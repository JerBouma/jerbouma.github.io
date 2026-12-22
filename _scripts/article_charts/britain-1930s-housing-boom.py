"""The charts of /articles/britain-1930s-housing-boom.

Writes assets/data/article-charts/britain-1930s-housing-boom.json and nothing else.
All series come from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/britain-1930s-housing-boom.py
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

SLUG = "britain-1930s-housing-boom"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", area=False, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def yearly_index(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.astype(float)
    frame.index = frame.index.astype(str).astype(int)
    return frame


def charts() -> dict:
    economics = Economics(start_date="1900-01-01", end_date="2025-12-31")
    out = {}
    cut = [{"x": "1932", "label": "Bank Rate 2%"}]

    boe = yearly_index(
        economics.get_millennium_of_macroeconomic_data(
            series=[
                "Bank Rate",
                "Consols / long-term government bond yields",
                "Mortgage rates",
                "House price index",
                "Secured credit",
                "Consumer price index",
                "Earnings per head",
                "Unemployment rate",
            ]
        )
    )
    boe = boe[[c for c in boe.columns if c != "Bank Rate (%, calendar year average)"]]

    # 1. Cheap money: Bank Rate, the consol yield and the mortgage rate, and Bank Rate to 2025
    rates = boe[["Bank Rate", "Consols / long-term government bond yields", "Mortgage rates"]].loc[1925:1945]
    bank_rate = yearly_index(economics.get_central_bank_policy_rate(countries=["United Kingdom"], period="yearly"))
    bank_rate = bank_rate.rename(columns={"United Kingdom": "Bank Rate"}).loc[1925:2025]
    out["h30-rates"] = {
        "type": "tabs",
        "title": "Bank Rate, the consol yield and the mortgage rate in Britain",
        "subtitle": "At the end of each year (Bank Rate) and yearly averages, 1925 to 1945, and Bank Rate 1925 to 2025",
        "note": [
            "Bank Rate is the rate at the end of each year. It was cut to 2% on 30 June 1932 and stayed there, apart from a few weeks in 1939, until November 1951. The consol yield is the yield on Britain's undated government bonds; the mortgage rate is the average rate charged by building societies.",
            "The consol yield fell from 4.4% in 1931 to 2.9% in 1935 and the mortgage rate from 5.9% in 1932 to 4.8% in 1939. In December 2025 Bank Rate was 3.75%.",
        ],
        "source": f"{BOE}; {GMD}",
        "tabs": [
            tab(
                "1925 to 1945",
                line(
                    "Bank Rate, the consol yield and the mortgage rate",
                    rates,
                    {"Bank Rate": "Bank Rate", "Consols / long-term government bond yields": "Consol yield", "Mortgage rates": "Mortgage rate"},
                    "percent",
                    markers=cut,
                ),
            ),
            tab("1925 to 2025", line("Bank Rate", bank_rate, {"Bank Rate": "Bank Rate"}, "percent", area=True, markers=cut)),
        ],
    }

    # 2. Mortgage lending: secured credit outstanding, in money of the time and in 1931 pounds
    credit = boe[["Secured credit"]].loc[1920:1940].copy()
    credit["Real"] = credit["Secured credit"] / boe["Consumer price index"].loc[1920:1940] * boe["Consumer price index"].loc[1931]
    out["h30-credit"] = line(
        "Mortgage debt outstanding in Britain",
        credit,
        {"Secured credit": "Mortgage debt, £ million"},
        "number",
        0,
        kind="bar",
        subtitle="Loans secured on homes at the end of each year, in millions of pounds of the time, 1920 to 1940",
        source=BOE,
        markers=cut,
        note=[
            "Secured credit is the stock of loans secured on dwellings, in the 1930s almost all of it lent by building societies. It rose from £341 million in 1931 to £633 million in 1939.",
            "Consumer prices fell between 1929 and 1933 and were about 4% higher in 1939 than in 1931, so in pounds of 1931 the rise from 1931 to 1939 is about 78%.",
        ],
    )

    # 3. House prices after inflation and against pay
    prices = pd.DataFrame(index=range(1920, 1941))
    real = boe["House price index"] / boe["Consumer price index"]
    to_pay = boe["House price index"] / boe["Earnings per head"]
    prices["Real"] = (real / real.loc[1931] * 100).loc[1920:1940]
    prices["Pay"] = (to_pay / to_pay.loc[1931] * 100).loc[1920:1940]
    out["h30-prices"] = {
        "type": "tabs",
        "title": "House prices in Britain after inflation and against pay",
        "subtitle": "Yearly, 1920 to 1940, 1931 = 100",
        "note": [
            "The house price index follows Luke Samy's earlier index for London up to 1938; the years 1939 to 1942 are interpolated in the dataset. Divided by the consumer price index it gives house prices after inflation, and divided by average earnings per worker it gives house prices against pay.",
            "After inflation, house prices peaked in 1933 and were about 5% lower by 1938. Against pay they were about 9% lower in 1938 than in 1931.",
        ],
        "source": BOE,
        "tabs": [
            tab("After inflation", line("House prices after inflation", prices, {"Real": "House prices after inflation"}, "number", 1, markers=cut)),
            tab("Against pay", line("House prices against pay", prices, {"Pay": "House prices against pay"}, "number", 1, markers=cut)),
        ],
    }

    # 4. The recovery: unemployment
    jobs = boe[["Unemployment rate"]].loc[1920:1940]
    out["h30-jobs"] = line(
        "Unemployment rate in Britain",
        jobs,
        {"Unemployment rate": "Unemployment rate"},
        "percent",
        kind="bar",
        subtitle="Yearly, 1920 to 1940, share of the labour force",
        source=BOE,
        markers=cut,
        note=[
            "The dataset's unemployment rate for these years is a reconstruction on a modern definition, so it is lower than the insured unemployment rate published at the time.",
            "Unemployment fell from 15.4% in 1932 to 7.7% in 1937.",
        ],
    )

    # 5. Then and Now: house prices against pay after the cuts to Bank Rate of 1932 and 2009
    years = range(0, 9)
    path = pd.DataFrame(
        {
            "1931": [to_pay[1931 + y] / to_pay[1931] * 100 for y in years],
            "2008": [to_pay[2008 + y] / to_pay[2008] * 100 for y in years],
        },
        index=[str(y) for y in years],
    )
    debt = pd.DataFrame(
        {
            "1931": [boe["Secured credit"][1931 + y] / boe["Consumer price index"][1931 + y] for y in years],
            "2008": [boe["Secured credit"][2008 + y] / boe["Consumer price index"][2008 + y] for y in years],
        },
        index=[str(y) for y in years],
    )
    debt = debt / debt.iloc[0] * 100
    year_one = [{"x": "1", "label": "Rate cut"}]
    out["h30-then"] = {
        "type": "tabs",
        "title": "House prices and mortgage debt after the cuts to Bank Rate of 1932 and 2009",
        "subtitle": "Yearly, by years from the year before the cut (= 100): 1931 to 1939 and 2008 to 2016",
        "note": [
            "House prices against pay is the house price index divided by average earnings per worker. Mortgage debt is the stock of loans secured on dwellings, divided by the consumer price index.",
            "By the eighth year house prices against pay were about 9% lower than in 1931, and about 5% higher than in 2008. Mortgage debt after inflation was about 78% higher than in 1931, and slightly lower than in 2008.",
        ],
        "source": BOE,
        "tabs": [
            tab(
                "House prices against pay",
                line("House prices against pay", path, {"1931": "From 1931", "2008": "From 2008"}, "number", 1, xname="Years after the year before the cut", markers=year_one),
            ),
            tab(
                "Mortgage debt after inflation",
                line("Mortgage debt after inflation", debt, {"1931": "From 1931", "2008": "From 2008"}, "number", 1, xname="Years after the year before the cut", markers=year_one),
            ),
        ],
    }
    return out


def main() -> None:
    result = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": result}, ensure_ascii=False, indent=1) + "\n")
    print(f"Wrote {len(result)} charts to {OUTPUT}")


if __name__ == "__main__":
    main()
