"""The charts of /articles/budget-1981-364-economists.

Writes assets/data/article-charts/budget-1981-364-economists.json and nothing else. Public
borrowing comes from the Bank of England's millennium dataset, quarterly real GDP growth from
the OECD, the monthly unemployment rate from the Office for National Statistics, yearly
inflation from the Global Macro Database and the daily policy rate from the BIS, all through
the Finance Toolkit's Economics module.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/budget-1981-364-economists.py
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

SLUG = "budget-1981-364-economists"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

UK = "United Kingdom"
BOE = "Bank of England, A millennium of macroeconomic data for the UK (v3.1)"
OECD = "OECD, quarterly national accounts"
ONS = "Office for National Statistics, labour force survey"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS = "Bank for International Settlements, central bank policy rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, area=False, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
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


def gdp_index(growth: pd.Series) -> pd.Series:
    """Real GDP as an index, chained from the quarterly growth rates."""
    level = (1 + growth).cumprod()
    level.index = level.index.astype(str)
    return level


def from_quarter(level: pd.Series, start: str, length: int = 20) -> pd.Series:
    """Real GDP from a quarter to some quarters after it, with that quarter at 100."""
    position = list(level.index).index(start)
    window = level.iloc[position : position + length + 1]
    return pd.Series((window / level.loc[start] * 100).values).reindex(range(length + 1))


def charts() -> dict:
    economics = Economics(start_date="1975-01-01", end_date="2025-12-31")
    out = {}

    # 1. Public sector net borrowing, 1975 to 1990
    lending = economics.get_millennium_of_macroeconomic_data(
        series="Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)"
    ).iloc[:, 0]
    lending.index = lending.index.astype(str)
    borrowing = -lending.loc["1975":"1990"]
    out["b81-borrowing"] = line(
        "UK public sector net borrowing",
        borrowing.to_frame("Borrowing"),
        {"Borrowing": "Net borrowing"},
        "percent",
        4,
        area=True,
        subtitle="Percent of GDP, calendar years, 1975 to 1990",
        markers=[{"x": "1981", "label": "Budget"}],
        note=[
            "Net borrowing of the whole public sector, central and local government and the public corporations, as a share of GDP in each calendar year. It was 3.9% of GDP in 1980, 3.1% in 1981 and 2.3% in 1982.",
            "The budget of March 1981 set its target for the financial year from April 1981 to March 1982: a borrowing requirement of about £10.5 billion, a little more than 4% of GDP, against about £14 billion without the new measures.",
        ],
        source=BOE,
    )

    # 2. Output and unemployment
    level = gdp_index(economics.get_gross_domestic_product_growth(countries=UK, rounding=6)[UK])
    output = (level / level.loc["1979Q2"] * 100).loc["1978Q1":"1986Q4"]
    unemployment = economics.get_unemployment_rate(countries=UK, period="monthly")[UK]
    unemployment.index = unemployment.index.astype(str)
    out["b81-economy"] = {
        "type": "tabs",
        "title": "UK output and unemployment",
        "source": f"{OECD}; {ONS}",
        "note": [
            "Output is real GDP, chained from the OECD's quarterly growth rates and set to 100 in the second quarter of 1979, the peak before the recession. It was about 5% lower at its low in the first quarter of 1981, the quarter of the budget, and back at the 1979 peak in the first quarter of 1983.",
            "Unemployment is the monthly rate of the Office for National Statistics for people aged 16 and over, seasonally adjusted. It was 5.3% in May 1979, 9.1% in March 1981, 11.9% at its high from March to May 1984 and 5.2% in December 2025.",
        ],
        "tabs": [
            tab(
                "Output",
                line(
                    "UK real GDP",
                    output.to_frame("GDP"),
                    {"GDP": "Real GDP"},
                    "number",
                    2,
                    subtitle="Quarterly index, second quarter of 1979 = 100, 1978 to 1986",
                    markers=[{"x": "1981Q1", "label": "Budget"}],
                    source=OECD,
                ),
            ),
            tab(
                "Unemployment, 1979 to 1987",
                line(
                    "UK unemployment rate",
                    unemployment.loc["1979-01":"1987-12"].to_frame("Rate"),
                    {"Rate": "Unemployment rate"},
                    "percent",
                    4,
                    subtitle="Percent of the labour force, monthly, 1979 to 1987",
                    markers=[{"x": "1981-03", "label": "Budget"}],
                    source=ONS,
                ),
            ),
            tab(
                "Unemployment, 1979 to 2025",
                line(
                    "UK unemployment rate",
                    unemployment.loc["1979-01":"2025-12"].to_frame("Rate"),
                    {"Rate": "Unemployment rate"},
                    "percent",
                    4,
                    subtitle="Percent of the labour force, monthly, 1979 to 2025",
                    markers=[{"x": "1981-03", "label": "Budget"}],
                    source=ONS,
                ),
            ),
        ],
    }

    # 3. The policy rate and inflation
    daily = economics.get_central_bank_policy_rate(countries=UK, period="daily")[UK]
    daily.index = pd.to_datetime(daily.index.astype(str))
    rate = daily.loc["1979-01-01":"1984-12-31"]
    rate = rate[rate.index.dayofweek < 5]  # weekdays
    rate.index = rate.index.strftime("%Y-%m-%d")
    inflation = economics.get_inflation_rate(countries=UK, period="yearly")[UK]
    inflation.index = inflation.index.astype(str)
    out["b81-rates"] = {
        "type": "tabs",
        "title": "Bank of England rate and UK inflation",
        "source": f"{BIS}; {GMD}",
        "note": [
            "The policy rate of the Bank of England as recorded by the Bank for International Settlements: its minimum lending rate until August 1981 and the rate at which it dealt in the money market after that. It was 17% from November 1979, 14% on the day of the budget, 12% the day after, and back at 14% on 15 September and 15% on 12 October 1981.",
            "Inflation is the yearly change in consumer prices: 18.0% in 1980, 11.9% in 1981 and 4.6% in 1983.",
            "The pound cost $2.38 at the start of January 1981 and $1.77 on 14 September 1981, the day before the first rise (BIS daily exchange rates).",
        ],
        "tabs": [
            tab(
                "Bank of England rate",
                line(
                    "Bank of England policy rate",
                    rate.to_frame("Rate"),
                    {"Rate": "Policy rate"},
                    "percent",
                    5,
                    subtitle="Daily, in percent, 1979 to 1984",
                    markers=[
                        {"x": "1981-03-11", "label": "Budget cut"},
                        {"x": "1981-10-12", "label": "15%"},
                    ],
                    source=BIS,
                ),
            ),
            tab(
                "Inflation",
                line(
                    "UK inflation",
                    inflation.loc["1975":"1990"].to_frame("Inflation"),
                    {"Inflation": "Consumer price inflation"},
                    "percent",
                    4,
                    subtitle="Yearly change in consumer prices, 1975 to 1990",
                    markers=[{"x": "1981", "label": "Budget"}],
                    source=GMD,
                ),
            ),
        ],
    }

    # 4. Then and Now: five years after the budgets of 1981 and 2010
    after = pd.DataFrame({"1981": from_quarter(level, "1981Q1"), "2010": from_quarter(level, "2010Q2")})
    after.index = [str(q) for q in after.index]
    out["b81-2010"] = line(
        "UK real GDP after the budgets of 1981 and 2010",
        after,
        {"1981": "From the 1981 budget", "2010": "From the 2010 budget"},
        "number",
        2,
        xname="Quarters after the budget",
        subtitle="Quarterly index, quarter of the budget = 100, 20 quarters",
        note=[
            "Real GDP chained from the OECD's quarterly growth rates, set to 100 in the quarter of each budget: the first quarter of 1981 (budget of 10 March 1981) and the second quarter of 2010 (budget of 22 June 2010). Twenty quarters later it was about 16% higher after 1981 and about 10% higher after 2010.",
            "The 1981 line starts at the low of the recession. In 2010 output had been growing for three quarters, and the Bank of England's rate was already at 0.5%, where it stayed until August 2016.",
        ],
        source=OECD,
    )

    return out


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    data = {"charts": charts()}
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(f"Wrote {OUTPUT.relative_to(OUTPUT.parent.parent.parent.parent)}")
