"""The charts of /articles/swiss-negative-rates-1970s.

Writes assets/data/article-charts/swiss-negative-rates-1970s.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (BIS exchange rates and
Global Macro Database inflation), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/swiss-negative-rates-1970s.py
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

SLUG = "swiss-negative-rates-1970s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, bilateral exchange rates"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"

# Brazil's tax on foreign portfolio inflows (IOF), Chamon and Garcia (2016), table 1
BRAZIL_MARKERS = [
    ("2009-10-19", "2% tax"),
    ("2010-10-18", "6% on bonds"),
    ("2011-07-26", "Derivatives tax"),
    ("2013-06-04", "Off bonds"),
]
BRAZIL_NOTE = [
    "A falling line is a rising real. A dollar bought 1.71 reais on 19 October 2009, when the tax of 2% on foreign money going into Brazilian shares and bonds began, and 1.53 on 26 July 2011, the strongest the real got.",
    "The tax on bonds went to 4% on 4 October 2010 and to 6% on 18 October 2010. A tax on the notional amount of currency derivatives followed on 26 July 2011. The tax on shares was dropped on 1 December 2011 and the one on bonds on 4 June 2013.",
]

# The D-mark per dollar: the BIS shows Germany's rate before 1999 converted to euros
DEM_PER_EUR = 1.95583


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


def as_str(frame, fmt=None):
    frame = frame.copy()
    frame.index = pd.to_datetime(frame.index.astype(str)).strftime(fmt) if fmt else frame.index.astype(str)
    return frame


def charts() -> dict:
    economics = Economics(start_date="1965-01-01", end_date="2025-12-31")
    out = {}

    daily = as_str(economics.get_exchange_rates(countries=["Switzerland", "Germany"], period="daily"), "%Y-%m-%d")
    monthly = as_str(economics.get_exchange_rates(countries=["Switzerland"], period="monthly"), "%Y-%m")
    inflation = as_str(economics.get_inflation_rate(countries=["Switzerland", "United States"], period="yearly"))

    # 1. Francs per dollar, daily 1970 to 1980, and month-end 1970 to 2025
    charge = ("1972-07-05", "Foreign charge")
    float_ = ("1973-01-23", "Franc floats")
    allowance = ("1978-02-22", "Allowance cut")
    target = ("1978-10-02", "D-mark target")
    franc_daily = daily["Switzerland"].loc["1970-01-01":"1980-12-31"].dropna()
    franc_monthly = monthly["Switzerland"].loc["1970-01":"2025-12"].dropna()
    out["snr-franc"] = {
        "type": "tabs",
        "title": "Swiss francs per US dollar",
        "subtitle": "Francs per dollar, daily, 1970 to 1980, and monthly averages, 1970 to 2025",
        "note": [
            "A falling line is a rising franc: a dollar bought 4.32 francs at the end of 1970, 1.46 on 26 September 1978 and 0.80 on average in December 2025.",
            "Until 23 January 1973 the franc was pegged to the dollar, revalued in May 1971 and again in the Smithsonian Agreement of December 1971. The labelled dates are the measures named in the text: the charge on foreign deposits of July 1972, the float, the lower allowance of February 1978 and the D-mark target of October 1978.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "1970 to 1980",
                line(
                    "Swiss francs per US dollar",
                    pd.DataFrame({"Franc": franc_daily}),
                    {"Franc": "Francs per dollar"},
                    "number",
                    markers=markers(charge, float_, allowance, target),
                ),
            ),
            tab(
                "1970 to 2025",
                line(
                    "Swiss francs per US dollar",
                    pd.DataFrame({"Franc": franc_monthly}),
                    {"Franc": "Francs per dollar"},
                    "number",
                    markers=markers(("1973-01", "Franc floats"), ("1978-10", "D-mark target")),
                ),
            ),
        ],
    }

    # 2. Inflation, Switzerland and the United States, 1965 to 1985
    out["snr-inflation"] = {
        **line(
            "Inflation in Switzerland and the United States",
            inflation.loc["1965":"1985"],
            {"Switzerland": "Switzerland", "United States": "United States"},
            "percent",
            markers=markers(("1973", "Franc floats"), ("1978", "D-mark target")),
        ),
        "subtitle": "Rise in consumer prices over the year, yearly, 1965 to 1985",
        "note": [
            "Inflation is the rise in the yearly average of consumer prices. Swiss inflation peaked at 9.8% in 1974, fell to 1.0% in 1978 and was back at 6.5% in 1981. American inflation was 7.6% in 1978.",
        ],
        "source": GMD,
    }

    # 3. Francs per 100 D-marks, daily, 1976 to 1980
    mark = (daily["Switzerland"] / (daily["Germany"] * DEM_PER_EUR) * 100).loc["1976-01-01":"1980-12-31"].dropna()
    out["snr-mark"] = {
        **line(
            "Swiss francs per 100 D-marks",
            pd.DataFrame({"Mark": mark}),
            {"Mark": "Francs per 100 D-marks"},
            "number",
            2,
            markers=markers(allowance, target),
        ),
        "subtitle": "Francs per 100 D-marks, daily, 1976 to 1980, cross rate of the dollar rates",
        "note": [
            "The cross rate is the francs per dollar divided by the D-marks per dollar. The BIS shows the D-mark before 1999 converted to euros, so it is multiplied back by 1.95583.",
            "On 1 October 1978 the Swiss National Bank said it would keep 100 D-marks well above 80 francs. Five days before, on 26 September, they had cost 75.",
        ],
        "source": BIS_FX,
    }

    # 4. Brazilian reais per dollar, daily, 2008 to 2014
    brazil = as_str(
        Economics(start_date="2008-01-01", end_date="2014-12-31").get_exchange_rates(countries=["Brazil"], period="daily"),
        "%Y-%m-%d",
    )["Brazil"].dropna()
    out["snr-brazil"] = {
        **line(
            "Brazilian reais per US dollar",
            pd.DataFrame({"Real": brazil}),
            {"Real": "Reais per dollar"},
            "number",
            markers=markers(*BRAZIL_MARKERS),
        ),
        "subtitle": "Reais per dollar, daily, 2008 to 2014",
        "note": BRAZIL_NOTE,
        "source": BIS_FX,
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
