"""The charts of /articles/euro-low-2000.

Writes assets/data/article-charts/euro-low-2000.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the daily exchange rates and
central bank policy rates of the Bank for International Settlements. Neither needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/euro-low-2000.py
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

SLUG = "euro-low-2000"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, daily exchange rates"
BIS_RATES = "Bank for International Settlements, central bank policy rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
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


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

    # dollars per euro: the BIS gives euros per US dollar
    fx = economics.get_exchange_rates(countries=["Euro Area"], period="daily")
    fx.index = pd.PeriodIndex(fx.index).to_timestamp()
    dollars = (1 / fx["Euro Area"]).dropna().to_frame("Euro")

    # 1. Dollars per euro, daily, 1999 to 2003
    slide = dollars.loc["1999-01-01":"2003-12-31"]
    out["e82-slide"] = {
        **chart(
            "US dollars per euro",
            days(slide),
            {"Euro": "Dollars per euro"},
            "number",
            4,
            markers=markers(
                ("2000-10-26", "Low"),
                ("2002-01-02", "Euro cash"),
                ("2002-07-15", "Back above $1"),
            ),
            min=0.8,
            max=1.3,
        ),
        "subtitle": "Daily, 4 January 1999 to 31 December 2003",
        "note": [
            "Dollars per euro are the inverse of the BIS rate of euros per US dollar, which follows the ECB's daily reference rate.",
            "The euro started at $1.1790 on 4 January 1999 and reached its low of $0.8252 on 26 October 2000, 30% lower. It closed above one dollar again on 15 July 2002 and ended 2003 at $1.2629.",
        ],
        "source": BIS_FX,
    }

    # 2. ECB and Fed policy rates, daily, 1999 to 2003
    policy = economics.get_central_bank_policy_rate(countries=["Euro Area", "United States"], period="daily")
    policy.index = pd.PeriodIndex(policy.index).to_timestamp()
    policy = policy.ffill()
    rates = policy.loc["1999-01-01":"2003-12-31"]
    out["e82-rates"] = {
        **chart(
            "ECB and Federal Reserve policy rates",
            days(rates),
            {"Euro Area": "European Central Bank", "United States": "Federal Reserve"},
            "percent",
            4,
            markers=markers(("2000-10-26", "Euro low")),
        ),
        "subtitle": "Policy rate in percent, daily, 1999 to 2003",
        "note": [
            "For the ECB the BIS series is the rate on its main refinancing operations, the rate at which it lent to banks each week. For the Federal Reserve it is the target for the federal funds rate.",
            "In May 2000 the Fed's rate was 6.5% and the ECB's 3.75%, a gap of 2.75 percentage points. By December 2001 the Fed's rate was 1.75% and the ECB's 3.25%.",
        ],
        "source": BIS_RATES,
    }

    # 3. The autumn of 2000, daily
    autumn = dollars.loc["2000-09-01":"2000-11-30"]
    out["e82-autumn"] = {
        **chart(
            "US dollars per euro in the autumn of 2000",
            days(autumn),
            {"Euro": "Dollars per euro"},
            "number",
            4,
            markers=markers(
                ("2000-09-22", "Joint intervention"),
                ("2000-10-26", "Low"),
                ("2000-11-03", "ECB buys euros"),
            ),
            min=0.8,
            max=0.92,
        ),
        "subtitle": "Daily, 1 September to 30 November 2000",
        "note": [
            "On 22 September 2000 the ECB, the Federal Reserve, the Bank of Japan, the Bank of England and the Bank of Canada bought euros together. The euro went from $0.8524 the day before to $0.8890.",
            "The ECB bought euros on its own on 3 November 2000. The daily rates are the reference rates set at 2.15 pm in Frankfurt, so they don't show the moves within the day.",
        ],
        "source": BIS_FX,
    }

    # 4. Then and now: from the peak of January 1999 and of January 2021, and the long view
    start_1999 = dollars.loc["1999-01-04":, "Euro"]
    start_2021 = dollars.loc["2021-01-06":, "Euro"]
    n = 480
    paths = pd.DataFrame(
        {
            "1999": (start_1999.iloc[: n + 1] / start_1999.iloc[0] * 100).to_numpy(),
            "2021": (start_2021.iloc[: n + 1] / start_2021.iloc[0] * 100).to_numpy(),
        }
    )
    monthly = dollars.groupby(dollars.index.strftime("%Y-%m")).mean()
    out["e82-then"] = {
        "type": "tabs",
        "title": "US dollars per euro",
        "subtitle": "By trading days from the high of 4 January 1999 and of 6 January 2021 (high = 100), and the monthly average from 1999 to 2025",
        "note": [
            "The first tab sets the euro to 100 on 4 January 1999, its first trading day, and on 6 January 2021, its highest close of 2021, and counts trading days from there. The 1999 path reaches its low of 70 after 469 trading days, the 2021 path its low of 78 after 446 trading days, on 28 September 2022.",
            "The second tab is the monthly average of the daily rates. In December 2025 a euro cost $1.17 on average.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "From the high",
                chart(
                    "US dollars per euro",
                    paths,
                    {"1999": "From 4 January 1999", "2021": "From 6 January 2021"},
                    "number",
                    2,
                    xname="Trading days from the high",
                ),
            ),
            tab(
                "1999 to 2025",
                chart(
                    "US dollars per euro",
                    monthly,
                    {"Euro": "Dollars per euro"},
                    "number",
                    4,
                    markers=markers(("2000-10", "Low of 2000"), ("2022-09", "Low of 2022")),
                ),
            ),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
