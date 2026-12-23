"""Charts of the article gold-real-yields (Tested on data): gold against real yields, 2003 to 2025.

Run with the ftenv python; writes only assets/data/article-charts/gold-real-yields.json.
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

OUT = Path(__file__).resolve().parents[2] / "assets/data/article-charts/gold-real-yields.json"
SOURCE_TREASURY = "U.S. Department of the Treasury, real par yield curve; data to 31 December 2025"
SOURCE_US = "U.S. Department of the Treasury, real par yield curve; World Bank, Commodity Price Data; Robert Shiller, US stock market data; data to 31 December 2025"

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

daily = economics.get_real_yield_curve(period="daily")
real_yields = daily.groupby(daily.index.asfreq("M")).mean()
gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
gold_gbp = economics.get_commodity_prices(commodity="Gold", currency="GBP", deflate_with="United Kingdom")["Gold"].astype(float)
gold_eur = economics.get_commodity_prices(commodity="Gold", currency="EUR", deflate_with="Euro Area")["Gold"].astype(float)
prices = economics.get_shiller_stock_market_data()["Consumer Price Index"].astype(float)

# the gold price in dollars of December 2025
real_gold = (gold / prices * prices.loc["2025-12"]).dropna()

us = pd.DataFrame({"Real yield": real_yields[("United States", "10Y")], "Gold": real_gold}).dropna().loc["2003-01":"2025-12"]
us["Log gold"] = np.log(us["Gold"])

# the relationship of 2003 to 2021: log real gold price on the real yield (in percent)
fit_window = us.loc[:"2021-12"]
model = sm.OLS(fit_window["Log gold"], sm.add_constant(fit_window["Real yield"] * 100)).fit()
us["Fitted"] = np.exp(model.predict(sm.add_constant(us["Real yield"] * 100)))

changes = us[["Real yield", "Log gold"]].diff().dropna()
rolling_changes = changes["Real yield"].rolling(36).corr(changes["Log gold"]).dropna()


def months(index):
    return [str(p) for p in index]


def r(values, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in values]


charts = {}

charts["gry-yield"] = {
    "type": "line",
    "title": "US 10-year real yield",
    "subtitle": "Yield of 10-year Treasury Inflation-Protected Securities, monthly average, January 2003 to December 2025",
    "x": months(us.index),
    "series": [{"name": "10-year real yield", "data": r(us["Real yield"])}],
    "format": "percent",
    "markers": [
        {"x": "2008-11", "label": "Lehman aftermath"},
        {"x": "2013-06", "label": "Taper tantrum"},
        {"x": "2020-03", "label": "Pandemic"},
        {"x": "2022-03", "label": "Fed starts hiking"},
    ],
    "source": SOURCE_TREASURY,
    "note": [
        "The yield is the Treasury's par yield of a 10-year TIPS, the return a buyer earns on top of US consumer price inflation if the bond is held to the end. Daily values are averaged per month, to match the monthly average gold price.",
    ],
}

fit_part = us.loc[:"2021-12"]
charts["gry-fit"] = {
    "type": "line",
    "title": "Gold price after inflation and the price the real yield gave",
    "subtitle": "US dollars per troy ounce in prices of December 2025, monthly, January 2003 to December 2021",
    "x": months(fit_part.index),
    "series": [
        {"name": "Gold", "data": r(fit_part["Gold"], 0)},
        {"name": "From the real yield", "data": r(fit_part["Fitted"], 0)},
    ],
    "format": "price",
    "markers": [{"x": "2013-06", "label": "Taper tantrum"}],
    "source": SOURCE_US,
    "note": [
        f"The price from the real yield comes from a regression of the logarithm of the gold price after inflation on the 10-year real yield, January 2003 to December 2021: each percentage point on the yield came with a gold price {abs(np.exp(model.params.iloc[1]) - 1):.0%} lower. The correlation of the two levels was {fit_part['Real yield'].corr(fit_part['Log gold']):.2f}, and {us.loc['2013-01':'2021-12', 'Real yield'].corr(us.loc['2013-01':'2021-12', 'Log gold']):.2f} from January 2013 to December 2021, after the period Erb and Harvey studied.",
        "Gold is the World Bank's monthly average price in US dollars, divided by the US consumer price index from Robert Shiller's data.",
    ],
}

ratio = us["Gold"] / us["Fitted"]
charts["gry-gap"] = {
    "type": "line",
    "title": "Gold price as a multiple of the price the real yield gave",
    "subtitle": "Gold price after inflation divided by the price from the 2003-2021 relationship with the 10-year real yield, monthly, January 2003 to December 2025",
    "x": months(us.index),
    "series": [{"name": "Gold / price from the real yield", "data": r(ratio, 2)}],
    "format": "multiple",
    "markers": [{"x": "2022-02", "label": "Russia's reserves frozen"}],
    "source": SOURCE_US,
    "note": [
        "A value of 1 means gold cost what the real yield gave in the relationship of January 2003 to December 2021. After 2021 the same relationship is carried forward with the real yield of each month, without being fitted again.",
        f"In December 2024 gold cost {ratio.loc['2024-12']:.1f} times the price from the real yield, and in December 2025 {ratio.loc['2025-12']:.1f} times.",
        "Fitted on other windows the relationship gives a different level: on January 2003 to December 2012 gold cost 4.2 times the fitted price in December 2025, on January 2013 to December 2021 3.3 times and on January 2008 to December 2021 3.1 times. The fall in 2022 that the fit implies ranges from about a third to about three fifths.",
    ],
}

# levels in three markets: rolling five-year correlation of the real yield and the gold price in local currency
markets = {
    "United States": (real_yields[("United States", "10Y")], real_gold),
    "United Kingdom": (real_yields[("United Kingdom", "10Y")], gold_gbp),
    "Germany": (real_yields[("Germany", "10Y")], gold_eur),
}
rolling_levels = {}
for name, (yields, price) in markets.items():
    both = pd.DataFrame({"y": yields, "g": np.log(price)}).dropna()
    rolling_levels[name] = both["y"].rolling(60).corr(both["g"])
levels = pd.DataFrame(rolling_levels).loc["1992-12":"2025-12"]
charts["gry-markets"] = {
    "type": "line",
    "title": "Correlation of the gold price and the 10-year real yield in three markets",
    "subtitle": "Correlation of monthly levels over the past five years, gold in local currency after inflation, December 1992 to December 2025",
    "x": months(levels.index),
    "series": [{"name": name, "data": r(levels[name], 2)} for name in levels.columns],
    "format": "ratio",
    "directLabels": False,
    "source": "U.S. Department of the Treasury; Bank of England; Deutsche Bundesbank; World Bank, Commodity Price Data; data to 31 December 2025",
    "note": [
        "Each point is the correlation of the monthly real yield and the logarithm of the gold price over the 60 months up to it: -1 means the two always moved in opposite directions, 0 that they had nothing to do with each other.",
        "United Kingdom: the Bank of England's 10-year real spot yield of index-linked gilts and gold in pounds after UK consumer price inflation (from 1988). Germany: the Bundesbank's 10-year real yield of inflation-linked federal securities (from 2014) and gold in euros after euro area inflation. United States: TIPS (from 2003) and gold after US inflation.",
    ],
}

charts["gry-changes"] = {
    "type": "line",
    "title": "Correlation of monthly changes in the gold price and the US 10-year real yield",
    "subtitle": f"Over the past three years, {rolling_changes.index[0].strftime('%B %Y')} to December 2025",
    "x": months(rolling_changes.index),
    "series": [{"name": "Correlation of monthly changes", "data": r(rolling_changes, 2)}],
    "format": "ratio",
    "markers": [{"x": "2022-02", "label": "Russia's reserves frozen"}],
    "source": SOURCE_US,
    "note": [
        "Each point is the correlation, over the 36 months up to it, of the monthly change in the 10-year real yield and the monthly change in the logarithm of the gold price after inflation.",
        f"Over all months, the correlation was {changes.loc[:'2021-12'].corr().iloc[0, 1]:.2f} from February 2003 to December 2021 and {changes.loc['2022-01':].corr().iloc[0, 1]:.2f} from January 2022 to December 2025. A rise of 0.1 percentage points in a month came with a gold price about 1% lower in both periods (regression t-values of -8.5 and -3.9, far from chance).",
    ],
}

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
print("slope", model.params.iloc[1], "R2", model.rsquared)
print(levels.resample("Y").last().round(2) if hasattr(levels, "resample") else levels[levels.index.month == 12].round(2))
print(ratio.loc[["2021-12", "2022-12", "2023-12", "2024-12", "2025-12"]].round(2))
