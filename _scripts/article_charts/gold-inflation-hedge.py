"""The charts of /articles/gold-inflation-hedge.

Writes assets/data/article-charts/gold-inflation-hedge.json and nothing else. The World Bank's commodity prices,
Shiller's data, the BIS policy and exchange rates and the consumer prices come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gold-inflation-hedge.py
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

SLUG = "gold-inflation-hedge"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GOLD = "World Bank, Commodity Price Data (the Pink Sheet)"
SHILLER = "Robert Shiller, US stock market data"
BIS = "Bank for International Settlements"
TO = "data to December 2025"
FIRST, LAST = "1971-08", "2025-12"
DECADES = {"1972-79": ("1971-12", "1979-12"), "1980-89": ("1979-12", "1989-12"), "1990-99": ("1989-12", "1999-12"),
           "2000-09": ("1999-12", "2009-12"), "2010-19": ("2009-12", "2019-12"), "2020-25": ("2019-12", "2025-12")}
EDGES, LABELS = [-1, 0.02, 0.04, 0.06, 0.08, np.inf], ["Below 2%", "2-4%", "4-6%", "6-8%", "Above 8%"]
CURRENCIES = {
    "Australia": "AUD", "Canada": "CAD", "Chile": "CLP", "Colombia": "COP", "Denmark": "DKK", "Egypt": "EGP", "Hungary": "HUF",
    "Iceland": "ISK", "India": "INR", "Indonesia": "IDR", "Israel": "ILS", "Japan": "JPY", "Kenya": "KES", "Malaysia": "MYR",
    "Mexico": "MXN", "New Zealand": "NZD", "Nigeria": "NGN", "Norway": "NOK", "Pakistan": "PKR", "Philippines": "PHP",
    "Poland": "PLN", "Singapore": "SGD", "South Africa": "ZAR", "South Korea": "KRW", "Sweden": "SEK", "Switzerland": "CHF",
    "Thailand": "THB", "Turkey": "TRY", "United Kingdom": "GBP", "United States": "USD",
}
NAMED = {"Turkey": "left", "Poland": "bottom", "Mexico": "top", "Nigeria": "top", "Colombia": "right",
         "Kenya": "bottom", "Hungary": "bottom", "South Africa": "top", "India": "top", "Japan": "top"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def r(value, digits: int = 4) -> float:
    return round(float(value), digits)


def years(a: str, b: str) -> float:
    return int(b[:4]) - int(a[:4]) + (int(b[5:]) - int(a[5:])) / 12


def per_year(x, a: str, b: str):
    return (x.loc[b] / x.loc[a]) ** (1 / years(a, b)) - 1


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
    shiller = economics.get_shiller_stock_market_data().astype(float)
    policy = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
    gold.index, shiller.index = gold.index.astype(str), shiller.index.astype(str)
    policy = policy.groupby(policy.index.astype(str).str[:7]).mean()

    # what $1 became in each asset, in dollars of the day
    prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
    before, discount = rate.shift(1), (1 + rate / 12) ** -119
    wealth = pd.DataFrame({
        "Gold": gold,
        "Shares": shiller["Real Total Return Price"] * prices,
        "Government bonds": (1 + ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)).cumprod(),
        "Cash": (1 + policy.reindex(prices.index).shift(1) / 12).fillna(1).cumprod(),
    }).loc[FIRST:LAST]
    prices = prices.loc[FIRST:LAST]
    real = wealth.div(prices, axis=0)

    # 1. decades
    table = pd.DataFrame({name: per_year(real, a, b) for name, (a, b) in DECADES.items()}).T
    nominal = pd.Series({name: per_year(gold, a, b) for name, (a, b) in DECADES.items()})
    inflation = pd.Series({name: per_year(prices, a, b) for name, (a, b) in DECADES.items()})
    facts["decades"] = table.assign(inflation=inflation, nominal=nominal).round(4).to_dict("index")
    out["ghi-decades"] = {
        "type": "tabs", "title": "Gold and inflation by decade",
        "subtitle": "Average change per year, United States, December 1971 to December 2025",
        "note": ["Each period runs from the December before its first year to the December of its last year, with monthly average prices. The last one has six years.",
                 "Shares are the S&P Composite with dividends reinvested, government bonds a ten-year bond bought at par and rolled every month, and cash the federal funds rate compounded monthly. Gold pays no income and no storage costs are taken off."],
        "source": f"{GOLD}; {SHILLER}; {BIS}, central bank policy rates; {TO}",
        "tabs": [
            {"type": "bar", "label": "Gold and prices", "title": "Gold price and consumer prices, per year", "x": list(DECADES), "format": "percent",
             "series": [{"name": "Gold price", "data": values(nominal)}, {"name": "Consumer prices", "data": values(inflation)}]},
            {"type": "bar", "label": "Against other assets", "title": "Return after inflation, per year", "x": list(DECADES), "format": "percent",
             "series": [{"name": c, "data": values(table[c])} for c in table]},
        ],
    }
    facts["starts"] = {a: {**per_year(real, a, LAST).round(4).to_dict(), "inflation": r(per_year(prices, a, LAST))} for a in (FIRST, "1971-12", "1974-12", "1979-12", "1980-01", "1980-12", "1999-12")}
    facts["1971-08 to 1980-12"] = per_year(real, FIRST, "1980-12").round(4).to_dict()
    in_2025 = real["Gold"] * prices[LAST]
    facts["real price"] = {m: r(in_2025[m], 0) for m in (FIRST, "1974-12", "1980-01", "2001-04", "2011-09", "2012-03", "2022-03", "2012-12", "2022-12", LAST)} | {"low": in_2025.idxmin(), "high": in_2025.idxmax(), "low after 1980": in_2025.loc["1980":].idxmin()}

    # 2. 12-month windows by the inflation in them
    # inflation a year earlier needs prices from before August 1971
    all_prices = shiller["Consumer Price Index"]
    change = all_prices.pct_change(12)
    d = pd.DataFrame({"inflation": change, "change": change - change.shift(12), "real": real["Gold"].pct_change(12), "nominal": gold.pct_change(12)}).dropna(subset=["real"])
    d["group"] = pd.cut(d["inflation"], EDGES, right=False, labels=LABELS)
    early, late = d.loc[:"1980-12"], d.loc["1981-12":]
    cells, groups = {}, {}
    for name, x in (("1971 to 1980", early), ("1980 to 2025", late), ("all", d)):
        groups[name] = x.groupby("group", observed=False)["real"].mean()
        high, up = x["inflation"] >= 0.04, x["change"] > 0
        cells[name] = {"Below 4%": x.loc[~high, "real"].mean(), "Above 4%, falling": x.loc[high & ~up, "real"].mean(), "Above 4%, rising": x.loc[high & up, "real"].mean()}
        facts[f"windows {name}"] = {
            "groups": groups[name].round(4).to_dict(), "n": x.groupby("group", observed=False).size().to_dict(), "direction": {k: r(v) for k, v in cells[name].items()},
            "n direction": [int((~high).sum()), int((high & ~up).sum()), int((high & up).sum())], "below and above 4%": [r(x.loc[~high, "real"].mean()), r(x.loc[high, "real"].mean())],
            "share ahead above 4%": r((x.loc[high, "real"] > 0).mean(), 3), "R2 level": r(x["inflation"].corr(x["real"]) ** 2, 3), "R2 change": r(x["change"].corr(x["real"]) ** 2, 3), "windows": len(x)}
    names = ["1971 to 1980", "1980 to 2025"]
    out["ghi-groups"] = {
        "type": "tabs", "title": "Return on gold after inflation by rate of inflation",
        "subtitle": "Average change of the gold price after US inflation over 12 months, grouped by inflation over the same 12 months",
        "note": [f"The first period has {len(early)} windows ending August 1972 to December 1980, the second {len(late)} windows ending December 1981 to December 2025. Windows that contain parts of both are left out. They start every month and overlap.",
                 "Inflation was never below 2% in the first period. In the second it was above 8% in only 9 windows. Rising means higher than over the 12 months before."],
        "source": f"{GOLD}; {SHILLER} (consumer prices); {TO}",
        "tabs": [
            {"type": "bar", "label": "By level", "title": "By inflation over the same 12 months", "x": LABELS, "format": "percent", "series": [{"name": n, "data": values(groups[n])} for n in names]},
            {"type": "bar", "label": "By direction", "title": "By level and direction of inflation", "x": list(cells["all"]), "format": "percent", "cards": False, "series": [{"name": n, "data": values(cells[n].values())} for n in names]},
        ],
    }
    late_high = late[late["inflation"] >= 0.04]["real"]
    spells = (pd.Series(late.index, late.index).map(lambda m: int(m[:4]) * 12 + int(m[5:]))[late_high.index].diff() != 1).cumsum()
    facts["spells above 4% since 1981"] = [(g.index[0], g.index[-1], len(g), r(g.mean(), 3)) for _, g in late_high.groupby(spells)]
    logs = np.log(pd.DataFrame({"gold": gold.loc[FIRST:], "prices": prices})).diff(12).dropna()
    facts["share of variance of 12-month change from real price"] = r((logs["gold"] - logs["prices"]).cov(logs["gold"]) / logs["gold"].var(), 3)
    facts["volatility"] = (wealth.pct_change().std() * 12**0.5).round(3).to_dict() | {"prices": r(prices.pct_change().std() * 12**0.5, 3)}

    # 3. holding periods
    ahead = pd.DataFrame({n: (real / real.shift(12 * n) > 1).where(real.shift(12 * n).notna()).astype(float).mean() for n in range(1, 31)}).T
    facts["ahead"] = ahead.loc[[1, 5, 10, 15, 20, 25, 30]].round(3).to_dict("index")
    spread = {n: (real["Gold"] / real["Gold"].shift(12 * n)) ** (1 / n) - 1 for n in (1, 10, 20, 30)}
    facts["spread"] = {n: (s.idxmin(), r(s.min()), s.idxmax(), r(s.max()), int(s.notna().sum())) for n, s in spread.items()}
    out["ghi-horizon"] = {
        "type": "line", "title": "Share of holding periods that beat inflation",
        "subtitle": "Share of periods with a positive return after inflation, by length in years, periods starting every month, United States, August 1971 to December 2025",
        "xname": "Years", "x": [str(n) for n in ahead.index], "format": "percent",
        "series": [{"name": c, "data": values(ahead[c])} for c in ahead],
        "note": ["Long periods overlap almost completely: the data has fewer than three separate periods of 20 years. All of the 30-year periods start between August 1971 and December 1995."],
        "source": f"{GOLD}; {SHILLER}; {BIS}, central bank policy rates; {TO}",
    }

    # 4. the real price and the ten years after it
    position = in_2025.index.get_indexer([m for m in in_2025.index if m.endswith("-12") and m <= "2015-12"])
    pairs = pd.DataFrame({"price": in_2025.iloc[position].values, "next": [(in_2025.iloc[p + 120] / in_2025.iloc[p]) ** 0.1 - 1 for p in position]}, index=[in_2025.index[p][:4] for p in position])
    facts["pairs"] = {"n": len(pairs), "R2 log": r(np.log(pairs["price"]).corr(pairs["next"]) ** 2, 3), "R2 without 1971-72": r(np.log(pairs["price"].iloc[2:]).corr(pairs["next"].iloc[2:]) ** 2, 3),
                      "median price": r(pairs["price"].median(), 0), "below median": r(pairs.loc[pairs["price"] < pairs["price"].median(), "next"].mean()), "above median": r(pairs.loc[pairs["price"] >= pairs["price"].median(), "next"].mean()),
                      "above 1500": pairs[pairs["price"] > 1500].round(3).to_dict("index"), "below 800": pairs[pairs["price"] < 800].round(3).to_dict("index")}
    month = np.log(in_2025)
    facts["all months R2"] = r(month.corr((month.shift(-120) - month) / 10) ** 2, 3)
    facts["per year between"] = {f"{a} to {b}": r(per_year(in_2025, a, b)) for a, b in (("2012-03", "2022-03"), ("2012-12", "2022-12"), ("1980-01", "1990-01"), ("2012-03", "2025-12"))}
    out["ghi-price"] = {
        "type": "tabs", "title": "Gold price after inflation",
        "subtitle": "US dollars of December 2025 per troy ounce, deflated with US consumer prices, August 1971 to December 2025",
        "note": ["The second tab has one point for each December from 1971 to 2015, the last one with ten years of data after it. Ten-year returns of neighbouring points share nine years, so the 45 points hold little more than four separate observations."],
        "source": f"{GOLD}; {SHILLER} (consumer prices); {TO}",
        "tabs": [
            {"type": "line", "label": "Price", "title": "Monthly average price in dollars of December 2025", "x": list(in_2025.index), "format": "number", "area": True, "series": [{"name": "Gold", "data": values(in_2025, 0)}]},
            {"type": "scatter", "label": "The next ten years", "title": "Price in December and the return after inflation over the next ten years", "xname": "Price in dollars of December 2025", "yname": "Return per year", "xformat": "number", "yformat": "percent",
             "labels": False, "lines": [{"axis": "y", "value": 0}], "points": [{"name": f"December {y}", "x": r(p, 0), "y": r(n)} for y, p, n in pairs.itertuples()]},
        ],
    }

    # 5. other countries, with averages of a year
    levels = economics.get_consumer_price_index(countries=list(CURRENCIES), period="yearly", rounding=None).astype(float)
    levels.index = levels.index.astype(str).astype(int)
    rows = {}
    for country, currency in CURRENCIES.items():
        local = economics.get_commodity_prices(commodity="Gold", currency=currency, rounding=12)["Gold"].astype(float)
        local = local.groupby(local.index.astype(str).str[:4]).mean()
        rise, cpi = (local["2025"] / local["1980"]) ** (1 / 45) - 1, (levels.loc[2025, country] / levels.loc[1980, country]) ** (1 / 45) - 1
        rows[country] = {"inflation": cpi, "gold": rise, "real": (1 + rise) / (1 + cpi) - 1}
    world = pd.DataFrame(rows).T.sort_values("inflation")
    facts["world"] = world.round(4).to_dict("index")
    facts["world summary"] = {"corr inflation, gold": r(world["inflation"].corr(world["gold"]), 3), "corr inflation, real": r(world["inflation"].corr(world["real"]), 3), "slope": r(np.polyfit(world["inflation"], world["gold"], 1)[0], 3), "median real": r(world["real"].median()), "n": len(world), "0 to 2.6%": int(world["real"].between(0, 0.027).sum()), "below 0": list(world.index[world["real"] < 0])}
    out["ghi-countries"] = {
        "type": "scatter", "title": "Inflation and the gold price in 30 countries",
        "subtitle": "Average change per year from 1980 to 2025, gold in each country's own currency; on the line both rose at the same rate",
        "xname": "Consumer prices", "yname": "Gold price", "xformat": "percent", "yformat": "percent", "curve": [[0, 0], [0.38, 0.38]],
        "points": [{"name": c, "x": r(w["inflation"]), "y": r(w["gold"]), **({"pos": NAMED[c]} if c in NAMED else {"label": False})} for c, w in world.iterrows()],
        "note": ["Gold is the average dollar price of each month converted at the average exchange rate of that month, averaged over the year. The exchange rates are the official ones. Where these were fixed at a rate nobody could trade at, as in Poland, Hungary and Nigeria around 1980, the result is less reliable.",
                 "Countries whose price index in 1980 rounds to zero after hyperinflation (Argentina, Brazil and Peru) are left out. Hover a point for its country."],
        "source": f"{GOLD}; {BIS}, US dollar exchange rates; Global Macro Database, consumer prices; data to 2025",
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=None, default=str).replace('}, "', '},\n"'))
