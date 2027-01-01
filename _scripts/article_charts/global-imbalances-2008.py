"""The charts of /articles/global-imbalances-2008.

Writes assets/data/article-charts/global-imbalances-2008.json and nothing else.
No key needed: the current account balances, GDP in dollars and the real effective exchange rate
come from the Global Macro Database and the net international investment position from the IMF,
all through the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/global-imbalances-2008.py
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

SLUG = "global-imbalances-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
IMF = "International Monetary Fund, International Investment Position statistics"

MAIN = ["United States", "China", "Germany"]
OIL = ["Saudi Arabia", "Russia", "Norway"]
JAPAN_GERMANY = ["Japan", "Germany"]
ALL = MAIN + ["Japan"] + OIL


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def yearly(frame):
    frame = frame.astype(float)
    frame.index = frame.index.astype(str).str[:4]
    return frame[~frame.index.duplicated(keep="last")]


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

    ratio = yearly(economics.get_current_account_balance_to_gdp_ratio(countries=ALL))
    gdp = yearly(economics.get_gross_domestic_product(countries=ALL, usd=True))
    # the balance in billions of dollars: its share of GDP times GDP in millions of dollars
    dollars = ratio * gdp / 1000

    # 1. The balances as a share of GDP, 1996 to 2008
    years = [str(y) for y in range(1996, 2009)]
    out["gim-balances"] = {
        "type": "line",
        "title": "Current account balance of the United States, China and Germany",
        "subtitle": "Percent of GDP per year, 1996 to 2008; below zero a deficit, above zero a surplus",
        "note": [
            "The current account is the trade balance in goods and services plus the income and transfers a country receives from abroad, minus those it pays. A deficit means the country spends more than it earns and borrows the difference from the rest of the world.",
            f"The American deficit was largest in 2006, at {-ratio.loc['2006', 'United States']:.1%} of GDP. China's surplus peaked at {ratio.loc['2007', 'China']:.1%} in 2007 and Germany's at {ratio.loc['2007', 'Germany']:.1%} in the same year.",
        ],
        "source": GMD,
        "x": years,
        "series": [{"name": c, "data": values(ratio.loc[years, c])} for c in MAIN],
        "format": "percent",
        "markers": markers(("1997", "Asian crisis"), ("2001", "China joins the WTO")),
    }

    # 2. Who lent: the balances in dollars, 1996 to 2008
    def lenders(first: int, last: int, label: str | None = None) -> dict:
        span = [str(y) for y in range(first, last + 1)]
        spec = {
            "type": "bar",
            "title": "" if label else "Current account balances in billions of dollars",
            "x": span,
            "series": [
                {"name": "United States", "data": values(dollars.loc[span, "United States"], 1)},
                {"name": "China", "data": values(dollars.loc[span, "China"], 1)},
                {"name": "Japan, Germany", "data": values(dollars.loc[span, JAPAN_GERMANY].sum(axis=1), 1)},
                {"name": "Oil exporters", "data": values(dollars.loc[span, OIL].sum(axis=1), 1)},
            ],
            "format": "billions",
            "stack": True,
        }
        if label:
            spec["label"] = label
        return spec

    oil_2006 = dollars.loc["2006", OIL].sum()
    lend = lenders(1996, 2008)
    lend.update({
        "subtitle": "Billions of US dollars per year, 1996 to 2008; the American deficit below zero, the surpluses above",
        "note": [
            "Each balance is its share of GDP times GDP in current US dollars. The oil exporters are Saudi Arabia, Russia and Norway. The four groups don't add up to zero: other countries ran surpluses and deficits too, and the world's balances never quite match in the statistics.",
            f"In 2006 the American deficit was about ${-dollars.loc['2006', 'United States']:.0f} billion. Saudi Arabia, Russia and Norway together had a surplus of about ${oil_2006:.0f} billion that year, and China about ${dollars.loc['2006', 'China']:.0f} billion.",
        ],
        "source": GMD,
    })
    out["gim-lenders"] = lend

    # 3. The dollar, 1995 to 2012
    reer = yearly(economics.get_real_effective_exchange_rate(countries="United States"))["United States"]
    span = [str(y) for y in range(1995, 2013)]
    out["gim-dollar"] = {
        "type": "line",
        "title": "Real effective exchange rate of the US dollar",
        "subtitle": "Index, 2010 = 100, yearly average, 1995 to 2012; higher is a stronger dollar",
        "note": [
            "The real effective exchange rate is the dollar against the currencies of America's trading partners, weighted by trade and adjusted for the difference in inflation.",
            f"From its high in 2001 to 2008 the dollar lost {1 - reer.loc['2008'] / reer.loc['2001']:.0%}. In 2009 it was {reer.loc['2009'] / reer.loc['2008'] - 1:.0%} higher than in 2008; the yearly average hides that the rise came in the months after September 2008.",
        ],
        "source": GMD,
        "x": span,
        "series": [{"name": "US dollar", "data": values(reer.loc[span], 1)}],
        "format": "number",
        "markers": markers(("2001", "Dollar high"), ("2008", "Lehman Brothers fails")),
    }

    # 4. The net international investment position
    niip = yearly(economics.get_net_international_investment_position_to_gdp_ratio(countries="United States", period="yearly"))["United States"]
    cumulative = ratio.loc["2002":"2007", "United States"].sum()

    def position(first: int, last: int, label: str, marks) -> dict:
        span = [str(y) for y in range(first, last + 1)]
        return {
            "type": "line",
            "label": label,
            "title": "",
            "x": span,
            "series": [{"name": "Net foreign assets", "data": values(niip.loc[span]), "area": "down"}],
            "format": "percent",
            "markers": marks,
        }

    out["gim-position"] = {
        "type": "tabs",
        "title": "Net international investment position of the United States",
        "subtitle": "What Americans own abroad minus what foreigners own in America, percent of GDP at the end of each year, 1996 to 2008 and 1996 to 2025",
        "note": [
            f"From 2002 to 2007 the current account deficits added up to {-cumulative:.0%} of a year's GDP, while the net position went from {niip.loc['2002']:.0%} to {niip.loc['2007']:.0%} of GDP. The difference is the change in the value of what was already owned: foreign shares that rose, and foreign assets worth more in dollars as the dollar fell.",
            f"At the end of 2025 the position was {niip.loc['2025']:.0%} of GDP.",
        ],
        "source": IMF,
        "tabs": [
            position(1996, 2008, "1996 to 2008", markers(("2008", "Crisis"))),
            position(1996, 2025, "1996 to 2025", markers(("2008", "Crisis"))),
        ],
    }

    # 5. Then and Now: the same balances, 2019 to 2025
    now = lenders(2019, 2025)
    now.update({
        "subtitle": "Billions of US dollars per year, 2019 to 2025; the American deficit below zero, the surpluses above",
        "note": [
            "Built the same way as the chart for 1996 to 2008: each balance is its share of GDP times GDP in current US dollars, and the oil exporters are Saudi Arabia, Russia and Norway.",
            f"As a share of GDP the American deficit was {-ratio.loc['2025', 'United States']:.1%} in 2025, China's surplus {ratio.loc['2025', 'China']:.1%} and Germany's {ratio.loc['2025', 'Germany']:.1%}. The figures for 2025 are first estimates and may still be revised.",
        ],
        "source": GMD,
        "markers": markers(("2020", "Pandemic")),
    })
    out["gim-now"] = now

    # numbers for the text
    print(ratio.loc["1996":"2008", ALL].round(3).to_string())
    print(dollars.loc[["1996", "2005", "2006", "2008", "2019", "2024", "2025"], ALL].round(0).to_string())
    print("oil 2006", round(oil_2006), "japan+germany 2006", round(dollars.loc["2006", JAPAN_GERMANY].sum()))
    print("reer", reer.loc["1995":"2012"].round(1).to_dict())
    print("niip", niip.loc["1996":"2025"].round(3).to_dict())
    print("cumulative 2002-2007", round(cumulative, 3))
    print(ratio.loc["2019":"2025", MAIN].round(3).to_string())
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
