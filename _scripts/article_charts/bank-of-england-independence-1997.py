"""The charts of /articles/bank-of-england-independence-1997.

Writes assets/data/article-charts/bank-of-england-independence-1997.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bank-of-england-independence-1997.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "bank-of-england-independence-1997"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

CURVES = "Bank of England, UK real and implied inflation spot curves"
GILTS = "Bank of England, nominal par yields of gilts"
MILLENNIUM = "Bank of England, A millennium of macroeconomic data (v3.1)"
ONS = "Office for National Statistics, Consumer Prices Index"
OECD = "OECD, Financial market statistics, long-term interest rates"
RPI_NOTE = (
    "Implied inflation is the inflation at which a conventional gilt and an index-linked gilt of the same maturity "
    "earn the same. Index-linked gilts pay the Retail Prices Index (RPI), which has run above the Consumer Prices "
    "Index (CPI), and the number includes a premium for inflation risk, so it is not a pure forecast."
)


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt="percent", digits=4, area=False, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def text_index(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    economics = Economics(start_date="1985-01-01", end_date="2024-12-31")
    out = {}

    # the day itself: the 10-year gilt yield and its two parts, and implied inflation at every maturity
    implied_daily = text_index(economics.get_breakeven_inflation_expectations(countries="United Kingdom", period="daily")["United Kingdom"])
    real_daily = text_index(economics.get_real_yield_curve(countries="United Kingdom", period="daily")["United Kingdom"])
    nominal_daily = text_index(economics.get_long_term_interest_rate(countries="United Kingdom", period="daily"))
    day = pd.DataFrame(
        {"nominal": nominal_daily["United Kingdom"], "real": real_daily["10Y"], "implied": implied_daily["10Y"]}
    ).loc["1997-04-01":"1997-06-30"].dropna()
    maturities = [f"{years}Y" for years in range(4, 23)]
    curve = implied_daily.loc[["1997-05-02", "1997-05-06"], maturities].T
    curve.index = [label[:-1] for label in curve.index]
    out["boe-day"] = {
        "type": "tabs",
        "title": "The 10-year gilt yield, the real yield and implied inflation",
        "subtitle": "United Kingdom: the 10-year yields per day from 1 April to 30 June 1997, and implied inflation per maturity on 2 May and 6 May 1997, the trading days before and of the announcement",
        "note": [
            RPI_NOTE,
            "The gilt yield is a par yield and the other two are spot rates, so the real yield and implied inflation do not add up to it exactly. Monday 5 May 1997 was a bank holiday.",
            "Bank Rate was raised to 6.25% on the same day, which by itself would have pushed yields up.",
        ],
        "source": f"{GILTS}; {CURVES}",
        "tabs": [
            tab("1 April to 30 June 1997", line(
                "The 10-year gilt yield, the real yield and implied inflation", day,
                {"nominal": "10-year gilt yield", "implied": "Implied inflation", "real": "Real yield"}, min=0.03, max=0.08)),
            tab("Per maturity", line(
                "Implied inflation per maturity", curve,
                {"1997-05-02": "2 May 1997", "1997-05-06": "6 May 1997"}, xname="Maturity in years", min=0.034, max=0.04)),
        ],
    }

    # inflation: yearly from the millennium dataset, monthly from the ONS
    millennium = Economics(start_date="1086-01-01").get_millennium_of_macroeconomic_data(series="Consumer price inflation")
    yearly = text_index(millennium)[["Consumer price inflation"]].loc["1970":"2016"]
    monthly = text_index(economics.get_inflation_rate(countries="United Kingdom", period="monthly"))
    out["boe-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in the United Kingdom",
        "subtitle": "Change of consumer prices on a year earlier: per year from 1970 to 2016, and per month from January 1989 to December 2007",
        "note": [
            "The yearly series is the consumer price inflation of the Bank of England's dataset, which ends in 2016. The monthly series is the Consumer Prices Index of the Office for National Statistics, which starts in 1989.",
            "The target was 1% to 4% on the Retail Prices Index excluding mortgage interest payments (RPIX) from October 1992, 2.5% on RPIX from May 1997 and 2% on the CPI from December 2003. Both charts show consumer prices, so before December 2003 they do not show the measure that was targeted.",
        ],
        "source": f"{MILLENNIUM}; {ONS}",
        "tabs": [
            tab("1970 to 2016", line("Consumer price inflation in the United Kingdom", yearly, {"Consumer price inflation": "Inflation"}, area=True)),
            tab("1989 to 2007, monthly", line(
                "Consumer price inflation in the United Kingdom", monthly.loc["1989-01":"2007-12"], {"United Kingdom": "CPI inflation"}, area=True)),
        ],
    }

    # the 10-year yield against Germany's
    yields = text_index(economics.get_long_term_interest_rate(countries=["United Kingdom", "Germany"], period="monthly"))
    yields["Gap"] = yields["United Kingdom"] - yields["Germany"]
    out["boe-spread"] = {
        "type": "tabs",
        "title": "10-year government bond yields of the United Kingdom and Germany",
        "subtitle": "Monthly averages, January 1990 to December 2007: both yields, and the yield of the United Kingdom minus that of Germany in percentage points",
        "note": [
            "The Bundesbank had set German interest rates without instructions from the government since 1957, which made the German yield the benchmark for a currency with a trusted central bank.",
            "The gap also moves with the difference in short rates: it widened to 1.15 points in June 2005, when Bank Rate stood at 4.75% and the European Central Bank's rate at 2%.",
        ],
        "source": OECD,
        "tabs": [
            tab("Yields", line(
                "10-year government bond yields", yields.loc["1990-01":"2007-12"], {"United Kingdom": "United Kingdom", "Germany": "Germany"})),
            tab("Gap", line(
                "10-year yield of the United Kingdom minus Germany", yields.loc["1990-01":"2007-12"], {"Gap": "United Kingdom minus Germany"}, area=True)),
        ],
    }

    # implied inflation over 10 years next to inflation itself
    implied = text_index(economics.get_breakeven_inflation_expectations(countries="United Kingdom", period="monthly")["United Kingdom"])
    priced = pd.DataFrame({"implied": implied["10Y"], "cpi": monthly["United Kingdom"]})
    # the second tab runs both series to December 2025; the other charts keep the end date above
    later = Economics(start_date="1985-01-01", end_date="2025-12-31")
    implied_later = text_index(later.get_breakeven_inflation_expectations(countries="United Kingdom", period="monthly")["United Kingdom"])
    cpi_later = text_index(later.get_inflation_rate(countries="United Kingdom", period="monthly"))
    priced_later = pd.DataFrame({"implied": implied_later["10Y"], "cpi": cpi_later["United Kingdom"]})
    names = {"implied": "Implied inflation, 10 years", "cpi": "CPI inflation"}
    out["boe-implied"] = {
        "type": "tabs",
        "title": "Implied inflation over 10 years and consumer price inflation",
        "subtitle": "United Kingdom, monthly, January 1985 to December 2007 and, in the second tab, to December 2025: implied inflation of 10-year gilts on the last trading day of the month, and the change of the Consumer Prices Index on a year earlier (from 1989)",
        "note": [
            RPI_NOTE,
            "The first line looks ten years ahead and the second one year back, so they are not expected to be equal in any month. The comparison is between their averages over several years.",
            "In November 2020 the government announced that the RPI will follow the lower CPIH measure from February 2030, which lowers the implied inflation of longer maturities in the later years.",
        ],
        "source": f"{CURVES}; {ONS}",
        "tabs": [
            tab("1985 to 2007", line("Implied and CPI inflation, 1985 to 2007", priced.loc["1985-01":"2007-12"], names)),
            tab("1985 to 2025", line("Implied and CPI inflation, 1985 to 2025", priced_later.loc["1985-01":"2025-12"], names)),
        ],
    }

    # then and now: the inflation of 2021 to 2023
    out["boe-then-now"] = {
        "type": "tabs",
        "title": "Inflation, implied inflation and the yield gap with Germany",
        "subtitle": "United Kingdom, monthly, January 2019 to December 2024: CPI inflation and the implied inflation of 10-year gilts, and the 10-year yield minus that of Germany in percentage points",
        "note": [
            RPI_NOTE,
            "In November 2020 the government announced that the RPI will follow the lower CPIH measure from February 2030. That lowers the inflation index-linked gilts pay after that date, and with it the implied inflation of longer maturities.",
        ],
        "source": f"{CURVES}; {ONS}; {OECD}",
        "tabs": [
            tab("Inflation and implied inflation", line(
                "CPI inflation and implied inflation over 10 years", priced.loc["2019-01":"2024-12"],
                {"cpi": "CPI inflation", "implied": "Implied inflation, 10 years"})),
            tab("Gap with Germany", line(
                "10-year yield of the United Kingdom minus Germany", yields.loc["2019-01":"2024-12"], {"Gap": "United Kingdom minus Germany"}, area=True)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
