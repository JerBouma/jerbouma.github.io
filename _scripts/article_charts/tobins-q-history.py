"""The charts of /articles/tobins-q-history.

Writes assets/data/article-charts/tobins-q-history.json and nothing else. The balance sheet and the
investment of US nonfinancial companies come straight from the Financial Accounts on FRED (free key in
FRED_API_KEY), until the Finance Toolkit has them as get_corporate_balance_sheet and
get_aggregate_tobins_q_ratio. Share returns, CAPE and consumer prices are a Finance Toolkit call.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/tobins-q-history.py
"""

import json
import logging
import os
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
import statsmodels.api as sm
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "tobins-q-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
ACCOUNTS = "Federal Reserve, Financial Accounts of the United States (Z.1)"
SHILLER = "Robert Shiller, US stock market data"
END = "data to 31 December 2025"
# table B.103, nonfinancial corporate business; levels at the end of a quarter, investment at an annual rate
SERIES = {
    "equity": "BOGZ1LM103181105Q", "net worth": "TNWMVBSNNCB", "liabilities": "TLBSNNCB", "assets": "TABSNNCB",
    "fixed": "BOGZ1FL105013865Q", "ip": "NCBNIPPCCB", "investment": "BOGZ1FA105013005Q", "depreciation": "BOGZ1FA106330005Q",
    "published": "NCBCEPNW",
}


def fred(series: str) -> pd.Series:
    params = {"series_id": series, "api_key": os.environ["FRED_API_KEY"], "file_type": "json"}
    for _ in range(5):
        response = requests.get("https://api.stlouisfed.org/fred/series/observations", params=params, timeout=90)
        if response.ok:
            return pd.Series({pd.Period(o["date"], "Q"): float(o["value"]) for o in response.json()["observations"] if o["value"] != "."})
        time.sleep(3)
    raise RuntimeError(f"{series} answered {response.status_code}")


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, label, title, frame, fmt="percent", digits=4, area=False) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": [{"name": c, "data": values(frame[c], digits), **({"area": True} if area else {})} for c in frame]}


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    us = pd.DataFrame({name: fred(code) for name, code in SERIES.items()}).astype(float)
    shiller = Economics(start_date="1947-01-01", end_date="2025-12-31", rounding=8).get_shiller_stock_market_data().astype(float)
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    ends = shiller[shiller.index.month % 3 == 0]
    ends.index = ends.index.asfreq("Q")
    us["cape"], us["wealth"], us["cpi"] = ends["CAPE"], ends["Real Total Return Price"], ends["Consumer Price Index"]
    us = us.loc["1951Q4":"2025Q4"]
    us["q"] = us["equity"] / us["net worth"]
    us["whole"] = (us["equity"] + us["liabilities"]) / us["assets"]
    q = us["q"]
    facts["largest gap with the published ratio"] = (q - us["published"] / 100).abs().max()

    # 1. Q itself
    facts["q"] = us.loc[["1951Q4", "1974Q3", "1982Q2", "2000Q1", "2009Q1", "2025Q3", "2025Q4"], ["q", "whole", "cape"]].round(3).to_dict("index")
    facts["low, high, last below 1"] = [str(q.idxmin()), str(q.idxmax()), str(q[q < 1].index[-1])]
    facts["averages"] = {"all": q.mean(), "to 2001": q[:"2001Q4"].mean(), "from 2002": q["2002Q1":].mean(), "share below 1": (q < 1).mean()}
    out["tbq-level"] = {
        "type": "tabs", "title": "Tobin's Q of US nonfinancial companies", "subtitle": "End of quarter, fourth quarter of 1951 to fourth quarter of 2025", "source": f"{ACCOUNTS}, {END}",
        "note": ["The first tab divides the market value of the shares by net worth: all assets minus all debts, with buildings, machines, software and inventories at what they would cost to buy and land at market value. The Federal Reserve publishes this ratio itself, as corporate equities as a percentage of net worth.",
                 "The second tab is closer to what Tobin wrote: shares plus debts, divided by all assets. Both are always above 1 at the same time. Debts are at their book value.",
                 "The shares include those of companies without a listing and the American subsidiaries of foreign companies. Banks and insurers are left out."],
        "tabs": [chart("line", "Shares", "Market value of the shares divided by net worth", q.to_frame("Tobin's Q"), "ratio", area=True),
                 chart("line", "Shares and debt", "Market value of shares plus debts, divided by all assets", us["whole"].to_frame("Tobin's Q"), "ratio", area=True)],
    }

    # 2. what moved in the ten years after a Q below and above 1
    real = us[["equity", "net worth", "fixed"]].div(us["cpi"], axis=0)
    moves = (real.shift(-40) / real - 1).assign(end=q.shift(-40), start=q).dropna()
    tables = {}
    for name, (a, b) in {"to 2001": ("1951Q4", "2001Q4"), "all": ("1951Q4", "2015Q4")}.items():
        tables[name] = moves.loc[a:b].groupby(np.where(moves.loc[a:b, "start"] < 1, "Q below 1", "Q above 1")).mean().loc[["Q below 1", "Q above 1"]]
        facts[f"ten years after, {name}"] = tables[name].round(3).to_dict("index")
    names = {"equity": "Value of the shares", "net worth": "Net worth"}
    out["tbq-moves"] = {
        "type": "tabs", "title": "Change in share value and in net worth over the next ten years", "subtitle": "Average total change over ten years after inflation, US nonfinancial companies", "source": f"{ACCOUNTS}; {SHILLER}, {END}",
        "note": ["The value of the shares is the total of all companies. It also changes when companies issue or buy back shares, so it isn't a return. Net worth also rises when land gets more expensive or when a company adds savings.",
                 f"The stock of buildings, equipment and intellectual property alone grew by {tables['to 2001'].loc['Q above 1', 'fixed']:.0%} after a Q above 1 and by {tables['to 2001'].loc['Q below 1', 'fixed']:.0%} after one below 1, for starts up to 2001.",
                 "The periods of ten years overlap. The first tab has starts from the fourth quarter of 1951 to the fourth quarter of 2001, the second up to the fourth quarter of 2015."],
        "tabs": [chart("bar", "Starts up to 2001", "Change over the next ten years, starts from 1951 to 2001", tables["to 2001"][list(names)].rename(columns=names)),
                 chart("bar", "All starts", "Change over the next ten years, starts from 1951 to 2015", tables["all"][list(names)].rename(columns=names))],
    }

    # 3. investment over four quarters as a share of the stock of fixed assets, and what Q a year earlier implied
    stock = us["fixed"].shift(1)
    rates = pd.DataFrame({"gross": us["investment"] / stock, "wear": us["depreciation"] / stock}).rolling(4).mean()
    rates["net"] = rates["gross"] - rates["wear"]
    rates["earlier"] = np.log(q.shift(4))
    rates = rates.dropna()
    early, late = rates.loc[:"2001Q4"], rates.loc["2002Q1":]
    implied = pd.Series(np.polyval(np.polyfit(early["earlier"], early["net"], 1), rates["earlier"]), index=rates.index)
    gross_implied = np.polyval(np.polyfit(early["earlier"], early["gross"], 1), late["earlier"])
    miss = (rates["net"] - implied).loc["2002Q1":]
    facts["investment"] = {"to 2001": early.drop(columns="earlier").mean().round(4).to_dict(), "from 2002": late.drop(columns="earlier").mean().round(4).to_dict(), "first": str(rates.index[0]),
                           "by Q to 2001": early.groupby(early["earlier"] < 0)["net"].mean().round(4).to_dict(), "by Q from 2002": late.groupby(late["earlier"] < 0)["net"].mean().round(4).to_dict(),
                           "correlation": [early["earlier"].corr(early["net"]), late["earlier"].corr(late["net"])], "miss": miss.mean(), "closest": miss.max(), "quarters below": (miss < 0).mean(),
                           "gross miss": (late["gross"] - gross_implied).mean(), "2025": rates.loc["2025Q4"].round(4).to_dict(), "implied 2025": implied["2025Q4"]}
    out["tbq-invest"] = {
        "type": "tabs", "title": "Investment of US nonfinancial companies and what Q implied", "subtitle": f"Average of four quarters as a share of buildings, equipment and intellectual property, {rates.index[0]} to 2025Q4", "source": f"{ACCOUNTS}, {END}",
        "note": ["Net investment is what companies spend on buildings, equipment and intellectual property minus depreciation in the same period, at an annual rate, divided by the stock at the end of the quarter before.",
                 f"The second line in the first tab is a straight line between net investment and the logarithm of Q a year earlier, fitted on the quarters up to 2001 and carried on after it. The correlation between the two is {facts['investment']['correlation'][0]:.2f} up to 2001 and {facts['investment']['correlation'][1]:.2f} from 2002.",
                 f"With spending before depreciation the same line misses by only {abs(facts['investment']['gross miss']) * 100:.1f} percentage points a year from 2002, against {abs(facts['investment']['miss']) * 100:.1f} for net investment."],
        "tabs": [chart("line", "Net investment", "Net investment and what Q implied, share of the capital stock", pd.DataFrame({"Net investment": rates["net"], "Implied by Q": implied})),
                 chart("line", "Spending and depreciation", "Spending and depreciation, share of the capital stock", rates[["gross", "wear"]].rename(columns={"gross": "Spending", "wear": "Depreciation"}))],
    }

    # 4. returns on shares in the next ten years, and the forecast of the time
    us["next"] = (us["wealth"].shift(-40) / us["wealth"]) ** (1 / 10) - 1
    sample = us.dropna(subset="next")
    split = {}
    for name, (a, b) in {"Starts 1951 to 2001": ("1951Q4", "2001Q4"), "Starts 2002 to 2015": ("2002Q1", "2015Q4")}.items():
        part = sample.loc[a:b]
        split[name] = part["next"].groupby(np.where(part["q"] < 1, "Q below 1", "Q above 1")).agg(["mean", "count"])
        fit = sm.OLS(part["next"], sm.add_constant(np.log(part["q"]))).fit(cov_type="HAC", cov_kwds={"maxlags": 40})
        split[name + " t"] = float(fit.tvalues.iloc[1])
        facts[f"returns, {name}"] = {**split[name].round(4).to_dict("index"), "t": split[name + " t"], "whole": part["next"].groupby(part["whole"] < 1).mean().round(4).to_dict()}
    facts["quarters below 1 from 2002"] = [str(i) for i in sample.loc["2002Q1":].index[sample.loc["2002Q1":, "q"] < 1]]
    rows = {}
    for i in range(79, len(sample)):
        past = sample.iloc[: i - 39]
        rows[sample.index[i]] = {"What shares returned": sample["next"].iloc[i], "Forecast with Q": np.polyval(np.polyfit(np.log(past["q"]), past["next"], 1), np.log(sample["q"].iloc[i])),
                                 "Average until then": past["next"].mean(), "cape": np.polyval(np.polyfit(np.log(past["cape"]), past["next"], 1), np.log(sample["cape"].iloc[i]))}
    forecast = pd.DataFrame(rows).T
    missed = forecast.drop(columns="What shares returned").rsub(forecast["What shares returned"], axis=0)
    for a, b in (("1971Q3", "1989Q4"), ("1990Q1", "2015Q4"), ("1971Q3", "2015Q4")):
        facts[f"forecast {a} to {b}"] = {"bias": missed.loc[a:b].mean().round(4).to_dict(), "absolute": missed.loc[a:b].abs().mean().round(4).to_dict(), "too low": (missed.loc[a:b] > 0).mean().round(3).to_dict()}
    facts["forecasts"] = forecast.loc[["1982Q2", "1999Q4", "2010Q4", "2015Q4"]].round(4).to_dict("index")
    size = missed.abs().mean() * 100
    later = missed.loc["1990Q1":].abs().mean() * 100
    table = pd.DataFrame({side: [split[p].loc[side, "mean"] for p in ("Starts 1951 to 2001", "Starts 2002 to 2015")] for side in ("Q below 1", "Q above 1")}, index=["Starts 1951 to 2001", "Starts 2002 to 2015"])
    n = {p: split[p]["count"] for p in table.index}
    out["tbq-returns"] = {
        "type": "tabs", "title": "Return on US shares in the ten years after a low and a high Q", "subtitle": "Per year after inflation, dividends included, by the quarter at the start, 1951Q4 to 2015Q4", "source": f"{ACCOUNTS}; {SHILLER}, {END}",
        "note": [f"Quarters below and above 1: {n['Starts 1951 to 2001']['Q below 1']} and {n['Starts 1951 to 2001']['Q above 1']} up to 2001, {n['Starts 2002 to 2015']['Q below 1']} and {n['Starts 2002 to 2015']['Q above 1']} from 2002. The periods of ten years overlap, so the 14 years from 2002 hold only about two separate periods.",
                 f"A regression of the return on the logarithm of Q has a t-statistic of {split['Starts 1951 to 2001 t']:.1f} up to 2001 and {split['Starts 2002 to 2015 t']:.1f} after it, with Newey-West standard errors of 40 lags. The second one rests on so few separate periods that it says little.",
                 f"The forecasts in the second tab only use periods of ten years that were complete at that moment. From 1971 to 2015 they are wrong by {size['Forecast with Q']:.1f} points a year on average, against {size['cape']:.1f} with CAPE and {size['Average until then']:.1f} with the plain average. From 1990 that is {later['Forecast with Q']:.1f}, {later['cape']:.1f} and {later['Average until then']:.1f}."],
        "tabs": [chart("bar", "Low and high Q", "Return in the next ten years, by Q at the start", table),
                 chart("line", "Forecast", "Forecast with Q and what shares returned", forecast[["What shares returned", "Forecast with Q", "Average until then"]])],
    }

    # 5. what the balance sheet leaves out
    last = us.loc["2025Q4"]
    facts["2025, trillions"] = {"shares": last["equity"] / 1e6, "net worth": last["net worth"] / 1e6, "gap": (last["equity"] - last["net worth"]) / 1e6, "intellectual property": last["ip"] / 1e6, "gap over ip": (last["equity"] - last["net worth"]) / last["ip"]}
    facts["q with more ip"] = {f"{k + 1} times": last["equity"] / (last["net worth"] + k * last["ip"]) for k in (1, 2, 3)}
    share = us["ip"] / us["fixed"]
    facts["ip share"] = share.loc[["1951Q4", "2001Q4", "2025Q4"]].round(4).to_dict()
    double, triple = us["equity"] / (us["net worth"] + us["ip"]), us["equity"] / (us["net worth"] + 2 * us["ip"])
    facts["triple"] = {"2000Q1": triple["2000Q1"], "2025Q4": triple["2025Q4"], "to 2001": triple[:"2001Q4"].mean()}
    out["tbq-missing"] = {
        "type": "tabs", "title": "Tobin's Q with more intangible assets", "subtitle": "US nonfinancial companies, end of quarter, fourth quarter of 1951 to fourth quarter of 2025", "source": f"{ACCOUNTS}, {END}",
        "note": ["The national accounts count three kinds of intellectual property: software, research and development, and originals such as films and books. A brand, staff training or the way a company is organised isn't on this balance sheet.",
                 "The second line in the first tab counts intellectual property three times instead of once in every quarter, as a rough allowance for what is left out. It is a what-if and not an estimate."],
        "tabs": [chart("line", "Q with more intangibles", "Tobin's Q with intellectual property counted once and three times", pd.DataFrame({"As published": q, "Counted three times": triple}), "ratio"),
                 chart("line", "Share of intellectual property", "Intellectual property, share of buildings, equipment and intellectual property", share.to_frame("Intellectual property"), area=True)],
    }
    return out, facts


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value if isinstance(value, (str, int)) else round(float(value), 4)


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for name, value in plain(numbers).items():
        print(name, json.dumps(value))
