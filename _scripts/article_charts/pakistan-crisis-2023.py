"""The charts of /articles/pakistan-crisis-2023.

Writes assets/data/article-charts/pakistan-crisis-2023.json and nothing else.
The daily price of a US dollar in Pakistani rupees (USDPKR) comes from FinancialModelingPrep
through the Finance Toolkit's Toolkit class (needs FINANCIAL_MODELING_PREP_API_KEY in the
environment). Reserves (World Bank) and monthly inflation (IMF) of Pakistan and Bangladesh come
from the Toolkit's Economics module.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/pakistan-crisis-2023.py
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

SLUG = "pakistan-crisis-2023"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FX = "Daily closing exchange rates via FinancialModelingPrep"
RESERVES = "World Bank, total reserves including gold (FI.RES.TOTL.CD) and in months of imports (FI.RES.TOTL.MO)"
CPI = "International Monetary Fund, Consumer Price Index (Pakistan Bureau of Statistics)"
CPI_BD = "International Monetary Fund, Consumer Price Index (Bangladesh Bureau of Statistics)"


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


def on_axis(series: pd.Series, date: str) -> str:
    """The first date of a daily series on or after date, as it appears on the chart's axis."""
    return series.loc[date:].index[0].strftime("%Y-%m-%d")


def days(series: pd.Series) -> pd.Series:
    series = series.copy()
    series.index = series.index.strftime("%Y-%m-%d")
    return series


def dollar(ticker: str, start: str) -> pd.Series:
    """The price of one US dollar in the local currency, daily close, to 31 December 2025."""
    toolkit = Toolkit(
        [ticker],
        api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
        start_date=start,
        end_date="2025-12-31",
        benchmark_ticker=None,
        enforce_source="FinancialModelingPrep",
    )
    close = toolkit.get_historical_data()["Close"].dropna().squeeze()
    close.index = close.index.to_timestamp()
    return close.sort_index().astype(float)


def as_text(series: pd.Series) -> pd.Series:
    series = series.astype(float).copy()
    series.index = series.index.astype(str)
    return series


def charts() -> dict:
    out = {}
    economics = Economics(start_date="2010-01-01", end_date="2025-12-31")
    rupee = dollar("USDPKR", "2021-01-01")

    inflation = as_text(economics.get_inflation_rate(countries="Pakistan", period="monthly")["Pakistan"])
    inflation_bd = as_text(economics.get_inflation_rate(countries="Bangladesh", period="monthly")["Bangladesh"])
    reserves_all = economics.get_foreign_exchange_reserves(countries=["Pakistan", "Bangladesh"])
    cover_all = economics.get_reserves_import_cover(countries=["Pakistan", "Bangladesh"])
    reserves = as_text(reserves_all["Pakistan"]) / 1_000
    reserves_bd = as_text(reserves_all["Bangladesh"]) / 1_000
    cover = as_text(cover_all["Pakistan"])
    cover_bd = as_text(cover_all["Bangladesh"])

    # 1. Reserves of Pakistan, 2012 to 2025: billions of dollars and months of imports
    held = reserves.loc["2012":"2025"].to_frame("Reserves")
    months = cover.loc["2012":"2025"].to_frame("Months")
    out["pk23-reserves"] = {
        "type": "tabs",
        "title": "Foreign exchange reserves of Pakistan",
        "subtitle": "Total reserves including gold at the end of each year, billions of US dollars and months of imports, 2012 to 2025",
        "note": [
            f"Reserves were ${reserves.loc['2021']:.1f} billion at the end of 2021 and ${reserves.loc['2022']:.1f} billion at the end of 2022, {1 - reserves.loc['2022'] / reserves.loc['2021']:.0%} less. In months of imports they fell from {cover.loc['2021']:.1f} to {cover.loc['2022']:.1f}, the lowest in the chart (2013: {cover.loc['2013']:.1f}).",
            "These totals include the central bank's gold. The weekly figure the State Bank of Pakistan publishes for its own reserves leaves the gold out and was far smaller: $2.9 billion in the week to 3 February 2023.",
            f"At the end of 2025 reserves were ${reserves.loc['2025']:.1f} billion, or {cover.loc['2025']:.1f} months of imports. Part of the rise from 2023 is the higher price of the gold they include.",
        ],
        "source": RESERVES,
        "tabs": [
            tab(
                "Billions of dollars",
                chart(
                    "Foreign exchange reserves of Pakistan",
                    held,
                    {"Reserves": "Reserves"},
                    "billions",
                    2,
                    kind="bar",
                    markers=markers(("2022", "Floods"), ("2023", "IMF loan")),
                ),
            ),
            tab(
                "Months of imports",
                chart(
                    "Reserves of Pakistan in months of imports",
                    months,
                    {"Months": "Months of imports"},
                    "number",
                    2,
                    kind="bar",
                    markers=markers(("2022", "Floods"), ("2023", "IMF loan")),
                ),
            ),
        ],
    }

    # 2. The rupee, daily: 2021 to 2023 and 2021 to 2025
    short = rupee.loc["2021-01-01":"2023-12-31"]
    long = rupee.loc["2021-01-01":"2025-12-31"]
    end_2021 = rupee.loc[:"2021-12-31"].iloc[-1]
    low_day = rupee.loc["2022":"2025"].idxmax()
    event_markers = [
        (on_axis(rupee, "2022-04-10"), "Khan removed"),
        (on_axis(rupee, "2023-01-26"), "Cap lifted"),
        (on_axis(rupee, "2023-07-12"), "IMF loan"),
        (on_axis(rupee, "2023-09-05"), "Crackdown"),
    ]
    out["pk23-rupee"] = {
        "type": "tabs",
        "title": "Price of one US dollar in Pakistani rupees",
        "subtitle": "Rupees per US dollar, daily close, January 2021 to December 2023 and January 2021 to December 2025",
        "note": [
            f"A dollar cost {end_2021:.2f} rupees at the end of 2021 and {rupee.loc['2023-01-25']:.2f} on 25 January 2023, the day exchange companies dropped their cap. Three trading days later, on 30 January, it cost {rupee.loc['2023-01-30']:.2f}: the rupee had lost {1 - rupee.loc['2023-01-25'] / rupee.loc['2023-01-30']:.0%} of its value. The State Bank of Pakistan's own rate fell 9.6% on 26 January alone.",
            f"The highest close was {rupee.loc[low_day]:.2f} on {low_day:%-d %B %Y}: from the end of 2021 the rupee had lost {1 - end_2021 / rupee.loc[low_day]:.0%} of its value in dollars. On 31 December 2025 a dollar cost {rupee.iloc[-1]:.2f} rupees.",
        ],
        "source": FX,
        "tabs": [
            tab(
                "2021 to 2023",
                chart(
                    "Price of one US dollar in Pakistani rupees",
                    days(short).to_frame("Dollar"),
                    {"Dollar": "Rupees per US dollar"},
                    "number",
                    2,
                    markers=markers(*event_markers),
                ),
            ),
            tab(
                "2021 to 2025",
                chart(
                    "Price of one US dollar in Pakistani rupees",
                    days(long).to_frame("Dollar"),
                    {"Dollar": "Rupees per US dollar"},
                    "number",
                    2,
                    markers=markers(*event_markers[1:3]),
                ),
            ),
        ],
    }

    # 3. Inflation, monthly: 2021 to 2023 and 2019 to 2025
    out["pk23-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in Pakistan",
        "subtitle": "Change in consumer prices on the same month a year earlier, monthly, 2021 to 2023 and 2019 to 2025",
        "note": [
            f"Inflation was {inflation.loc['2022-05']:.1%} in May 2022 and {inflation.loc['2022-06']:.1%} in June 2022, after fuel prices were raised at the end of May. It peaked at {inflation.loc['2023-05']:.1%} in May 2023, the highest in the chart.",
            f"It fell to {inflation.loc['2025-04']:.1%} in April 2025, partly because prices were compared with the high level of a year before, and was {inflation.loc['2025-12']:.1%} in December 2025.",
        ],
        "source": CPI,
        "tabs": [
            tab(
                "2021 to 2023",
                chart(
                    "Consumer price inflation in Pakistan",
                    inflation.loc["2021-01":"2023-12"].to_frame("Inflation"),
                    {"Inflation": "Inflation"},
                    "percent",
                    markers=markers(("2022-06", "Fuel prices raised"), ("2022-08", "Floods"), ("2023-01", "Cap lifted")),
                ),
            ),
            tab(
                "2019 to 2025",
                chart(
                    "Consumer price inflation in Pakistan",
                    inflation.loc["2019-01":"2025-12"].to_frame("Inflation"),
                    {"Inflation": "Inflation"},
                    "percent",
                    markers=markers(("2023-01", "Cap lifted"), ("2023-07", "IMF loan")),
                ),
            ),
        ],
    }

    # 4. Then and Now: Bangladesh, inflation monthly 2021 to 2025 and reserves in months of imports 2015 to 2025
    prices = pd.DataFrame({"Pakistan": inflation.loc["2021-01":"2025-12"], "Bangladesh": inflation_bd.loc["2021-01":"2025-12"]})
    buffers = pd.DataFrame({"Pakistan": cover.loc["2015":"2025"], "Bangladesh": cover_bd.loc["2015":"2025"]})
    since_2023 = prices.loc["2023-03":"2025-12"]
    out["pk23-then"] = {
        "type": "tabs",
        "title": "Pakistan and Bangladesh",
        "subtitle": "Change in consumer prices on a year earlier, monthly, 2021 to 2025, and total reserves including gold in months of imports at the end of each year, 2015 to 2025",
        "note": [
            f"Bangladesh's inflation was {inflation_bd.loc['2021-12']:.1%} in December 2021, {inflation_bd.loc['2023-05']:.1%} in May 2023 and {inflation_bd.loc['2024-07']:.1%} in July 2024, the highest in the chart. It stayed at or above {since_2023['Bangladesh'].min():.0%} from March 2023 to December 2025 and was {inflation_bd.loc['2025-12']:.1%} in December 2025, against {inflation.loc['2025-12']:.1%} in Pakistan.",
            f"Bangladesh's reserves fell from ${reserves_bd.loc['2021']:.1f} billion at the end of 2021 to ${reserves_bd.loc['2024']:.1f} billion at the end of 2024, or from {cover_bd.loc['2021']:.1f} to {cover_bd.loc['2024']:.1f} months of imports, and were ${reserves_bd.loc['2025']:.1f} billion ({cover_bd.loc['2025']:.1f} months) at the end of 2025.",
        ],
        "source": f"{CPI}; {CPI_BD}; {RESERVES}",
        "tabs": [
            tab(
                "Inflation",
                chart(
                    "Consumer price inflation in Pakistan and Bangladesh",
                    prices,
                    {"Pakistan": "Pakistan", "Bangladesh": "Bangladesh"},
                    "percent",
                    markers=markers(("2023-01", "Rupee cap lifted"), ("2024-05", "Taka crawling peg")),
                ),
            ),
            tab(
                "Reserves",
                chart(
                    "Reserves in months of imports",
                    buffers,
                    {"Pakistan": "Pakistan", "Bangladesh": "Bangladesh"},
                    "number",
                    2,
                ),
            ),
        ],
    }

    # numbers for the text
    print("reserves", reserves.loc["2012":"2025"].round(2).to_dict())
    print("cover", cover.loc["2012":"2025"].round(2).to_dict())
    print("rupee end 2021", end_2021, "25 jan 23", rupee.loc["2023-01-25"], "30 jan", rupee.loc["2023-01-30"], "max", rupee.loc[low_day], low_day)
    print("rupee end 2022", rupee.loc[:"2022-12-31"].iloc[-1], "end 2023", rupee.loc[:"2023-12-31"].iloc[-1], "end 2024", rupee.loc[:"2024-12-31"].iloc[-1], "end 2025", rupee.iloc[-1])
    print("rupee 2024-2025 range", rupee.loc["2024":"2025"].min(), rupee.loc["2024":"2025"].max())
    print("rupee 6 sep to end sep 2023", rupee.loc["2023-09-06"], rupee.loc[:"2023-09-30"].iloc[-1], "gain", rupee.loc["2023-09-06"] / rupee.loc[:"2023-09-30"].iloc[-1] - 1)
    print("lost to end 2025", 1 - end_2021 / rupee.iloc[-1])
    print("inflation", inflation.loc[["2021-12", "2022-05", "2022-06", "2022-08", "2022-12", "2023-05", "2023-12", "2024-12", "2025-04", "2025-12"]].round(4).to_dict())
    print("inflation bd", inflation_bd.loc[["2021-12", "2022-12", "2023-05", "2023-12", "2024-07", "2024-12", "2025-12"]].round(4).to_dict())
    print("bd min since mar 2023", since_2023["Bangladesh"].min(), "pk below bd from", prices[prices["Pakistan"] < prices["Bangladesh"]].index[:3].tolist())
    print("reserves bd", reserves_bd.loc["2019":"2025"].round(2).to_dict(), "cover bd", cover_bd.loc["2019":"2025"].round(2).to_dict())
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT.relative_to(OUTPUT.parent.parent.parent.parent)}")
    for key, spec in data["charts"].items():
        print(key, "|", spec["note"] if "note" in spec else "")


if __name__ == "__main__":
    main()
