"""The charts of /articles/new-zealand-inflation-target-1990.

Writes assets/data/article-charts/new-zealand-inflation-target-1990.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: yearly consumer price
inflation from the Global Macro Database, quarterly inflation and the policy rate from the
Bank for International Settlements, unemployment and GDP from the OECD. No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/new-zealand-inflation-target-1990.py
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

SLUG = "new-zealand-inflation-target-1990"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

NZ = "New Zealand"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen)"
BIS_CPI = "Bank for International Settlements, consumer prices (Stats NZ)"
BIS_RATE = "Bank for International Settlements, central bank policy rates"
OECD = "OECD, unemployment rates and Quarterly National Accounts"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt="percent", digits=4, **extra) -> dict:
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


def quarterly(frame: pd.DataFrame) -> pd.DataFrame:
    """Monthly rows that only hold quarter ends, as quarters ("1990 Q1")."""
    frame = frame.dropna(how="all")
    frame.index = [f"{p.year} Q{(p.month - 1) // 3 + 1}" for p in frame.index]
    return frame


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    out = {}

    # 1. Yearly consumer price inflation, 1965 to 1995 and to 2025
    yearly = economics.get_inflation_rate(countries=NZ, period="yearly")
    yearly.index = [int(str(i)[:4]) for i in yearly.index]
    marks = markers(("1974", "Oil shock"), ("1982", "Wage and price freeze"), ("1990", "First target"))
    out["nzt-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in New Zealand",
        "subtitle": "Yearly change in consumer prices",
        "tabs": [
            tab("1965 to 1995", line("Consumer price inflation in New Zealand", yearly.loc[1965:1995], {NZ: "Inflation"}, area=True, markers=marks)),
            tab("1965 to 2025", line("Consumer price inflation in New Zealand", yearly.loc[1965:2025], {NZ: "Inflation"}, area=True, markers=marks)),
        ],
        "note": [
            "The yearly rate is the change in the average level of consumer prices from one year to the next.",
            "Inflation was in double figures in every year from 1974 to 1982 and again from 1985 to 1987. The dip of 1983 and 1984 came while wages and prices were frozen by law; it ended when the freeze was lifted.",
        ],
        "source": GMD,
    }

    # 2. Quarterly inflation around the first target, with its 2% ceiling
    q = quarterly(economics.get_inflation_rate(countries=NZ, period="monthly").loc["1987-01":"1994-12"])
    q["Ceiling"] = np.where(pd.Index(q.index) >= "1990 Q1", 0.02, np.nan)
    out["nzt-target"] = {
        **line(
            "Consumer price inflation in New Zealand and the top of the first target",
            q,
            {NZ: "Inflation", "Ceiling": "Top of the 0 to 2% target"},
            markers=markers(("1989 Q3", "GST to 12.5%"), ("1990 Q1", "First target"), ("1991 Q4", "Below 2%")),
        ),
        "subtitle": "Change in consumer prices over the past year, by quarter, 1987 to 1994",
        "note": [
            "Each value is the rise in the consumer price index over the twelve months to the end of the quarter, as Stats NZ measures it.",
            "A rise in the goods and services tax is a one-off jump in prices that stays in the twelve-month rate for four quarters. The tax was introduced at 10% in October 1986 and raised to 12.5% on 1 July 1989, which is why inflation fell from 17% to below 10% at the end of 1987 and from 7.6% to 5.0% in the third quarter of 1990. Without the 1989 rise the Reserve Bank put underlying inflation at 5.3% in December 1989.",
            "The first Policy Targets Agreement of March 1990 asked for 0 to 2% by the end of 1992; in December 1990 the deadline was moved to the end of 1993. From 1991 the target applied to underlying inflation, which leaves out mortgage interest, oil prices and changes in taxes, so headline inflation above 2% at the end of 1994 was not a breach by itself.",
        ],
        "source": BIS_CPI,
    }

    # 3. The cost: unemployment and real GDP growth over the past year
    u = economics.get_unemployment_rate(countries=NZ, period="quarterly")
    g = economics.get_gross_domestic_product_growth(countries=NZ, year_over_year=True)
    cost = pd.concat([u[NZ].rename("u"), g[NZ].rename("g")], axis=1)
    cost.index = [f"{p.year} Q{p.quarter}" for p in cost.index]
    cost = cost.loc["1986 Q1":"1995 Q4"]
    out["nzt-cost"] = {
        **line(
            "Unemployment and economic growth in New Zealand",
            cost,
            {"u": "Unemployment", "g": "GDP growth"},
            markers=markers(("1987 Q4", "Share crash"), ("1990 Q1", "First target"), ("1991 Q4", "Inflation below 2%")),
        ),
        "subtitle": "Share of the labour force and change in real GDP over four quarters, 1986 to 1995",
        "note": [
            "Unemployment is the seasonally adjusted rate from the Household Labour Force Survey, which started in 1986. GDP growth is the change in real output against the same quarter a year earlier, from 1988.",
            "Unemployment went from about 4% in 1987 to just over 11% in the third quarter of 1991. Output was lower at the end of 1991 than a year before.",
        ],
        "source": OECD,
    }

    # 4. New Zealand next to two countries that followed with a target later
    peers = economics.get_inflation_rate(countries=[NZ, "Canada", "Australia"], period="yearly")
    peers.index = [int(str(i)[:4]) for i in peers.index]
    out["nzt-peers"] = {
        **line(
            "Consumer price inflation in New Zealand, Canada and Australia",
            peers.loc[1985:2000],
            {NZ: "New Zealand", "Canada": "Canada", "Australia": "Australia"},
            markers=markers(("1990", "New Zealand target"), ("1991", "Canada target"), ("1993", "Australia target")),
        ),
        "subtitle": "Yearly change in consumer prices, 1985 to 2000",
        "note": [
            "The markers show the year each country first announced an inflation target: New Zealand in March 1990, Canada in February 1991 and Australia in 1993, when the Reserve Bank of Australia began to aim for 2 to 3% on average.",
        ],
        "source": GMD,
    }

    # 5. Then and Now: the inflation of 2021 to 2023 and the cash rate, by quarter to December 2025
    cpi = quarterly(economics.get_inflation_rate(countries=NZ, period="monthly").loc["2019-01":"2025-12"])
    rate = economics.get_central_bank_policy_rate(countries=NZ, period="monthly").loc["2019-01":"2025-12"]
    rate = rate[rate.index.month % 3 == 0]
    rate.index = [f"{p.year} Q{(p.month - 1) // 3 + 1}" for p in rate.index]
    now = pd.concat([cpi[NZ].rename("cpi"), rate[NZ].rename("ocr")], axis=1)
    out["nzt-2021"] = {
        **line(
            "Consumer price inflation and the Official Cash Rate in New Zealand",
            now,
            {"cpi": "Inflation", "ocr": "Official Cash Rate"},
            markers=markers(("2021 Q4", "First rise"), ("2022 Q2", "Inflation peak"), ("2024 Q3", "Back below 3%")),
        ),
        "subtitle": "Change in consumer prices over the past year and the cash rate at the end of each quarter, 2019 to 2025",
        "note": [
            "Inflation is the rise in the consumer price index over the twelve months to the end of the quarter. The Official Cash Rate is the rate the Reserve Bank sets, taken at the end of each quarter.",
            "The target since 2002 has been inflation between 1 and 3% on average over the medium term. In the December 2025 quarter inflation was 3.1% and the cash rate 2.25%.",
        ],
        "source": f"{BIS_CPI}; {BIS_RATE}",
    }
    return out


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")
