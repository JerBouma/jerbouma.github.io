"""The charts of /articles/cocoa-price-spike-2024.

Writes assets/data/article-charts/cocoa-price-spike-2024.json and nothing else.
The monthly commodity prices come from the Finance Toolkit's Economics module, which needs
no key. The company figures need a FinancialModelingPrep key in FINANCIAL_MODELING_PREP_KEY.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cocoa-price-spike-2024.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "cocoa-price-spike-2024"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK_SHEET = "World Bank, Commodity Price Data (The Pink Sheet)"
FILINGS = "Company filings via FinancialModelingPrep"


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


def months(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def around(series: pd.Series, month: str, before: int = 24, after: int = 60) -> pd.Series:
    """The series from some months before a month to some months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position - before : position + after + 1]
    window = (window / series.loc[month] * 100).reset_index(drop=True)
    return window.reindex(range(before + after + 1)).set_axis(range(-before, after + 1))


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    out = {}

    crops = ["Cocoa", "Coffee Arabica", "Sugar world"]
    prices = months(economics.get_commodity_prices(commodity=crops))
    real = months(economics.get_commodity_prices(commodity=["Cocoa"], deflate_with="United States"))
    cocoa = prices["Cocoa"]
    # no US consumer price index was published for October 2025: the middle of September and November
    deflator = (cocoa / real["Cocoa"]).interpolate()
    real["Cocoa"] = cocoa / deflator
    real_cocoa = real["Cocoa"]

    out["coc-price"] = {
        "type": "tabs",
        "title": "Cocoa price",
        "subtitle": "Average price of each month in US dollars per kilogram: January 2020 to December 2025, and January 1960 to December 2025 in dollars of December 2025",
        "note": [
            "Each point is the average of a month, so the highs of single trading days are not in it. The price is the International Cocoa Organization's daily price, an average of the nearest futures contracts in London and New York.",
            "The second tab is the same series corrected for the rise in US consumer prices, in dollars of December 2025. No US consumer price index was published for October 2025, so that month is corrected with the middle of the index of September and November.",
            "The International Cocoa Organization counts 4.365 million tonnes of production in the season from October 2023 to September 2024 and 4.810 million tonnes ground, a deficit of 489,000 tonnes. Stocks at the end of that season stood at 26.5% of a year's grindings, down from about 35% a year earlier.",
        ],
        "source": PINK_SHEET,
        "tabs": [
            tab("2020 to 2025", line("Cocoa price", prices.loc["2020-01":"2025-12"], {"Cocoa": "Cocoa"}, "ratio", 2, area=True)),
            tab("Since 1960, real", line("Cocoa price in dollars of December 2025", real.loc["1960-01":"2025-12"], {"Cocoa": "Cocoa"}, "ratio", 2, area=True)),
        ],
    }

    index = prices / prices.loc["2022-01":"2022-12"].mean() * 100
    out["coc-softs"] = line(
        "Prices of cocoa, coffee and sugar",
        index.loc["2020-01":"2025-12"],
        {"Cocoa": "Cocoa", "Coffee Arabica": "Arabica coffee", "Sugar world": "Sugar"},
        "number",
        1,
        subtitle="Average price of each month in US dollars, January 2020 to December 2025, average of 2022 = 100",
        note=[
            "Each price is set to 100 at its own average of 2022, the last year before cocoa started to rise. The prices are in dollars of the day and are not corrected for inflation.",
            "Sugar is the world price of raw sugar and coffee is arabica, the larger of the two kinds of coffee in world trade.",
        ],
        source=PINK_SHEET,
    )

    # the chocolate makers: gross margin per fiscal year
    companies = {"HSY": "Hershey", "MDLZ": "Mondelez", "BARN.SW": "Barry Callebaut"}
    toolkit = Toolkit(
        list(companies),
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="2015-01-01",
        end_date="2025-12-31",
        progress_bar=False,
    )
    margin = toolkit.ratios.get_gross_margin().T.astype(float)
    margin.index = margin.index.astype(str)
    income = toolkit.get_income_statement()
    barry = income.loc["BARN.SW"].loc[["Revenue", "Gross Profit"]].T.astype(float)
    barry.index = barry.index.astype(str)
    hershey = income.loc["HSY"].loc[["Revenue", "Cost of Goods Sold", "Gross Profit", "Net Income"]].T.astype(float)
    hershey.index = hershey.index.astype(str)
    out["coc-margins"] = {
        "type": "tabs",
        "title": "Gross margin of chocolate makers",
        "subtitle": "Gross profit as a share of revenue per fiscal year, 2015 to 2025, and Barry Callebaut's revenue and gross profit in Swiss francs",
        "note": [
            "Gross margin is revenue minus the cost of the goods sold, divided by revenue. The fiscal years of Hershey and Mondelez end in December and that of Barry Callebaut on 31 August.",
            "The reported cost of goods sold of Hershey and Mondelez includes the gains and losses on their commodity derivatives as the market price moves, which lifted the margin of 2024 and lowered that of 2025.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Gross margin", line("Gross margin", margin.loc["2015":"2025"], companies, "percent", 4)),
            tab("Barry Callebaut", line("Barry Callebaut's revenue and gross profit", barry.loc["2015":"2025"], {"Revenue": "Revenue", "Gross Profit": "Gross profit"}, "billions", 0, kind="bar")),
        ],
    }

    compare = pd.DataFrame({"1977": around(real_cocoa, "1977-07"), "2025": around(real_cocoa, "2025-01")})
    real_yearly = real_cocoa.groupby(real_cocoa.index.str[:4]).mean()
    out["coc-1977"] = {
        "type": "tabs",
        "title": "Cocoa after the highs of 1977 and 2025",
        "subtitle": "Real price by months from July 1977 and January 2025, that month = 100, to December 2025; and the average real price of each year, 1960 to 2025, in dollars of December 2025",
        "note": [
            "Month 0 is the month with the highest average price of each rise: July 1977 and January 2025. The line of 2025 ends at month 11, December 2025.",
            "Both lines are corrected for US consumer prices before they are set to 100. No index was published for October 2025, month 9 of the later line, so that month uses the middle of the index of September and November.",
        ],
        "source": PINK_SHEET,
        "tabs": [
            tab("Months from the high", line("Real cocoa price by months from the high", compare, {"1977": "From July 1977", "2025": "From January 2025"}, "number", 1, xname="Months from the highest month")),
            tab("Per year, real", line("Real cocoa price per year", real_yearly.to_frame("Cocoa").loc["1960":"2025"], {"Cocoa": "Cocoa"}, "ratio", 2, area=True)),
        ],
    }

    # the numbers used in the text
    yearly = prices.groupby(prices.index.str[:4]).mean()
    later = real_cocoa.loc["1977-08":]
    facts = {
        "cocoa 2022-10..2025-12": cocoa.loc["2022-10":"2025-12"].round(2).to_dict(),
        "cocoa record month": (cocoa.idxmax(), cocoa.max()),
        "cocoa record before 2023": (cocoa.loc[:"2022-12"].idxmax(), cocoa.loc[:"2022-12"].max()),
        "first month above old record": [m for m in cocoa.loc["2023-01":].index if cocoa.loc[m] > cocoa.loc[:"2022-12"].max()][:1],
        "jan 2025 / dec 2022": cocoa.loc["2025-01"] / cocoa.loc["2022-12"],
        "jan 2025 / 2022 avg": cocoa.loc["2025-01"] / yearly.loc["2022", "Cocoa"],
        "apr 2024 / jan 2024": cocoa.loc["2024-04"] / cocoa.loc["2024-01"] - 1,
        "apr 2024 / dec 2022": cocoa.loc["2024-04"] / cocoa.loc["2022-12"],
        "may 2024 / apr 2024": cocoa.loc["2024-05"] / cocoa.loc["2024-04"] - 1,
        "dec 2025 / jan 2025": cocoa.loc["2025-12"] / cocoa.loc["2025-01"] - 1,
        "dec 2025 / dec 2022": cocoa.loc["2025-12"] / cocoa.loc["2022-12"],
        "cocoa range 2017-2022": (cocoa.loc["2017-01":"2022-12"].min(), cocoa.loc["2017-01":"2022-12"].max(), cocoa.loc["2017-01":"2022-12"].mean()),
        "yearly 2015-2025": yearly.loc["2015":"2025"].round(2).to_dict(),
        "yearly cocoa 2024 / 2022": yearly.loc["2024", "Cocoa"] / yearly.loc["2022", "Cocoa"],
        "real record": (real_cocoa.idxmax(), real_cocoa.max()),
        "real jan 2025, apr 2024, dec 2024, dec 2025, dec 2022": real_cocoa.loc[["2025-01", "2024-04", "2024-12", "2025-12", "2022-12"]].round(2).to_dict(),
        "real jan 2025 / jul 1977": real_cocoa.loc["2025-01"] / real_cocoa.loc["1977-07"],
        "nominal jul 1977": cocoa.loc["1977-07"],
        "real last month above jan 2025 before 2024": [m for m in real_cocoa.loc[:"2023-12"].index if real_cocoa.loc[m] > real_cocoa.loc["2025-01"]][-1:],
        "real low": (real_cocoa.idxmin(), real_cocoa.min()),
        "real yearly": real_yearly.round(2).to_dict(),
        "real yearly 2000 / 1977": real_yearly.loc["2000"] / real_yearly.loc["1977"] - 1,
        "index at jan 2025, feb 2025, dec 2025": index.loc[["2024-04", "2025-01", "2025-02", "2025-11", "2025-12"]].round(1).to_dict(),
        "index highs": {k: (index[k].loc["2020-01":].idxmax(), round(index[k].loc["2020-01":].max(), 1)) for k in crops},
        "index lows 2023-2025": {k: (index[k].loc["2023-01":].idxmin(), round(index[k].loc["2023-01":].min(), 1)) for k in crops},
        "arabica record": (prices["Coffee Arabica"].idxmax(), prices["Coffee Arabica"].max()),
        "arabica first month above 100 * 1.5": [m for m in index.index if m >= "2023-01" and index.loc[m, "Coffee Arabica"] > 150][:1],
        "correlation of monthly changes 2020-2025": prices.loc["2019-12":"2025-12"].pct_change().corr().round(2).to_dict(),
        "margins": margin.round(4).to_dict(),
        "margin change 2025 - 2023 (points)": ((margin.loc["2025"] - margin.loc["2023"]) * 100).round(1).to_dict(),
        "margin change 2025 - 2024 (points)": ((margin.loc["2025"] - margin.loc["2024"]) * 100).round(1).to_dict(),
        "margin average 2015-2023": margin.loc["2015":"2023"].mean().round(4).to_dict(),
        "margin min 2015-2023": margin.loc["2015":"2023"].min().round(4).to_dict(),
        "barry": (barry / 1e9).round(3).to_dict(),
        "barry revenue 2025 / 2023": barry.loc["2025", "Revenue"] / barry.loc["2023", "Revenue"] - 1,
        "barry gross profit 2025 / 2023": barry.loc["2025", "Gross Profit"] / barry.loc["2023", "Gross Profit"] - 1,
        "hershey": (hershey / 1e9).round(3).to_dict(),
        "hershey cogs 2025 / 2023, revenue": (hershey.loc["2025", "Cost of Goods Sold"] / hershey.loc["2023", "Cost of Goods Sold"] - 1, hershey.loc["2025", "Revenue"] / hershey.loc["2023", "Revenue"] - 1),
        "hershey net income 2025 / 2024": hershey.loc["2025", "Net Income"] / hershey.loc["2024", "Net Income"] - 1,
        "compare": compare.round(1).to_dict(),
        "1977: months until below 50": [m for m in compare.index if m > 0 and compare.loc[m, "1977"] < 50][:1],
        "after jul 1977: first month real below half": [m for m in later.index if later.loc[m] < real_cocoa.loc["1977-07"] / 2][:1],
        "icco: deficit 2023/24 as share of grindings": 489 / 4810,
        "icco: production 2023/24 vs 2022/23 (5,016)": 4365 / 5016 - 1,
    }
    for name, value in facts.items():
        print(f"{name:44s} {value if not isinstance(value, float) else round(value, 4)}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
