"""The charts of /articles/yen-slide-2022.

Writes assets/data/article-charts/yen-slide-2022.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the daily US dollar exchange
rates and central bank policy rates of the Bank for International Settlements (2021 to 2025)
and the yearly real effective exchange rate of the Global Macro Database (1970 to 2025).
No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/yen-slide-2022.py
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

SLUG = "yen-slide-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, US dollar exchange rates"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
GMD = "Global Macro Database, real effective exchange rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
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


def daily(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.astype(float)
    frame.index = [str(i)[:10] for i in frame.index]
    return frame


def charts() -> dict:
    economics = Economics(start_date="2021-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    # 1. Policy rates of the United States and Japan, daily, 2021 to 2023 and 2021 to 2025
    rates = daily(economics.get_central_bank_policy_rate(countries=["United States", "Japan"], period="daily")).dropna()
    rate_names = {"United States": "Federal Reserve", "Japan": "Bank of Japan"}
    out["ys22-rates"] = {
        "type": "tabs",
        "title": "Policy rates of the United States and Japan",
        "subtitle": "Daily, %, 2021 to 2023, and 2021 to 2025",
        "note": [
            "The Federal Reserve sets a range for its policy rate; the Bank for International Settlements shows its midpoint, so 3.625% stands for the range of 3.5% to 3.75%. A change shows on the day it takes effect, usually the day after the decision.",
            "The Bank of Japan kept a rate of -0.1% on part of the money banks hold with it from February 2016 to March 2024. At the end of 2022 the gap between the two rates was about 4.5 percentage points, and in December 2025 about 2.9.",
        ],
        "source": BIS_RATES,
        "tabs": [
            tab(
                "2021 to 2023",
                line(
                    "Policy rates of the United States and Japan",
                    rates.loc["2021-01-01":"2023-12-31"],
                    rate_names,
                    "percent",
                    markers=markers(("2022-03-17", "First Fed rise")),
                ),
            ),
            tab(
                "2021 to 2025",
                line(
                    "Policy rates of the United States and Japan",
                    rates,
                    rate_names,
                    "percent",
                    markers=markers(("2022-03-17", "First Fed rise"), ("2024-03-19", "Japan ends negative rate")),
                ),
            ),
        ],
    }

    # 2. Yen per dollar, daily, 2021 to 2023 and 2021 to 2025
    yen = daily(economics.get_exchange_rates(countries="Japan", period="daily")).dropna()
    marks_2022 = (
        ("2022-09-22", "22 Sep"),
        ("2022-10-21", "21 Oct"),
        ("2022-12-20", "Bank of Japan"),
    )
    out["ys22-yen"] = {
        "type": "tabs",
        "title": "Japanese yen per US dollar",
        "subtitle": "Daily, 2021 to 2023, and 2021 to 2025",
        "note": [
            "A higher number is a weaker yen. The daily rate of the Bank for International Settlements is one rate per day, so the highs within a day are not in it: on 21 October 2022 the yen traded at almost 152 per dollar before Japan stepped in.",
            "Japan's Ministry of Finance bought yen for about ¥2.8 trillion on 22 September 2022 and about ¥6.4 trillion on 21 and 24 October 2022. On 20 December 2022 the Bank of Japan let the 10-year yield rise to 0.5%, from 0.25%.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "2021 to 2023",
                line(
                    "Japanese yen per US dollar",
                    yen.loc["2021-01-01":"2023-12-31"],
                    {"Japan": "Yen per dollar"},
                    "number",
                    2,
                    markers=markers(*marks_2022),
                ),
            ),
            tab(
                "2021 to 2025",
                line(
                    "Japanese yen per US dollar",
                    yen,
                    {"Japan": "Yen per dollar"},
                    "number",
                    2,
                    markers=markers(("2022-10-21", "Intervention"), ("2024-04-29", "Intervention"), ("2024-07-11", "Intervention")),
                ),
            ),
        ],
    }

    # 3. Real effective exchange rate of the yen, yearly, 1970 to 2025, 2015 = 100
    reer = Economics(start_date="1970-01-01", end_date="2025-12-31", rounding=None).get_real_effective_exchange_rate(
        countries="Japan"
    ).astype(float)
    reer.index = [str(i)[:4] for i in reer.index]
    out["ys22-real"] = {
        **line(
            "Real effective exchange rate of the yen",
            reer,
            {"Japan": "Real effective exchange rate"},
            "number",
            1,
            area=True,
            markers=markers(("1995", "Strongest"), ("2022", "2022")),
        ),
        "subtitle": "Against Japan's trading partners, adjusted for inflation, yearly, 1970 to 2025, 2015 = 100",
        "note": [
            "The real effective exchange rate is the yen against the currencies of all of Japan's trading partners, weighted by trade and corrected for the difference in inflation. A lower number means Japanese goods, wages and holidays are cheaper for the rest of the world.",
            "It was about 102 in 2021 and 88 in 2022, then the lowest in the series. It fell further to about 79 in 2024 and was about 81 in 2025. Its high was about 195 in 1995.",
        ],
        "source": GMD,
    }

    # 4. Then and Now: yen per dollar by trading days from the first intervention, 2022 and 2024
    windows = {}
    for label, day in (("2022 (from 22 September)", "2022-09-22"), ("2024 (from 29 April)", "2024-04-29")):
        position = yen.index.get_loc(day)
        window = yen["Japan"].iloc[position - 60 : position + 121]
        windows[label] = window.reset_index(drop=True)
    then = pd.DataFrame(windows)
    then.index = range(-60, 121)
    out["ys22-then"] = {
        **line(
            "Japanese yen per US dollar around the first intervention",
            then,
            {column: column for column in then.columns},
            "number",
            2,
            markers=markers(("0", "First intervention"), ("66", "2024 Bank of Japan rise")),
        ),
        "subtitle": "Daily, 60 trading days before to 120 after the first day Japan bought yen, 2022 and 2024",
        "note": [
            "Day 0 is the first day of yen buying: 22 September 2022 and 29 April 2024. Japan bought again on 21 and 24 October 2022 (day 21 and 22) and on 1 May 2024 (a day without a rate in the series), 11 July and 12 July 2024 (day 52 and 53). The 2022 line ends on 10 March 2023, the 2024 line on 15 October 2024.",
            "In 2024 the Ministry of Finance bought about ¥9.8 trillion of yen in April and May and ¥5.5 trillion in July. The Bank of Japan raised its rate to 0.25% on 31 July 2024.",
        ],
        "source": BIS_FX,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")
    for key, chart in data["charts"].items():
        print(key)


if __name__ == "__main__":
    main()
