"""The charts of /articles/european-monetary-system-1979.

Writes assets/data/article-charts/european-monetary-system-1979.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (BIS, OECD and the
Global Macro Database), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/european-monetary-system-1979.py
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

SLUG = "european-monetary-system-1979"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, daily exchange rates"
BIS_POLICY = "Bank for International Settlements, central bank policy rates"
OECD_RATES = "OECD, short-term interest rates"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"

CENTRAL_RATE_DKK = 7.46038


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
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


def markers(axis, *pairs) -> list:
    """Markers at the first axis value on or after each date."""
    axis = [str(x) for x in axis]
    out = []
    for date, label in pairs:
        x = next(value for value in axis if value >= date)
        out.append({"x": x, "label": label})
    return out


def charts() -> dict:
    economics = Economics(start_date="1978-01-01", end_date="2025-12-31")
    out = {}

    # 1. The franc, the lira and the pound in D-marks, 13 March 1979 = 100, weekly to 31 December 1998
    fx = economics.get_exchange_rates(countries=["Germany", "France", "Italy", "United Kingdom", "Netherlands"], period="daily")
    fx.index = pd.PeriodIndex(fx.index).to_timestamp()
    # D-marks per unit of each currency; the scale of each series drops out in the rebasing
    in_marks = pd.DataFrame(
        {country: fx["Germany"] / fx[country] for country in ["France", "Italy", "United Kingdom", "Netherlands"]}
    ).loc["1979-03-13":"1998-12-31"]
    in_marks = in_marks / in_marks.loc["1979-03-13"] * 100
    weekly = in_marks.resample("W-FRI").last()
    weekly.loc[pd.Timestamp("1979-03-13")] = 100.0
    weekly = weekly.sort_index()
    weekly.index = weekly.index.where(weekly.index <= pd.Timestamp("1998-12-31"), pd.Timestamp("1998-12-31"))
    weekly.index = weekly.index.strftime("%Y-%m-%d")
    last = in_marks.loc["1998-12-31"]
    print("Value in D-marks, 31 December 1998 (13 March 1979 = 100):", last.round(1).to_dict())
    out["ems-currencies"] = {
        **line(
            "The franc, the lira and the pound in D-marks",
            weekly,
            {"France": "French franc", "Italy": "Italian lira", "United Kingdom": "Pound sterling"},
            "number",
            1,
            markers=markers(
                weekly.index,
                ("1979-03-13", "EMS starts"),
                ("1983-03-21", "Franc devalued"),
                ("1987-01-12", "Last realignment"),
                ("1992-09-16", "Pound and lira leave"),
            ),
        ),
        "subtitle": "Value of each currency in D-marks, 13 March 1979 = 100, end of each week, March 1979 to December 1998",
        "note": [
            "A fall means the currency bought fewer D-marks. The steps in the franc and the lira up to January 1987 are the realignments, when the members agreed new central rates. The pound did not take part in the exchange rate mechanism until 8 October 1990 and left it on 16 September 1992; the lira was out from 17 September 1992 to 25 November 1996.",
            f"By the end of 1998 the franc was worth {last['France']:.0f}, the lira {last['Italy']:.0f} and the pound {last['United Kingdom']:.0f}. The Dutch guilder, which followed the D-mark closely, was worth {last['Netherlands']:.0f}.",
            "Each currency's value in D-marks is its dollar rate divided by the D-mark's dollar rate, at the end of each week. The BIS gives the currencies that became the euro in euros per dollar at the conversion rates of 31 December 1998, which changes the units but not the cross rates.",
        ],
        "source": BIS_FX,
    }

    # 2. Inflation in Germany, France and Italy, 1978 to 1998 and 1978 to 2025
    inflation = economics.get_inflation_rate(countries=["Germany", "France", "Italy"], period="yearly")
    inflation.index = inflation.index.astype(str)
    print("Inflation 1980, 1981, 1983, 1998, 2025:\n", inflation.loc[["1980", "1981", "1983", "1998", "2025"]].round(3))
    names = {"Germany": "Germany", "France": "France", "Italy": "Italy"}
    short = inflation.loc["1978":"1998"]
    long = inflation.loc["1978":"2025"]
    out["ems-inflation"] = {
        "type": "tabs",
        "title": "Inflation in Germany, France and Italy",
        "subtitle": "Change in consumer prices on the year before, 1978 to 1998 and 1978 to 2025",
        "note": [
            f"In 1980 consumer prices rose {inflation.loc['1980', 'Germany']:.1%} in Germany, {inflation.loc['1980', 'France']:.1%} in France and {inflation.loc['1980', 'Italy']:.1%} in Italy. In 1998 the rates were {inflation.loc['1998', 'Germany']:.1%}, {inflation.loc['1998', 'France']:.1%} and {inflation.loc['1998', 'Italy']:.1%}.",
            f"In 2025 they were {inflation.loc['2025', 'Germany']:.1%}, {inflation.loc['2025', 'France']:.1%} and {inflation.loc['2025', 'Italy']:.1%}.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1978 to 1998",
                line(
                    "Inflation in Germany, France and Italy",
                    short,
                    names,
                    "percent",
                    markers=markers(short.index, ("1979", "EMS starts"), ("1983", "Franc devalued")),
                ),
            ),
            tab(
                "1978 to 2025",
                line(
                    "Inflation in Germany, France and Italy",
                    long,
                    names,
                    "percent",
                    markers=markers(long.index, ("1979", "EMS starts"), ("1999", "Euro")),
                ),
            ),
        ],
    }

    # 3. Short-term rates of France and Italy minus Germany's, monthly, 1979 to 1998
    rates = economics.get_short_term_interest_rate(countries=["Germany", "France", "Italy"], period="monthly")
    rates.index = rates.index.astype(str)
    gap = pd.DataFrame({"France": rates["France"] - rates["Germany"], "Italy": rates["Italy"] - rates["Germany"]}).loc["1979-03":"1998-12"]
    yearly_gap = gap.groupby(gap.index.str[:4]).mean()
    print("Average gap with Germany by year:\n", yearly_gap.loc[["1983", "1990", "1998"]].round(4))
    out["ems-rates"] = {
        **line(
            "Interest rates of France and Italy above Germany's",
            gap,
            {"France": "France", "Italy": "Italy"},
            "percent",
            markers=markers(gap.index, ("1983-03", "Franc devalued"), ("1987-01", "Last realignment"), ("1992-09", "Pound and lira leave")),
        ),
        "subtitle": "Three-month interest rate minus Germany's, percentage points, monthly, March 1979 to December 1998",
        "note": [
            "The three-month rate is a money market rate for three months (an interbank, money market or Treasury bill rate, depending on the country), an average of the month. The gap is the extra a lender in francs or lire asked over a lender in D-marks, which is the price of the doubt that the currency would keep its value.",
            "France and Italy had capital controls until about 1990, which kept money from leaving and held domestic rates below what an open market would have asked, so the gaps of the early 1980s understate the pressure.",
            f"On average over 1983 the French rate was {yearly_gap.loc['1983', 'France'] * 100:.1f} points above the German one and the Italian rate {yearly_gap.loc['1983', 'Italy'] * 100:.1f} points. Over 1998 the gaps were {yearly_gap.loc['1998', 'France'] * 100:.1f} and {yearly_gap.loc['1998', 'Italy'] * 100:.1f} points.",
        ],
        "source": OECD_RATES,
    }

    # 4. Then and Now: the Danish krone in January and February 2015, and to December 2025
    later = Economics(start_date="1999-01-01", end_date="2025-12-31")
    fx_now = later.get_exchange_rates(countries=["Denmark", "Euro Area"], period="daily")
    fx_now.index = pd.PeriodIndex(fx_now.index).to_timestamp()
    krone = (fx_now["Denmark"] / fx_now["Euro Area"]).dropna()
    policy = later.get_central_bank_policy_rate(countries=["Denmark", "Switzerland"], period="daily")
    policy.index = pd.PeriodIndex(policy.index).to_timestamp()
    policy = policy.ffill()
    window = pd.DataFrame({"Krone": krone, "Central": CENTRAL_RATE_DKK}).loc["2014-10-01":"2015-12-31"]
    window.index = window.index.strftime("%Y-%m-%d")
    pol = policy.loc["2014-10-01":"2015-12-31"]
    pol = pol[pol.index.dayofweek < 5]
    pol.index = pol.index.strftime("%Y-%m-%d")
    monthly = pd.DataFrame({"Krone": krone.groupby(krone.index.strftime("%Y-%m")).mean(), "Central": CENTRAL_RATE_DKK})
    print("Krone per euro, low of 2015:", round(window["Krone"].min(), 4), window["Krone"].idxmin())
    print("Krone per euro, December 2025 average:", round(monthly.loc["2025-12", "Krone"], 4))
    print("Danish policy rate, 1 October 2014 and 6 February 2015:", pol.loc["2014-10-01", "Denmark"], pol.loc["2015-02-06", "Denmark"])
    snb = ("2015-01-15", "Swiss floor ends")
    out["ems-krone"] = {
        "type": "tabs",
        "title": "The Danish krone peg",
        "subtitle": "Kroner per euro and policy rates, October 2014 to December 2015, and the krone 1999 to 2025",
        "note": [
            f"The central rate is {CENTRAL_RATE_DKK} kroner per euro, with a band of 2.25% either side in the exchange rate mechanism that followed the euro's start in 1999. In practice Danmarks Nationalbank keeps the krone much closer to it. A lower number means a stronger krone.",
            f"The Danish policy rate is the rate on certificates of deposit, cut four times in three weeks (in effect from 20, 23 and 30 January and 6 February 2015), from {pol.loc['2014-10-01', 'Denmark']:.2%} to {pol.loc['2015-02-06', 'Denmark']:.2%}. The Swiss rate is the Swiss National Bank's policy rate. The krone line is daily in 2014 and 2015 and a monthly average from 1999 to 2025. In December 2025 a euro cost {monthly.loc['2025-12', 'Krone']:.2f} kroner on average.",
        ],
        "source": f"{BIS_FX}; {BIS_POLICY}",
        "tabs": [
            tab(
                "Krone, 2014 to 2015",
                line(
                    "Kroner per euro",
                    window,
                    {"Krone": "Kroner per euro", "Central": "Central rate"},
                    "plain",
                    markers=markers(window.index, snb),
                ),
            ),
            tab(
                "Policy rates, 2014 to 2015",
                line(
                    "Policy rates",
                    pol,
                    {"Denmark": "Denmark", "Switzerland": "Switzerland"},
                    "percent",
                    markers=markers(pol.index, snb),
                ),
            ),
            tab(
                "Krone, 1999 to 2025",
                line(
                    "Kroner per euro",
                    monthly,
                    {"Krone": "Kroner per euro", "Central": "Central rate"},
                    "plain",
                    markers=markers(monthly.index, ("2015-01", "Swiss floor ends")),
                ),
            ),
        ],
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print("Wrote", OUTPUT)


if __name__ == "__main__":
    main()
