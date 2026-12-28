"""The charts of /articles/marshall-plan.

Writes assets/data/article-charts/marshall-plan.json and nothing else.
All series come from the Finance Toolkit's Economics module (Global Macro Database), which
needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/marshall-plan.py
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

SLUG = "marshall-plan"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
FOUR = {"United Kingdom": "United Kingdom", "France": "France", "Italy": "Italy", "Germany": "West Germany"}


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


def years(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    economics = Economics(start_date="1930-01-01", end_date="2025-12-31")
    out = {}

    gdp = years(
        economics.get_gross_domestic_product(
            countries=["United Kingdom", "France", "Italy", "Germany"], inflation_adjusted=True, gmdb_source=True
        )
    )

    # 1. Output against 1938, before the aid
    prewar = gdp / gdp.loc["1938"] * 100
    out["mpl-prewar"] = line(
        "Real GDP of the United Kingdom, France and Italy",
        prewar.loc["1938":"1948"],
        {"United Kingdom": "United Kingdom", "France": "France", "Italy": "Italy"},
        "number",
        1,
        subtitle="Gross domestic product after inflation, yearly, 1938 to 1948, 1938 = 100",
        markers=[{"x": "1945", "label": "War ends"}],
        note=[
            "Each country's output after inflation, set to 100 in 1938, the last full year before the Second World War. Germany is left out: its figures before and after the war cover different borders, so they can't be compared with 1938.",
            "In 1947 the United Kingdom stood at 113, France at 102 and Italy at 96.",
        ],
        source=GMD,
    )

    # 2. How far exports paid for imports
    exports = years(economics.get_exports(countries=list(FOUR)))
    imports = years(economics.get_imports(countries=list(FOUR)))
    cover = exports / imports
    out["mpl-trade"] = line(
        "Exports as a share of imports",
        cover.loc["1946":"1956"],
        FOUR,
        "percent",
        3,
        subtitle="Exports of goods and services divided by imports, in each country's own currency, yearly, 1946 to 1956",
        markers=[{"x": "1948", "label": "Aid begins"}, {"x": "1950", "label": "Payments union"}],
        note=[
            "A value of 100% means a country earned as much from its exports as it spent on its imports. Both are in the country's own currency, so the ratio is not distorted by the devaluations of 1949. It counts trade with every country, not only with the dollar area.",
            "In 1947 exports paid for 75% of British imports, 68% of French and 68% of Italian imports. The West German figures start in 1948, at 47%.",
        ],
        source=GMD,
    )

    # 3. Growth from 1947, the last year before the aid, to 1960 and to 2025
    growth = gdp / gdp.loc["1947"] * 100
    out["mpl-growth"] = {
        "type": "tabs",
        "title": "Real GDP of the four largest recipients of Marshall aid",
        "subtitle": "Gross domestic product after inflation, yearly, 1947 = 100",
        "note": [
            "Each country's output after inflation, set to 100 in 1947, the last year before the aid arrived. The German figures are those of the western zones and West Germany from 1946 and of unified Germany from 1991, joined by their growth rates.",
            "By 1952 the United Kingdom stood at 116, France at 144, Italy at 145 and West Germany at 185. In 2025 the United Kingdom stood at about 640, Italy at about 950, France at about 1,130 and Germany at about 1,360. The figures for 2025 are estimates.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1947 to 1960",
                line(
                    "Real GDP of the four largest recipients of Marshall aid",
                    growth.loc["1947":"1960"],
                    FOUR,
                    "number",
                    1,
                    markers=[{"x": "1948", "label": "Aid begins"}, {"x": "1952", "label": "Aid ends"}],
                ),
            ),
            tab(
                "1947 to 2025",
                line(
                    "Real GDP of the four largest recipients of Marshall aid",
                    growth.loc["1947":"2025"],
                    {"United Kingdom": "United Kingdom", "France": "France", "Italy": "Italy", "Germany": "Germany"},
                    "number",
                    1,
                    log=True,
                    markers=[{"x": "1948", "label": "Aid begins"}],
                ),
            ),
        ],
    }

    # 4. Then and Now: the EU recovery fund of 2020
    recent = years(
        economics.get_gross_domestic_product(
            countries=["Italy", "Spain", "France", "Germany"], inflation_adjusted=True, gmdb_source=True
        )
    )
    since = recent / recent.loc["2019"] * 100
    out["mpl-ngeu"] = line(
        "Real GDP of Italy, Spain, France and Germany",
        since.loc["2019":"2025"],
        {"Spain": "Spain", "Italy": "Italy", "France": "France", "Germany": "Germany"},
        "number",
        1,
        subtitle="Gross domestic product after inflation, yearly, 2019 to 2025, 2019 = 100",
        markers=[{"x": "2020", "label": "Fund agreed"}],
        note=[
            "Each country's output after inflation, set to 100 in 2019, the year before the pandemic. The EU leaders agreed on the recovery fund on 21 July 2020, and the money was paid out from 2021 against reforms and investments each country had promised.",
            "In 2025 Spain stood at 110, Italy at 106, France at 105 and Germany at 100. The figures for 2025 are estimates.",
        ],
        source=GMD,
    )
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    data = charts()
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
