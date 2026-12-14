"""The charts of /articles/buyback-yield-history.

Writes assets/data/article-charts/buyback-yield-history.json and nothing else. The shares that US
nonfinancial companies issue and retire come from the Financial Accounts on FRED (free key in FRED_API_KEY)
and the Enhanced Financial Accounts of the Federal Reserve, until the Finance Toolkit has them as
get_corporate_equity_issuance. Everything else is a Finance Toolkit call (key in
FINANCIAL_MODELING_PREP_API_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/buyback-yield-history.py
"""

import io
import json
import logging
import os
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "buyback-yield-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
ACCOUNTS = "Federal Reserve, Financial Accounts of the United States (Z.1)"
DETAIL = "https://www.federalreserve.gov/releases/efa/equity-issuance-retirement-quarterly-historical.csv"
SHILLER = "Robert Shiller, US stock market data"
END = "data to 31 December 2025"
# nonfinancial corporate business, millions of dollars; flows per quarter, not at an annual rate
SERIES = {"issuance": "BOGZ1FU103164103Q", "dividends": "BOGZ1FU106121075Q", "value": "NCBCEL"}
# the Dow Jones Industrial Average at the end of 2015, without DD, GE, UTX (now RTX), HD, NKE and WMT
COMPANIES = {
    "AAPL": "Apple", "AXP": "American Express", "BA": "Boeing", "CAT": "Caterpillar", "CSCO": "Cisco", "CVX": "Chevron", "DIS": "Disney", "GS": "Goldman Sachs",
    "IBM": "IBM", "INTC": "Intel", "JNJ": "Johnson & Johnson", "JPM": "JPMorgan Chase", "KO": "Coca-Cola", "MCD": "McDonald's", "MMM": "3M", "MRK": "Merck",
    "MSFT": "Microsoft", "PFE": "Pfizer", "PG": "Procter & Gamble", "TRV": "Travelers", "UNH": "UnitedHealth", "V": "Visa", "VZ": "Verizon", "XOM": "ExxonMobil",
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


def chart(kind, label, title, frame, fmt="percent", digits=4, area=False, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": [{"name": c, "data": values(frame[c], digits), **({"area": True} if area else {})} for c in frame], **extra}


def by_year(frame):
    frame = frame.astype(float)
    frame.index = [int(str(i)[:4]) for i in frame.index]
    return frame


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1951-01-01", end_date="2025-12-31", rounding=8)
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    ends = shiller[shiller.index.month % 3 == 0]
    ends.index = ends.index.asfreq("Q")

    # 1. dividends, and dividends plus the shares retired on balance; quarterly flows start in 1952
    us = pd.DataFrame({name: fred(code) for name, code in SERIES.items()}).loc["1952Q1":"2025Q4"]
    us["Dividends"] = ends["Dividend"] / ends["Price"]
    us["Net retirement"] = -us["issuance"].rolling(4).sum() / us["value"]
    us["With net retirement"] = us["Dividends"] + us["Net retirement"]
    us["Fed dividends"] = us["dividends"].rolling(4).sum() / us["value"]
    us["wealth"] = ends["Real Total Return Price"]
    us = us.loc["1952Q4":]
    spans = {"1952 to 1983": ("1952Q4", "1983Q4"), "1984 to 2025": ("1984Q1", "2025Q4"), "1984 to 1990": ("1984Q1", "1990Q4"), "1991 to 2025": ("1991Q1", "2025Q4"), "2016 to 2025": ("2016Q1", "2025Q4")}
    averages = pd.DataFrame({name: us.loc[a:b, ["Dividends", "Net retirement", "With net retirement", "Fed dividends"]].mean() for name, (a, b) in spans.items()}).T
    averages["Fed total"] = averages["Fed dividends"] + averages["Net retirement"]
    facts["averages"] = averages.to_dict("index")
    facts["at"] = us.loc[["1982Q4", "1984Q4", "2007Q4", "2025Q4"], ["Dividends", "Net retirement", "With net retirement"]].rename(index=str).to_dict("index")
    facts["share of quarters with net retirement"] = {"to 1983": (us.loc[:"1983Q4", "Net retirement"] > 0).mean(), "from 1984": (us.loc["1984Q1":, "Net retirement"] > 0).mean()}
    total = us[["Dividends", "With net retirement"]]
    out["bby-payout"] = {
        "type": "tabs", "title": "Dividend yield and total payout yield of US companies", "source": f"{SHILLER}; {ACCOUNTS}, {END}",
        "note": ["'With net retirement' adds the value of the shares that US nonfinancial companies retired over four quarters, minus the new shares they sold, as a share of the market value of those companies. It includes companies without a listing. The dividend yield is that of the S&P Composite.",
                 f"Retired shares are those bought back and those of companies taken over for cash. The second tab shows this part alone: below zero, companies sold more shares than they retired.",
                 f"The Federal Reserve has its own dividend series for these companies, after subtracting the dividends they receive, which drops in 2005 and 2018 when foreign profits were brought home. With it the total is {averages.loc['1952 to 1983', 'Fed total']:.1%} on average up to 1983 and {averages.loc['1984 to 2025', 'Fed total']:.1%} after it."],
        "tabs": [chart("line", "Yields", "Dividend yield, and the same with net share retirement", total, subtitle="Share of market value, per quarter, past four quarters, fourth quarter of 1952 to fourth quarter of 2025"),
                 chart("line", "Net retirement", "Shares retired minus new shares, as a share of market value", us[["Net retirement"]], area=True, subtitle="US nonfinancial companies, past four quarters, fourth quarter of 1952 to fourth quarter of 2025"),
                 chart("bar", "Averages", "Average yield per period", averages.loc[["1952 to 1983", "1984 to 2025", "1984 to 1990", "1991 to 2025"], ["Dividends", "With net retirement"]], subtitle="Average of the quarters in each period")],
    }

    # 2. what is behind the balance, from 1997
    response = requests.get(DETAIL, headers={"User-Agent": "Mozilla/5.0"}, timeout=90)
    response.raise_for_status()
    detail = pd.read_csv(io.StringIO(response.text), skipinitialspace=True)
    detail.columns = [c.strip() for c in detail.columns]
    detail.index = detail.pop("Date").str[:4].astype(int)
    detail = detail.apply(lambda c: pd.to_numeric(c.astype(str).str.replace(",", "").str.strip())).groupby(level=0).sum().loc[1997:2025]
    flows = pd.DataFrame({"Buybacks": detail["Retirements, Repurchases"], "Takeovers": detail["Retirements, Mergers and Acquisitions"], "New shares": detail["Issuance, Gross"]})
    value = us.loc[us.index.quarter == 4, "value"] / 1000
    value.index = value.index.year
    shares = flows.div(value.loc[1997:2025], axis=0)
    facts["flows total, trillions"] = (flows.sum() / 1000).to_dict()
    facts["flows 2025, billions"] = flows.loc[2025].to_dict()
    facts["flows average share"] = shares.mean().to_dict()
    facts["new shares above buybacks, years"] = int((flows["New shares"] > flows["Buybacks"]).sum())
    out["bby-flows"] = {
        "type": "tabs", "title": "Shares bought back, taken over and newly sold by US companies", "source": "Federal Reserve, Enhanced Financial Accounts, Equity Issuance and Retirement, " + END,
        "note": ["US nonfinancial companies, calendar years. 'Buybacks' are repurchases by listed companies. 'Takeovers' are shares retired in takeovers paid in cash, plus takeovers by foreign companies whichever way they are paid.",
                 "'New shares' are all shares sold for money by listed and private companies: stock market listings, later share sales, venture capital and private placements, and shares that employees pay for. The detail starts in the last quarter of 1996, so the first full year is 1997."],
        "tabs": [chart("line", "Dollars", "Value of shares per year, billions of dollars", flows * 1e9, "usd", 0, subtitle="US nonfinancial companies, per year, 1997 to 2025"),
                 chart("line", "Share of value", "Value of shares per year as a share of the market value", shares, subtitle="US nonfinancial companies, per year, as a share of the market value at the end of the year")],
    }

    # 3. the share count of large companies
    toolkit = Toolkit(list(COMPANIES), api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="2015-01-01", end_date="2025-12-31", benchmark_ticker=None)
    cash, income = toolkit.get_cash_flow_statement(), toolkit.get_income_statement()
    prices = toolkit.get_historical_data(period="monthly")["Close"][list(COMPANIES)]
    prices = prices.groupby([int(str(i)[:4]) for i in prices.index]).mean()
    spent = -by_year(cash.xs("Common Stock Purchased", level=1).T)[list(COMPANIES)]
    count = by_year(income.xs("Weighted Average Shares", level=1).T)[list(COMPANIES)]
    table = pd.DataFrame({"Bought back": (spent / prices).loc[2016:2025].sum() / count.loc[2015], "Fall in share count": 1 - count.loc[2025] / count.loc[2015], "spent": spent.loc[2016:2025].sum() / 1e9})
    table = table.sort_values("Bought back", ascending=False)
    facts["companies"] = table.round(3).to_dict("index")
    facts["companies median"] = table.median().to_dict()
    facts["fewer shares"] = int((table["Fall in share count"] > 0).sum())
    facts["spent total"] = table["spent"].sum()
    out["bby-count"] = {
        "type": "bar", "title": "Shares bought back and the fall in the share count", "subtitle": "2015 to 2025, as a share of the number of shares in 2015", "source": "Company filings and prices via FinancialModelingPrep, " + END,
        "note": ["The companies in the Dow Jones Industrial Average at the end of 2015. Six are left out: DuPont, General Electric and United Technologies because mergers and break-ups changed their number of shares, and Home Depot, Nike and Walmart because their fiscal year for 2025 ends in 2026.",
                 "The shares bought back are estimated: the money spent each year divided by the average price in that year, adjusted for stock splits. The share count is the average over the fiscal year, without options. Money spent includes shares withheld for the taxes of employees.",
                 "Prices before a spin-off are lowered by the value of the part that was split off, which makes the estimate slightly too high for companies such as 3M and IBM."],
        "x": list(table.index), "format": "percent", "series": [{"name": c, "data": values(table[c])} for c in ("Bought back", "Fall in share count")],
    }

    # 4. the S&P 500: buybacks before new shares
    recent = Economics(start_date="2001-01-01", end_date="2025-12-31", rounding=8)
    index = by_year(recent.get_implied_equity_risk_premium(period="yearly", show_columns=["S&P 500", "Cash Flow"]))
    december = by_year(shiller[shiller.index.month == 12])
    points = pd.DataFrame({"Dividends": december["Dividend"], "Buybacks": index["Cash Flow"] - december["Dividend"]}).loc[2001:2025]
    yields = points.div(index["S&P 500"], axis=0)
    facts["sp points"] = points.loc[[2007, 2009, 2021, 2022, 2025]].to_dict("index")
    facts["sp 2007-2009"] = (points.loc[2009] / points.loc[2007] - 1).to_dict()
    facts["sp 2019-2020"] = (points.loc[2020] / points.loc[2019] - 1).to_dict()
    facts["sp yields"] = {"average": yields.mean().to_dict(), "2007": yields.loc[2007].to_dict(), "2009": yields.loc[2009].to_dict(), "2025": yields.loc[2025].to_dict()}
    facts["buybacks below dividends"] = [int(i) for i in points.index[points["Buybacks"] < points["Dividends"]]]
    out["bby-sp500"] = {
        "type": "tabs", "title": "Dividends and buybacks of the S&P 500", "source": f"Aswath Damodaran (NYU Stern), Implied Equity Risk Premiums; {SHILLER}, {END}",
        "note": ["Damodaran adds up the dividends and buybacks of the index over the twelve months that were known at the end of each year. The buybacks here are that total minus the dividends in Shiller's data. The two sources don't cover exactly the same months, so a single year can be slightly off.",
                 "Buybacks are before any new shares, so this overstates how much money shareholders received on balance."],
        "tabs": [chart("line", "Index points", "Dividends and buybacks in index points", points, "number", 1, subtitle="S&P 500, twelve months to the end of each year, 2001 to 2025"),
                 chart("line", "Yields", "Dividend yield and buyback yield", yields, subtitle="S&P 500, share of the index level at the end of each year, 2001 to 2025")],
    }

    # 5. forecasts of the next ten years, made with the decades that had ended
    actual = ((us["wealth"].shift(-40) / us["wealth"]) ** (1 / 10) - 1).dropna()
    rows = {}
    for quarter in actual.loc["1988Q1":].index:
        known = actual.loc[: quarter - 40]
        row = {"Return that followed": actual[quarter], "Plain average": known.mean()}
        for name, column in {"Dividend yield": "Dividends", "With net retirement": "With net retirement"}.items():
            slope, start = np.polyfit(us.loc[known.index, column], known, 1)
            row[name] = start + slope * us.loc[quarter, column]
        rows[str(quarter)] = row
    forecast = pd.DataFrame(rows).T
    names = ["Dividend yield", "With net retirement", "Plain average"]
    errors = forecast[names].sub(forecast["Return that followed"], axis=0)
    misses = pd.DataFrame({"1988 to 2003": errors.loc[:"2003Q4"].abs().mean(), "2004 to 2015": errors.loc["2004Q1":].abs().mean(), "1988 to 2015": errors.abs().mean()}).T
    facts["misses"], facts["bias"], facts["forecasts"] = misses.to_dict("index"), errors.mean().to_dict(), len(errors)
    facts["dividend forecast too low"] = float((errors["Dividend yield"] < 0).mean())
    fit = lambda a, b: {c: np.corrcoef(us.loc[actual.loc[a:b].index, c], actual.loc[a:b])[0, 1] ** 2 for c in ("Dividends", "With net retirement")}
    facts["explained"] = {"1952-2015": fit("1952Q4", "2015Q4"), "1984-2015": fit("1984Q1", "2015Q4")}
    out["bby-forecast"] = {
        "type": "tabs", "title": "Forecasts of the ten-year return on US shares", "source": f"{SHILLER}; {ACCOUNTS}, {END}",
        "note": ["For each quarter a line is fitted between the yield and the return over the next ten years, using only the decades that had already ended. The plain average is the average return of those same decades, which start in 1952, so its miss differs from that of a history that starts in 1871. Returns include dividends and are after inflation.",
                 f"With all 253 quarters from 1952 to 2015 in hindsight, the dividend yield explains {facts['explained']['1952-2015']['Dividends']:.0%} of the differences in return (R²) and the yield with net retirement {facts['explained']['1952-2015']['With net retirement']:.0%}. From 1984 that is {facts['explained']['1984-2015']['Dividends']:.0%} and {facts['explained']['1984-2015']['With net retirement']:.0%}.",
                 "The ten-year periods overlap, so the 112 forecasts hold fewer than four separate decades."],
        "tabs": [chart("line", "Forecasts", "Forecast and return per year over the next ten years", forecast[["Dividend yield", "With net retirement", "Return that followed"]], subtitle="Per year after inflation, by first quarter of the ten years, first quarter of 1988 to fourth quarter of 2015"),
                 chart("bar", "Average miss", "Average distance between forecast and return", misses, subtitle="Per year, by first quarter of the ten years")],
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
    for key, value in numbers.items():
        print(key, json.dumps(plain(value)))
