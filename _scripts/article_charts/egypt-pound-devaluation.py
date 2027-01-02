"""The charts of /articles/egypt-pound-devaluation.

Writes assets/data/article-charts/egypt-pound-devaluation.json and nothing else.
The daily price of a US dollar in Egyptian pounds comes from FinancialModelingPrep through the
Finance Toolkit's Toolkit class (needs FINANCIAL_MODELING_PREP_API_KEY in the environment).
Egypt's reserves (World Bank) and monthly inflation (IMF) come from the Toolkit's Economics module.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/egypt-pound-devaluation.py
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

SLUG = "egypt-pound-devaluation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FX = "Daily closing exchange rates via FinancialModelingPrep"
RESERVES = "World Bank, total reserves including gold (FI.RES.TOTL.CD)"
CPI = "International Monetary Fund, Consumer Price Index (urban consumer prices of CAPMAS)"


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


def days(series: pd.Series) -> pd.Series:
    series = series.copy()
    series.index = series.index.strftime("%Y-%m-%d")
    return series


def pound() -> pd.Series:
    """The price of one US dollar in Egyptian pounds, daily close, 2015 to 2025."""
    toolkit = Toolkit(
        ["USDEGP"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
        start_date="2015-01-01",
        end_date="2025-12-31",
        benchmark_ticker=None,
        enforce_source="FinancialModelingPrep",
    )
    close = toolkit.get_historical_data()["Close"].dropna()
    close.index = close.index.to_timestamp()
    return close.sort_index()


def charts() -> dict:
    out = {}
    economics = Economics(start_date="2005-01-01", end_date="2025-12-31")
    dollar = pound()

    inflation = economics.get_inflation_rate(countries="Egypt", period="monthly")["Egypt"].astype(float)
    inflation.index = inflation.index.astype(str)

    # 1. Foreign exchange reserves at the end of each year, 2005 to 2016, in billions of dollars
    reserves = economics.get_foreign_exchange_reserves(countries="Egypt")["Egypt"].astype(float) / 1_000
    reserves.index = reserves.index.astype(str)
    before = reserves.loc["2005":"2016"].to_frame("Reserves")
    out["egv-reserves"] = {
        **chart(
            "Foreign exchange reserves of Egypt",
            before,
            {"Reserves": "Foreign exchange reserves"},
            "billions",
            1,
            kind="bar",
            markers=markers(("2011", "Revolution"), ("2016", "Float")),
        ),
        "subtitle": "Reserves at the end of each year, billions of US dollars, 2005 to 2016",
        "note": [
            f"Reserves were ${reserves.loc['2010']:.0f} billion at the end of 2010 and ${reserves.loc['2011']:.0f} billion a year later. From 2012 to 2015 they stayed between ${before.loc['2012':'2015', 'Reserves'].min():.0f} billion and ${before.loc['2012':'2015', 'Reserves'].max():.0f} billion.",
            f"The rise to ${reserves.loc['2016']:.0f} billion at the end of 2016 came after the float, helped by the first payment of about $2.75 billion from the IMF loan.",
        ],
        "source": RESERVES,
    }

    # 2. The pound from 2015 to 2017: the devaluation of March 2016 and the float of November 2016
    first = days(dollar.loc["2015-01-01":"2017-12-31"]).to_frame("Dollar")
    peak_2016 = dollar.loc["2016-11-01":"2017-12-31"]
    out["egv-float"] = {
        **chart(
            "Price of one US dollar in Egyptian pounds",
            first,
            {"Dollar": "Egyptian pounds per US dollar"},
            "number",
            2,
            markers=markers(("2016-03-14", "Devaluation"), ("2016-11-03", "Float")),
        ),
        "subtitle": "Egyptian pounds per US dollar, daily close, January 2015 to December 2017",
        "note": [
            f"A dollar cost {dollar.loc[:'2016-11-02'].iloc[-1]:.2f} pounds on 2 November 2016, the last day of the fixed rate, and {dollar.loc[:'2016-11-03'].iloc[-1]:.2f} on 3 November, the rate the central bank named when it let the pound float. The highest close was {peak_2016.max():.2f} on {peak_2016.idxmax():%-d %B %Y}.",
            f"At the end of 2017 a dollar cost {dollar.loc[:'2017-12-31'].iloc[-1]:.2f} pounds, twice the fixed rate of {dollar.loc[:'2016-11-02'].iloc[-1]:.2f}.",
        ],
        "source": FX,
    }

    # 3. Inflation after the float, monthly, 2015 to 2019
    prices = inflation.loc["2015-01":"2019-12"].to_frame("Inflation")
    out["egv-prices"] = {
        **chart(
            "Consumer price inflation in Egypt",
            prices,
            {"Inflation": "Inflation"},
            "percent",
            markers=markers(("2016-11", "Float"),),
        ),
        "subtitle": "Change in urban consumer prices on the same month a year earlier, monthly, January 2015 to December 2019",
        "note": [
            f"Inflation was {inflation.loc['2016-10']:.1%} in October 2016, the month before the float, and peaked at {prices['Inflation'].max():.1%} in {pd.Period(prices['Inflation'].idxmax()).strftime('%B %Y')}. It was back below 10% by {pd.Period(prices.loc['2018':].query('Inflation < 0.1').index[0]).strftime('%B %Y')}.",
            "Part of the rise came from the value-added tax of October 2016 and the higher fuel prices of November 2016, which took effect in the same months as the fall of the pound.",
        ],
        "source": CPI,
    }

    # 4. The war in Ukraine: three steps down, 2021 to 2023, and inflation over the same years
    war = days(dollar.loc["2021-01-01":"2023-12-31"]).to_frame("Dollar")
    war_prices = inflation.loc["2021-01":"2023-12"].to_frame("Inflation")
    out["egv-war"] = {
        "type": "tabs",
        "title": "The pound and prices in Egypt after the invasion of Ukraine",
        "subtitle": "Egyptian pounds per US dollar, daily close, and the change in urban consumer prices on a year earlier, monthly, January 2021 to December 2023",
        "note": [
            f"A dollar cost {dollar.loc[:'2022-02-23'].iloc[-1]:.2f} pounds the day before the invasion, {dollar.loc[:'2022-03-21'].iloc[-1]:.2f} on 21 March 2022, {dollar.loc[:'2022-10-27'].iloc[-1]:.2f} on 27 October 2022 and {dollar.loc[:'2023-01-31'].iloc[-1]:.2f} at the end of January 2023. It stayed at about {dollar.loc['2023-03':'2023-12'].mean():.1f} for the rest of 2023.",
            f"Inflation rose from {inflation.loc['2022-02']:.1%} in February 2022 to {war_prices['Inflation'].max():.1%} in {pd.Period(war_prices['Inflation'].idxmax()).strftime('%B %Y')}.",
        ],
        "source": f"{FX}; {CPI}",
        "tabs": [
            tab(
                "Pound",
                chart(
                    "Egyptian pounds per US dollar",
                    war,
                    {"Dollar": "Egyptian pounds per US dollar"},
                    "number",
                    2,
                    markers=markers(("2022-03-21", "Devaluation"), ("2022-10-27", "Flexible rate"), ("2023-01-11", "January 2023")),
                ),
            ),
            tab(
                "Inflation",
                chart(
                    "Consumer price inflation in Egypt",
                    war_prices,
                    {"Inflation": "Inflation"},
                    "percent",
                    markers=markers(("2022-02", "Invasion"), ("2022-10", "Flexible rate")),
                ),
            ),
        ],
    }

    # 5. Then and Now: inflation after the floats of 2016 and 2024, and the pound to 2025
    # month 0 is the month of each float (November 2016 and March 2024), from one month before to 21 after
    offsets = list(range(-1, 22))
    months = pd.period_range("2016-10", periods=len(offsets), freq="M").astype(str)
    months_2024 = pd.period_range("2024-02", periods=len(offsets), freq="M").astype(str)
    after = pd.DataFrame(
        {
            "2016": inflation.reindex(months).to_numpy(),
            "2024": inflation.reindex(months_2024).to_numpy(),
        },
        index=offsets,
    )
    # the last trading day of each week, with its own date
    weekly = dollar.loc["2015-01-01":"2025-12-31"]
    weekly = weekly.groupby(weekly.index.to_period("W-FRI")).tail(1)
    weekly.index = weekly.index.strftime("%Y-%m-%d")
    out["egv-then"] = {
        "type": "tabs",
        "title": "Inflation after the floats of 2016 and 2024, and the pound to 2025",
        "subtitle": "Change in urban consumer prices on a year earlier by months from the float (0 = November 2016 and March 2024), to December 2025, and Egyptian pounds per US dollar, weekly close, 2015 to 2025",
        "note": [
            f"Month 0 is the month of each float, November 2016 and March 2024, and month -1 the month before it: inflation was {inflation.loc['2016-10']:.1%} in October 2016 and {inflation.loc['2024-02']:.1%} in February 2024. Eight months after the float it was {after.loc[8, '2016']:.1%} in July 2017 and {after.loc[8, '2024']:.1%} in November 2024.",
            f"The fall from {inflation.loc['2025-01']:.1%} in January 2025 to {inflation.loc['2025-02']:.1%} in February 2025 is mostly the jump in prices of February 2024 dropping out of the comparison with a year earlier.",
            f"On 31 December 2025 a dollar cost {dollar.iloc[-1]:.2f} pounds, and inflation was {inflation.loc['2025-12']:.1%} in December 2025. After the float of March 2024 the highest close was {dollar.loc['2024-03-06':].max():.2f}, on {dollar.loc['2024-03-06':].idxmax():%-d %B %Y}.",
        ],
        "source": f"{CPI}; {FX}",
        "tabs": [
            tab(
                "Inflation after the floats",
                chart(
                    "Inflation by months after the float",
                    after,
                    {"2016": "Float of November 2016", "2024": "Float of March 2024"},
                    "percent",
                    xname="Months from the float",
                ),
            ),
            tab(
                "Pound, 2015 to 2025",
                chart(
                    "Egyptian pounds per US dollar",
                    weekly.to_frame("Dollar"),
                    {"Dollar": "Egyptian pounds per US dollar"},
                    "number",
                    2,
                    markers=markers(("2016-11-04", "Float 2016"), ("2022-03-25", "War"), ("2024-03-08", "Float 2024")),
                ),
            ),
        ],
    }

    # numbers for the text
    print("reserves", reserves.loc["2008":"2016"].round(1).to_dict())
    print("pound jan 2016", dollar.loc[:"2016-01-31"].iloc[-1], "float", dollar.loc[:"2016-11-03"].iloc[-1], "mar 2024 pre", dollar.loc[:"2024-03-05"].iloc[-1], "post", dollar.loc[:"2024-03-06"].iloc[-1])
    print("lost since jan 2016 to end 2025", 1 - dollar.loc[:"2016-01-31"].iloc[-1] / dollar.iloc[-1])
    print("lost nov 2016 day", 1 - dollar.loc[:"2016-11-02"].iloc[-1] / dollar.loc[:"2016-11-03"].iloc[-1], "to peak", 1 - dollar.loc[:"2016-11-02"].iloc[-1] / peak_2016.max())
    print("lost mar 2024", 1 - dollar.loc[:"2024-03-05"].iloc[-1] / dollar.loc[:"2024-03-06"].iloc[-1])
    print("lost 2022-23", 1 - dollar.loc[:"2022-02-23"].iloc[-1] / dollar.loc[:"2023-01-31"].iloc[-1])
    print(after.round(3).T.to_string())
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
