"""The charts of /articles/china-stock-bubble-2007.

Writes assets/data/article-charts/china-stock-bubble-2007.json and nothing else.
The index closes come from Yahoo Finance through the Finance Toolkit (the key is read from
FINANCIAL_MODELING_PREP_API_KEY), the policy rate and inflation from the Bank for International
Settlements and real GDP growth from the Global Macro Database, both through the Economics module.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/china-stock-bubble-2007.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "china-stock-bubble-2007"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

YAHOO = "Yahoo Finance, daily index closes"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
CPI = "Bank for International Settlements, consumer prices (National Bureau of Statistics of China)"
GMDB = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A chart of the named columns of frame (column: legend name)."""
    out = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    out.update(extra)
    return out


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def days(frame):
    frame = frame.copy()
    frame.index = frame.index.strftime("%Y-%m-%d")
    return frame


def months(frame):
    frame = frame.copy()
    frame.index = frame.index.strftime("%Y-%m")
    return frame


def trading_days(frame):
    """Drop the days on which every index repeats its previous close (holidays)."""
    return frame[(frame.diff() != 0).any(axis=1)]


def charts() -> dict:
    out = {}
    toolkit = Toolkit(
        ["000001.SS", "^HSI", "^GSPC"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
        start_date="2004-01-01",
        end_date="2025-12-31",
        enforce_source="YahooFinance",
    )
    closes = toolkit.get_historical_data()["Close"][["000001.SS", "^HSI", "^GSPC"]]
    closes.index = closes.index.to_timestamp()

    shanghai = trading_days(closes[["000001.SS"]])["000001.SS"]
    low = shanghai.loc["2005"].idxmin()
    peak = shanghai.loc["2007"].idxmax()
    bottom = shanghai.loc["2008"].idxmin()

    # 1. Shanghai Composite, daily 2005 to 2009 and month-end 2005 to 2025
    daily = shanghai.loc["2005-01-01":"2009-12-31"].to_frame("Close")
    month_end = shanghai.loc["2005-01-01":"2025-12-31"].resample("ME").last().to_frame("Close")
    end_2025 = float(month_end["Close"].iloc[-1])
    out["cn7-index"] = {
        "type": "tabs",
        "title": "Shanghai Composite Index",
        "subtitle": "Index points, daily closes from 2005 to 2009 and month-end closes from 2005 to 2025",
        "note": [
            f"The lowest close of 2005 was {shanghai[low]:,.0f} on {low:%-d %B %Y} and the highest of 2007 {shanghai[peak]:,.0f} on {peak:%-d %B %Y}, {shanghai[peak] / shanghai[low]:.1f} times as much. The index then fell to {shanghai[bottom]:,.0f} on {bottom:%-d %B %Y}, {1 - shanghai[bottom] / shanghai[peak]:.0%} below the peak.",
            f"At the end of December 2025 the index closed at {end_2025:,.0f}, {1 - end_2025 / shanghai[peak]:.0%} below the peak of 2007. Between 2009 and the end of 2025 the highest close was {shanghai.loc["2009":"2025"].max():,.0f} on {shanghai.loc["2009":"2025"].idxmax():%-d %B %Y}.",
            "The index is a price index in yuan without dividends. Days on which the series repeats the previous close, Chinese holidays, are left out.",
        ],
        "source": YAHOO,
        "tabs": [
            tab(
                "2005 to 2009",
                chart(
                    "Shanghai Composite Index",
                    days(daily),
                    {"Close": "Shanghai Composite"},
                    "number",
                    2,
                    markers=markers(
                        ("2007-02-27", "9% fall"),
                        ("2007-05-30", "Stamp duty"),
                        ("2007-10-16", "Peak"),
                    ),
                ),
            ),
            tab(
                "2005 to 2025",
                chart(
                    "Shanghai Composite Index",
                    months(month_end),
                    {"Close": "Shanghai Composite"},
                    "number",
                    2,
                    markers=markers(("2007-10", "Peak of 2007"), ("2015-06", "Peak of 2015")),
                ),
            ),
        ],
    }

    # 2. Benchmark lending rate at the end of each month and inflation, 2005 to 2009
    economics = Economics(start_date="2003-01-01", end_date="2025-12-31")
    rate = economics.get_central_bank_policy_rate(countries=["China"], period="daily")
    rate.index = pd.PeriodIndex(rate.index).to_timestamp()
    rate = rate["China"].ffill()
    inflation = economics.get_inflation_rate(countries=["China"], period="monthly")["China"]
    inflation.index = pd.PeriodIndex(inflation.index, freq="M").to_timestamp()
    money = pd.DataFrame(
        {
            "Lending rate": rate.groupby(rate.index.to_period("M")).last(),
            "Inflation": inflation.groupby(inflation.index.to_period("M")).last(),
        }
    )
    money.index = money.index.to_timestamp()
    money = money.loc["2005-01-01":"2009-12-31"]
    growth = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["China"], growth=True)["China"]
    out["cn7-rates"] = {
        **chart(
            "China's benchmark lending rate and inflation",
            months(money),
            {"Lending rate": "One-year lending rate", "Inflation": "Inflation"},
            "percent",
            4,
            markers=markers(("2007-10", "Share peak")),
        ),
        "subtitle": "Percent, monthly, 2005 to 2009",
        "note": [
            "The lending rate is the People's Bank of China's benchmark one-year lending rate at the end of each month. Inflation is the change in consumer prices against the same month a year earlier.",
            f"The People's Bank of China raised its benchmark one-year lending rate six times in 2007, from {money.loc['2007-01-01', 'Lending rate']:.2%} to {money.loc['2007-12-01', 'Lending rate']:.2%}. Inflation rose from {money.loc['2007-01-01', 'Inflation']:.1%} in January 2007 to {money['Inflation'].max():.1%} in {money['Inflation'].idxmax():%B %Y}, the highest in the period.",
            f"Real GDP grew {growth.loc['2007']:.1%} in 2007, the fastest in the Global Macro Database since 1992, and {growth.loc['2008']:.1%} in 2008.",
        ],
        "source": f"{BIS_RATES}; {CPI}; {GMDB}",
    }

    # 3. The fall from the peak: Shanghai, Hong Kong and the S&P 500, 16 October 2007 = 100
    fall = closes.loc[peak:"2008-12-31"].ffill()
    fall = trading_days(fall)
    fall = fall / fall.iloc[0] * 100
    lehman = fall.loc[:"2008-09-12"].iloc[-1]
    out["cn7-fall"] = {
        **chart(
            "Shanghai, Hong Kong and US shares after the peak of 2007",
            days(fall),
            {"000001.SS": "Shanghai Composite", "^HSI": "Hang Seng", "^GSPC": "S&P 500"},
            "number",
            2,
            markers=markers(("2008-09-15", "Lehman Brothers")),
        ),
        "subtitle": "Daily closes, 16 October 2007 = 100, to 31 December 2008",
        "note": [
            f"On 12 September 2008, the last trading day before Lehman Brothers failed, the Shanghai Composite was {100 - lehman['000001.SS']:.0f}% below its peak of 16 October 2007, the Hang Seng {100 - lehman['^HSI']:.0f}% and the S&P 500 {100 - lehman['^GSPC']:.0f}%.",
            f"With the peak at 100, the lowest values up to the end of 2008 were {fall['000001.SS'].min():.0f} for Shanghai, {fall['^HSI'].min():.0f} for the Hang Seng and {fall['^GSPC'].min():.0f} for the S&P 500. All three are price indices without dividends, each in its own currency; on days when one market was closed its previous close is carried forward.",
        ],
        "source": YAHOO,
    }

    # 4. Then and Now: by trading days from the peaks of 16 October 2007 and 12 June 2015
    then = shanghai.loc[peak:].iloc[:501]
    later_peak = shanghai.loc["2015"].idxmax()
    now = shanghai.loc[later_peak:].iloc[:501]
    paths = pd.DataFrame(
        {"2007": (then / then.iloc[0] * 100).values, "2015": (now / now.iloc[0] * 100).values},
        index=range(len(then)),
    )
    start_2014 = shanghai.loc["2014"].idxmin()
    out["cn7-then"] = {
        **chart(
            "Shanghai Composite after the peaks of 2007 and 2015",
            paths,
            {"2007": "From 16 October 2007", "2015": "From 12 June 2015"},
            "number",
            2,
            xname="Trading days from the peak",
        ),
        "subtitle": "Daily closes by trading days from each peak, peak = 100",
        "note": [
            f"The 2007 path reached its lowest close, {paths['2007'].min():.0f}, {int(paths['2007'].idxmin())} trading days after the peak; within these 500 trading days the 2015 path was lowest at {paths['2015'].min():.0f}, after {int(paths['2015'].idxmin())} trading days. The series covers 500 trading days from each peak. After 500 trading days they stood at {paths['2007'].iloc[-1]:.0f} and {paths['2015'].iloc[-1]:.0f}.",
            f"Before its peak the index had risen {shanghai[peak] / shanghai[low]:.1f} times from the low of {low:%B %Y}, and {shanghai[later_peak] / shanghai[start_2014]:.1f} times from its low of {start_2014:%B %Y} before the peak of 2015.",
        ],
        "source": YAHOO,
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT} with {len(data['charts'])} charts")
    for key, spec in data["charts"].items():
        print(key, spec.get("note"))


if __name__ == "__main__":
    main()
