"""The charts of /articles/japan-long-bear-market.

Writes assets/data/article-charts/japan-long-bear-market.json and nothing else. Through the Finance Toolkit: the
daily closes of the Nikkei 225 (^N225) from FinancialModelingPrep, Japan's consumer price index (the OECD monthly
series to 2021, chained to the monthly series of the Statistics Bureau of Japan from 2015), the OECD share price index
of Japan (monthly averages of a broad index) and the OECD ten-year government bond yield of Japan. Japanese shares
with dividends are the value-weighted market return in yen from Kenneth French's international country files,
read with the Toolkit's French loader URL. The ten-year bond is a par bond bought at each month's yield and sold a
month later at the next month's yield. Everything starts at the end of December 1989, the Nikkei's record close.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/japan-long-bear-market.py
"""

import io
import json
import logging
import os
import re
import time
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from financetoolkit import Economics, Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "japan-long-bear-market"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")
START = pd.Period("1989-12", "M")
END = pd.Period("2025-12", "M")
RECORD = 38915.87  # the Nikkei 225's close of 29 December 1989
DATA_END = "data to 31 December 2025"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def months(index) -> list:
    return [str(p) for p in index]


def french_japan() -> pd.Series:
    """Monthly value-weighted market return of Japan in yen, with dividends (second table of Japan.Dat)."""
    for wait in (0, 5, 20):  # the server drops a connection now and then
        time.sleep(wait)
        try:
            answer = requests.get(KEN_FRENCH_URL + "F-F_International_Countries.zip", headers={"User-Agent": "Mozilla/5.0"}, timeout=60)
            answer.raise_for_status()
            break
        except requests.RequestException as error:
            problem = error
    else:
        raise problem
    text = zipfile.ZipFile(io.BytesIO(answer.content)).read("Japan.Dat").decode("latin1")
    tables = []
    for line in text.splitlines():
        if "Value-Weight" in line:
            tables.append({})
        row = re.match(r"\s*(\d{6})\s+(-?[\d.]+)", line)
        if row and tables:
            tables[-1][pd.Period(row[1], "M")] = float(row[2]) / 100
    local = pd.Series(tables[1]).sort_index()  # "Value-Weight Local Returns", all 4 data items not required
    return local.loc["1975-01":str(END)]


def bond_returns(rate: pd.Series, years: int = 10) -> pd.Series:
    """Monthly return of a par bond of a fixed maturity, rolled every month (a zero yield uses the limit)."""
    before, left = rate.shift(1), 12 * years - 1
    discount = (1 + rate / 12) ** -left
    annuity = ((1 - discount) / (rate / 12)).where(rate != 0, left)
    return before / 12 * annuity + discount + before / 12 - 1


def consumer_prices(economics: Economics) -> pd.Series:
    older = economics.get_consumer_price_index(countries="Japan", oecd_source=True, period="monthly")["Japan"].dropna()
    newer = economics.get_consumer_price_index(countries="Japan", period="monthly")["Japan"].dropna()
    overlap = (older.loc["2015-01":"2021-06"] / newer.loc["2015-01":"2021-06"]).mean()
    return pd.concat([older.loc[:"2014-12"], newer * overlap])


def saver(returns: pd.Series, amount: float = 1.0) -> pd.Series:
    """Value at each month end of paying `amount` in at the start of every month."""
    value, out = 0.0, []
    for r in returns:
        value = (value + amount) * (1 + r)
        out.append(value)
    return pd.Series(out, index=returns.index)


def money_weighted(returns: pd.Series) -> float:
    """Return a year that turns the monthly payments into the final value."""
    final, n = saver(returns).iloc[-1], len(returns)
    low, high = -0.05, 0.05
    for _ in range(200):
        mid = (low + high) / 2
        if sum((1 + mid) ** (n - k) for k in range(n)) > final:
            high = mid
        else:
            low = mid
    return (1 + mid) ** 12 - 1


def charts() -> tuple[dict, dict]:
    toolkit = Toolkit(["^N225"], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    nikkei = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna().astype(float).sort_index()
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    cpi = consumer_prices(economics)
    broad = economics.get_share_prices(countries="Japan", period="monthly")["Japan"].dropna()
    yields = economics.get_long_term_interest_rate(countries="Japan", period="monthly")["Japan"].dropna()
    shares = french_japan()
    bonds = bond_returns(yields).loc["1990-01":str(END)]
    period = pd.period_range(START, END, freq="M")
    facts = {}

    # 1. the wait: price indices and the market with dividends, end of 1989 = 100
    nikkei_m = nikkei.groupby(nikkei.index.asfreq("M")).last().reindex(period)
    with_dividends = pd.concat([pd.Series([1.0], index=[START]), (1 + shares.loc["1990-01":]).cumprod()])
    inflation = cpi.reindex(period) / cpi.loc[START]
    wait = pd.DataFrame({
        "Nikkei 225": nikkei_m / nikkei_m.loc[START] * 100,
        "Broad market, price only": broad.reindex(period) / broad.loc[START] * 100,
        "Broad market, with dividends": with_dividends * 100,
    })
    real = wait[["Nikkei 225", "Broad market, with dividends"]].div(inflation, axis=0)
    after = wait.loc["1991-01":]
    tr = after["Broad market, with dividends"]
    daily_after = nikkei.loc["1990-01-01":]
    facts["wait"] = {
        "Nikkei first close above 29 Dec 1989": str(daily_after[daily_after > RECORD].index[0]),
        "broad price first month at Dec 1989": str(after.index[after["Broad market, price only"] >= 100][0]),
        "with dividends first month back": str(tr.index[tr >= 100][0]), "with dividends last month below": str(tr.index[tr < 100][-1]),
        "lowest with dividends": [str(tr.idxmin()), round(tr.min(), 1)],
        "end values": wait.iloc[-1].round(1).to_dict(), "end real": real.iloc[-1].round(1).to_dict(),
        "real with dividends first back": str(real.loc["1991":].index[real.loc["1991":, "Broad market, with dividends"] >= 100][0]),
        "consumer prices Dec 1989 to Dec 2025": round(float(inflation.iloc[-1]), 3),
    }
    back = facts["wait"]["with dividends first month back"]
    nikkei_back = facts["wait"]["Nikkei first close above 29 Dec 1989"][:7]
    chart_wait = {
        "type": "tabs", "title": "Japanese shares after the end of 1989",
        "tabs": [
            {"label": "In yen", "type": "line", "title": "Japanese shares after the end of 1989", "x": months(period),
             "series": [{"name": n, "data": values(wait[n], 1)} for n in wait.columns], "format": "number",
             "subtitle": "Index, end of December 1989 = 100, month ends (broad price index: monthly averages)",
             "markers": [{"x": back, "label": "Back with dividends"}, {"x": nikkei_back, "label": "Nikkei back"}]},
            {"label": "After inflation", "type": "line", "title": "Japanese shares after the end of 1989, after inflation", "x": months(period),
             "series": [{"name": n, "data": values(real[n], 1)} for n in real.columns], "format": "number",
             "subtitle": "Index after Japanese consumer prices, end of December 1989 = 100, month ends",
             "markers": [{"x": facts["wait"]["real with dividends first back"], "label": "Back with dividends"}]},
        ],
        "source": f"Nikkei 225 via FinancialModelingPrep; OECD, share prices and consumer prices; Statistics Bureau of Japan, consumer prices; Kenneth French Data Library, Japan market return in yen, {DATA_END}",
        "note": [
            "The broad market is Kenneth French's value-weighted index of Japanese shares (MSCI data to 2006, Bloomberg from 2007), with dividends reinvested. The price-only line is the OECD's share price index of Japan, an average of daily closes in each month, so its turning points are smoother.",
            "The Nikkei 225 is a price index of 225 large companies in which a share with a high price weighs more. After inflation means divided by Japan's consumer price index, which rose by about 29% from December 1989 to December 2025.",
        ],
    }

    # 2. shares with dividends against a ten-year government bond
    both = pd.DataFrame({"Shares with dividends": with_dividends, "Ten-year government bond": pd.concat([pd.Series([1.0], index=[START]), (1 + bonds).cumprod()])}) * 100
    years = (END - START).n / 12
    ahead = both["Shares with dividends"] >= both["Ten-year government bond"]
    facts["bonds"] = {
        "end": both.iloc[-1].round(1).to_dict(), "per year": (both.iloc[-1] / 100).pow(1 / years).sub(1).round(4).to_dict(),
        "months shares at or ahead (after Dec 1989)": int(ahead.iloc[1:].sum()), "ahead in": months(ahead.iloc[1:][ahead.iloc[1:]].index),
        "yield Dec 1989": float(yields.loc[START]), "yield lowest": [str(yields.idxmin()), float(yields.min())], "yield Dec 2025": float(yields.loc[END]),
        "2012": both.loc["2012-12"].round(1).to_dict(),
    }
    # the second bond series: the Jordà-Schularick-Taylor yearly returns to 2020, then the rolled ten-year bond
    jst = economics.get_long_run_asset_returns(asset_class="bonds", countries="Japan", accept_licence=True)["Japan"].astype(float)
    jst.index = jst.index.astype(str)
    bond_years = (1 + bonds).groupby(bonds.index.year).prod() - 1
    bond_years.index = bond_years.index.astype(str)
    second = pd.concat([jst.loc["1990":"2020"], bond_years.loc["2021":"2025"]])
    year_ends = both.loc[[p for p in both.index if p.month == 12]]
    yearly = pd.DataFrame({
        "Shares with dividends": year_ends["Shares with dividends"].to_numpy(),
        "Ten-year government bond": year_ends["Ten-year government bond"].to_numpy(),
        "Macrohistory bonds": np.concatenate([[100.0], (1 + second).cumprod().to_numpy() * 100]),
    }, index=[str(p.year) for p in year_ends.index])
    facts["bonds"]["second series end"] = round(float(yearly.iloc[-1, 2]), 1)
    facts["bonds"]["second series per year"] = round(float((yearly.iloc[-1, 2] / 100) ** (1 / years) - 1), 4)
    facts["bonds"]["Macrohistory 1990-2020 per year vs rolled bond"] = [round(float((1 + jst.loc["1990":"2020"]).prod() ** (1 / 31) - 1), 4), round(float((1 + bond_years.loc["1990":"2020"]).prod() ** (1 / 31) - 1), 4)]
    chart_bonds = {
        "type": "tabs", "title": "Japanese shares and government bonds after the end of 1989",
        "tabs": [
            {"label": "Value", "type": "line", "title": "Japanese shares and a ten-year government bond after the end of 1989", "x": months(period),
             "series": [{"name": n, "data": values(both[n], 1)} for n in both.columns], "format": "number",
             "subtitle": "Value of 100 yen invested at the end of December 1989, dividends and interest reinvested, month ends",
             "markers": [{"x": str(tr.idxmin()), "label": "Lowest"}]},
            {"label": "Bond yield", "type": "line", "title": "Yield of the ten-year government bond of Japan", "x": months(yields.loc[START:].index),
             "series": [{"name": "Ten-year yield", "data": values(yields.loc[START:], 4)}], "format": "percent",
             "subtitle": "Monthly average, December 1989 to December 2025"},
            {"label": "Two bond series", "type": "line", "title": "Japanese shares and two series of government bond returns after the end of 1989", "x": list(yearly.index),
             "series": [{"name": n, "data": values(yearly[n], 1)} for n in yearly.columns], "format": "number",
             "subtitle": "Value of 100 yen invested at the end of December 1989, dividends and interest reinvested, year ends"},
        ],
        "source": f"Kenneth French Data Library, Japan market return in yen; OECD, long-term interest rate of Japan; Jordà-Schularick-Taylor Macrohistory Database (R6), bond returns to 2020, {DATA_END}",
        "note": [
            "The ten-year bond is a government bond bought at par at the month's yield, held for a month and sold at the next month's yield with 119 months left. It has no costs and no taxes.",
            "The second series in the third tab uses the yearly return of Japanese government bonds in the Jordà-Schularick-Taylor Macrohistory Database from 1990 to 2020, 4.6% a year against 3.4% for the ten-year bond over those years, and the ten-year bond from 2021, when the database ends.",
            "Shares are Kenneth French's value-weighted index of Japanese shares with dividends, in yen.",
        ],
    }

    # 3. a saver who puts the same amount in every month from January 1990 (10,000 yen, shown in millions)
    monthly = shares.loc["1990-01":]
    paid = pd.Series(np.arange(1, len(monthly) + 1) * 0.01, index=monthly.index)
    plan = pd.DataFrame({"Shares with dividends": saver(monthly, 0.01), "Ten-year government bond": saver(bonds, 0.01), "Paid in": paid})
    below = plan["Shares with dividends"] < plan["Paid in"]
    behind = plan["Shares with dividends"] < plan["Ten-year government bond"]
    facts["saver"] = {
        "end millions": plan.iloc[-1].round(2).to_dict(), "money-weighted per year": {"shares": round(money_weighted(monthly), 4), "bonds": round(money_weighted(bonds), 4)},
        "last month shares below paid in": str(plan.index[below][-1]), "share of months below paid in": round(float(below.mean()), 3),
        "last month shares behind bonds": str(plan.index[behind][-1]), "2012": (plan.loc["2012-12"] / plan.loc["2012-12", "Paid in"]).round(2).to_dict(),
    }
    chart_saver = {
        "type": "line", "title": "A monthly saver in Japanese shares or government bonds from 1990", "x": months(plan.index),
        "series": [{"name": n, "data": values(plan[n], 3)} for n in plan.columns], "format": "number",
        "subtitle": "Value of 10,000 yen paid in at the start of every month from January 1990, million yen, month ends",
        "markers": [{"x": facts["saver"]["last month shares below paid in"], "label": "Last month below"}],
        "source": f"Kenneth French Data Library, Japan market return in yen; OECD, long-term interest rate of Japan, {DATA_END}",
        "note": ["Dividends and interest are reinvested, without costs or taxes. Paid in is the sum of the payments, 4.32 million yen over 432 months. The bond is the same rolled ten-year par bond as in the chart before."],
    }

    # 4. the verdict by end date and by start date
    ends = [pd.Period(f"{y}-12", "M") for y in range(1992, 2026)]
    by_end = pd.DataFrame({n: [(both.loc[e, n] / 100) ** (1 / ((e - START).n / 12)) - 1 for e in ends] for n in both.columns}, index=[str(e.year) for e in ends])
    starts = [pd.Period(f"{y}-12", "M") for y in range(1989, 2016)]
    by_start = pd.DataFrame({
        "Shares with dividends": [(1 + shares.loc[s + 1:]).prod() ** (12 / len(shares.loc[s + 1:])) - 1 for s in starts],
        "Ten-year government bond": [(1 + bonds.loc[s + 1:]).prod() ** (12 / len(bonds.loc[s + 1:])) - 1 for s in starts],
    }, index=[str(s.year) for s in starts])
    facts["end date"] = by_end.loc[["2002", "2007", "2012", "2019", "2025"]].round(4).to_dict()
    facts["start date"] = by_start.loc[["1989", "1990", "1992", "2002", "2012"]].round(4).to_dict()
    facts["end date shares ahead from"] = [y for y in by_end.index if by_end.loc[y].iloc[0] >= by_end.loc[y].iloc[1]]
    chart_dates = {
        "type": "tabs", "title": "Return a year of Japanese shares and government bonds",
        "tabs": [
            {"label": "Bought end of 1989, by end year", "type": "line", "title": "Return a year from the end of 1989, by end year", "x": list(by_end.index),
             "series": [{"name": n, "data": values(by_end[n], 4)} for n in by_end.columns], "format": "percent",
             "subtitle": "Return a year with dividends or interest, from the end of December 1989 to the end of each year, 1992 to 2025",
             "markers": [{"x": "2012", "label": "Abenomics"}]},
            {"label": "Held to 2025, by start year", "type": "line", "title": "Return a year to the end of 2025, by start year", "x": list(by_start.index),
             "series": [{"name": n, "data": values(by_start[n], 4)} for n in by_start.columns], "format": "percent",
             "subtitle": "Return a year with dividends or interest, from the end of each year 1989 to 2015 to the end of December 2025"},
        ],
        "source": f"Kenneth French Data Library, Japan market return in yen; OECD, long-term interest rate of Japan, {DATA_END}",
        "note": ["Both tabs use the same two series as the chart of shares against bonds. In the first tab every point starts at the end of 1989 and ends at the end of the year on the axis; in the second every point ends in December 2025 and starts at the end of the year on the axis."],
    }
    data = {"jlb-wait": chart_wait, "jlb-bonds": chart_bonds, "jlb-saver": chart_saver, "jlb-dates": chart_dates}
    return data, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))
