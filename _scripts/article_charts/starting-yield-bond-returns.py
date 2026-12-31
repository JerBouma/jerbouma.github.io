"""The charts of /articles/starting-yield-bond-returns.

Writes assets/data/article-charts/starting-yield-bond-returns.json and nothing else. Shiller's data, the OECD
yields, the BIS consumer prices and the Macrohistory Database come through the Finance Toolkit without a key; the
Macrohistory Database needs its non-commercial licence accepted.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/starting-yield-bond-returns.py

The bond is a 10-year government bond bought at par at the December yield, sold a year later at the next December's
yield with nine years left, and replaced by a new 10-year bond: a bond fund that keeps its maturity at ten years.
Coupons are paid twice a year. The return over the next ten years is the yearly average of ten such years.
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "starting-yield-bond-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Robert Shiller, US stock market data (monthly), data to 31 December 2025"
SOURCE_OECD = ("OECD, long-term interest rates (monthly); Bank for International Settlements, consumer prices; "
               "data to 31 December 2025")
BOND = ("The bond is a 10-year US government bond bought at par at the December yield, sold a year later with nine "
        "years left and replaced by a new one, as a bond fund that keeps its maturity at ten years would do. "
        "Coupons twice a year, no costs or taxes.")


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


def pct(series, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def charts():
    out, facts = {}, {}

    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
    shiller.index = shiller.index.astype(str)
    december = shiller[shiller.index.str.endswith("-12")]
    december.index = december.index.str[:4].astype(int)
    level, prices = december["Long Interest Rate"], december["Consumer Price Index"]

    returns = pd.Series({year: one_year(level[year - 1], level[year]) for year in level.index[1:]})
    rows = {}
    for start in level.index:
        if start + 10 > level.index[-1]:
            break
        nominal = (1 + returns.loc[start + 1:start + 10]).prod() ** 0.1 - 1
        inflation = (prices[start + 10] / prices[start]) ** 0.1 - 1
        rows[start] = {"Yield": level[start], "Return": nominal, "Inflation": inflation,
                       "Real": (1 + nominal) / (1 + inflation) - 1, "Rise": level[start + 10] - level[start]}
    decades = pd.DataFrame(rows).T
    decades["Miss"] = decades["Return"] - decades["Yield"]
    years = [str(y) for y in decades.index]

    # 1. yield at purchase against the return over the next ten years
    out["syb-us"] = {
        "type": "line",
        "title": "Yield of a 10-year US government bond and its return over the next ten years",
        "subtitle": "Per year, by year of purchase, 1871 to 2015",
        "x": years,
        "series": [{"name": "Yield at purchase", "data": pct(decades["Yield"])},
                   {"name": "Return, next ten years", "data": pct(decades["Return"])}],
        "format": "percent",
        "xname": "Year of purchase",
        "markers": [{"x": "1940", "label": "2% yield"}, {"x": "1981", "label": "Peak yield"}],
        "note": [BOND + " The yield is that of December of the year of purchase, the return the average per year over the ten years after it.",
                 "The return comes from the same yields as the yield at purchase, so part of the match is bond arithmetic. "
                 "Before 1953 Shiller's long rate is a yearly yield on long government bonds, filled in between Januaries, "
                 "which makes the misses before then look smaller than they were.",
                 "The ten-year periods overlap: the 145 years of purchase hold about 14 separate decades. "
                 f"The correlation between the two lines is {decades['Yield'].corr(decades['Return']):.2f}."],
        "source": SOURCE,
    }
    facts["corr"] = round(decades["Yield"].corr(decades["Return"]), 3)
    facts["mean abs miss"] = round(decades["Miss"].abs().mean(), 4)
    facts["share within 1 pt"] = round((decades["Miss"].abs() < 0.01).mean(), 3)
    facts["share within 0.5 pt"] = round((decades["Miss"].abs() < 0.005).mean(), 3)
    facts["1940"] = decades.loc[1940].round(4).to_dict()
    facts["1981"] = decades.loc[1981].round(4).to_dict()
    facts["1940 real value after ten years"] = round((1 + decades.loc[1940, "Real"]) ** 10, 3)

    # 2. the misses, return minus yield
    middle = decades.loc[1965:1985]
    rest = decades.drop(middle.index)
    out["syb-miss"] = {
        "type": "bar",
        "title": "Return of a 10-year US government bond over the next ten years minus its yield at purchase",
        "subtitle": "Percentage points per year, years of purchase 1871 to 2015",
        "x": years,
        "series": [{"name": "Return minus yield at purchase", "data": pct(decades["Miss"])}],
        "format": "percent",
        "xname": "Year of purchase",
        "markers": [{"x": "1971", "label": "1971"}, {"x": "1976", "label": "1976"}],
        "note": [BOND,
                 f"Purchases from 1965 to 1985 missed the yield by {middle['Miss'].abs().mean() * 100:.1f} points a year on average, "
                 f"the others by {rest['Miss'].abs().mean() * 100:.1f}. Without the purchases of 1965 to 1985 the correlation "
                 f"between yield and return is {rest['Yield'].corr(rest['Return']):.2f}, against {decades['Yield'].corr(decades['Return']):.2f} with them.",
                 f"Held for twelve to fifteen years the miss is a little smaller still ({facts_miss_by_horizon(returns, level)}), "
                 "in line with Leibowitz, Bova and Kogelman (2014), who find that the return of a bond fund with a steady duration "
                 "converges to its starting yield over horizons of several years."],
        "source": SOURCE,
    }
    facts["miss 1965-85"] = round(middle["Miss"].abs().mean(), 4)
    facts["miss rest"] = round(rest["Miss"].abs().mean(), 4)
    facts["corr without 1965-85"] = round(rest["Yield"].corr(rest["Return"]), 3)
    facts["largest misses"] = decades["Miss"].abs().nlargest(6).index.tolist()
    facts["miss 1971, 1976"] = [round(decades.loc[1971, "Miss"], 4), round(decades.loc[1976, "Miss"], 4)]
    facts["rise 1971, 1976"] = [round(decades.loc[1971, "Rise"], 4), round(decades.loc[1976, "Rise"], 4)]
    below5 = decades[decades["Yield"] < 0.05]
    facts["below 5% purchases"] = len(below5)
    facts["below 5% miss"] = round(below5["Miss"].abs().mean(), 4)

    # 3. after inflation
    out["syb-real"] = {
        "type": "line",
        "title": "Yield of a 10-year US government bond and its return over the next ten years after inflation",
        "subtitle": "Per year after US consumer price inflation, by year of purchase, 1871 to 2015",
        "x": years,
        "series": [{"name": "Yield at purchase", "data": pct(decades["Yield"])},
                   {"name": "Return after inflation", "data": pct(decades["Real"])}],
        "format": "percent",
        "xname": "Year of purchase",
        "markers": [{"x": "1940", "label": "1940"}, {"x": "1971", "label": "1971"}],
        "note": [BOND + " Inflation is the change in Shiller's consumer price index from December to December.",
                 f"Of the {int((decades['Yield'] < 0.03).sum())} purchases at a yield below 3%, "
                 f"{int(((decades['Yield'] < 0.03) & (decades['Real'] < 0)).sum())} lost money after inflation over the next ten years. "
                 f"Of the {int(((decades['Yield'] >= 0.03) & (decades['Yield'] < 0.05)).sum())} purchases between 3% and 5%, "
                 f"{int(((decades['Yield'] >= 0.03) & (decades['Yield'] < 0.05) & (decades['Real'] < 0)).sum())} did."],
        "source": SOURCE,
    }
    for lo, hi in [(0, 0.03), (0.03, 0.05), (0.05, 0.08), (0.08, 1)]:
        band = decades[(decades["Yield"] >= lo) & (decades["Yield"] < hi)]
        facts[f"band {lo}-{hi}"] = {"n": len(band), "yield": round(band["Yield"].mean(), 4), "return": round(band["Return"].mean(), 4),
                                    "real": round(band["Real"].mean(), 4), "share real < 0": round((band["Real"] < 0).mean(), 3)}
    facts["1940s purchases"] = decades.loc[1940:1949, ["Yield", "Return", "Inflation", "Real"]].mean().round(4).to_dict()
    facts["corr yield inflation"] = round(decades["Yield"].corr(decades["Inflation"]), 3)

    # 4. other countries: the purchases of December 2015, and the long history of the Macrohistory Database
    fixedincome = FixedIncome(start_date="2015-01-01", end_date="2025-12-31")
    oecd = fixedincome.get_government_bond_yield(period="monthly", rounding=8).astype(float)
    oecd.index = oecd.index.astype(str)
    oecd = oecd[oecd.index.str.endswith("-12")].drop(columns=["Euro Area", "EA20"], errors="ignore")
    oecd.index = oecd.index.str[:4].astype(int)
    world = Economics(start_date="2015-01-01", end_date="2025-12-31")
    cpi = world.get_consumer_price_index(period="monthly", rounding=8).astype(float)
    cpi.index = cpi.index.astype(str)
    cpi = cpi[cpi.index.str.endswith("-12")]
    cpi.index = cpi.index.str[:4].astype(int)
    points = {}
    for country in oecd.columns:
        path = oecd[country].loc[2015:2025]
        if path.isna().any() or len(path) < 11 or country not in cpi or pd.isna(cpi[country].get(2015)) or pd.isna(cpi[country].get(2025)):
            continue
        nominal = np.prod([1 + one_year(path[y - 1], path[y]) for y in range(2016, 2026)]) ** 0.1 - 1
        inflation = (cpi[country][2025] / cpi[country][2015]) ** 0.1 - 1
        points[country] = {"Yield": path[2015], "Return": nominal, "Real": (1 + nominal) / (1 + inflation) - 1}
    countries = pd.DataFrame(points).T.sort_values("Yield")
    show = {"United States", "Switzerland", "Germany", "South Africa", "Brazil", "India"}

    def scatter(column, label, yname):
        return {
            "type": "scatter", "label": label,
            "title": "Yield of 10-year government bonds in December 2015 and their return over the next ten years",
            "xname": "Yield in December 2015", "yname": yname, "xformat": "percent", "yformat": "percent",
            "highlight": list(countries.index).index("United States"),
            "points": [{"name": c, "x": round(float(r["Yield"]), 4), "y": round(float(r[column]), 4),
                        **({"pos": "bottom"} if c == "Germany" else {}), **({} if c in show else {"label": False})} for c, r in countries.iterrows()],
        }

    out["syb-countries"] = {
        "type": "tabs",
        "title": "Yield of 10-year government bonds in December 2015 and their return over the next ten years",
        "subtitle": f"{len(countries)} countries, average return per year from December 2015 to December 2025 in local currency",
        "tabs": [scatter("Return", "Before inflation", "Return per year"),
                 scatter("Real", "After inflation", "Return per year after inflation")],
        "note": ["Each country's bond is a 10-year government bond at the OECD's December yield, renewed every year as in the US "
                 "charts. Inflation is the change in the BIS consumer price index from December 2015 to December 2025.",
                 "All countries bought in the same month, so they share one decade: the low rates of the late 2010s and "
                 "the inflation of 2021 and 2022."],
        "source": SOURCE_OECD,
    }
    facts["countries"] = len(countries)
    facts["countries corr"] = round(countries["Yield"].corr(countries["Return"]), 3)
    facts["countries median miss"] = round((countries["Return"] - countries["Yield"]).abs().median(), 4)
    facts["countries real < 0"] = int((countries["Real"] < 0).sum())
    facts["countries below 2% yield"] = int((countries["Yield"] < 0.02).sum())
    facts["countries below 2% real < 0"] = int(((countries["Yield"] < 0.02) & (countries["Real"] < 0)).sum())
    facts["countries below 2% nominal < 0"] = int(((countries["Yield"] < 0.02) & (countries["Return"] < 0)).sum())
    facts["countries 2015"] = countries.round(4).to_dict(orient="index")

    # the long history: 16 countries, purchases 1870 to 2010, Macrohistory bond returns and GMDB yields
    history = Economics(start_date="1860-01-01", end_date="2025-12-31")
    bonds = history.get_long_run_asset_returns(asset_class="bonds", accept_licence=True, rounding=8).astype(float)
    real_bonds = history.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True, rounding=8).astype(float)
    long_rate = history.get_long_term_interest_rate(period="yearly", gmdb_source=True, rounding=8).astype(float)
    for frame in (bonds, real_bonds, long_rate):
        frame.index = frame.index.astype(str).astype(int)
    rows = []
    for country in bonds.columns:
        for start in range(1870, 2011):
            window, real_window = bonds[country].loc[start + 1:start + 10], real_bonds[country].loc[start + 1:start + 10]
            if window.count() < 10 or real_window.count() < 10 or pd.isna(long_rate[country].get(start)):
                continue
            rows.append({"Country": country, "Start": start, "Yield": long_rate[country][start],
                         "Return": (1 + window).prod() ** 0.1 - 1, "Real": (1 + real_window).prod() ** 0.1 - 1})
    jst = pd.DataFrame(rows)
    low = jst[jst["Yield"] < 0.03]
    facts["jst purchases"] = len(jst)
    facts["jst corr nominal"] = round(jst["Yield"].corr(jst["Return"]), 3)
    facts["jst corr real"] = round(jst["Yield"].corr(jst["Real"]), 3)
    facts["jst low n"] = len(low)
    facts["jst low median real"] = round(low["Real"].median(), 4)
    facts["jst low share real < 0"] = round((low["Real"] < 0).mean(), 3)
    facts["jst other share real < 0"] = round((jst[jst["Yield"] >= 0.03]["Real"] < 0).mean(), 3)
    facts["jst low by country"] = low.groupby("Country")["Real"].agg(["size", "mean"]).round(4).to_dict(orient="index")

    # 5. the purchase of December 2020, five years in
    path = pd.Series({2020: 100.0})
    for year in range(2021, 2026):
        path[year] = path[year - 1] * (1 + one_year(level[year - 1], level[year]))
    real_path = path / (prices.loc[2020:2025] / prices[2020])
    promise = 100 * (1 + level[2020]) ** (path.index - 2020)
    out["syb-2020"] = {
        "type": "line",
        "title": "Value of $100 put in a 10-year US government bond in December 2020",
        "subtitle": "Value in December, coupons reinvested, 2020 to 2025",
        "x": [str(y) for y in path.index],
        "series": [{"name": "At the 2020 yield", "data": [round(float(v), 1) for v in promise]},
                   {"name": "Bond", "data": [round(float(v), 1) for v in path]},
                   {"name": "After inflation", "data": [round(float(v), 1) for v in real_path]}],
        "format": "price",
        "note": [BOND,
                 "The line at the 2020 yield grows by the December 2020 yield every year, which is what the bond would have "
                 "earned if yields had stayed where they were."],
        "source": SOURCE,
    }
    facts["2020 yield"] = round(level[2020], 4)
    facts["2020 path"] = [round(float(v), 1) for v in path]
    facts["2020 real path"] = [round(float(v), 1) for v in real_path]
    facts["2025 yield"] = round(level[2025], 4)
    facts["2015 purchase"] = decades.loc[2015].round(4).to_dict()
    return out, facts


def facts_miss_by_horizon(returns, level):
    text = []
    for horizon in (10, 12, 15):
        misses = []
        for start in level.index:
            if start + horizon > level.index[-1]:
                break
            misses.append(abs((1 + returns.loc[start + 1:start + horizon]).prod() ** (1 / horizon) - 1 - level[start]))
        text.append(f"{horizon} years {np.mean(misses) * 100:.2f} points")
    return ", ".join(text)


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
