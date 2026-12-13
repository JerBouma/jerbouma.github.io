"""The charts of /articles/buffett-indicator-market-cap-to-gdp.

Writes assets/data/article-charts/buffett-indicator-market-cap-to-gdp.json and nothing else. The market
value of all US corporations and its ratio to GDP come straight from the Financial Accounts on FRED (free
key in FRED_API_KEY) and the other countries from the World Bank, until the Finance Toolkit has them as
get_stock_market_capitalization_to_gdp_ratio. Everything else is a Finance Toolkit call.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/buffett-indicator-market-cap-to-gdp.py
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

SLUG = "buffett-indicator-market-cap-to-gdp"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
ACCOUNTS = "Federal Reserve, Financial Accounts of the United States (Z.1)"
BEA = "US Bureau of Economic Analysis"
SHILLER = "Robert Shiller, US stock market data"
END = "data to 31 December 2025"
COUNTRIES = ["Australia", "Belgium", "Denmark", "Finland", "France", "Germany", "Italy", "Japan", "Netherlands", "Norway", "Portugal", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States"]
LATEST = {"Switzerland": "Switzerland", "South Africa": "South Africa", "United States": "United States", "Canada": "Canada", "Japan": "Japan", "Korea, Rep.": "South Korea", "Australia": "Australia", "China": "China", "Spain": "Spain", "Germany": "Germany", "Brazil": "Brazil"}


def download(url: str, **params) -> dict:
    for _ in range(5):
        response = requests.get(url, params=params, timeout=90)
        if response.ok:
            return response.json()
        time.sleep(3)
    raise RuntimeError(f"{url.split('?')[0]} answered {response.status_code}")


def fred(series: str) -> pd.Series:
    data = download("https://api.stlouisfed.org/fred/series/observations", series_id=series, api_key=os.environ["FRED_API_KEY"], file_type="json")
    return pd.Series({pd.Period(o["date"], "Q"): float(o["value"]) for o in data["observations"] if o["value"] != "."})


def world_bank() -> pd.DataFrame:
    data = download("https://api.worldbank.org/v2/country/all/indicator/CM.MKT.LCAP.GD.ZS", format="json", per_page=20000)[1]
    frame = pd.DataFrame([(r["country"]["value"], int(r["date"]), r["value"] / 100) for r in data if r["value"] is not None], columns=["country", "year", "ratio"])
    return frame.pivot(index="year", columns="country", values="ratio")


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def line(label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    return {"type": "line", "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": [{"name": c, "data": values(frame[c], digits)} for c in frame], **extra}


def bars(label, title, frame, **extra) -> dict:
    return {"type": "bar", "label": label, "title": title, "x": [str(i) for i in frame.index], "format": "percent", "series": [{"name": c, "data": values(frame[c])} for c in frame], **extra}


def t_value(y, x, lags=60) -> float:
    data = pd.concat([y, x], axis=1).dropna()
    return float(sm.OLS(data.iloc[:, 0], sm.add_constant(data.iloc[:, 1:])).fit(cov_type="HAC", cov_kwds={"maxlags": lags}).tvalues.iloc[1])


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1947-01-01", end_date="2025-12-31", rounding=8)
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    ends = shiller[shiller.index.month % 3 == 0]
    ends.index = ends.index.asfreq("Q")
    share = economics.get_corporate_profits(share_of_income=True)["Profits After Tax"].astype(float)
    share.index = pd.PeriodIndex(share.index.astype(str), freq="Q")

    gdp = fred("GDP") * 1000
    us = pd.DataFrame({"ratio": fred("BOGZ1LM883164105Q") / gdp, "listed": fred("BOGZ1LM883164115Q") / gdp, "cape": ends["CAPE"], "wealth": ends["Real Total Return Price"], "share": share}).loc["1951Q4":"2025Q4"]
    us["next"] = (us["wealth"].shift(-40) / us["wealth"]) ** (1 / 10) - 1
    us["multiple"] = us["ratio"] / us["share"]
    ratio, following = us["ratio"], us["next"].dropna()

    # 1. the ratio itself; listed companies are only separate from the fourth quarter of 1996
    facts["ratio"] = us.loc[["1951Q4", "1982Q2", "1999Q4", "2000Q1", "2001Q3", "2001Q4", "2009Q1", "2018Q3", "2021Q4", "2022Q3", "2025Q4"], ["ratio", "listed", "share", "multiple", "cape"]].round(4).to_dict("index")
    facts["lowest"], facts["highest"] = str(ratio.idxmin()), str(ratio.idxmax())
    facts["last below 80%"], facts["last below 200%"], facts["first above 200%"] = str(ratio[ratio < 0.8].index[-1]), str(ratio[ratio < 2].index[-1]), str(ratio[ratio > 2].index[0])
    for start in ("2001Q4", "2018Q3"):
        facts[f"real return {start} to 2025Q4"] = (us["wealth"]["2025Q4"] / us["wealth"][start]) ** (4 / (len(us.loc[start:]) - 1)) - 1
    out["bi-ratio"] = {
        "type": "tabs", "title": "Market value of US corporations as a share of GDP", "subtitle": "End of quarter, fourth quarter of 1951 to fourth quarter of 2025", "source": f"{ACCOUNTS}; {BEA}, {END}",
        "note": ["The market value is that of all corporate equities issued by US companies, divided by GDP at an annual rate. It includes companies that aren't listed.",
                 "The Federal Reserve shows listed companies separately from the fourth quarter of 1996. Before it, private companies are part of the same series, so a series of listed companies only would break in that quarter.",
                 f"In his article of December 2001 Buffett says the ratio approached 200% in 1999 and 2000 and was 133% 'recently'. This series has {ratio['2000Q1']:.0%} in the first quarter of 2000, and {ratio['2001Q3']:.0%} and {ratio['2001Q4']:.0%} in the last two quarters of 2001. He divided by GNP, which differs from GDP by about 1%."],
        "tabs": [line("All corporations", "Market value of all US corporations, share of GDP", ratio.to_frame("All corporations"), area=True),
                 line("Listed only", "Market value with and without private companies, share of GDP", us.loc["1996Q4":, ["ratio", "listed"]].rename(columns={"ratio": "All corporations", "listed": "Listed companies"}))],
    }

    # 2. what shares returned in the next ten years, per level of the ratio
    levels = pd.cut(ratio, [0, 0.6, 0.8, 1, 1.5, 9], labels=["Below 60%", "60 to 80%", "80 to 100%", "100 to 150%", "Above 150%"])
    group = following.groupby(levels.loc[following.index], observed=False)
    early = pd.Series(np.where(following.index < pd.Period("2002Q1"), "Start up to 2001", "Start from 2002"), index=following.index)
    facts["next ten years per level"] = group.agg(["mean", "min", "max", "count"]).round(4).to_dict("index")
    facts["early and late"] = following.groupby([early, np.where(ratio.loc[following.index] < 0.8, "below 80%", "above 80%")]).agg(["mean", "min", "max", "count"]).round(4).to_dict("index")
    known = following.loc[:"1991Q4"]
    facts["outcome known in 2001"] = known.groupby(ratio.loc[known.index] < 0.8).agg(["mean", "count"]).round(4).to_dict("index")
    facts["all starts"] = following.mean()
    for name, (a, b) in {"1951-2001": ("1951Q4", "2001Q4"), "2002-2015": ("2002Q1", "2015Q4"), "all": ("1951Q4", "2015Q4")}.items():
        for measure in ("ratio", "cape"):
            facts[f"corr {measure} {name}"] = np.corrcoef(np.log(us.loc[a:b, measure]), us.loc[a:b, "next"])[0, 1]
    facts["t"] = {m: t_value(us["next"], np.log(us[m])) for m in ("ratio", "cape")}
    both = pd.concat([us["next"], np.log(us[["ratio", "cape"]])], axis=1).dropna()
    facts["t both"] = sm.OLS(both["next"], sm.add_constant(both[["ratio", "cape"]])).fit(cov_type="HAC", cov_kwds={"maxlags": 60}).tvalues.round(2).to_dict()
    counts = ", ".join(f"{int(n)}" for n in group.count())
    out["bi-returns"] = {
        "type": "tabs", "title": "Return on US shares in the ten years after each level of the ratio", "subtitle": "Average per year after inflation, dividends included, starts from the fourth quarter of 1951 to the fourth quarter of 2015", "source": f"{ACCOUNTS}; {BEA}; {SHILLER}, {END}",
        "note": [f"Quarters per group, from low to high: {counts}. The periods of ten years overlap, so these {len(following)} quarters hold only about seven separate periods.",
                 f"A regression of the ten-year return on the logarithm of the ratio has a t-statistic of {facts['t']['ratio']:.1f}, and {facts['t']['cape']:.1f} for CAPE, with Newey-West standard errors of 60 lags. With both in one regression the ratio adds nothing to CAPE.",
                 "The second tab shows the quarters below and above 80%, with the starts split at the end of 2001, when Buffett's article came out. After 2001 no quarter was below 80%. With listed companies only, the last quarter of 2008 and the first of 2009 were."],
        "tabs": [bars("By level", "Return in the next ten years per level of the ratio", group.mean().to_frame("Return per year")),
                 bars("Before and after 2001", "Return in the next ten years, starts up to 2001 and from 2002", pd.DataFrame({"Return per year": [facts["early and late"][("Start up to 2001", "below 80%")]["mean"], facts["early and late"][("Start up to 2001", "above 80%")]["mean"], facts["early and late"][("Start from 2002", "above 80%")]["mean"]]}, index=["Below 80%, up to 2001", "Above 80%, up to 2001", "Above 80%, from 2002"]))],
    }

    # 3. the forecast someone could have made at the time, only with ten-year returns that were complete
    rows = {}
    for i in range(79, len(following)):
        past = us.iloc[: i - 39]
        fit = {m: np.polyfit(np.log(past[m]), past["next"], 1) for m in ("ratio", "cape")}
        rows[us.index[i]] = {"What shares returned": us["next"].iloc[i], "Forecast with the ratio": np.polyval(fit["ratio"], np.log(ratio.iloc[i])), "Average until then": past["next"].mean(), "Forecast with CAPE": np.polyval(fit["cape"], np.log(us["cape"].iloc[i]))}
    forecast = pd.DataFrame(rows).T
    miss = forecast.drop(columns="What shares returned").rsub(forecast["What shares returned"], axis=0)
    facts["forecast start"] = str(forecast.index[0])
    facts["forecast misses"] = {a: {"bias": miss.loc[a:].mean().round(4).to_dict(), "absolute": miss.loc[a:].abs().mean().round(4).to_dict(), "too low": (miss.loc[a:] > 0).mean().round(3).to_dict()} for a in ("1971Q3", "1990Q1")}
    facts["forecast quarters"] = forecast.loc[["1974Q3", "1989Q4", "1999Q4", "2009Q1", "2010Q4", "2015Q4"]].round(4).to_dict("index")
    first = miss["Forecast with the ratio"]
    facts["last quarter forecast too high"] = str(first[first < 0].index[-1])
    out["bi-forecast"] = {
        "type": "tabs", "title": "Forecast of the next ten years and what shares returned", "subtitle": "US shares, per year after inflation, by the quarter in which the forecast is made, third quarter of 1971 to fourth quarter of 2015", "source": f"{ACCOUNTS}; {BEA}; {SHILLER}, {END}",
        "note": ["Each quarter a straight line is fitted between the logarithm of the ratio and the return of the ten years after it, only with periods of ten years that were complete by then. The forecast is what that line gives for the ratio of that quarter. The second tab does the same with CAPE.",
                 f"From 1990 to 2015 the forecast with the ratio is wrong by {miss.loc['1990Q1':, 'Forecast with the ratio'].abs().mean() * 100:.1f} points a year on average, that with CAPE by {miss.loc['1990Q1':, 'Forecast with CAPE'].abs().mean() * 100:.1f} and the average of all earlier periods by {miss.loc['1990Q1':, 'Average until then'].abs().mean() * 100:.1f}."],
        "tabs": [line("The ratio", "Forecast with the ratio of market value to GDP", forecast[["What shares returned", "Forecast with the ratio", "Average until then"]]),
                 line("CAPE", "Forecast with CAPE", forecast[["What shares returned", "Forecast with CAPE", "Average until then"]])],
    }

    # 4. the ratio is the profit share times what is paid for a dollar of profit
    facts["shares"] = {f"{a} to {b}": us.loc[a:b, ["share", "multiple"]].mean().round(4).to_dict() for a, b in (("1951Q4", "1999Q4"), ("1951Q4", "2001Q4"), ("2010Q1", "2025Q4"))}
    facts["above 6.5%"] = {"last below": str(us["share"][us["share"] < 0.065].index[-1]), "share of quarters up to 2001": float((us.loc[:"2001Q4", "share"] > 0.065).mean())}
    for a in ("1951Q4", "1982Q2"):
        facts[f"part of rise from profits since {a}"] = np.log(us["share"]["2025Q4"] / us["share"][a]) / np.log(ratio["2025Q4"] / ratio[a])
    facts["2025 ratio with the old profit share"] = us["multiple"]["2025Q4"] * us.loc[:"2001Q4", "share"].mean()
    facts["2025 ratio with the old multiple"] = us["share"]["2025Q4"] * us.loc[:"2001Q4", "multiple"].mean()
    out["bi-parts"] = {
        "type": "tabs", "title": "Profits and the price of profits", "subtitle": "United States, fourth quarter of 1951 to fourth quarter of 2025", "source": f"{BEA}; {ACCOUNTS}, {END}",
        "note": ["Profits are corporate profits after tax from the national accounts, with the adjustments for inventories and depreciation, as a share of gross domestic income. That is the same economy as GDP, measured by what is earned in it. The profits include what US companies earn abroad.",
                 "The second tab divides the market value by these profits. The profit share times this multiple gives the ratio of the first chart, apart from the small difference between GDP and gross domestic income.",
                 f"In logarithms the profit share accounts for {facts['part of rise from profits since 1982Q2']:.0%} of the rise since the second quarter of 1982 and {facts['part of rise from profits since 1951Q4']:.0%} of that since the end of 1951."],
        "tabs": [line("Profit share", "Profits after tax, share of gross domestic income", us["share"].to_frame("Profits after tax"), area=True),
                 line("Price of profits", "Market value of US corporations divided by their profits", us["multiple"].to_frame("Times profits"), "number", 2, area=True)],
    }

    # 5. other countries: levels at the end of 2025, and returns against each market's own average
    bank = world_bank()
    latest = bank.loc[2025, list(LATEST)].rename(LATEST).sort_values(ascending=False)
    facts["2025 by country"], facts["Hong Kong"], facts["US World Bank"] = latest.round(3).to_dict(), bank.loc[2025, "Hong Kong SAR, China"], bank.loc[2025, "United States"]
    long = Economics(start_date="1900-01-01", end_date="2020-12-31", rounding=8)
    returns = long.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)[COUNTRIES]
    returns.index = returns.index.astype(str).astype(int)
    decade = np.expm1(np.log1p(returns).rolling(10).mean().shift(-10))
    start = bank[COUNTRIES].loc[1975:2010]
    data = pd.DataFrame({"own": (start / start.mean()).stack(), "next": decade.stack(), "level": start.stack()}).dropna()
    table = data.groupby([data.index.get_level_values(1), np.where(data["own"] < 1, "Below own average", "Above own average")])["next"].mean().unstack()[["Below own average", "Above own average"]]
    facts["sixteen countries"] = {"table": table.round(4).to_dict("index"), "pooled": data.groupby(data["own"] < 1)["next"].agg(["mean", "count"]).round(4).to_dict("index"), "mean of countries": table.mean().round(4).to_dict(), "better below": int((table.iloc[:, 0] > table.iloc[:, 1]).sum())}
    average = pd.DataFrame({"ratio": start.mean(), "return": np.expm1(np.log1p(returns.loc[1976:2020]).mean())})
    facts["corr of average level and return"] = average.corr().iloc[0, 1]
    facts["average level"] = average.round(3).to_dict("index")
    order = table.iloc[:, 0].sort_values(ascending=False).index
    out["bi-countries"] = {
        "type": "tabs", "title": "Stock market value as a share of GDP in other countries", "subtitle": "Listed domestic companies; returns per year after inflation", "source": "World Bank, World Development Indicators, data to 31 December 2025; Jordà-Schularick-Taylor Macrohistory Database (R6), data to 31 December 2020",
        "note": ["The World Bank counts listed domestic companies and leaves out private ones, so its figure for the United States is lower than the Federal Reserve's. Hong Kong is left out of the first tab, because at more than 1,400% of GDP it would flatten the rest. India is left out because its figure nearly doubles in 2025, from 136% to 267%, which is far more than share prices did.",
                 "The second tab takes each year from 1975 to 2010 with a figure, compares it with the country's own average over those years and shows the return of the ten years after it. That average was only known afterwards. Some series are shorter: Portugal starts in 1997, Finland in 1982, and Denmark, Finland and Sweden end before 2006."],
        "tabs": [bars("Level in 2025", "Stock market value at the end of 2025, share of GDP", latest.to_frame("Share of GDP")),
                 bars("Next ten years", "Return in the next ten years, by the country's own average ratio", table.loc[order])],
    }

    # 6. the ratio against its own past twenty years, which anyone could see at the time
    past = ratio.rolling(80).mean()
    relative = (ratio / past).dropna()
    sample = pd.DataFrame({"relative": relative, "next": us["next"]}).dropna()
    facts["against own past"] = {name: sample.loc[a:b].groupby(sample.loc[a:b, "relative"] < 1)["next"].agg(["mean", "count"]).round(4).to_dict("index") for name, (a, b) in {"all": ("1971Q3", "2015Q4"), "to 2001": ("1971Q3", "2001Q4"), "from 2002": ("2002Q1", "2015Q4")}.items()}
    facts["against own past start"], facts["against own past 2025"] = str(sample.index[0]), relative["2025Q4"]
    facts["against own past t"] = t_value(sample["next"], np.log(sample["relative"]))
    facts["last below own past"] = str(relative[relative < 1].index[-1])
    sixty = (ratio / ratio.rolling(60).mean()).dropna()
    other = pd.DataFrame({"relative": sixty, "next": us["next"]}).dropna()
    facts["fifteen years"] = other.groupby(other["relative"] < 1)["next"].agg(["mean", "count"]).round(4).to_dict("index")
    split = facts["against own past"]
    out["bi-own"] = {
        "type": "tabs", "title": "The ratio against its own past twenty years", "subtitle": "Market value of US corporations as a share of GDP, third quarter of 1971 to fourth quarter of 2025; returns per year after inflation", "source": f"{ACCOUNTS}; {BEA}; {SHILLER}, {END}",
        "note": [f"The average covers the 80 quarters up to and including each quarter. The second tab has {split['all'][True]['count']} starts below it and {split['all'][False]['count']} above it, from the third quarter of 1971 to the fourth quarter of 2015. Of the starts from 2002 only {split['from 2002'][True]['count']} are below it, all from 2008 to 2011.",
                 f"With an average of 15 years the returns are {facts['fifteen years'][True]['mean']:.1%} below and {facts['fifteen years'][False]['mean']:.1%} above. The t-statistic of the regression on the distance from the 20-year average is {facts['against own past t']:.1f}, with Newey-West standard errors of 60 lags."],
        "tabs": [line("The ratio", "The ratio and its average of the past twenty years", pd.DataFrame({"Ratio": ratio, "Average of past 20 years": past}).loc["1971Q3":]),
                 bars("Next ten years", "Return in the next ten years, below and above the 20-year average", pd.DataFrame({"Below the average": [split[k][True]["mean"] for k in ("to 2001", "from 2002")], "Above the average": [split[k][False]["mean"] for k in ("to 2001", "from 2002")]}, index=["Start up to 2001", "Start from 2002"]))],
    }
    facts["below own past from 2002"] = [str(i) for i in sample.loc["2002Q1":].index[sample.loc["2002Q1":, "relative"] < 1]]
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
    print(json.dumps(plain(numbers), indent=None))
