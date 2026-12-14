"""The charts of /articles/kodak-bankruptcy-digital-camera.

Writes assets/data/article-charts/kodak-bankruptcy-digital-camera.json and nothing else. Kodak's
statements up to 2004, its cash flow and cash, and the prices and statements of Garmin come through
the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY). Digital and traditional sales, segment earnings, patent income and the
quarterly share prices are in Kodak's annual reports (Form 10-K) for 1999 to 2011, Garmin's segments
in its annual reports for 2009 to 2019.
The longer gross margin series adds Kodak's report for 2012 and the statements for 2013 to 2025.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/kodak-bankruptcy-digital-camera.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "kodak-bankruptcy-digital-camera"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"


def years(first: int, last: int) -> list:
    return [str(year) for year in range(first, last + 1)]


# millions of dollars, as reported; from 2006 without the Health Group, which was sold in 2007
REPORTED = pd.DataFrame(
    {"sales": [14268, 10568, 10301, 9416, 7609, 7167, 6022], "net": [-1362, -601, 676, -442, -210, -687, -764]},
    index=years(2005, 2011),
)
MIX = pd.DataFrame(
    {"digital": [2963, 3978, 5532, 7757, 7736], "traditional": [9564, 8931, 7985, 6511, 5538]},
    index=years(2002, 2006),
)
GROSS = pd.DataFrame(
    {
        "sales": [13994, 13229, 12835, 12909, 13517, 14268, 10568, 10301, 9416, 7609, 7167, 6022],
        "profit": [5619, 4568, 4610, 4158, 3935, 3651, 2409, 2516, 2169, 1759, 1946, 887],
    },
    index=years(2000, 2011),
)
# patents: 2.3% of sales in 2007 and 2.4% in 2008, in dollars from 2009; 64 of the 82 million of 2011 was in this segment
SEGMENTS = pd.DataFrame(
    {"film": [281, 196, 187, 91, 34], "consumer": [-17, -177, -10, 278, -349], "patents": [0.023 * 10301, 0.024 * 9416, 435, 838, 64]},
    index=years(2007, 2011),
)
# highest and lowest share price per quarter on the New York Stock Exchange
PRICES = {
    1998: [(67.75, 57.9375), (76.1875, 62.75), (88.9375, 72.8125), (85.25, 70)],
    1999: [(80.375, 62.3125), (79.8125, 60.8125), (78.25, 68.25), (77.5, 56.625)],
    2000: [(67.50, 53.31), (63.63, 53.19), (65.69, 39.75), (48.50, 35.31)],
    2001: [(46.65, 38.19), (49.95, 37.76), (47.38, 30.75), (36.10, 24.40)],
    2002: [(34.30, 25.58), (35.49, 28.15), (32.36, 26.30), (38.48, 25.60)],
    2003: [(41.08, 26.88), (32.46, 26.99), (30.10, 20.39), (25.83, 20.43)],
    2004: [(31.55, 24.25), (27.44, 24.55), (33.50, 24.75), (34.74, 28.93)],
    2005: [(35.19, 30.87), (33.10, 24.63), (29.24, 23.97), (25.14, 20.77)],
    2006: [(30.91, 23.49), (28.68, 22.49), (23.87, 18.93), (27.57, 21.93)],
    2007: [(27.08, 22.41), (30.20, 22.54), (29.29, 24.71), (29.60, 21.42)],
    2008: [(22.03, 16.31), (19.60, 12.20), (17.71, 12.80), (15.68, 5.83)],
    2009: [(7.66, 2.01), (4.57, 2.44), (6.82, 2.65), (4.74, 3.26)],
    2010: [(6.94, 4.12), (9.08, 4.33), (5.11, 3.49), (5.95, 3.84)],
    2011: [(5.85, 2.90), (3.81, 2.75), (3.44, 0.54), (1.63, 0.62)],
}
# Garmin's net sales in millions of dollars
GARMIN = pd.DataFrame(
    {
        "car": [2342.184, 2538.411, 2054.127, 1668.939, 1590.598, 1492.440, 1302.314, 1240.377, 1048.125, 909.690, 785.139, 634.213, 548.103],
        "total": [3180.319, 3494.077, 2946.440, 2689.911, 2758.569, 2715.675, 2631.851, 2870.658, 2820.270, 3045.797, 3121.560, 3347.444, 3757.505],
    },
    index=years(2007, 2019),
)
PEAK, LAST = pd.Timestamp("2007-10-29"), pd.Timestamp("2019-12-31")
REPORTS = "Eastman Kodak annual reports (Form 10-K)"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def statement(frame) -> pd.DataFrame:
    frame = frame.T.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    kodak = Toolkit(["KODK"], api_key=key, start_date="1985-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")
    income = statement(kodak.get_income_statement()) / 1e6
    balance = statement(kodak.get_balance_sheet_statement()) / 1e6
    flow = statement(kodak.get_cash_flow_statement()) / 1e6

    # 1. sales and profit over the long run
    early = income.loc["1985":"2004", ["Revenue", "Net Income"]].set_axis(["sales", "net"], axis=1)
    long = pd.concat([early, REPORTED])
    out["kdk-history"] = {
        "type": "tabs",
        "title": "Net income and net sales of Eastman Kodak",
        "subtitle": "Billions of dollars per year, 1985 to 2011",
        "note": [
            "The figures up to 2004 are from the statements in the database. Those from 2005 are as Kodak published them at the time, because the database restates them for businesses that were sold later.",
            "The fall in sales in 1993 and 1994 comes from businesses that left the company, such as Eastman Chemical. From 2006 the Health Group, sold in April 2007 with about $2.5 billion of yearly sales, is no longer in net sales. Net income for 2007 includes the gain on that sale.",
        ],
        "source": f"Company statements via FinancialModelingPrep to 2004; {REPORTS} for 2005 to 2011",
        "tabs": [
            tab("Net income", chart("bar", "Net income", long / 1000, {"net": "Net income"}, "number", 3)),
            tab("Net sales", chart("bar", "Net sales", long / 1000, {"sales": "Net sales"}, "number", 2)),
        ],
    }

    # 2. digital and traditional
    out["kdk-digital"] = chart(
        "bar", "Kodak's net sales of digital and traditional products", MIX / 1000, {"digital": "Digital", "traditional": "Traditional"}, "number", 2,
        subtitle="Billions of dollars per year, whole company including the Health Group, 2002 to 2006",
        note=[
            "Digital covers cameras, printers, kiosks, medical imaging and equipment for commercial printers. Traditional is mostly film, paper, chemicals and photofinishing.",
            "Kodak moved products between the two several times. Each year is taken from the report for that year, except 2002 (report for 2004) and 2003 (report for 2005). On the definitions of 2006, digital sales in 2005 were $7.4 billion instead of $7.8 billion.",
        ],
        source=f"{REPORTS} for 2004 to 2006",
    )

    # 3. gross profit
    gross = GROSS.copy()
    gross["margin"] = gross["profit"] / gross["sales"]
    # 2012 as first reported, from 2013 the company that came out of bankruptcy
    report_2012 = pd.DataFrame({"sales": [4114], "profit": [591]}, index=["2012"])
    later = income.loc["2013":"2025", ["Revenue", "Gross Profit"]].set_axis(["sales", "profit"], axis=1)
    long_gross = pd.concat([gross[["sales", "profit"]], report_2012, later])
    long_gross["margin"] = long_gross["profit"] / long_gross["sales"]
    out["kdk-margin"] = {
        "type": "tabs",
        "title": "Kodak's gross margin and gross profit",
        "subtitle": "Gross profit as a share of net sales, and in billions of dollars, per year, 2000 to 2011 and, in the third tab, to 2025",
        "note": [
            "Gross profit is net sales minus the cost of goods sold, as Kodak reported it: 2000 to 2002 in the report for 2002, 2003 to 2005 in the one for 2005, and later years in the reports for 2007 to 2011. The years from 2006 leave out the Health Group.",
            "The margins of 2009 and 2010 include patent licences of $435 million and $838 million, which have no cost of goods sold.",
            "In the third tab, 2012 is from the report for 2012. The years from 2013 are from the statements in the database, which restates them for businesses that were sold later.",
        ],
        "source": f"{REPORTS} for 2002 to 2012; company statements via FinancialModelingPrep for 2013 to 2025",
        "tabs": [
            tab("Margin, 2000 to 2011", chart("line", "Gross margin", gross, {"margin": "Gross margin"}, "percent")),
            tab("Profit, 2000 to 2011", chart("bar", "Gross profit", gross / 1000, {"profit": "Gross profit"}, "number", 3)),
            tab("Margin, 2000 to 2025", chart("line", "Gross margin, 2000 to 2025", long_gross, {"margin": "Gross margin"}, "percent")),
        ],
    }

    # 4. patents
    segments = SEGMENTS.copy()
    segments["rest"] = segments["consumer"] - segments["patents"]
    out["kdk-patents"] = {
        "type": "tabs",
        "title": "Earnings of Kodak's consumer digital and film businesses",
        "subtitle": "Millions of dollars per year, before interest, taxes and restructuring costs, 2007 to 2011",
        "note": [
            "The consumer digital business is the Consumer Digital Imaging Group: cameras, inkjet printers, photo kiosks and the licensing of digital imaging patents. Film is the Film, Photofinishing and Entertainment Group.",
            "Patents are the licences Kodak calls non-recurring. For 2007 and 2008 it only gave them as 2.3% and 2.4% of its net sales, so those amounts are calculated from rounded percentages. They carry few costs, and I count them in full as earnings.",
            "2007 and 2008 come from the report for 2009, the other years from the one for 2011, which moved some costs between the segments.",
        ],
        "source": f"{REPORTS} for 2007, 2009 and 2011",
        "tabs": [
            tab("Consumer digital", chart("bar", "Consumer digital business", segments, {"patents": "Patent licences", "rest": "Everything else"}, "number", 0)),
            tab("Film", chart("bar", "Film, photofinishing and entertainment", segments, {"film": "Film"}, "number", 0)),
        ],
    }

    # 5. the share price and the cash
    price = pd.DataFrame([(f"{y} Q{q + 1}", *pair) for y, quarters in PRICES.items() for q, pair in enumerate(quarters)], columns=["quarter", "high", "low"]).set_index("quarter")
    cash = pd.DataFrame({"flow": flow["Cash Flow from Operations"], "cash": balance["Cash and Short Term Investments"]}).loc["2001":"2011"]
    out["kdk-cash"] = {
        "type": "tabs",
        "title": "Kodak's share price, cash flow and cash",
        "subtitle": "Highest and lowest share price per quarter in dollars, 1998 to 2011; cash flow from operations per year and cash at the end of the year in billions of dollars, 2001 to 2011",
        "note": [
            "Daily prices of the shares that were traded until the bankruptcy aren't in the database, so the chart shows the quarterly highs and lows Kodak printed in its annual reports. Dividends are left out.",
            "Cash includes short-term investments.",
        ],
        "source": f"{REPORTS} for 1999 to 2011; cash flow and balance sheets via FinancialModelingPrep",
        "tabs": [
            tab("Share price", chart("line", "Share price", price, {"high": "Highest in the quarter", "low": "Lowest in the quarter"}, "price", 2, directLabels=False)),
            tab("Cash flow", chart("bar", "Cash flow from operations", cash / 1000, {"flow": "Cash flow from operations"}, "number", 3)),
            tab("Cash", chart("bar", "Cash at the end of the year", cash / 1000, {"cash": "Cash"}, "number", 3)),
        ],
    }

    # 6. then and now: Garmin
    garmin = Toolkit(["GRMN"], api_key=key, start_date="2007-01-01", end_date="2019-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    g_price = garmin.get_historical_data()["Close"].astype(float).rename(columns={"GRMN": "garmin", "Benchmark": "index"}).dropna()
    g_price.index = pd.to_datetime(g_price.index.astype(str))
    rebased = g_price / g_price.loc[PEAK] * 100
    weekly = rebased.groupby(rebased.index.to_period("W-FRI")).tail(1)
    weekly.index = [str(d.date()) for d in weekly.index]
    g_income = statement(garmin.get_income_statement()) / 1e6
    sales = GARMIN.copy()
    sales["other"] = sales["total"] - sales["car"]
    g_gross = pd.DataFrame({"margin": g_income["Gross Profit"] / g_income["Revenue"]}).loc["2007":"2019"]
    out["kdk-then-now"] = {
        "type": "tabs",
        "title": "Garmin: sales, gross margin and share price",
        "subtitle": "Net sales in billions of dollars and gross margin per fiscal year, 2007 to 2019; weekly closing prices, 29 October 2007 = 100, January 2007 to December 2019",
        "note": [
            "Car navigation is the segment Garmin called Automotive/Mobile and later Auto. Everything else is outdoor, fitness, marine and aviation. The years 2016 and 2017 are as restated in the report for 2018.",
            "29 October 2007 is Garmin's highest close before 2020. Dividends are left out.",
        ],
        "source": "Garmin annual reports (Form 10-K) for 2009, 2012, 2015, 2018 and 2019; prices and statements via FinancialModelingPrep",
        "tabs": [
            tab("Sales", chart("bar", "Net sales", sales / 1000, {"car": "Car navigation", "other": "Everything else"}, "number", 2, stack=True)),
            tab("Gross margin", chart("line", "Gross margin", g_gross, {"margin": "Gross margin"}, "percent")),
            tab("Share price", chart("line", "Garmin and the S&P 500", weekly, {"garmin": "Garmin", "index": "S&P 500"}, "number", 1)),
        ],
    }

    paid = flow.loc["1996":"2000", ["Common Dividends Paid", "Common Stock Purchased", "Free Cash Flow"]].sum().to_dict()
    g00, g05 = gross.loc["2000"], gross.loc["2005"]
    summary = {
        "max_net": [long["net"].idxmax(), long["net"].max()],
        "long": long.to_dict("index"),
        "paid_1996_2000": paid,
        "mix_growth": (MIX.loc["2005"] / MIX.loc["2002"]).to_dict(),
        "share": (MIX["digital"] / MIX.sum(axis=1)).to_dict(),
        "change_gross": [g05["profit"] - g00["profit"], (g05["margin"] - g00["margin"]) * g05["sales"], (g05["sales"] - g00["sales"]) * g00["margin"]],
        "gross": gross.round(3).to_dict("index"),
        "gross_to_2025": long_gross.round(3).to_dict("index"),
        "segments": segments.round(0).to_dict("index"),
        "sum_0811": segments.loc["2008":"2011"].sum().to_dict(),
        "fall": [price["low"].min() / price["high"].max() - 1, price["low"].idxmin(), price["high"].idxmax()],
        "cash": cash.to_dict("index"),
        "flow0811": cash.loc["2008":"2011", "flow"].sum(),
        "garmin": sales.round(0).to_dict("index"),
        "garmin_change": (sales.loc["2019"] / sales.loc["2008"]).to_dict(),
        "garmin_gross": g_gross["margin"].round(3).to_dict(),
        "garmin_oper": g_income["Operating Income"].loc[["2008", "2019"]].tolist(),
        "garmin_price": {d: [*g_price.loc[d].round(2).tolist(), *rebased.loc[d].round(1).tolist()] for d in ["2007-10-29", "2009-10-27", "2009-10-28", "2009-02-20", "2019-12-31"]},
        "garmin_move": g_price["garmin"].pct_change().loc["2009-10-28"],
        "garmin_peak": str(g_price["garmin"].idxmax()),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, default=str))
