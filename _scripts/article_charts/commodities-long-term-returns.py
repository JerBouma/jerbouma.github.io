"""The charts of /articles/commodities-long-term-returns.

Writes assets/data/article-charts/commodities-long-term-returns.json and nothing else. The World Bank's commodity prices,
Shiller's data, the BIS policy rate and the prices from Yahoo Finance come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/commodities-long-term-returns.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "commodities-long-term-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

WORLD_BANK = "World Bank, Commodity Price Data (the Pink Sheet)"
SHILLER = "Robert Shiller, US stock market data"
BIS = "Bank for International Settlements, central bank policy rates"
FIRST, LAST = "1960-01", "2025-12"
NAMES = {
    "Crude oil average": "Crude oil", "Natural gas US": "Natural gas", "Cocoa": "Cocoa", "Coffee Arabica": "Coffee", "Soybeans": "Soybeans",
    "Soybean oil": "Soybean oil", "Soybean meal": "Soybean meal", "Maize": "Corn", "Wheat US HRW": "Wheat", "Sugar world": "Sugar",
    "Cotton A Index": "Cotton", "Orange": "Oranges", "Beef": "Beef", "Aluminum": "Aluminium", "Copper": "Copper", "Lead": "Lead", "Tin": "Tin",
    "Nickel": "Nickel", "Zinc": "Zinc", "Gold": "Gold", "Platinum": "Platinum", "Silver": "Silver",
}
FUNDS = {"USO": ("CL=F", "WTI oil"), "BNO": ("BZ=F", "Brent oil"), "UGA": ("RB=F", "Gasoline"), "UNG": ("NG=F", "Natural gas"),
         "CORN": ("ZC=F", "Corn"), "WEAT": ("ZW=F", "Wheat"), "SOYB": ("ZS=F", "Soybeans"), "CPER": ("HG=F", "Copper")}
EDGES, LABELS = [-1, 0.02, 0.04, 0.06, 0.08, np.inf], ["Below 2%", "2-4%", "4-6%", "6-8%", "Above 8%"]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def r(value, digits: int = 4) -> float:
    return round(float(value), digits)


def per_year(x, a: str, b: str):
    years = int(b[:4]) - int(a[:4]) + (int(b[5:]) - int(a[5:])) / 12
    return (x.loc[b] / x.loc[a]) ** (1 / years) - 1


def rebalanced(prices: pd.DataFrame) -> pd.Series:
    """The value of an equally weighted basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    spot = economics.get_commodity_prices(commodity=list(NAMES), rounding=6)[list(NAMES)].astype(float).rename(columns=NAMES)
    shiller = economics.get_shiller_stock_market_data().astype(float)
    policy = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
    spot.index, shiller.index = spot.index.astype(str), shiller.index.astype(str)
    policy = policy.groupby(policy.index.astype(str).str[:7]).mean()
    prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
    before, discount = rate.shift(1), (1 + rate / 12) ** -119
    bond = (1 + ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)).cumprod()
    cash = (1 + policy.reindex(prices.index).shift(1) / 12).fillna(1).cumprod()

    # 1. prices since 1960, after inflation
    real = pd.DataFrame({
        "Commodities": rebalanced(spot) / prices,
        "Commodities, untouched": (spot / spot.iloc[0]).mean(axis=1) / prices,
        "Shares": shiller["Real Total Return Price"],
        "Government bonds": bond / prices,
        "Cash": cash / prices,
    }).loc[FIRST:LAST]
    real = real / real.iloc[0]
    single = per_year(spot.div(prices, axis=0).loc[FIRST:LAST], FIRST, LAST).sort_values(ascending=False)
    facts["single"] = single.round(4).to_dict() | {"median": r(single.median()), "above inflation": int((single > 0).sum()), "mean": r(single.mean())}
    facts["real per year"] = per_year(real, FIRST, LAST).round(4).to_dict()
    facts["real end"] = real.loc[LAST].round(2).to_dict()
    for a, b in ((FIRST, "1971-12"), ("1971-12", "1980-12"), ("1980-12", "2001-12"), ("2001-12", "2011-12"), ("2011-12", LAST)):
        facts[f"real {a} {b}"] = per_year(real, a, b).round(4).to_dict()
    facts["nominal basket"] = [r(per_year(rebalanced(spot), FIRST, LAST)), r(per_year((spot / spot.iloc[0]).mean(axis=1), FIRST, LAST)), r(per_year(prices, FIRST, LAST))]
    out["cas-spot"] = {
        "type": "tabs", "title": "Commodity prices after inflation",
        "subtitle": "US dollars deflated with US consumer prices, January 1960 to December 2025",
        "note": ["The 22 commodities are the ones with futures contracts that the World Bank prices in every month since 1960. Beef stands in for cattle and oranges for orange juice. The basket goes back to equal weights every December. The other one starts with equal weights and is never adjusted.",
                 "Commodity prices are prices only, with no storage costs taken off and no interest added. Shares include dividends. The official gold price was fixed until 1968."],
        "source": f"{WORLD_BANK}; {SHILLER}; data to December 2025",
        "tabs": [
            {"type": "bar", "label": "By commodity", "title": "Price change after inflation, per year", "x": list(single.index), "format": "percent", "cards": False, "series": [{"name": "Price after inflation", "data": values(single)}]},
            {"type": "line", "label": "Basket and shares", "title": "Value of $1 after inflation, log scale", "x": list(real.index), "format": "price", "log": True,
             "series": [{"name": n, "data": values(real[c], 3)} for c, n in {"Shares": "Shares", "Commodities": "Basket, rebalanced", "Commodities, untouched": "Basket, untouched"}.items()]},
        ],
    }

    # 2. the index of futures prices and the fund that follows it
    tickers = ["GSG", "^SPGSCI", "DBC", "SPY", "^IRX", *FUNDS, *[f for f, _ in FUNDS.values()]]
    toolkit = Toolkit(tickers, start_date="2006-06-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    daily = toolkit.get_historical_data(period="daily")["Adj Close"]
    daily.index = daily.index.astype(str)
    month = daily.ffill(limit=5).groupby(daily.index.str[:7]).last()
    bills = (1 + (month["^IRX"].shift(1) / 100 / 12).fillna(0)).cumprod()
    start = "2006-12"
    paths = pd.DataFrame({"Futures prices": month["^SPGSCI"], "With interest": month["^SPGSCI"] * bills, "Fund": month["GSG"]}).loc[start:LAST]
    paths = paths / paths.iloc[0] * 100

    def split(fund: pd.Series, index: pd.Series) -> pd.Series:
        return (1 + fund) / ((1 + index) * (1 + bills.loc[ends].pct_change().dropna())) - 1

    ends = [f"{y}-12" for y in range(2006, 2026)]
    years = month.loc[ends].pct_change().iloc[1:]
    roll = split(years["GSG"], years["^SPGSCI"])
    total = {c: per_year(month[c], start, LAST) for c in ("GSG", "^SPGSCI", "DBC", "SPY")} | {"bills": per_year(bills, start, LAST)}
    facts["gsci"] = {k: r(v) for k, v in total.items()} | {
        "end": paths.iloc[-1].round(1).to_dict(), "DBC total": r(month["DBC"][LAST] / month["DBC"][start] - 1), "SPY total": r(month["SPY"][LAST] / month["SPY"][start] - 1),
        "excess": r((1 + total["GSG"]) / (1 + total["bills"]) - 1), "roll and fee": r((1 + total["GSG"]) / (1 + total["^SPGSCI"]) / (1 + total["bills"]) - 1),
        "DBC excess": r((1 + total["DBC"]) / (1 + total["bills"]) - 1),
        "years negative": int((roll < 0).sum()), "roll": roll.round(3).to_dict(),
        "without the two worst": r(np.exp(np.log1p(roll.drop(roll.nsmallest(2).index)).mean()) - 1), "two worst": list(roll.nsmallest(2).index),
        "2007-2020": r(np.exp(np.log1p(roll.loc[:"2020-12"]).mean()) - 1), "2021-2025": r(np.exp(np.log1p(roll.loc["2021-12":]).mean()) - 1),
        "fund 2021-2025": r(per_year(month["GSG"], "2020-12", LAST)), "index 2021-2025": r(per_year(month["^SPGSCI"], "2020-12", LAST)), "SPY 2021-2025": r(per_year(month["SPY"], "2020-12", LAST)), "bills 2021-2025": r(per_year(bills, "2020-12", LAST)),
        "price inflation": r(per_year(prices, start, LAST)),
    }
    facts["years"] = years[["GSG", "^SPGSCI", "DBC", "SPY"]].round(3).to_dict("index")
    changes = month[["GSG", "DBC", "SPY", "^SPGSCI"]].loc[start:].pct_change().dropna()
    facts["monthly"] = {"corr with SPY": changes.corr()["SPY"].round(2).to_dict(), "vol": (changes.std() * 12**0.5).round(3).to_dict(), "vol 90/10": r((0.9 * changes["SPY"] + 0.1 * changes["GSG"]).std() * 12**0.5)}
    facts["falls"] = {f"{a} {b}": (month.loc[b] / month.loc[a] - 1)[["GSG", "DBC", "SPY"]].round(3).to_dict() for a, b in (("2007-10", "2009-02"), ("2019-12", "2020-03"), ("2021-12", "2022-12"))}
    out["cas-roll"] = {
        "type": "tabs", "title": "The S&P GSCI and the fund that follows it",
        "subtitle": "December 2006 to December 2025, month-end values",
        "note": ["The S&P GSCI spot index follows the prices of the futures contracts closest to delivery, without the gain or loss from replacing them. The fund is the iShares S&P GSCI Commodity-Indexed Trust (GSG), which follows the total return version of the same index. Interest is the three-month US Treasury bill.",
                 "The yearly difference is the fund's return divided by the index and the interest. It holds the roll, the fund's fee of 0.75% a year and small tracking differences."],
        "source": "Daily prices via Yahoo Finance, data to 31 December 2025",
        "tabs": [
            {"type": "line", "label": "Price and fund", "title": "Index and fund, December 2006 = 100", "x": list(paths.index), "format": "number", "series": [{"name": c, "data": values(paths[c], 2)} for c in paths]},
            {"type": "bar", "label": "The roll per year", "title": "Return of the fund beyond futures prices and interest, per year", "x": [d[:4] for d in roll.index], "format": "percent", "cards": False, "series": [{"name": "Roll and costs", "data": values(roll)}]},
        ],
    }

    # 3. funds in one commodity
    begin = "2011-12"
    rows = {}
    for fund, (future, name) in FUNDS.items():
        price, earned = per_year(month[future], begin, LAST), per_year(month[fund], begin, LAST)
        rows[name] = {"price": price, "fund": earned, "rest": (1 + earned) / (1 + price) / (1 + per_year(bills, begin, LAST)) - 1, "price total": month[future][LAST] / month[future][begin] - 1, "fund total": month[fund][LAST] / month[fund][begin] - 1}
    table = pd.DataFrame(rows).T.sort_values("rest", ascending=False)
    facts["funds"] = table.round(4).to_dict("index") | {"median rest": r(table["rest"].median()), "bills": r(per_year(bills, begin, LAST)), "corr price, fund": r(table["price"].corr(table["fund"]), 3), "R2 rest": r(table["rest"].corr(table["fund"]) ** 2, 3), "spread": [r(table["price"].max() - table["price"].min()), r(table["rest"].max() - table["rest"].min())]}
    out["cas-funds"] = {
        "type": "bar", "title": "Futures prices and funds in one commodity",
        "subtitle": "Average change per year, December 2011 to December 2025",
        "x": list(table.index), "format": "percent", "cards": False,
        "series": [{"name": "Futures price", "data": values(table["price"])}, {"name": "Fund", "data": values(table["fund"])}],
        "note": ["The funds are USO (WTI oil), BNO (Brent oil), UGA (gasoline), UNG (natural gas), CORN, WEAT, SOYB (soybeans) and CPER (copper), after fees. The futures price is that of the contract closest to delivery. The funds also earn interest on their cash.",
                 "The three crop funds and the copper fund spread their money over several delivery months. USO held only the nearest contract until the spring of 2020 and has spread it since. The period starts with the first December in which all eight funds existed."],
        "source": "Daily prices via Yahoo Finance, data to 31 December 2025",
    }

    # 4. inflation
    change = prices.pct_change(12)
    d = real[["Commodities", "Shares", "Government bonds"]].pct_change(12).dropna()
    d["inflation"], d["change"] = change, change - change.shift(12)
    d["group"] = pd.cut(d["inflation"], EDGES, right=False, labels=LABELS)
    assets = ["Commodities", "Shares", "Government bonds"]

    def direction(x: pd.DataFrame) -> pd.DataFrame:
        high, up = x["inflation"] >= 0.04, x["change"] > 0
        return pd.DataFrame({"Below 4%, falling": x[~high & ~up][assets].mean(), "Below 4%, rising": x[~high & up][assets].mean(), "Above 4%, falling": x[high & ~up][assets].mean(), "Above 4%, rising": x[high & up][assets].mean()}).T

    groups, ways = d.groupby("group", observed=False)[assets].mean(), direction(d)
    for name, x in (("all", d), ("to 1980", d.loc[:"1980-12"]), ("after 1980", d.loc["1981-12":])):
        facts[f"inflation {name}"] = {"groups": x.groupby("group", observed=False)[assets].mean().round(3).to_dict("index"), "n": x.groupby("group", observed=False).size().to_dict(), "direction": direction(x).round(3).to_dict("index"), "above 4%": x[x["inflation"] >= 0.04][assets].mean().round(3).to_dict(), "below 4%": x[x["inflation"] < 0.04][assets].mean().round(3).to_dict(),
                                      "R2 level": r(x["inflation"].corr(x["Commodities"]) ** 2, 3), "R2 change": r(x["change"].corr(x["Commodities"]) ** 2, 3), "shares": r(x["Shares"].corr(x["Commodities"]), 2), "rise share": r((x[(x["inflation"] >= 0.04) & (x["change"] > 0)]["Commodities"] > 0).mean(), 2)}
    poor = d["Shares"] <= d["Shares"].quantile(0.2)
    facts["worst fifth of shares"] = {"worst": d[poor][assets].mean().round(3).to_dict(), "rest": d[~poor][assets].mean().round(3).to_dict()}
    out["cas-inflation"] = {
        "type": "tabs", "title": "Returns after inflation by rate of inflation",
        "subtitle": "Average over 12 months, United States, grouped by inflation over the same 12 months, January 1960 to December 2025",
        "note": [f"There are {len(d)} windows of 12 months, one starting every month, so they overlap. Only {int((d['inflation'] >= 0.08).sum())} of them had inflation above 8%, and {int((d.loc[:'1980-12', 'inflation'] >= 0.08).sum())} of those ended before 1981.",
                 "Commodities are the prices of the basket with equal weights, without the result of rolling futures and without interest. Shares include dividends and government bonds are a ten-year bond rolled every month. Rising means higher than over the 12 months before."],
        "source": f"{WORLD_BANK}; {SHILLER}; data to December 2025",
        "tabs": [
            {"type": "bar", "label": "By level", "title": "By inflation over the same 12 months", "x": LABELS, "format": "percent", "cards": False, "series": [{"name": c, "data": values(groups[c])} for c in assets]},
            {"type": "bar", "label": "By direction", "title": "By level and direction of inflation", "x": list(ways.index), "format": "percent", "cards": False, "series": [{"name": c, "data": values(ways[c])} for c in assets]},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=None, default=str).replace('}, "', '},\n"'))
