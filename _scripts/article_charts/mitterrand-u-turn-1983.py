"""The charts of /articles/mitterrand-u-turn-1983.

Writes assets/data/article-charts/mitterrand-u-turn-1983.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: real GDP, the current account,
inflation and unemployment from the Global Macro Database, daily exchange rates from the Bank
for International Settlements and long-term interest rates from the OECD. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/mitterrand-u-turn-1983.py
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

SLUG = "mitterrand-u-turn-1983"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS = "Bank for International Settlements, daily US dollar exchange rates"
OECD = "OECD, long-term interest rates (10-year government bonds)"

# the BIS gives the franc and the D-mark in euros per dollar, converted at the fixed euro rates
FRANCS_PER_EURO = 6.55957
MARKS_PER_EURO = 1.95583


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
    if extra.pop("area", False):
        for series in chart["series"]:
            series["area"] = True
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
    turn = markers(("1981", "Mitterrand elected"), ("1983", "Change of course"))

    # 1. Growth and the current account, 1978 to 1988
    economics = Economics(start_date="1977-01-01", end_date="1988-12-31")
    gdp = as_text(economics.get_gross_domestic_product(inflation_adjusted=True, countries=["France", "Germany", "United States"]))
    growth = gdp.pct_change().loc["1978":"1988"]
    current = as_text(economics.get_current_account_balance_to_gdp_ratio(countries=["France", "Germany"])).loc["1978":"1988"]
    out["mit-growth"] = {
        "type": "tabs",
        "title": "Growth and the current account of France and Germany",
        "subtitle": "Real GDP growth and current account balance as a share of GDP, yearly, 1978 to 1988",
        "note": [
            "Real GDP growth is the yearly change in total output at constant prices. Germany is West Germany.",
            "The current account is what a country earns from the rest of the world (exports, income from abroad) minus what it pays to it. A deficit has to be paid for by borrowing abroad or by selling reserves.",
        ],
        "source": GMD,
        "tabs": [
            tab("Real GDP growth", line("Real GDP growth", growth, {"France": "France", "Germany": "Germany", "United States": "United States"}, "percent", kind="bar", markers=turn)),
            tab("Current account", line("Current account balance, share of GDP", current, {"France": "France", "Germany": "Germany"}, "percent", markers=turn)),
        ],
    }

    # 2. Francs per D-mark, daily, 1980 to 1984
    daily = Economics(start_date="1980-01-01", end_date="1984-12-31")
    fx = daily.get_exchange_rates(countries=["France", "Germany"], period="daily")
    fx.index = pd.PeriodIndex(fx.index).to_timestamp()
    francs = (fx["France"] * FRANCS_PER_EURO / (fx["Germany"] * MARKS_PER_EURO)).dropna().to_frame("francs")
    francs.index = francs.index.strftime("%Y-%m-%d")
    out["mit-franc"] = {
        **line(
            "French francs per D-mark",
            francs,
            {"francs": "Francs per D-mark"},
            "ratio",
            markers=markers(
                ("1981-05-11", "Mitterrand elected"),
                ("1981-10-05", "Devaluation"),
                ("1982-06-14", "Devaluation"),
                ("1983-03-22", "Devaluation"),
            ),
        ),
        "subtitle": "Daily, January 1980 to December 1984",
        "note": [
            "The Bank for International Settlements gives both currencies in euros per dollar, converted at the fixed rates of 1999 (6.55957 francs and 1.95583 D-marks per euro). Multiplying back gives the franc price of a D-mark.",
            "The agreed changes in the central rates were larger than the jumps in the market rate: 8.5% in October 1981, 10% in June 1982 and 8% in March 1983 against the D-mark. Before each one the franc had already sunk to the bottom of its band, and afterwards it started near the top of the new one.",
            "Markers sit on the first day with a market rate after each decision.",
        ],
        "source": BIS,
    }

    # 3. Inflation and unemployment, 1978 to 1988 and to 2025
    long_run = Economics(start_date="1975-01-01", end_date="2025-12-31")
    inflation = as_text(long_run.get_inflation_rate(countries=["France"], period="yearly"))
    unemployment = as_text(long_run.get_unemployment_rate(countries=["France"], gmdb_source=True))
    frame = pd.DataFrame({"inflation": inflation["France"], "unemployment": unemployment["France"]})
    # the database switches to the OECD series in 1983, at a lower level than the series before it:
    # the two parts are shown as separate lines
    frame["older"] = frame["unemployment"].where(frame.index.astype(int) <= 1982)
    frame["newer"] = frame["unemployment"].where(frame.index.astype(int) >= 1983)
    names = {"inflation": "Inflation", "older": "Unemployment, older series", "newer": "Unemployment"}

    def unemployment_styled(chart):
        # both parts of the unemployment rate in one colour, the older one dashed
        chart["series"][1].update({"color": "#f97316", "dashed": True})
        chart["series"][2].update({"color": "#f97316"})
        return chart
    out["mit-prices"] = {
        "type": "tabs",
        "title": "Inflation and unemployment in France",
        "subtitle": "Consumer price inflation and unemployment rate, yearly, 1978 to 1988 and 1978 to 2025",
        "note": [
            "Inflation is the yearly change in the average level of consumer prices. The unemployment rate is the share of the workforce without a job and looking for one.",
            "From 1983 the unemployment rate is the OECD's. The years before come from an older series that runs at a higher level, which is why 1982 shows above 1983 and why the older part is drawn as a dashed line. The OECD's monthly figures rise all through 1983, from 6.7% in January to 8.0% in December.",
            "In 2025 consumer prices in France rose 0.9% and 7.6% of the workforce was unemployed.",
        ],
        "source": GMD,
        "tabs": [
            tab("1978 to 1988", unemployment_styled(line("Inflation and unemployment", frame.loc["1978":"1988"], names, "percent", markers=turn))),
            tab("1978 to 2025", unemployment_styled(line("Inflation and unemployment", frame.loc["1978":"2025"], names, "percent", markers=turn))),
        ],
    }

    # 4. Then and Now: the bond yield gap with Germany after France's election of May 1981
    # and Greece's of January 2015, by months from the election month
    france = Economics(start_date="1981-01-01", end_date="1984-12-31")
    fr = as_text(france.get_long_term_interest_rate(countries=["France", "Germany"], period="monthly"))
    greece = Economics(start_date="2014-12-01", end_date="2018-12-31")
    gr = as_text(greece.get_long_term_interest_rate(countries=["Greece", "Germany"], period="monthly"))
    fr_gap = (fr["France"] - fr["Germany"]).loc["1981-05":"1984-05"].values
    gr_gap = (gr["Greece"] - gr["Germany"]).loc["2015-01":"2018-01"].values
    months = pd.DataFrame({"France": fr_gap, "Greece": gr_gap}, index=range(37))
    out["mit-greece"] = {
        **line(
            "Ten-year bond yield minus Germany's",
            months,
            {"France": "France from May 1981", "Greece": "Greece from January 2015"},
            "percent",
            markers=markers(("6", "Greece accepts a programme"), ("22", "France stays in the EMS")),
            xname="Months from the election",
        ),
        "subtitle": "Percentage points, monthly, 36 months from the election month (month 0)",
        "note": [
            "Each line is the ten-year government bond yield minus the German one, in percentage points, starting in the month of the election: May 1981 for France and January 2015 for Greece.",
            "There is no Greek yield for July 2015 (month 6), when the banks were closed and the government accepted the terms of a third rescue programme. The line has a gap there.",
        ],
        "source": OECD,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
