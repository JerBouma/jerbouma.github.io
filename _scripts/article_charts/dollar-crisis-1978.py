"""The charts of /articles/dollar-crisis-1978.

Writes assets/data/article-charts/dollar-crisis-1978.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (BIS exchange rates and
policy rates, Global Macro Database inflation), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dollar-crisis-1978.py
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

SLUG = "dollar-crisis-1978"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, bilateral exchange rates"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"

# The BIS shows Germany's rate before 1999 converted to euros
DEM_PER_EUR = 1.95583
CURRENCIES = {"Germany": "D-mark", "Switzerland": "Swiss franc", "Japan": "Yen"}

PROGRAM = ("1978-10-24", "Anti-inflation program")
RESCUE = ("1978-11-01", "Rescue package")
# the BIS has no exchange rate for 1 November 1978, so the FX charts mark the next day
RESCUE_FX = ("1978-11-02", "Rescue package")
VOLCKER = ("1979-10-08", "Volcker's new policy")


def values(series, digits: int = 2) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=2, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def daily_index(frame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = pd.to_datetime(frame.index.astype(str))
    return frame


def charts() -> dict:
    out = {}

    # 1. Inflation, United States against Germany, Switzerland and Japan, 1970 to 1985
    inflation = Economics(start_date="1970-01-01", end_date="1985-12-31").get_inflation_rate(
        countries=["United States", "Germany", "Switzerland", "Japan"], period="yearly"
    )
    inflation.index = inflation.index.astype(str)
    out["dcr-inflation"] = {
        **line(
            "Inflation in the United States, Germany, Switzerland and Japan",
            inflation.loc["1970":"1985"],
            {"United States": "United States", "Germany": "Germany", "Switzerland": "Switzerland", "Japan": "Japan"},
            "percent",
            4,
            markers=markers(("1977", "Carter takes office")),
        ),
        "subtitle": "Rise in consumer prices over the year, yearly, 1970 to 1985",
        "note": [
            "Inflation is the rise in the yearly average of consumer prices. In 1978 it was 7.6% in the United States, 2.7% in Germany, 1.0% in Switzerland and 4.2% in Japan.",
        ],
        "source": GMD,
    }

    # 2. The dollar against the D-mark, franc and yen, daily 1976 to 1980 and monthly 1977 to 2025
    fx = daily_index(
        Economics(start_date="1976-01-01", end_date="2025-12-31").get_exchange_rates(
            countries=list(CURRENCIES), period="daily"
        )
    )
    fx["Germany"] = fx["Germany"] * DEM_PER_EUR
    short = fx.loc["1976-01-01":"1980-12-31"].dropna(how="all")
    short = short / short.loc["1977-01-03"] * 100
    short.index = short.index.strftime("%Y-%m-%d")
    monthly = fx.loc["1977-01-01":"2025-12-31"].resample("ME").mean()
    monthly = monthly / monthly.iloc[0] * 100
    monthly.index = monthly.index.strftime("%Y-%m")
    out["dcr-dollar"] = {
        "type": "tabs",
        "title": "What a dollar bought in D-marks, Swiss francs and yen",
        "subtitle": "Units per dollar, 3 January 1977 = 100, daily, 1976 to 1980, and monthly averages, January 1977 = 100, 1977 to 2025",
        "note": [
            "A falling line is a falling dollar. On 31 October 1978 a dollar bought 1.73 D-marks, 1.48 Swiss francs and 177 yen, against 2.35 marks, 2.44 francs and 293 yen on 3 January 1977.",
            "The BIS shows the D-mark before 1999 converted to euros, so it is multiplied back by 1.95583; after 1998 the line is the euro, counted in D-marks. In December 2025 a dollar bought on average 0.80 francs and 156 yen.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "1976 to 1980",
                line(
                    "What a dollar bought in D-marks, Swiss francs and yen",
                    short,
                    CURRENCIES,
                    "number",
                    1,
                    markers=markers(RESCUE_FX, VOLCKER),
                ),
            ),
            tab(
                "1977 to 2025",
                line(
                    "What a dollar bought in D-marks, Swiss francs and yen",
                    monthly,
                    CURRENCIES,
                    "number",
                    1,
                    markers=markers(("1978-11", "Rescue package"), ("1985-09", "Plaza Accord")),
                ),
            ),
        ],
    }

    # 3. The US policy rate, daily 1976 to 1980, and the dollar around the rescue
    rate = daily_index(
        Economics(start_date="1976-01-01", end_date="1980-12-31").get_central_bank_policy_rate(
            countries=["United States"], period="daily"
        )
    )["United States"].loc["1976-01-01":"1980-12-31"].dropna()
    rate.index = rate.index.strftime("%Y-%m-%d")
    around = fx.loc["1978-09-01":"1979-01-31"].dropna(how="all")
    around = around / around.loc["1978-10-31"] * 100
    around.index = around.index.strftime("%Y-%m-%d")
    out["dcr-rescue"] = {
        "type": "tabs",
        "title": "The Federal Reserve's policy rate and the dollar around the rescue",
        "subtitle": "Federal funds rate, daily, 1976 to 1980; units per dollar, 31 October 1978 = 100, daily, September 1978 to January 1979",
        "note": [
            "The policy rate is the federal funds rate as reported to the BIS, the rate at which banks lend each other overnight. On 1 November 1978 the Federal Reserve also raised its discount rate from 8.5% to 9.5%.",
            "From 31 October to 2 November 1978 the dollar rose 7.5% against the D-mark, 8.1% against the Swiss franc and 5.9% against the yen. There is no BIS rate for 1 November itself.",
        ],
        "source": BIS_FX + "; " + BIS_RATES,
        "tabs": [
            tab(
                "Policy rate, 1976 to 1980",
                line(
                    "Federal funds rate",
                    pd.DataFrame({"Rate": rate}),
                    {"Rate": "Federal funds rate"},
                    "percent",
                    4,
                    markers=markers(RESCUE, VOLCKER),
                ),
            ),
            tab(
                "Dollar, autumn 1978",
                line(
                    "What a dollar bought in D-marks, Swiss francs and yen",
                    around,
                    CURRENCIES,
                    "number",
                    1,
                    markers=markers(PROGRAM, RESCUE_FX),
                ),
            ),
        ],
    }

    # 4. Then and Now: the yen in 2021 to 2023 and the two policy rates
    recent = Economics(start_date="2021-01-01", end_date="2023-12-31")
    yen = daily_index(recent.get_exchange_rates(countries=["Japan"], period="daily"))["Japan"].dropna()
    yen.index = yen.index.strftime("%Y-%m-%d")
    rates = daily_index(recent.get_central_bank_policy_rate(countries=["United States", "Japan"], period="daily"))
    rates = rates.loc["2021-01-01":"2023-12-31"].dropna(how="all")
    rates.index = rates.index.strftime("%Y-%m-%d")
    first = ("2022-09-22", "Intervention")
    second = ("2022-10-21", "Intervention")
    out["dcr-yen"] = {
        "type": "tabs",
        "title": "Yen per US dollar and the policy rates of the two central banks",
        "subtitle": "Yen per dollar, daily, 2021 to 2023; policy rates of the Federal Reserve and the Bank of Japan, daily, 2021 to 2023",
        "note": [
            "A rising line is a falling yen. A dollar bought 115 yen on 3 January 2022, 152 on 21 October 2022 and 128 on 3 February 2023.",
            "Japan's Ministry of Finance bought yen for about 2.8 trillion yen on 22 September 2022 and 6.3 trillion yen on 21 and 24 October 2022. The policy rates are the midpoint of the Federal Reserve's target range and the Bank of Japan's rate on part of the banks' deposits with it, -0.1%.",
        ],
        "source": BIS_FX + "; " + BIS_RATES,
        "tabs": [
            tab(
                "Yen, 2021 to 2023",
                line(
                    "Yen per US dollar",
                    pd.DataFrame({"Yen": yen}),
                    {"Yen": "Yen per dollar"},
                    "number",
                    2,
                    markers=markers(first, second),
                ),
            ),
            tab(
                "Policy rates, 2021 to 2023",
                line(
                    "Policy rates of the Federal Reserve and the Bank of Japan",
                    rates,
                    {"United States": "Federal Reserve", "Japan": "Bank of Japan"},
                    "percent",
                    4,
                    markers=markers(first, second),
                ),
            ),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
