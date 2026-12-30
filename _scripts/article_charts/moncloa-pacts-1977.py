"""The charts of /articles/moncloa-pacts-1977.

Writes assets/data/article-charts/moncloa-pacts-1977.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: yearly inflation and unemployment
from the Global Macro Database, the monthly twelve-month inflation rate of Spain (the Bank for
International Settlements' long consumer price series, Eurostat's HICP for recent years) and daily
exchange rates from the Bank for International Settlements. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/moncloa-pacts-1977.py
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

SLUG = "moncloa-pacts-1977"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
CPI_BIS = "Bank for International Settlements, consumer prices (long series)"
HICP = "Eurostat, HICP, monthly data (annual rate of change)"
BIS = "Bank for International Settlements, daily US dollar exchange rates"

# the BIS gives the peseta in euros per dollar, converted at the fixed euro rate of 1999
PESETAS_PER_EURO = 166.386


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


def as_text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    out = {}

    # 1. Inflation in Spain and its neighbours, yearly, 1970 to 1985
    economics = Economics(start_date="1965-01-01", end_date="2025-12-31")
    inflation = as_text(economics.get_inflation_rate(countries=["Spain", "France", "Germany", "Italy"], period="yearly"))
    neighbours = inflation.loc["1970":"1985"]
    out["mcl-europe"] = {
        **line(
            "Consumer price inflation in Spain, Italy, France and Germany",
            neighbours,
            {"Spain": "Spain", "Italy": "Italy", "France": "France", "Germany": "Germany"},
            "percent",
            markers=markers(("1973", "Oil shock"), ("1975", "Franco dies"), ("1977", "Moncloa Pacts")),
        ),
        "subtitle": "Yearly change in consumer prices, 1970 to 1985",
        "note": [
            "Inflation is the change in the average level of consumer prices from one year to the next. Germany is West Germany.",
        ],
        "source": GMD,
    }

    # 2. Pesetas per dollar, daily, April 1976 to 1979
    daily = Economics(start_date="1976-04-01", end_date="1979-12-31")
    fx = daily.get_exchange_rates(countries=["Spain"], period="daily")
    fx.index = pd.PeriodIndex(fx.index).to_timestamp()
    pesetas = (fx["Spain"] * PESETAS_PER_EURO).dropna().to_frame("pesetas")
    pesetas.index = pesetas.index.strftime("%Y-%m-%d")
    out["mcl-peseta"] = {
        **line(
            "Pesetas per US dollar",
            pesetas,
            {"pesetas": "Pesetas per dollar"},
            "ratio",
            digits=2,
            markers=markers(("1977-07-12", "Devaluation"), ("1977-10-25", "Moncloa Pacts")),
        ),
        "subtitle": "Daily, April 1976 to December 1979",
        "note": [
            "The Bank for International Settlements gives the peseta in euros per dollar, converted at the fixed rate of 1999 (166.386 pesetas per euro). Multiplying back gives pesetas per dollar.",
            "A higher line is a weaker peseta. On the last trading day before the devaluation a dollar cost about 70 pesetas, on the first day after it about 87.",
            "The chart starts in April 1976, after an earlier devaluation in February 1976 that took the dollar from about 60 to 66 pesetas.",
        ],
        "source": BIS,
    }

    # 3. Monthly inflation, 1976 to 1980
    monthly = Economics(start_date="1975-01-01", end_date="1980-12-31")
    rate = as_text(monthly.get_inflation_rate(countries=["Spain"], period="monthly")).loc["1976-01":"1980-12"]
    out["mcl-monthly"] = {
        **line(
            "Consumer price inflation in Spain",
            rate,
            {"Spain": "Spain"},
            "percent",
            markers=markers(("1977-07", "Devaluation"), ("1977-10", "Moncloa Pacts")),
        ),
        "subtitle": "Change in consumer prices over twelve months, monthly, January 1976 to December 1980",
        "note": [
            "Each month shows how much higher consumer prices were than in the same month a year earlier.",
            "The pacts set pay rises for 1978 at 20%, or 22% with seniority and promotions, and allowed a review only if prices rose by more than 11.5% in the first half of 1978.",
        ],
        "source": CPI_BIS,
    }

    # 4. Inflation and unemployment, 1970 to 1990 and 1970 to 2025
    unemployment = as_text(economics.get_unemployment_rate(countries=["Spain"], gmdb_source=True))
    frame = pd.DataFrame({"inflation": inflation["Spain"], "unemployment": unemployment["Spain"]})
    # the rates before and from 1977 do not join smoothly (1977 sits below 1976):
    # the two parts are shown as separate lines, the older one dashed
    frame["older"] = frame["unemployment"].where(frame.index.astype(int) <= 1976)
    frame["newer"] = frame["unemployment"].where(frame.index.astype(int) >= 1977)
    names = {"inflation": "Inflation", "older": "Unemployment, older series", "newer": "Unemployment"}
    pacts = markers(("1977", "Moncloa Pacts"))

    def unemployment_styled(chart):
        chart["series"][1].update({"color": "#f97316", "dashed": True})
        chart["series"][2].update({"color": "#f97316"})
        return chart
    out["mcl-jobs"] = {
        "type": "tabs",
        "title": "Inflation and unemployment in Spain",
        "subtitle": "Consumer price inflation and unemployment rate, yearly, 1970 to 1990 and 1970 to 2025",
        "note": [
            "Inflation is the yearly change in the average level of consumer prices. The unemployment rate is the share of the workforce without a job and looking for one.",
            "The unemployment rates of the database before and from 1977 do not join smoothly (1977 shows below 1976), which points to a change of source, so the years up to 1976 are drawn as a separate, dashed line.",
            "In 2025 consumer prices in Spain rose 2.7% on average and 10.5% of the workforce was unemployed.",
        ],
        "source": GMD,
        "tabs": [
            tab("1970 to 1990", unemployment_styled(line("Inflation and unemployment", frame.loc["1970":"1990"], names, "percent", markers=pacts))),
            tab("1970 to 2025", unemployment_styled(line("Inflation and unemployment", frame.loc["1970":"2025"], names, "percent", markers=pacts))),
        ],
    }

    # 5. Then and Now: monthly inflation, 2021 to 2025
    recent = Economics(start_date="2020-01-01", end_date="2025-12-31")
    rate = as_text(recent.get_inflation_rate(countries=["Spain"], period="monthly")).loc["2021-01":"2025-12"]
    out["mcl-2023"] = {
        **line(
            "Consumer price inflation in Spain",
            rate,
            {"Spain": "Spain"},
            "percent",
            markers=markers(("2022-02", "Invasion of Ukraine"), ("2023-05", "Wage agreement")),
        ),
        "subtitle": "Change in consumer prices over twelve months, monthly, January 2021 to December 2025",
        "note": [
            "Each month shows how much higher consumer prices were than in the same month a year earlier, on the harmonised index that Eurostat uses to compare countries.",
            "The agreement of May 2023 advised pay rises of 4% for 2023 and 3% for 2024 and 2025, with up to one point more in a year when prices rose by more than that.",
        ],
        "source": HICP,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
