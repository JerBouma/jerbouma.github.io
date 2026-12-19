"""The charts of /articles/lowest-interest-rate-in-history-uk.

Writes assets/data/article-charts/lowest-interest-rate-in-history-uk.json and nothing else.
The Bank of England's millennium dataset, the daily policy rates of the BIS and the OECD's
long-term interest rates come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/lowest-interest-rate-in-history-uk.py
"""

import json
import logging
import warnings
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "lowest-interest-rate-in-history-uk"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SERIES = {
    "Bank Rate": "rate",
    "Bank Rate (%, calendar year average)": "average",
    "Consols / long-term government bond yields": "long",
    "10 year/medium-term government bond yields": "ten",
    "Consumer price inflation": "inflation",
    "Mortgage rates": "mortgage",
    "Bank of England Balance sheet (% of nominal GDP)": "balance",
}
MILLENNIUM = "Bank of England, A millennium of macroeconomic data (v3.1)"
YEARLY_SOURCE = MILLENNIUM + ", to 2016; Bank for International Settlements, central bank policy rates, 2017 to 2024"
DAILY_SOURCE = "Bank for International Settlements, central bank policy rates (daily)"
BANDS = {
    "Observations At Or Below 0.01": "1% or less",
    "Observations Above 0.01 To 0.02": "1% to 2%",
    "Observations Above 0.02 To 0.03": "2% to 3%",
    "Observations Above 0.03 To 0.04": "3% to 4%",
    "Observations Above 0.04 To 0.05": "4% to 5%",
    "Observations Above 0.05 To 0.06": "5% to 6%",
    "Observations Above 0.06 To 0.08": "6% to 8%",
    "Observations Above 0.08 To 0.1": "8% to 10%",
    "Observations Above 0.1": "Above 10%",
}


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def days_between(first: str, last: str) -> int:
    return (date.fromisoformat(last) - date.fromisoformat(first)).days


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1694-01-01", end_date="2025-12-31")
    millennium = economics.get_millennium_of_macroeconomic_data().astype(float)[list(SERIES)]
    millennium.columns = list(SERIES.values())
    millennium.index = millennium.index.astype(str).astype(int)
    millennium = millennium.loc[1694:2016]

    # the daily rate of the BIS from 1946: its last quote of each year extends the yearly series to 2024
    daily = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")["United Kingdom"].dropna().astype(float)
    daily.index = daily.index.astype(str)
    year_end = daily.groupby(daily.index.str[:4].astype(int)).last()
    overlap = (year_end.loc[1946:2016] - millennium["rate"].loc[1946:2016]).abs()
    rate = pd.concat([millennium["rate"].dropna(), year_end.loc[2017:2024]])

    # 1. Bank Rate at the end of each year, and the number of year-ends per level up to 2009
    until_2009 = rate.loc[:2009].rename("Bank Rate")
    until_2009.index = pd.to_datetime(until_2009.index.astype(str) + "-12-31")
    econometrics = Econometrics(data=until_2009, changes="difference")
    significance = econometrics.get_level_significance(level=0.02, bins="0.01,0.02,0.03,0.04,0.05,0.06,0.08,0.10").loc["Bank Rate"]
    bands = pd.DataFrame({"years": [int(significance[column]) for column in BANDS]}, index=list(BANDS.values()))
    out["lir-long"] = {
        "type": "tabs",
        "title": "Bank Rate",
        "subtitle": "Bank of England's official rate at the end of each year, 1694 to 2024, and the number of year-ends at each level, 1694 to 2009",
        "note": [
            "The yearly series is the rate on the last day of each year, so a level that was reached and left within one year does not show. From 2017 it is the last daily quote of the year in the BIS series. Over the years the two sources share, 1946 to 2016, they give the same year-end rate in every year.",
            "The official rate had other names for part of the period: Minimum Lending Rate from 1972 to 1981, the Bank's dealing rates until 1997 and the repo rate until 2006. The dataset joins them into one series.",
            "A band in the second tab includes its upper edge: a year that ended at 5% counts in 4% to 5%.",
        ],
        "source": YEARLY_SOURCE,
        "tabs": [
            tab("Per year", chart("line", "Bank Rate", rate.to_frame("rate"), {"rate": "Bank Rate"}, "percent", 4, area=True)),
            tab("Years per level", chart("bar", "Year-ends per level of Bank Rate", bands, {"years": "Year-ends, 1694 to 2009"}, "count", 0)),
        ],
    }

    # 2. the cuts of 2008 and 2009, per day
    cuts = daily.loc["2007-01-02":"2009-12-31"]
    out["lir-cuts"] = chart(
        "line",
        "Bank Rate per day",
        cuts.to_frame("rate"),
        {"rate": "Bank Rate"},
        "percent",
        4,
        area=True,
        subtitle="Bank of England's official rate on each working day, 2 January 2007 to 31 December 2009",
        note=[
            "The Monetary Policy Committee announced its decisions at noon on a Thursday, except the cut of Wednesday 8 October 2008, which was made together with five other central banks.",
        ],
        source=DAILY_SOURCE,
    )

    # 3. the long yield of the government next to Bank Rate
    yields = millennium.loc[1703:2016, ["average", "long"]].copy()
    yields["gap"] = yields["long"] - yields["average"]
    out["lir-yields"] = {
        "type": "tabs",
        "title": "Bank Rate and the long-term government bond yield",
        "subtitle": "Yearly averages, 1703 to 2016, and the long-term yield minus Bank Rate in percentage points",
        "note": [
            "The long-term yield is that of consols, government bonds without a redemption date, for most of the period, and of gilts with a long maturity in the last decades. Consols date from the 1750s, and the years before them use older long government debt.",
            "Both series are averages over the calendar year here, so the Bank Rate of 2009 is 0.64%: it was 2% on 1 January, 1.5% from 8 January, 1% from 5 February and 0.5% from 5 March.",
        ],
        "source": MILLENNIUM,
        "tabs": [
            tab("Rates", chart("line", "Bank Rate and the long-term yield", yields, {"long": "Long-term yield", "average": "Bank Rate"}, "percent", 4)),
            tab("Gap", chart("bar", "Long-term yield minus Bank Rate", yields, {"gap": "Long-term yield minus Bank Rate"}, "percent", 4)),
        ],
    }

    # 4. Bank Rate after inflation
    real = millennium.loc[1900:2016, ["average", "inflation"]].copy()
    real["real"] = real["average"] - real["inflation"]
    full_real = (millennium["average"] - millennium["inflation"]).dropna()
    out["lir-real"] = {
        "type": "tabs",
        "title": "Bank Rate after inflation",
        "subtitle": "Yearly average of Bank Rate minus consumer price inflation of the same year, 1900 to 2016",
        "note": [
            "This is the rate after the inflation of the same year, which is known only afterwards. A saver or a borrower decides on the inflation they expect, and that is not in the data.",
            "Consumer price inflation before 1914 comes from reconstructed price indices and moves far more from year to year than modern indices do, which is why the chart starts in 1900.",
        ],
        "source": MILLENNIUM,
        "tabs": [
            tab("After inflation", chart("bar", "Bank Rate minus inflation", real, {"real": "Bank Rate minus inflation"}, "percent", 4)),
            tab("Rate and inflation", chart("line", "Bank Rate and inflation", real, {"average": "Bank Rate", "inflation": "Consumer price inflation"}, "percent", 4)),
        ],
    }

    # 5. the balance sheet of the Bank of England
    balance = millennium["balance"].dropna()
    out["lir-balance"] = chart(
        "line",
        "Bank of England balance sheet",
        balance.to_frame("balance"),
        {"balance": "Balance sheet"},
        "percent",
        4,
        area=True,
        subtitle="Balance sheet of the Bank of England as a share of nominal GDP, 1701 to 2016",
        note=[
            "The assets bought under the asset purchase programme from March 2009 were held in a separate company, the Asset Purchase Facility, and paid for with a loan from the Bank. That loan is on the balance sheet, so the purchases show in this series.",
            "The dataset carries a second balance sheet series that lies higher in the first half of the 19th century. Both have their highest value in 2013 and their earlier high in 1732.",
        ],
        source=MILLENNIUM,
    )

    # 6. then and now: Bank Rate at the end of each month and the 10-year yield, 2009 to 2024,
    # and the same series up to December 2025 in a second tab (where it stands)
    month_end = daily.groupby(daily.index.str[:7]).last()
    ten_year = economics.get_long_term_interest_rate(countries="United Kingdom", period="monthly")["United Kingdom"].dropna().astype(float)
    ten_year.index = ten_year.index.astype(str)
    to_2025 = pd.DataFrame({"rate": month_end, "ten": ten_year}).loc["2009-01":"2025-12"]
    later = to_2025.loc["2009-01":"2024-12"]
    names = {"rate": "Bank Rate", "ten": "10-year gilt yield"}
    out["lir-then-now"] = {
        "type": "tabs",
        "title": "Bank Rate and the 10-year gilt yield",
        "subtitle": "Bank Rate at the end of each month and the monthly average of the 10-year government bond yield, January 2009 to December 2024, and to December 2025",
        "note": [
            "Bank Rate is the last daily quote of each month, and the yield is an average over the month, so a change of the rate late in a month shows in the rate before it shows fully in the yield.",
        ],
        "source": "Bank for International Settlements, central bank policy rates; OECD, long-term interest rates",
        "tabs": [
            tab("2009 to 2024", chart("line", "Bank Rate and the 10-year gilt yield", later, names, "percent", 4)),
            tab("2009 to 2025", chart("line", "Bank Rate and the 10-year gilt yield", to_2025, names, "percent", 4)),
        ],
    }

    # the numbers the text uses
    changes = daily[daily.diff().fillna(0) != 0]
    steps = daily.diff().dropna()
    steps = steps[steps != 0]
    positions = pd.Series(range(len(daily)), index=daily.index)
    calendar = pd.Series(daily.to_numpy(), index=pd.to_datetime(daily.index)).resample("D").ffill()
    fall_148 = calendar - calendar.shift(148)
    relative_148 = calendar / calendar.shift(148) - 1
    spells = (calendar != calendar.shift()).cumsum()
    spell_lengths = calendar.groupby(spells).agg(["first", "size"])
    spell_lengths.index = calendar.groupby(spells).apply(lambda s: s.index[0].date().isoformat())
    below_2 = calendar[calendar < 0.02]
    low_real = full_real.loc[:2008]
    summary = {
        "overlap BIS vs BoE year-end 1946-2016 (max abs, years differing)": (round(overlap.max(), 5), list(overlap[overlap > 0.00006].index)),
        "level significance 2009": significance.to_dict(),
        "bands": bands["years"].to_dict(),
        "year-ends 1694-2008 at 2%": list(rate.loc[:2008][rate.loc[:2008] <= 0.02].index),
        "year-ends below 3% 1694-2008": int((rate.loc[:2008] < 0.03).sum()),
        "year-ends at exactly 5%, first and last of the long run": (int((rate.loc[:2009] == 0.05).sum()), list(rate.loc[1716:1723].round(4).items()), list(rate.loc[1819:1823].round(4).items())),
        "all 5% from 1719 to 1821": bool((rate.loc[1719:1821] == 0.05).all()),
        "highest year-ends": rate.sort_values().tail(4).round(4).to_dict(),
        "mean, median year-end 1694-2008": (round(rate.loc[:2008].mean(), 4), round(rate.loc[:2008].median(), 4)),
        "year-ends 2009-2024": rate.loc[2007:2024].round(4).to_dict(),
        "share of year-ends 4-5% of 316": round(159 / 316, 3),
        "changes 2007-2009": changes.loc["2007-01-01":"2009-12-31"].round(4).to_dict(),
        "days 2008-10-08 to 2009-03-05, 2007-12-06 to 2009-03-05": (days_between("2008-10-08", "2009-03-05"), days_between("2007-12-06", "2009-03-05")),
        "largest cuts since 1946": steps.sort_values().head(8).round(4).to_dict(),
        "largest rises since 1946": steps.sort_values().tail(5).round(4).to_dict(),
        "largest fall over 148 days (pp), date": (round(fall_148.min(), 4), fall_148.idxmin().date().isoformat(), round(fall_148.loc["2009-03-05"], 4)),
        "largest 148-day falls before 2008 by year": fall_148.loc[:"2008-06-30"].groupby(fall_148.loc[:"2008-06-30"].index.year).min().sort_values().head(5).round(4).to_dict(),
        "largest relative fall over 148 days, date, and before 2008": (round(relative_148.min(), 4), relative_148.idxmin().date().isoformat(), round(relative_148.loc[:"2008-06-30"].min(), 4), relative_148.loc[:"2008-06-30"].idxmin().date().isoformat()),
        "longest spells without a change since 1946": spell_lengths.sort_values("size").tail(6).to_dict("index"),
        "days at 0.5% from 2009-03-05 to 2016-08-04": days_between("2009-03-05", "2016-08-04"),
        "below 2%: first, last, days": (below_2.index[0].date().isoformat(), below_2.index[-1].date().isoformat(), len(below_2), round(len(below_2) / 365.25, 1)),
        "at or below 0.5%: days": int((calendar <= 0.005).sum()),
        "at or below 0.75% first/last": (calendar[calendar <= 0.0075].index[0].date().isoformat(), calendar[calendar <= 0.0075].index[-1].date().isoformat()),
        "lowest daily": (round(daily.min(), 4), daily.idxmin(), daily[daily == daily.min()].index[-1]),
        "long yield: lowest to 2008 and year, 2009, 2010, 2016, lowest overall": (round(yields["long"].loc[:2008].min(), 4), int(yields["long"].loc[:2008].idxmin()), round(yields.loc[2009, "long"], 4), round(yields.loc[2010, "long"], 4), round(yields.loc[2016, "long"], 4), int(yields["long"].idxmin())),
        "long yield: years to 2008 below the 2009 level": int((yields["long"].loc[:2008] < yields.loc[2009, "long"]).sum()),
        "long yield: years below 3%": list(yields["long"][yields["long"] < 0.03].index),
        "gap: 2008-2016": yields["gap"].loc[2006:2016].round(4).to_dict(),
        "gap: largest": yields["gap"].sort_values().tail(8).round(4).to_dict(),
        "gap: mean 1703-2008, share positive": (round(yields["gap"].loc[:2008].mean(), 4), round(float((yields["gap"].loc[:2008] > 0).mean()), 3)),
        "gap: mean 2009-2016": round(yields["gap"].loc[2009:2016].mean(), 4),
        "average Bank Rate 2007-2010": millennium["average"].loc[2007:2010].round(4).to_dict(),
        "ten-year 2007-2016": millennium["ten"].loc[2007:2016].round(4).to_dict(),
        "mortgage: 2007-2016, lowest to 2008": (millennium["mortgage"].loc[2007:2016].round(4).to_dict(), round(millennium["mortgage"].loc[:2008].min(), 4), int(millennium["mortgage"].loc[:2008].idxmin())),
        "mortgage minus Bank Rate 2007, 2009, 2016, mean 1853-2008": (round(millennium.loc[2007, "mortgage"] - millennium.loc[2007, "average"], 4), round(millennium.loc[2009, "mortgage"] - millennium.loc[2009, "average"], 4), round(millennium.loc[2016, "mortgage"] - millennium.loc[2016, "average"], 4), round((millennium["mortgage"] - millennium["average"]).loc[1853:2008].mean(), 4)),
        "real 2007-2016": real["real"].loc[2007:2016].round(4).to_dict(),
        "inflation 2007-2016": real["inflation"].loc[2007:2016].round(4).to_dict(),
        "real: mean 2009-2016, lowest of those": (round(real["real"].loc[2009:2016].mean(), 4), round(real["real"].loc[2009:2016].min(), 4), int(real["real"].loc[2009:2016].idxmin())),
        "real: years 1900-2008 below 2009, below the 2011 low": (int((real["real"].loc[:2008] < real.loc[2009, "real"]).sum()), int((real["real"].loc[:2008] < real.loc[2011, "real"]).sum()), list(real["real"].loc[:2008][real["real"].loc[:2008] < real.loc[2011, "real"]].index)),
        "real: lowest since 1900": real["real"].sort_values().head(8).round(4).to_dict(),
        "real: years 1695-2008 below 2009, below 2011": (int((low_real < full_real.loc[2009]).sum()), int((low_real < full_real.loc[2011]).sum()), len(low_real)),
        "real: period means": {name: round(full_real.loc[a:b].mean(), 4) for name, (a, b) in {"1695-1913": (1695, 1913), "1900-2008": (1900, 2008), "1914-1920": (1914, 1920), "1940-1951": (1940, 1951), "1970-1980": (1970, 1980), "1981-2008": (1981, 2008), "2009-2016": (2009, 2016)}.items()},
        "rate and inflation: 1917, 1940, 1975, 1980": {year: (round(real.loc[year, "average"], 4), round(real.loc[year, "inflation"], 4), round(real.loc[year, "real"], 4)) for year in [1917, 1920, 1940, 1975, 1980, 2009, 2011]},
        "balance: 2006-2016": balance.loc[2006:2016].round(4).to_dict(),
        "balance: highest to 2008, highest overall, lowest": (round(balance.loc[:2008].max(), 4), int(balance.loc[:2008].idxmax()), round(balance.max(), 4), int(balance.idxmax()), round(balance.min(), 4), int(balance.idxmin())),
        "balance: mean 1701-2008, multiple 2013 vs 2008": (round(balance.loc[:2008].mean(), 4), round(balance.loc[2013] / balance.loc[2008], 2)),
        "balance: years above 20% before 2009": list(balance.loc[:2008][balance.loc[:2008] > 0.2].index),
        "changes 2016-2024": changes.loc["2016-01-01":"2024-12-31"].round(4).to_dict(),
        "rises from 2021-12-16 to 2023-08-03: number, pp, days": (int((steps.loc["2021-12-16":"2023-08-03"] > 0).sum()), round(daily.loc["2023-08-03"] - daily.loc["2021-12-15"], 4), days_between("2021-12-16", "2023-08-03")),
        "days at 0.1%": days_between("2020-03-19", "2021-12-16"),
        "first day at or above 2% after 2009": calendar.loc["2009-03-05":][calendar.loc["2009-03-05":] >= 0.02].index[0].date().isoformat(),
        "last quote of 2024": (daily.loc[:"2024-12-31"].index[-1], round(daily.loc[:"2024-12-31"].iloc[-1], 4)),
        "last quote of 2025": (daily.index[-1], round(daily.iloc[-1], 4)),
        "changes 2025": changes.loc["2025-01-01":"2025-12-31"].round(4).to_dict(),
        "ten-year 2025-12, 2025 average": (round(to_2025.loc["2025-12", "ten"], 4), round(to_2025.loc["2025-01":"2025-12", "ten"].mean(), 4)),
        "ten-year monthly: lowest, month, 2009-03, 2016-08, 2020-03, 2021-12, 2023-08, highest, month, 2024-12": (round(later["ten"].min(), 4), later["ten"].idxmin(), round(later.loc["2009-03", "ten"], 4), round(later.loc["2016-08", "ten"], 4), round(later.loc["2020-03", "ten"], 4), round(later.loc["2021-12", "ten"], 4), round(later.loc["2023-08", "ten"], 4), round(later["ten"].max(), 4), later["ten"].idxmax(), round(later.loc["2024-12", "ten"], 4)),
        "ten-year minus rate: months below zero, first": (int((later["ten"] < later["rate"]).sum()), list(later.index[later["ten"] < later["rate"]][:3]), list(later.index[later["ten"] < later["rate"]][-2:])),
        "ten-year mean 2009-03 to 2021-12": round(later["ten"].loc["2009-03":"2021-12"].mean(), 4),
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
    }
    for name, value in summary.items():
        print(name, ":", value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
