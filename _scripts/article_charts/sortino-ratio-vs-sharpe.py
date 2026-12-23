"""The charts of /articles/sortino-ratio-vs-sharpe.

Writes assets/data/article-charts/sortino-ratio-vs-sharpe.json and nothing else. Everything comes through the
Finance Toolkit (no API key needed for these datasets):

- Kenneth French's data library (`Toolkit.performance.get_fama_and_french_portfolios` and
  `Toolkit.performance.get_factor_returns`): the 49 value-weighted industry portfolios, the market, value (HML)
  and momentum (MOM) factors and the one-month Treasury bill, monthly, 1927 to 2025, and the regional factors of
  Europe, Japan and Asia Pacific ex Japan from 1991;
- Robert Shiller's monthly US stock market data (`Economics.get_shiller_stock_market_data`) for US shares and the
  ten-year Treasury yield, and the World Bank's monthly gold price (`Economics.get_commodity_prices`), 1972 to 2025.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sortino-ratio-vs-sharpe.py

Definitions (monthly returns, annualised with the square root of 12):
- Sharpe ratio = mean(R - Rf) / std(R - Rf)
- Sortino ratio = mean(R - Rf) / sqrt(mean(min(R - Rf, 0)^2)), the target is the bill rate and the downside
  deviation divides by all months (Sortino and Price 1994; the Toolkit's get_sortino_ratio)
- Calmar ratio = compound yearly total return / abs(maximum drawdown) over the same months (Young 1991 used
  36 months). The long-short factors get the bill rate added back for their total return.
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm, spearmanr

from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "sortino-ratio-vs-sharpe"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
FRENCH = "Kenneth R. French, Data Library (49 industry portfolios, Fama/French factors); data to 31 December 2025"
FRENCH_FACTORS = "Kenneth R. French, Data Library (Fama/French factors and momentum factor); data to 31 December 2025"
ASSETS = ("Robert Shiller, US stock market data (monthly); World Bank, commodity prices (gold); Kenneth R. French, "
          "Data Library (Treasury bill); data to 31 December 2025")

NAMES = {
    "Agric": "Agriculture", "Food": "Food", "Beer": "Beer and liquor", "Smoke": "Tobacco", "Toys": "Toys",
    "Fun": "Recreation", "Books": "Printing and publishing", "Hshld": "Consumer goods", "Clths": "Apparel",
    "MedEq": "Medical equipment", "Drugs": "Pharmaceuticals", "Chems": "Chemicals", "Txtls": "Textiles",
    "BldMt": "Building materials", "Cnstr": "Construction", "Steel": "Steel", "Mach": "Machinery",
    "ElcEq": "Electrical equipment", "Autos": "Automobiles", "Aero": "Aircraft", "Ships": "Shipbuilding",
    "Mines": "Metal mining", "Coal": "Coal", "Oil": "Oil and gas", "Util": "Utilities", "Telcm": "Telecoms",
    "BusSv": "Business services", "Hardw": "Computers", "Chips": "Electronic equipment", "LabEq": "Measuring equipment",
    "Boxes": "Shipping containers", "Trans": "Transportation", "Whlsl": "Wholesale", "Rtail": "Retail",
    "Meals": "Restaurants and hotels", "Banks": "Banking", "Insur": "Insurance", "RlEst": "Real estate",
    "Fin": "Trading", "Other": "Other",
}
LABELLED = {"Smoke": "left", "RlEst": None, "Coal": "top", "Beer": "top"}


def r(x, digits=3):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def sharpe(excess):
    return excess.mean() / excess.std() * np.sqrt(12)


def sortino(excess):
    return excess.mean() / np.sqrt((np.minimum(excess, 0) ** 2).mean()) * np.sqrt(12)


def even_sortino(sharpe_ratio):
    """The Sortino ratio of normally distributed monthly returns with the same Sharpe ratio (target = bill rate)."""
    k = sharpe_ratio / np.sqrt(12)
    return k / np.sqrt((k ** 2 + 1) * norm.cdf(-k) - k * norm.pdf(k)) * np.sqrt(12)


def against_even(excess):
    """How much higher (or lower) the Sortino ratio is than evenly spread returns with the same Sharpe ratio give."""
    return sortino(excess) / even_sortino(sharpe(excess)) - 1


def max_drawdown(returns):
    level = np.concatenate([[1.0], np.cumprod(1 + np.asarray(returns, dtype=float))])
    return (level / np.maximum.accumulate(level) - 1).min()


def calmar(returns):
    returns = np.asarray(returns, dtype=float)
    yearly = np.prod(1 + returns) ** (12 / len(returns)) - 1
    return yearly / abs(max_drawdown(returns))


toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly", rounding=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "HML", "MOM", "RF"], period="monthly", rounding=None)
all_columns = list(industries.columns)
industries = industries.loc["1927-01":"2025-12"].dropna(axis=1).astype(float)
factors = factors.loc["1927-01":"2025-12"].astype(float)
bill = factors["RF"]
excess = industries.sub(bill, axis=0)
print("industries with the full history:", industries.shape[1], "dropped:",
      sorted(set(all_columns) - set(industries.columns)))

# 1. the 40 industries on the three ratios, 1927 to 2025
table = pd.DataFrame({"sharpe": excess.apply(sharpe), "sortino": excess.apply(sortino), "calmar": industries.apply(calmar)})
table["multiple"] = table.sortino / table.sharpe
ranks = table.rank(ascending=False)
top = set(ranks.sharpe.nsmallest(10).index)
print("rank correlation Sharpe-Sortino", r(spearmanr(table.sharpe, table.sortino)[0]),
      "Sharpe-Calmar", r(spearmanr(table.sharpe, table.calmar)[0]))
print("largest move Sortino", (ranks.sharpe - ranks.sortino).abs().max(), (ranks.sharpe - ranks.sortino).abs().idxmax(),
      "Calmar", (ranks.sharpe - ranks.calmar).abs().max(), (ranks.sharpe - ranks.calmar).abs().idxmax())
print("top ten in common: Sortino", len(top & set(ranks.sortino.nsmallest(10).index)),
      "Calmar", len(top & set(ranks.calmar.nsmallest(10).index)))
print("Sortino as a multiple of Sharpe:", r(table.multiple.min(), 2), "to", r(table.multiple.max(), 2),
      "median", r(table.multiple.median(), 2))
gap = excess.apply(against_even)
print("Sortino against even returns with the same Sharpe:", r(gap.min()), "to", r(gap.max()), "median", r(gap.median()))
print("even-returns multiple at Sharpe 0, 0.45, 1:", [r(even_sortino(x) / x, 2) for x in (1e-6, 0.45, 1.0)])
print(table.sort_values("sharpe", ascending=False).round(3).head(6))

# three-year blocks: agreement within a block and how many of the top ten stayed in the next block
agree, stayed, previous = [], {"sharpe": [], "sortino": [], "calmar": []}, None
for start in range(1927, 2026, 3):
    block = slice(f"{start}-01", f"{start + 2}-12")
    current = pd.DataFrame({"sharpe": excess.loc[block].apply(sharpe), "sortino": excess.loc[block].apply(sortino),
                            "calmar": industries.loc[block].apply(calmar)})
    agree.append((spearmanr(current.sharpe, current.sortino)[0], spearmanr(current.sharpe, current.calmar)[0]))
    if previous is not None:
        for key in stayed:
            stayed[key].append(len(set(previous[key].nlargest(10).index) & set(current[key].nlargest(10).index)))
    previous = current
agree = np.array(agree)
print("three-year blocks, median rank correlation Sharpe-Sortino", r(np.median(agree[:, 0])),
      "Sharpe-Calmar", r(np.median(agree[:, 1])), "lowest", r(agree[:, 0].min()), r(agree[:, 1].min()))
print("of the top ten, still in the top ten three years later:", {k: r(np.mean(v), 2) for k, v in stayed.items()},
      "chance 2.5")

# asset classes, 1972 to 2025
economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
gold.index = pd.PeriodIndex(gold.index.astype(str), freq="M")
cpi = shiller["Consumer Price Index"]
inflation = cpi.pct_change()
rate = shiller["Long Interest Rate"]
half = rate / 2
assets = pd.DataFrame({
    "US shares": (shiller["Real Total Return Price"] * cpi).pct_change(),
    "10-year Treasuries": rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12,
    "Gold": gold.pct_change(),
}).loc["1972-01":"2025-12"]
assets["60/40 mix"] = 0.6 * assets["US shares"] + 0.4 * assets["10-year Treasuries"]
assets = assets[["US shares", "60/40 mix", "Gold", "10-year Treasuries"]]
asset_excess = assets.sub(bill.loc["1972-01":"2025-12"], axis=0)
real = (1 + assets).div(1 + inflation.loc["1972-01":"2025-12"], axis=0) - 1
asset_table = pd.DataFrame({
    "sharpe": asset_excess.apply(sharpe), "sortino": asset_excess.apply(sortino), "calmar": assets.apply(calmar),
    "drawdown": assets.apply(max_drawdown), "real calmar": real.apply(calmar), "real drawdown": real.apply(max_drawdown),
})
print(asset_table.round(3))

# 2. market, value and momentum, 1927 to 2025, and without July and August 1932
trio = pd.DataFrame({"Market": factors["Mkt-RF"], "Value": factors["HML"], "Momentum": factors["MOM"]})
without = trio.drop(pd.PeriodIndex(["1932-07", "1932-08"], freq="M"))
print("July-August 1932:", ((1 + trio.loc["1932-07":"1932-08"]).prod() - 1).round(3).to_dict())
for label, data in {"1927-2025": trio, "without Jul-Aug 1932": without, "1940-2025": trio.loc["1940-01":]}.items():
    print(label, {c: (r(sharpe(data[c]), 2), r(sortino(data[c]), 2), r(sortino(data[c]) / sharpe(data[c]), 2)) for c in data})

# 3. the same factors in other regions, 1991 to 2025
regions = {"United States, 1927 to 2025": {c: against_even(trio[c]) for c in trio}}
print("US 1927-2025 against even", {c: r(v) for c, v in regions["United States, 1927 to 2025"].items()})
for region, label in [("United States", "United States, 1991 to 2025"), ("Europe", "Europe"), ("Japan", "Japan"),
                      ("Asia Pacific ex Japan", "Asia Pacific ex Japan")]:
    data = toolkit.performance.get_factor_returns(["Mkt-RF", "HML", "MOM"], region=region, period="monthly", rounding=None)
    data = data.loc["1991-01":"2025-12"].astype(float).rename(columns={"Mkt-RF": "Market", "HML": "Value", "MOM": "Momentum"})
    regions[label] = {c: against_even(data[c]) for c in data}
    print(label, {c: (r(sharpe(data[c]), 2), r(sortino(data[c]), 2), r(regions[label][c])) for c in data})

# 4. the Calmar ratio of the US market over 36 months, and over longer records
market = factors["Mkt-RF"] + bill
rolling = market.rolling(36).apply(calmar, raw=True).dropna()
print("36-month Calmar: median", r(rolling.median(), 2), "below zero", r((rolling < 0).mean(), 3),
      "highest", r(rolling.max(), 2), rolling.idxmax(), "lowest", r(rolling.min(), 2), rolling.idxmin())
peak = rolling.idxmax()
window = market.loc[peak - 35:peak]
print("  that window's worst fall", r(max_drawdown(window)), "yearly return", r((1 + window).prod() ** (1 / 3) - 1))
for year in (1999, 2002, 2007, 2009, 2021):
    print("  36 months to December", year, r(rolling.loc[f"{year}-12"], 2))
for years in (3, 5, 10, 20, 50):
    values = [calmar(market.iloc[i:i + 12 * years].to_numpy()) for i in range(0, len(market) - 12 * years + 1, 12)]
    print(f"median Calmar over {years} years (start each January):", r(np.median(values), 2))
print("full record 1927-2025", r(calmar(market.to_numpy()), 2))

# --- chart specs
names = [NAMES[c] for c in table.index]


def points(xcol, ycol, frame, labels):
    out = []
    for code, row in frame.iterrows():
        point = {"name": labels(code), "x": r(row[xcol]), "y": r(row[ycol])}
        if code not in LABELLED:
            point["label"] = False
        elif LABELLED[code]:
            point["pos"] = LABELLED[code]
        out.append(point)
    return out


asset_points = [{"name": name, "x": r(row.sharpe), "y": r(row.sortino)} for name, row in asset_table.iterrows()]
charts = {
    "sct-rank": {
        "type": "tabs",
        "title": "Sharpe ratio against the Sortino and Calmar ratios",
        "source": "Kenneth R. French, Data Library (49 industry portfolios, Treasury bill); Robert Shiller, US stock market data; World Bank, commodity prices (gold); data to 31 December 2025",
        "note": [
            "Each point is one of Kenneth French's 49 US industry portfolios, value-weighted; the 40 with returns for every month from January 1927 to December 2025 are shown. The Sharpe ratio is the average monthly return above the one-month Treasury bill divided by the volatility of that excess return, the Sortino ratio the same average divided by the downside deviation (only the months below the bill rate count, divided by all months), both times the square root of 12. The Calmar ratio is the compound yearly return divided by the deepest fall from a previous high.",
            "The rank correlation of the 40 industries is 0.98 between Sharpe and Sortino and 0.97 between Sharpe and Calmar. The asset classes run from January 1972 to December 2025: US shares from Shiller's total return, a ten-year Treasury bought at par each month at Shiller's yield, the World Bank gold price and a 60/40 mix rebalanced monthly.",
        ],
        "tabs": [
            {
                "type": "scatter", "label": "Sharpe and Sortino",
                "title": "Sharpe ratio against the Sortino ratio",
                "subtitle": "40 US industry portfolios, monthly returns above Treasury bills, annualised, 1927 to 2025",
                "xname": "Sharpe ratio", "yname": "Sortino ratio", "xformat": "ratio", "yformat": "ratio",
                "points": points("sharpe", "sortino", table, lambda c: NAMES[c]),
            },
            {
                "type": "scatter", "label": "Sharpe and Calmar",
                "title": "Sharpe ratio against the Calmar ratio",
                "subtitle": "40 US industry portfolios, Calmar = yearly return / deepest fall, 1927 to 2025",
                "xname": "Sharpe ratio", "yname": "Calmar ratio", "xformat": "ratio", "yformat": "ratio",
                "points": points("sharpe", "calmar", table, lambda c: NAMES[c]),
            },
            {
                "type": "scatter", "label": "Asset classes",
                "title": "Sharpe ratio against the Sortino ratio",
                "subtitle": "US shares, 10-year Treasuries, gold and a 60/40 mix, monthly returns above Treasury bills, 1972 to 2025",
                "xname": "Sharpe ratio", "yname": "Sortino ratio", "xformat": "ratio", "yformat": "ratio",
                "points": asset_points,
            },
        ],
    },
    "sct-mom": {
        "type": "tabs",
        "title": "Sharpe and Sortino ratios of the market, value and momentum",
        "source": FRENCH_FACTORS,
        "note": [
            "Market is the US stock market above the one-month Treasury bill, value Fama and French's HML (cheap shares on book-to-market minus expensive ones) and momentum French's momentum factor (the shares with the highest return over the prior twelve months, skipping the last one, minus those with the lowest). All three are returns above a cash rate, so the ratios divide their average by their volatility (Sharpe) or by their downside deviation (Sortino), monthly and times the square root of 12.",
            "In July and August 1932, as shares rebounded from their Depression low, momentum lost 74% and value gained 82%. The second tab leaves out those two months.",
        ],
        "tabs": [],
    },
    "sct-reg": {
        "type": "bar",
        "title": "Sortino ratio against evenly spread returns with the same Sharpe ratio",
        "subtitle": "Market, value and momentum factors, % above or below, monthly, US 1927 to 2025 and four regions 1991 to 2025",
        "source": "Kenneth R. French, Data Library (regional Fama/French factors and momentum); data to 31 December 2025",
        "format": "percent",
        "x": [label.replace("United States, ", "US ").replace(" to ", "-") for label in regions],
        "series": [{"name": c, "data": [r(regions[reg][c], 4) for reg in regions]} for c in ["Market", "Value", "Momentum"]],
        "note": [
            "For each factor the Sortino ratio is set against the Sortino ratio that normally distributed monthly returns with the same Sharpe ratio would have (the downside deviation of a normal distribution below the bill rate). Those even returns give a Sortino ratio of about 1.4 times the Sharpe ratio at a Sharpe ratio near zero, 1.57 times at 0.45 and 1.8 times at 1. A bar below zero means the losses were larger than even returns would give, a bar above zero that the gains were.",
            "French's regional factors start in July 1990 (momentum in November 1990), so the regions are compared from January 1991. Europe, Japan and Asia Pacific ex Japan don't overlap. For the 40 US industries from 1927 the same measure runs from -5% to +11%.",
        ],
    },
    "sct-cal": {
        "type": "line",
        "title": "Calmar ratio of the US stock market over 36 months",
        "subtitle": "Compound yearly return / deepest fall within the same 36 months, monthly, 1929 to 2025",
        "source": "Kenneth R. French, Data Library (US market and one-month Treasury bill); data to 31 December 2025",
        "format": "ratio",
        "x": [str(p) for p in rolling.index],
        "series": [{"name": "Calmar ratio", "data": [r(v, 2) for v in rolling]}],
        "note": [
            "Terry Young's 1991 definition: the average yearly return over the last 36 months divided by the deepest fall from a high within those months. The market return is the US market above bills plus the bill rate, value-weighted, with dividends, before inflation.",
            f"The median over all windows is {rolling.median():.2f}, and {round((rolling < 0).mean() * 100)}% of the windows were below zero. Over ten-year records the median was 0.37, over the full 99 years 0.12.",
        ],
    },
}
for label, data in [("1927 to 2025", trio), ("Without July and August 1932", without)]:
    charts["sct-mom"]["tabs"].append({
        "type": "bar", "label": label, "format": "ratio",
        "title": "Sharpe and Sortino ratios of the market, value and momentum",
        "subtitle": "US factors, monthly returns above Treasury bills, annualised, " + ("1927 to 2025" if label == "1927 to 2025" else "1927 to 2025 without July and August 1932"),
        "x": ["Sharpe ratio", "Sortino ratio"],
        "series": [{"name": c, "data": [r(sharpe(data[c]), 2), r(sortino(data[c]), 2)]} for c in data],
    })

OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
print("wrote", OUTPUT)
