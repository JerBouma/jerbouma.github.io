"""The charts of /articles/panic-of-1857.

Writes assets/data/article-charts/panic-of-1857.json and nothing else.
All series come from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/panic-of-1857.py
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

SLUG = "panic-of-1857"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"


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
    economics = Economics(start_date="1800-01-01", end_date="2025-12-31")
    both = ["United States", "United Kingdom"]
    out = {}
    panic = [{"x": "1857", "label": "Panic"}]

    # 1. Trade across the Atlantic before and after the panic
    imports = yearly_index(economics.get_imports(countries=["United States"]))
    exports = yearly_index(economics.get_exports(countries=["United Kingdom"]))
    trade = pd.DataFrame({"US imports": imports["United States"], "UK exports": exports["United Kingdom"]}).loc[1850:1860]
    out["p57-trade"] = {
        "type": "tabs",
        "title": "Imports of the United States and exports of the United Kingdom",
        "subtitle": "Yearly, 1850 to 1860, in millions of US dollars and millions of pounds, in money of the time",
        "note": [
            "Both series are in money of the time. Prices fell by about a tenth in 1858 in both countries, so part of the fall in that year is lower prices rather than fewer goods.",
            "US imports fell from $388 million in 1856 to $346 million in 1858. British exports, which also went to Europe, India and South America, dipped in 1858 and were at a new high in 1859.",
        ],
        "source": GMD,
        "tabs": [
            tab("US imports", line("Imports of the United States", trade, {"US imports": "US imports, $ million"}, "number", 1, kind="bar", markers=panic)),
            tab("UK exports", line("Exports of the United Kingdom", trade, {"UK exports": "UK exports, £ million"}, "number", 1, kind="bar", markers=panic)),
        ],
    }

    # 2. Bank Rate, 1850 to 1860 and where it stands
    bank_rate = yearly_index(economics.get_central_bank_policy_rate(countries=["United Kingdom"], period="yearly"))
    bank_rate = bank_rate.rename(columns={"United Kingdom": "Bank Rate"})
    out["p57-rate"] = {
        "type": "tabs",
        "title": "Bank Rate of the Bank of England",
        "subtitle": "At the end of each year, 1850 to 1860 and 1850 to 2025",
        "note": [
            "The rate at the end of each year. Within 1857 the Bank raised it step by step from 6% in early October to 10% on 12 November, and cut it to 8% on 24 December, so the 10% does not show in a yearly series. The same goes for 1866, when it was also at 10% for three months.",
            "Up to 2016 the series is the Bank of England's own millennium dataset; the Global Macro Database has the same values and runs on to 2025. In December 2025 Bank Rate was 3.75%.",
        ],
        "source": f"{GMD}; {BOE}",
        "tabs": [
            tab("1850 to 1860", line("Bank Rate", bank_rate.loc[1850:1860], {"Bank Rate": "Bank Rate"}, "percent", kind="bar", markers=panic)),
            tab("1850 to 2025", line("Bank Rate", bank_rate.loc[1850:2025], {"Bank Rate": "Bank Rate"}, "percent", area=True, markers=panic)),
        ],
    }

    # 3. Banking crises started per year, 1800 to 1900
    crises = yearly_index(economics.get_banking_crisis())
    count = (crises == 1).sum(axis=1).to_frame("Countries").loc[1800:1900]
    out["p57-crises"] = line(
        "Countries where a banking crisis started",
        count,
        {"Countries": "Countries"},
        "number",
        0,
        kind="bar",
        subtitle="Number of countries in which a banking crisis started in each year, out of the 68 countries covered, 1800 to 1900",
        source=GMD,
        markers=[{"x": "1857", "label": "1857"}, {"x": "1873", "label": "1873"}],
        note=[
            "In 1857 the database marks a banking crisis in the United States, the United Kingdom, Germany and Denmark: four countries, more than in any earlier year since 1800. Germany here stands mostly for Hamburg, then a free city and the main port and money market of northern Germany.",
            "The database records the year in which a crisis started and builds on earlier lists of crises, such as that of Carmen Reinhart and Kenneth Rogoff. Places where merchants and banks got into trouble without a full banking crisis are not counted.",
        ],
    )

    # 4. Prices, money and output after the panic
    inflation = yearly_index(economics.get_inflation_rate(countries=both, period="yearly")).loc[1850:1862]
    output = yearly_index(economics.get_real_gross_domestic_product_per_capita(countries=both))
    output = (output / output.loc[1856] * 100).loc[1850:1862]
    money = yearly_index(economics.get_millennium_of_macroeconomic_data(series="Broad Money")).loc[1850:1862]
    out["p57-after"] = {
        "type": "tabs",
        "title": "Prices, money and output after the Panic of 1857",
        "subtitle": "Yearly, 1850 to 1862: change in consumer prices on a year earlier, broad money in Britain in millions of pounds, and real GDP per person (1856 = 100)",
        "note": [
            "Consumer prices fell by 9.1% in Britain and 5.7% in the United States in 1858. Broad money in Britain, mainly bank deposits and notes, fell by 10.4% that year.",
            "Output figures for the 1850s are reconstructions by economic historians, so moves of one or two percent are within their margin of error.",
            "The price index repeats the value of the year before in 1853 and 1860 for the United States and in 1856 for Britain, so inflation shows as zero in those years.",
        ],
        "source": f"{GMD}; {BOE}",
        "tabs": [
            tab("Prices", line("Consumer price inflation", inflation, {"United States": "United States", "United Kingdom": "United Kingdom"}, "percent", markers=panic)),
            tab("Money in Britain", line("Broad money in Britain", money, {"Broad Money": "Broad money, £ million"}, "number", 1, kind="bar", markers=panic)),
            tab("Output", line("Real GDP per person", output, {"United States": "United States", "United Kingdom": "United Kingdom"}, "number", 1, markers=panic)),
        ],
    }

    # 5. Then and Now: the Panic of 1907
    us = yearly_index(economics.get_real_gross_domestic_product_per_capita(countries=["United States"]))["United States"]
    years = range(0, 6)
    path = pd.DataFrame(
        {
            "1857": [us[1856 + y] / us[1856] * 100 for y in years],
            "1907": [us[1906 + y] / us[1906] * 100 for y in years],
        },
        index=[str(y) for y in years],
    )
    out["p57-1907"] = line(
        "Real GDP per person in the United States after the panics of 1857 and 1907",
        path,
        {"1857": "From 1856", "1907": "From 1906"},
        "number",
        1,
        subtitle="Yearly, by years from the year before the panic (= 100): 1856 to 1861 and 1906 to 1911",
        xname="Years after the year before the panic",
        source=GMD,
        markers=[{"x": "1", "label": "Panic year"}],
        note=[
            "Real GDP per person fell 2.2% in 1857 and 12.6% in 1908. After 1857 it was back above the level of 1856 by 1859; after 1907 it was still below the level of 1906 in 1911.",
            "Bank Rate ended 1907 at 7%, after the Bank of England raised it on 7 November 1907, and the database marks a banking crisis in eight countries that year.",
        ],
    )
    return out


def main() -> None:
    result = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": result}, ensure_ascii=False, indent=1) + "\n")
    print(f"Wrote {len(result)} charts to {OUTPUT}")


if __name__ == "__main__":
    main()
