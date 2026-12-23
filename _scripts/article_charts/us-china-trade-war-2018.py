"""The charts of /articles/us-china-trade-war-2018.

Writes assets/data/article-charts/us-china-trade-war-2018.json and nothing else.

The yuan, soybean prices and China's exports come from the Finance Toolkit's Economics module.
US trade in goods with China (Census Bureau, through FRED: IMPCH and EXPCH) isn't a Toolkit
function yet (toolkit-gaps.md, proposed `economics.get_bilateral_trade`), so this script reads
it with the Toolkit's FRED loader and needs a FRED key in the environment:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/us-china-trade-war-2018.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics
from financetoolkit.fixedincome.sources.fred_model import get_fred_data

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "us-china-trade-war-2018"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

CENSUS = "US Census Bureau, U.S. International Trade in Goods and Services (via FRED)"
BIS = "Bank for International Settlements, daily exchange rates"
PINK = "World Bank, Commodity Price Data (The Pink Sheet)"
GMD = "Global Macro Database"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


def bilateral() -> pd.DataFrame:
    """Monthly US goods imports from and exports to China, in millions of dollars."""
    key = os.environ.get("FRED_API_KEY")
    data = get_fred_data(["IMPCH", "EXPCH"], "2005-01-01", "2025-12-31", key)
    data.index = pd.PeriodIndex(data.index, freq="M")
    return data.rename(columns={"IMPCH": "Imports", "EXPCH": "Exports"}).astype(float)


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="2005-01-01", end_date="2025-12-31", rounding=None)

    # 1. US trade in goods with China, sums over 12 months, 2016 to 2020
    trade = bilateral()
    yearly = trade.groupby(trade.index.year).sum() / 1000
    facts["imports_yearly_bn"] = yearly["Imports"].round(1).to_dict()
    facts["exports_yearly_bn"] = yearly["Exports"].round(1).to_dict()
    facts["imports_2019_vs_2018"] = round(yearly.loc[2019, "Imports"] / yearly.loc[2018, "Imports"] - 1, 4)
    facts["exports_2019_vs_2017"] = round(yearly.loc[2019, "Exports"] / yearly.loc[2017, "Exports"] - 1, 4)
    facts["deficit_bn"] = (yearly["Exports"] - yearly["Imports"]).round(1).to_dict()
    rolling = trade.rolling(12).sum() / 1000
    window = rolling.loc["2016-01":"2020-12"]
    facts["rolling_imports_peak"] = (str(rolling.loc["2017":"2020", "Imports"].idxmax()), round(rolling.loc["2017":"2020", "Imports"].max(), 1))
    facts["rolling_imports_low_2020"] = (str(rolling.loc["2019":"2020", "Imports"].idxmin()), round(rolling.loc["2019":"2020", "Imports"].min(), 1))
    out["tw-trade"] = {
        "type": "line",
        "subtitle": "US trade in goods with China, sum of the last 12 months, billions of dollars, 2016 to 2020",
        "note": [
            "Each point adds up the twelve months to that month, which removes the dip of the Chinese New Year and other seasons. The figures are goods only, at customs value, not seasonally adjusted.",
            f"The United States bought ${yearly.loc[2018, 'Imports']:.0f} billion of goods from China in 2018 and ${yearly.loc[2019, 'Imports']:.0f} billion in 2019, and sold it ${yearly.loc[2017, 'Exports']:.0f} billion in 2017 and ${yearly.loc[2019, 'Exports']:.0f} billion in 2019.",
        ],
        "source": CENSUS,
        "title": "US trade in goods with China",
        "x": [str(p) for p in window.index],
        "series": [
            {"name": "Imports from China", "data": values(window["Imports"], 1)},
            {"name": "Exports to China", "data": values(window["Exports"], 1)},
        ],
        "format": "billions",
        "min": 0,
        "markers": [
            {"x": "2018-07", "label": "First tariffs"},
            {"x": "2019-05", "label": "25% on $200bn"},
            {"x": "2020-01", "label": "Phase one"},
        ],
    }

    # 2. the yuan per dollar, daily, 2017 to 2020
    yuan = economics.get_exchange_rates("China", period="daily")["China"].astype(float)
    yuan.index = pd.to_datetime(yuan.index.astype(str))
    yuan = yuan.loc["2017-01-01":"2020-12-31"].dropna()
    strongest = yuan.loc["2018-01-01":"2018-06-30"]
    weakest = yuan.loc["2018-01-01":"2020-06-30"]
    facts["yuan_strongest_2018"] = (str(strongest.idxmin().date()), round(strongest.min(), 4))
    facts["yuan_weakest"] = (str(weakest.idxmax().date()), round(weakest.max(), 4))
    facts["yuan_loss_in_dollars"] = round(1 - strongest.min() / weakest.max(), 4)
    for day in ["2018-07-06", "2018-10-31", "2019-05-10", "2019-08-05", "2020-01-15", "2020-12-31"]:
        facts[f"yuan_{day}"] = round(yuan.loc[:day].iloc[-1], 4)
    out["tw-yuan"] = {
        "type": "line",
        "title": "Chinese yuan per US dollar",
        "subtitle": "Yuan per dollar, daily, 2017 to 2020 (a higher line is a weaker yuan)",
        "note": [
            f"The yuan was at its strongest of the period on {strongest.idxmin():%-d %B %Y}, at {strongest.min():.2f} per dollar, and at its weakest on {weakest.idxmax():%-d %B %Y}, at {weakest.max():.2f}. In dollars it lost {1 - strongest.min() / weakest.max():.0%} of its value between the two.",
            "The rates are those of the onshore yuan (CNY), which China's central bank lets move each day within a band around a midpoint it sets.",
        ],
        "source": BIS,
        "x": [d.strftime("%Y-%m-%d") for d in yuan.index],
        "series": [{"name": "Yuan per dollar", "data": values(yuan, 4)}],
        "format": "ratio",
        "markers": [
            {"x": "2018-07-06", "label": "First tariffs"},
            {"x": "2019-08-05", "label": "Past 7"},
        ],
    }

    # 3. soybeans, monthly, 2016 to 2020
    soy = economics.get_commodity_prices("Soybeans")["Soybeans"].astype(float)
    soy.index = soy.index.astype(str)
    soy = soy.loc["2016-01":"2020-12"]
    facts["soy_2018_04"] = soy.loc["2018-04"]
    facts["soy_2018_09"] = soy.loc["2018-09"]
    facts["soy_fall_apr_sep_2018"] = round(soy.loc["2018-09"] / soy.loc["2018-04"] - 1, 4)
    facts["soy_low"] = (soy.loc["2018":"2020"].idxmin(), soy.loc["2018":"2020"].min())
    facts["soy_2020_12"] = soy.loc["2020-12"]
    facts["soy_mean_2016_2017"] = round(soy.loc["2016-01":"2017-12"].mean(), 1)
    out["tw-soy"] = {
        "type": "line",
        "title": "Price of soybeans",
        "subtitle": "US dollars per metric ton, monthly average, 2016 to 2020",
        "note": [
            "The World Bank's soybean price is that of US soybeans delivered to Rotterdam, a world price rather than the price a farmer in the Midwest got.",
            f"The price averaged ${soy.loc['2016-01':'2017-12'].mean():.0f} a ton in 2016 and 2017, was ${soy.loc['2018-04']:.0f} in April 2018 and ${soy.loc['2018-09']:.0f} in September 2018.",
        ],
        "source": PINK,
        "x": list(soy.index),
        "series": [{"name": "Soybeans", "data": values(soy, 1)}],
        "format": "price",
        "markers": [
            {"x": "2018-07", "label": "China's tariff"},
            {"x": "2020-01", "label": "Phase one"},
        ],
    }

    # 4. then and now: China's exports to the world against what the United States bought from it
    exports = economics.get_exports("China", usd=True)["China"].astype(float)
    exports.index = exports.index.astype(str)
    exports = exports.loc["2015":"2025"]
    us_imports = yearly["Imports"].copy()
    us_imports.index = us_imports.index.astype(str)
    us_imports = us_imports.loc["2015":"2025"]
    index = pd.DataFrame({
        "World": exports / exports.loc["2017"] * 100,
        "US": us_imports / us_imports.loc["2017"] * 100,
    })
    facts["china_exports_bn"] = (exports / 1000).round(0).to_dict()
    facts["china_exports_2025_vs_2018"] = round(exports.loc["2025"] / exports.loc["2018"] - 1, 4)
    facts["us_imports_2025_vs_2018"] = round(us_imports.loc["2025"] / us_imports.loc["2018"] - 1, 4)
    lower = yearly["Imports"][yearly["Imports"] < yearly.loc[2025, "Imports"]]
    facts["last_year_imports_below_2025"] = int(lower.index.max()) if len(lower) else None
    facts["index"] = index.round(1).to_dict()
    facts["us_share_of_china_exports"] = (us_imports / exports * 1000).round(3).to_dict()
    out["tw-around"] = {
        "type": "line",
        "title": "China's exports and what the United States bought from China",
        "subtitle": "In US dollars, 2017 = 100, yearly, 2015 to 2025",
        "note": [
            f"China's exports are its sales of goods and services to the whole world: ${exports.loc['2018'] / 1e6:.1f} trillion in 2018 and ${exports.loc['2025'] / 1e6:.1f} trillion in 2025. US imports from China are goods only, as the US Census Bureau counts them: ${yearly.loc[2018, 'Imports']:.0f} billion in 2018 and ${yearly.loc[2025, 'Imports']:.0f} billion in 2025.",
            "Both are set to 100 in 2017, the last year before the tariffs, so the lines show how each grew or shrank from there, not how large they are.",
        ],
        "source": f"{GMD}; {CENSUS}",
        "x": list(index.index),
        "series": [
            {"name": "China's exports", "data": values(index["World"], 1)},
            {"name": "US imports from China", "data": values(index["US"], 1)},
        ],
        "format": "count",
        "markers": [
            {"x": "2018", "label": "Tariffs"},
            {"x": "2025", "label": "2025 tariffs"},
        ],
    }

    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str, ensure_ascii=False))


if __name__ == "__main__":
    main()
