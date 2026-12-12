"""The charts of /articles/purchasing-power-parity.

Writes assets/data/article-charts/purchasing-power-parity.json and nothing else. The yearly exchange rates and consumer
prices of the Global Macro Database come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/purchasing-power-parity.py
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

SLUG = "purchasing-power-parity"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Global Macro Database, exchange rates and consumer prices, data to 2024"
US = "United States"
MAJOR = ["United Kingdom", "Germany", "Japan", "Switzerland", "Sweden", "Norway", "Canada", "Australia", "New Zealand"]
RICH = [*MAJOR, "France", "Italy", "Spain", "Portugal", "Netherlands", "Belgium", "Austria", "Ireland", "Finland", "Denmark"]
HORIZONS = [1, 2, 3, 5, 10, 15, 20, 25, 30]
# the points with a name, and where it goes
LABELS = {"Argentina": "topleft", "Brazil": "left", "Angola": "right", "Peru": "right", "Uruguay": "right", "Chile": "left", "Ghana": "right", "Israel": "left", "Mexico": "right"}
CLOSE = {"Switzerland": "right", "Japan": "right", "Germany": "bottom", "Canada": "top", "Denmark": "right", "Australia": "right", "Spain": "right", "Portugal": "bottom", "India": "left", "Malaysia": "top", "Tunisia": "left"}


def r(value, digits: int = 4) -> float:
    return round(float(value), digits)


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def r2(x, y) -> float:
    return r(np.corrcoef(x, y)[0, 1] ** 2, 3)


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1900-01-01", end_date="2024-12-31")
    fx = economics.get_exchange_rates(period="yearly", rounding=20).astype(float)
    cpi = economics.get_consumer_price_index(period="yearly", rounding=20).astype(float)
    fx.index, cpi.index = fx.index.astype(str).astype(int), cpi.index.astype(str).astype(int)
    # in logs: the price of a dollar, consumer prices over those of the United States, and the value of the currency after prices
    rate = np.log(fx.where(fx > 0))
    prices = np.log(cpi.where(cpi > 0))
    prices = prices.sub(prices[US], axis=0)
    real = prices - rate

    for c in ("United Kingdom", "Japan", "Switzerland"):
        facts[c] = {"rate 1950, 2024": [r(np.exp(rate[c][y]), 4) for y in (1950, 2024)], "dollars": [r(np.exp(-rate[c][y]), 4) for y in (1950, 2024)],
                    "prices over US": r(np.exp(prices[c][2024] - prices[c][1950]), 3), "dollars by prices alone": r(np.exp(-rate[c][1950] - prices[c][2024] + prices[c][1950]), 3)}

    # 1. all currencies, 1950 to 2024
    full = real.loc[1950:2024].dropna(axis=1).drop(columns=[US, "Panama", "Puerto Rico"])
    everything = list(full.columns)
    currencies = [c for c in everything if full[c].diff().abs().max() < np.log(4)]
    inflation = (prices.loc[2024] - prices.loc[1950])[currencies]
    change = (rate.loc[2024] - rate.loc[1950])[currencies]
    allx = (prices.loc[2024] - prices.loc[1950])[everything], (rate.loc[2024] - rate.loc[1950])[everything]
    table = pd.DataFrame({"x": np.exp(inflation / 74) - 1, "y": np.exp(change / 74) - 1}).sort_values("x")
    close = table["x"].abs() < 0.03
    facts["all"] = {"n": len(table), "left out": sorted(set(everything) - set(currencies)), "R2": r2(inflation, change), "slope": r(np.polyfit(inflation, change, 1)[0], 2),
                    "within 3 points": [int(close.sum()), r2(inflation[close], change[close])], "nothing left out": [len(everything), r2(*allx)],
                    "median real change": r(np.exp((inflation - change).median()) - 1, 3), "rich": r(np.exp((inflation - change)[RICH].median()) - 1, 3),
                    "others": r(np.exp((inflation - change).drop(RICH).median()) - 1, 3), "median abs gap per year": r((table["x"] - table["y"]).abs().median(), 4), "largest": table.tail(6).round(3).to_dict("index")}
    def points(part: pd.DataFrame, named: dict) -> list:
        return [{"name": c, "x": r(part["x"][c]), "y": r(part["y"][c])} | ({"pos": named[c]} if c in named else {"label": False}) for c in part.index]

    left_out = len(everything) - len(currencies)
    axes = {"type": "scatter", "xname": "Inflation above US inflation", "yname": "Rise in the price of a dollar", "xformat": "percent", "yformat": "percent"}
    out["ppp-long"] = {
        "type": "tabs", "title": "Inflation and exchange rates against the United States",
        "subtitle": "Per year, 1950 to 2024",
        "note": ["Both axes are compound changes per year from the yearly average of 1950 to that of 2024. The line is where purchasing power parity puts every currency: the price of a dollar rises by the difference in inflation. Countries with a currency reform are measured in one currency throughout, and euro countries in euros.",
                 f"Left out are Panama and Puerto Rico, which use the dollar, and {left_out} countries where the rate after prices changes more than fourfold in a single year, such as Ecuador, which switched to the dollar, and Iran and Iraq, where the official rate was far from the market rate. With those {left_out} included the R² is {r2(*allx) * 100:.0f}% instead of {r2(inflation, change) * 100:.0f}%."],
        "source": SOURCE,
        "tabs": [
            axes | {"label": f"All {len(table)} currencies", "title": f"{len(table)} currencies", "points": points(table, LABELS), "curve": [[-0.02, -0.02], [0.6, 0.6]]},
            axes | {"label": "Inflation close to the US", "title": f"The {int(close.sum())} currencies within 3 points of US inflation", "points": points(table[close], CLOSE), "curve": [[-0.02, -0.02], [0.035, 0.035]]},
        ],
    }

    # 2. how much inflation explains, by horizon, since 1973
    def horizon(names: list, start: int = 1973, end: int = 2024, pairs: bool = False) -> pd.DataFrame:
        p, e = prices[names].copy(), rate[names].copy()
        if pairs:
            names = [*names, US]
            p[US], e[US] = 0.0, 0.0
            combos = [(a, b) for i, a in enumerate(names) for b in names[:i]]
            p, e = (pd.concat([z[a] - z[b] for a, b in combos], axis=1, keys=range(len(combos))) for z in (p, e))
        rows = {}
        for h in (h for h in HORIZONS if h <= (end - start) / 2 or (start, end) == (1973, 2024)):
            x, y = (z.diff(h).loc[start + h:end].to_numpy().ravel() for z in (p, e))
            rows[h] = {"R2": r2(x, y), "slope": r(np.polyfit(x, y, 1)[0], 2), "gap": r(np.median(np.exp(np.abs(y - x)) - 1), 4), "inflation": r(np.median(np.exp(np.abs(x)) - 1), 4),
                       "n": len(x), "error, no change": r(np.sqrt((y**2).mean())), "error, inflation": r(np.sqrt(((y - x) ** 2).mean()))}
        return pd.DataFrame(rows).T

    main = horizon(RICH)
    facts["horizon"] = main.to_dict("index")
    for name, z in (("from 1950", horizon(RICH, 1950)), ("nine", horizon(MAJOR)), ("pairs", horizon(RICH, pairs=True)), ("1973-1998", horizon(RICH, 1973, 1998)), ("1999-2024 nine", horizon(MAJOR, 1999))):
        facts["horizon " + name] = z["R2"].to_dict()
    years = [f"{h} year" + ("s" if h > 1 else "") for h in HORIZONS]
    out["ppp-horizon"] = {
        "type": "tabs", "title": "Inflation and exchange rates by length of period",
        "subtitle": "19 rich countries against the US dollar, all periods of each length between 1973 and 2024",
        "note": ["The R² is the share of the differences in exchange rate changes that goes with the differences in inflation. The median inflation gap is how far prices in the country and the United States moved apart. The median gap to parity is how far the exchange rate ended from where that inflation alone would have put it.",
                 "The periods overlap, so there are far fewer independent observations than periods: 51 years hold only two and a half periods of 20 years. The ten euro countries in the set share an exchange rate from 1999, but have their own inflation."],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Share explained", "title": "R² of inflation differences and exchange rate changes", "x": years, "format": "percent", "cards": False, "series": [{"name": "R²", "data": values(main["R2"])}]},
            {"type": "line", "label": "Gap to parity", "title": "Median inflation gap and gap to parity", "directLabels": False, "x": years, "format": "percent", "series": [{"name": "Inflation gap", "data": values(main["inflation"])}, {"name": "Gap to parity", "data": values(main["gap"])}]},
        ],
    }

    # 3. the value of three currencies after prices
    level = np.exp(real.loc[1973:2024, MAJOR])
    level = level / level.mean() * 100
    facts["level"] = {c: {"max": [int(level[c].idxmax()), r(level[c].max(), 0)], "min": [int(level[c].idxmin()), r(level[c].min(), 0)], "2024": r(level[c][2024], 0)} for c in MAJOR}
    facts["level years"] = level[["United Kingdom", "Japan", "Switzerland"]].loc[[1978, 1980, 1985, 1995, 2011, 2022]].round(0).to_dict("index")
    facts["distance"] = {"median abs": r((level / 100 - 1).abs().stack().median(), 3), "share of years over 20%": r(((level / 100 - 1).abs() > 0.2).stack().mean(), 3)}

    def half_life(names: list, start: int, end: int = 2024) -> list:
        z = real.loc[start:end, names]
        z = z - z.mean()
        x, y = z.iloc[:-1].to_numpy().ravel(), z.iloc[1:].to_numpy().ravel()
        rho = (x * y).sum() / (x**2).sum()
        return [r(rho, 3), r(np.log(0.5) / np.log(rho), 1)]

    facts["half-life"] = {"nine": half_life(MAJOR, 1973), "rich": half_life(RICH, 1973)} | {c: half_life([c], 1973) for c in ("United Kingdom", "Switzerland", "Japan")}
    out["ppp-real"] = {
        "type": "line", "title": "Three currencies against the dollar after prices",
        "subtitle": "Value in dollars adjusted for consumer prices in both countries, average of 1973 to 2024 = 100",
        "x": [str(y) for y in level.index], "format": "number",
        "series": [{"name": n, "data": values(level[c], 1)} for n, c in (("Pound", "United Kingdom"), ("Yen", "Japan"), ("Swiss franc", "Switzerland"))],
        "note": ["Yearly averages. Above 100 the currency buys more in the United States than it did on average over these 52 years, compared with what it buys at home. If purchasing power parity held every year, the lines would be flat.",
                 "The average runs to 2024, so nobody could have known it in an earlier year. The test in the next chart uses only the 20 years before."],
        "source": SOURCE,
    }

    # 4. what followed a cheap or expensive currency
    def follow(h: int, window: int = 20, names: list = MAJOR) -> pd.DataFrame:
        gap = (real[names] - real[names].rolling(window).mean()).loc[1973:2024 - h]
        parts = {"gap": gap, "real": real[names].shift(-h) - real[names], "currency": rate[names] - rate[names].shift(-h)}
        return pd.DataFrame({k: v.loc[gap.index].stack() for k, v in parts.items()}).dropna()

    edges = [-9, np.log(0.9), 0, np.log(1.1), np.log(1.2), 9]
    groups = ["Over 10% below", "0 to 10% below", "0 to 10% above", "10 to 20% above", "Over 20% above"]
    after = {}
    for h in (1, 5, 10):
        z = follow(h)
        by = z.groupby(pd.cut(z["gap"], edges, labels=groups), observed=False)["real"]
        after[h] = np.exp(by.mean()) - 1
        facts[f"after {h}"] = {"n": by.size().to_dict(), "mean": after[h].round(3).to_dict(), "slope": r(np.polyfit(z["gap"], z["real"], 1)[0], 2), "slope currency": r(np.polyfit(z["gap"], z["currency"], 1)[0], 2), "R2": r2(z["gap"], z["real"]),
                               "toward average": r((np.sign(z["gap"]) != np.sign(z["real"])).mean(), 3), "error no change": r(np.sqrt((z["currency"] ** 2).mean())), "error halfway": r(np.sqrt(((z["currency"] + z["gap"] / 2) ** 2).mean())), "n all": len(z)}
    for w in (10, 30):
        z = follow(5, w)
        facts[f"after 5, window {w}"] = [r(np.polyfit(z["gap"], z["real"], 1)[0], 2), r2(z["gap"], z["real"]), r((np.sign(z["gap"]) != np.sign(z["real"])).mean(), 2)]
    z = follow(5, 20, RICH)
    facts["after 5, rich"] = [r(np.polyfit(z["gap"], z["real"], 1)[0], 2), r2(z["gap"], z["real"])]

    # the same test among the ten currencies, so without the dollar's own swings
    ten = real[[*MAJOR, US]]
    gap = ten - ten.rolling(20).mean()
    ranks = ["Cheapest two", "3rd and 4th", "5th and 6th", "7th and 8th", "Most expensive two"]
    within = {}
    for h in (1, 5, 10):
        own = gap.sub(gap.mean(axis=1), axis=0).loc[1973:2024 - h]
        later = ten.shift(-h) - ten
        later = later.sub(later.mean(axis=1), axis=0).loc[1973:2024 - h]
        place = ((own.rank(axis=1) - 1) // 2).astype(int)
        within[h] = pd.Series({ranks[k]: np.exp(later.where(place == k).stack().mean()) - 1 for k in range(5)})
        facts[f"within {h}"] = {"mean": within[h].round(3).to_dict(), "slope": r(np.polyfit(own.to_numpy().ravel(), later.to_numpy().ravel(), 1)[0], 2), "R2": r2(own.to_numpy().ravel(), later.to_numpy().ravel()), "n": own.size}
    cheap = gap[MAJOR].mean(axis=1).loc[1973:2019]
    facts["dollar years"] = {"share of variance common": r(1 - (gap[MAJOR].sub(gap[MAJOR].mean(axis=1), axis=0).loc[1973:2019] ** 2).to_numpy().sum() / (gap[MAJOR].loc[1973:2019] ** 2).to_numpy().sum(), 2),
                             "cheapest years": cheap.nsmallest(6).round(2).to_dict(), "below 10% count by year": (gap[MAJOR].loc[1973:2019] < np.log(0.9)).sum(axis=1).pipe(lambda s: s[s > 0]).to_dict()}
    out["ppp-after"] = {
        "type": "tabs", "title": "What cheap and expensive currencies did next",
        "subtitle": "Average change after inflation, starting years 1973 to 2023 for one year and 1973 to 2019 for five",
        "note": ["The first tab compares the value of each of nine currencies in dollars, after prices, with its own average over the 20 years to that moment. The nine are the pound, the German mark (later the euro), the yen, the Swiss franc, the Swedish and Norwegian krona, and the Canadian, Australian and New Zealand dollars.",
                 "The second tab ranks the nine and the US dollar on that gap each year and measures the change after inflation against the average of all ten. The five-year periods overlap, so the number of independent cases is small."],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Against the dollar", "title": "By distance from the 20-year average, against the dollar", "x": groups, "format": "percent", "cards": False, "series": [{"name": "Next year", "data": values(after[1])}, {"name": "Next five years", "data": values(after[5])}]},
            {"type": "bar", "label": "Among ten currencies", "title": "By rank among ten currencies, against their average", "x": ranks, "format": "percent", "cards": False, "series": [{"name": "Next year", "data": values(within[1])}, {"name": "Next five years", "data": values(within[5])}]},
        ],
    }

    # the base year: where prices alone would have put the yen in 2024
    yen = np.exp(rate["Japan"] + prices["Japan"][2024] - prices["Japan"])
    facts["yen parity 2024 by base"] = {y: r(yen[y], 0) for y in (1950, 1960, 1973, 1980, 1985, 1990, 1995, 2000, 2010)} | {"average 1973-2024": r(np.exp(rate["Japan"][2024] + real["Japan"][2024] - np.log(np.exp(real["Japan"].loc[1973:2024]).mean())), 0)}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for key, value in facts.items():
        print(key, json.dumps(value, default=str))
