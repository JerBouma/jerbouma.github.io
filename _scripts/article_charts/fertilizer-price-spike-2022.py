"""The charts of /articles/fertilizer-price-spike-2022.

Writes assets/data/article-charts/fertilizer-price-spike-2022.json and nothing else.
Every series comes from the World Bank's monthly commodity prices through the Finance
Toolkit's Economics module, so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/fertilizer-price-spike-2022.py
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

SLUG = "fertilizer-price-spike-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
WORLD_BANK = "World Bank, Commodity Price Data (The Pink Sheet)"

COMMODITIES = ["Natural gas Europe", "Urea", "DAP", "Potassium chloride", "Maize", "Wheat US HRW"]
INVASION = {"x": "2022-02", "label": "Invasion of Ukraine"}


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


def line(title, frame, names, fmt, digits=1, **extra) -> dict:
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


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    prices = economics.get_commodity_prices(commodity=COMMODITIES)
    prices.index = prices.index.astype(str)
    prices = prices.sort_index()

    # 1. Natural gas in Europe and urea, average of 2019 and 2020 = 100, log scale
    base = prices.loc["2019-01":"2020-12"].mean()
    rebased = prices / base * 100
    window = rebased.loc["2019-01":"2023-12"]
    facts["2019-20 averages"] = base.round(1).to_dict()
    facts["urea Jan 2021 and Nov 2021"] = prices.loc[["2021-01", "2021-11"], "Urea"].round(1).to_dict()
    facts["urea Nov 2021 / Jan 2021"] = round(prices.loc["2021-11", "Urea"] / prices.loc["2021-01", "Urea"], 2)
    facts["gas peak"] = (prices["Natural gas Europe"].idxmax(), round(prices["Natural gas Europe"].max(), 1))
    facts["gas peak / 2019-20"] = round(rebased["Natural gas Europe"].max() / 100, 1)
    facts["urea Aug 2022"] = round(prices.loc["2022-08", "Urea"], 1)
    out["fz-gas"] = line(
        "Natural gas in Europe and urea",
        window,
        {"Natural gas Europe": "Natural gas, Europe", "Urea": "Urea"},
        "number",
        1,
        log=True,
        subtitle="Average price of each month in US dollars, January 2019 to December 2023, average of 2019 and 2020 = 100, log scale",
        source=WORLD_BANK,
        markers=[{"x": "2021-09", "label": "Yara cuts output"}, INVASION],
        note=[
            "Both prices are set to 100 at their own average of 2019 and 2020, before either started to rise, so the lines show how many times dearer each became. The axis is a log scale: each step up is the same multiple.",
            "Natural gas is the price in the Netherlands (TTF), in dollars per million British thermal units. Urea is the price of prilled urea at the port of export: the Black Sea until February 2022 and the Middle East from March 2022, when the World Bank changed its benchmark after the invasion.",
        ],
    )

    # 2. Urea, DAP and potash in dollars a tonne, 2019 to 2023 and 2019 to 2025
    names = {"Urea": "Urea", "DAP": "DAP (phosphate)", "Potassium chloride": "Potash"}
    for column in names:
        facts[f"{column} peak"] = (prices[column].idxmax(), round(prices[column].max(), 1))
        facts[f"{column} peak / 2019-20"] = round(prices[column].max() / base[column], 2)
        facts[f"{column} Dec 2025"] = round(prices.loc["2025-12", column], 1)
        facts[f"{column} Dec 2025 / 2019-20"] = round(prices.loc["2025-12", column] / base[column], 2)
    real = economics.get_commodity_prices(commodity=["Urea", "DAP", "Potassium chloride"], deflate_with="United States")
    real.index = real.index.astype(str)
    for column in names:
        facts[f"{column} real peak"] = (real[column].idxmax(), round(real[column].max(), 1))
        facts[f"{column} real 2022 peak"] = round(real.loc["2022-01":"2022-12", column].max(), 1)
    out["fz-prices"] = {
        "type": "tabs",
        "title": "Urea, DAP and potash",
        "subtitle": "Average price of each month in US dollars per tonne, January 2019 to December 2023 and to December 2025",
        "source": WORLD_BANK,
        "note": [
            "Urea is a nitrogen fertilizer, DAP (diammonium phosphate) brings phosphorus and nitrogen, and potash (potassium chloride) brings potassium. The prices are in dollars of the day and are not corrected for inflation.",
            "Urea is quoted at the Black Sea until February 2022 and in the Middle East from March 2022. Potash is the price delivered to Brazil from January 2020 and at Vancouver before that, so its highs of the 2020s and of earlier decades are not measured at the same place. DAP is the price at the US Gulf.",
        ],
        "tabs": [
            {**line("Urea, DAP and potash", prices.loc["2019-01":"2023-12"], names, "number", 1, markers=[INVASION]), "label": "2019 to 2023"},
            {**line("Urea, DAP and potash", prices.loc["2019-01":"2025-12"], names, "number", 1, markers=[INVASION]), "label": "2019 to 2025"},
        ],
    }

    # 3. Urea priced in maize, 1960 to 2025, and wheat and maize, 2019 to 2023
    ratio = (prices["Urea"] / prices["Maize"]).to_frame("Urea in maize")
    facts["ratio peak"] = (ratio["Urea in maize"].idxmax(), round(ratio["Urea in maize"].max(), 2))
    facts["ratio average 1960-2020"] = round(ratio.loc[:"2020-12", "Urea in maize"].mean(), 2)
    facts["ratio average 2019-2020"] = round(ratio.loc["2019-01":"2020-12", "Urea in maize"].mean(), 2)
    facts["ratio 2008 peak"] = round(ratio.loc["2008-01":"2008-12", "Urea in maize"].max(), 2)
    facts["ratio Apr 2022"] = round(ratio.loc["2022-04", "Urea in maize"], 2)
    facts["ratio Aug 2025"] = round(ratio.loc["2025-08", "Urea in maize"], 2)
    facts["ratio Dec 2025"] = round(ratio.loc["2025-12", "Urea in maize"], 2)
    facts["grain peaks"] = {c: (prices[c].loc["2019-01":"2023-12"].idxmax(), round(prices[c].loc["2019-01":"2023-12"].max(), 1)) for c in ["Maize", "Wheat US HRW"]}
    facts["grain peak / 2019-20"] = {c: round(prices[c].loc["2019-01":"2023-12"].max() / base[c], 2) for c in ["Maize", "Wheat US HRW"]}
    out["fz-ratio"] = {
        "type": "tabs",
        "title": "Urea priced in maize",
        "subtitle": "Tonnes of maize that buy a tonne of urea, by month, January 1960 to December 2025; and wheat and maize in US dollars per tonne, 2019 to 2023",
        "source": WORLD_BANK,
        "note": [
            "The ratio divides the monthly price of a tonne of urea by that of a tonne of US maize, both in dollars. It is a rough measure of what a farmer gives up for fertilizer: a farmer outside the United States pays local prices and sells at local prices.",
            "Urea is quoted at the Black Sea until February 2022 and in the Middle East from March 2022. Before 1977 the World Bank has one urea price per year, so the ratio moves with maize alone within each of those years. Maize is US yellow maize at the Gulf ports and wheat US hard red winter wheat.",
        ],
        "tabs": [
            {**line("Urea priced in maize", ratio, {"Urea in maize": "Tonnes of maize per tonne of urea"}, "ratio", 2, markers=[{"x": "1974-01", "label": "1974"}, {"x": "2008-08", "label": "2008"}, {"x": "2021-11", "label": "November 2021"}]), "label": "1960 to 2025"},
            {**line("Wheat and maize", prices.loc["2019-01":"2023-12"], {"Wheat US HRW": "Wheat", "Maize": "Maize"}, "number", 1, markers=[INVASION]), "label": "Wheat and maize, 2019 to 2023"},
        ],
    }

    # 4. Then and Now: urea and DAP, 2023 to 2025
    later = prices.loc["2023-01":"2025-12"]
    for column in ["Urea", "DAP"]:
        facts[f"{column} 2025 high"] = (later.loc["2025-01":, column].idxmax(), round(later.loc["2025-01":, column].max(), 1))
        facts[f"{column} 2024 low"] = (later.loc["2024-01":"2024-12", column].idxmin(), round(later.loc["2024-01":"2024-12", column].min(), 1))
    facts["urea May 2025 / Aug 2025"] = (round(prices.loc["2025-05", "Urea"], 1), round(prices.loc["2025-08", "Urea"], 1))
    out["fz-then-now"] = line(
        "Urea and DAP",
        later,
        {"Urea": "Urea", "DAP": "DAP (phosphate)"},
        "number",
        1,
        subtitle="Average price of each month in US dollars per tonne, January 2023 to December 2025",
        source=WORLD_BANK,
        markers=[{"x": "2025-06", "label": "Israel-Iran war"}],
        note=[
            "Urea is prilled urea at the port of export in the Middle East and DAP the price at the US Gulf. The prices are in dollars of the day.",
            "The EU tariffs on fertilizer from Russia and Belarus apply from 1 July 2025 and rise each year to 2028.",
        ],
    )
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    for key, value in facts.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
