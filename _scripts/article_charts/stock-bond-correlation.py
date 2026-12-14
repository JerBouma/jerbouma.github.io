"""The charts of /articles/stock-bond-correlation.

Writes assets/data/article-charts/stock-bond-correlation.json and nothing else. Shiller's data, the OECD series,
the US Treasury real yields and the Macrohistory Database come through the Finance Toolkit without a key; the
month-end check on index prices uses FINANCIAL_MODELING_PREP_API_KEY when it is set.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stock-bond-correlation.py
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

SLUG = "stock-bond-correlation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2025"
SOURCE_REAL = "Robert Shiller, US stock market data; US Treasury par yield and real yield curves, data to December 2025"
SOURCE_OECD = "OECD, share prices and long-term interest rates (monthly), data to December 2025"
SOURCE_JST = "Jordà-Schularick-Taylor Macrohistory Database (release 6), CC BY-NC-SA 4.0, data to 2020"
BUILD = (
    "Shares are Shiller's total return price of the S&P Composite index, with dividends reinvested. The bond is a "
    "ten-year US government bond bought at par at the yield of the month, held for one month and sold at the next "
    "month's yield. Both returns are before inflation."
)
AVERAGES = "Share prices and yields are averages of the days in a month, so the returns differ from those between two month-ends."
PERIODS = {"1953 to 1965": ("1953-02", "1965-12"), "1966 to 1999": ("1966-01", "1999-12"),
           "2000 to 2021": ("2000-01", "2021-12"), "2022 to 2025": ("2022-01", "2025-12")}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def bond_returns(rate: pd.Series, years: int = 10) -> pd.Series:
    """Monthly return of a par bond of a fixed maturity, rolled every month."""
    before, left = rate.shift(1), 12 * years - 1
    discount = (1 + rate / 12) ** -left
    return (before / rate) * (1 - discount) + discount + before / 12 - 1


def short(period: str) -> str:
    return period.replace(" to ", "-")


def corr(frame, a="shares", b="bonds") -> float:
    return round(float(frame[a].corr(frame[b])), 4)


def interval(r: float, n: int) -> tuple:
    z, half = np.arctanh(r), 1.96 / np.sqrt(n - 3)
    return round(float(np.tanh(z - half)), 2), round(float(np.tanh(z + half)), 2)


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
    shiller.index = shiller.index.astype(str)
    prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
    returns = pd.DataFrame({"shares": (shiller["Real Total Return Price"] * prices).pct_change(), "bonds": bond_returns(rate),
                            "inflation": prices.pct_change(12)}).loc["1871-02":]
    monthly = returns.loc["1953-02":]

    # 1. the history
    rolling = monthly["shares"].rolling(60).corr(monthly["bonds"]).dropna()
    facts["whole"] = (corr(monthly), len(monthly))
    for name, (a, z) in PERIODS.items():
        x = monthly.loc[a:z]
        facts[name] = {"corr": corr(x), "95%": interval(corr(x), len(x)), "n": len(x), "inflation": round(float(x["inflation"].mean()), 4),
                       "vol": [round(float(x[c].std() * 12**0.5), 4) for c in ("shares", "bonds")]}
    facts["rolling"] = {"high": (rolling.idxmax(), rolling.max()), "low": (rolling.idxmin(), rolling.min()), "end": rolling.iloc[-1], "first": (rolling.index[0], rolling.iloc[0]),
                        "below 0 from-to": [m for m in rolling.index[1:] if rolling[m] * rolling.shift(1)[m] < 0]}
    for name, a, z in (("2022 and 2023", "2022-01", "2023-12"), ("2024 and 2025", "2024-01", "2025-12")):
        x = monthly.loc[a:z]
        facts[name] = {"corr": corr(x), "95%": interval(corr(x), len(x)), "n": len(x), "inflation": round(float(x["inflation"].mean()), 4)}
    later = rolling.shift(-60).dropna()
    facts["five years predicts next"] = {"corr": round(float(rolling[later.index].corr(later)), 2), "same sign": round(float((np.sign(rolling[later.index]) == np.sign(later)).mean()), 3),
                                         "mean absolute change": round(float((rolling[later.index] - later).abs().mean()), 2), "n": len(later)}
    wealth = pd.DataFrame({"shares": (1 + returns["shares"]).cumprod(), "bonds": (1 + returns["bonds"]).cumprod(), "prices": prices.loc["1871-02":]})
    by_year = wealth[wealth.index.str.endswith("-12")].pct_change().dropna()
    by_year.index = [m[:4] for m in by_year.index]
    rolling_years = by_year["shares"].rolling(20).corr(by_year["bonds"]).dropna()
    facts["yearly"] = {f"{a}-{z}": corr(by_year.loc[a:z]) for a, z in (("1872", "1913"), ("1872", "1952"), ("1953", "2025"), ("1872", "2025"))}
    facts["yearly rolling"] = {"max": (rolling_years.idxmax(), rolling_years.max()), "min": (rolling_years.idxmin(), rolling_years.min()), "end": rolling_years.iloc[-1],
                               "to 1952": (rolling_years.loc[:"1952"].min(), rolling_years.loc[:"1952"].max())}
    out["sbc-history"] = {
        "type": "tabs",
        "title": "Correlation between US shares and ten-year government bonds",
        "subtitle": "Correlation of total returns before inflation over the period that ends at each date, United States",
        "note": [BUILD, AVERAGES, "Before 1953 the bond yield is a yearly figure, so monthly correlations mean little in those years. The second tab uses calendar-year returns for that reason.",
                 "The 95% interval around the 0.36 of 2022 to 2025 is 0.08 to 0.58. For 2024 and 2025 alone it is -0.55 to 0.24."],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Monthly returns", "title": "Monthly returns, past five years, January 1958 to December 2025", "x": list(rolling.index),
             "series": [{"name": "Correlation", "data": values(rolling)}], "format": "ratio"},
            {"type": "line", "label": "Yearly returns", "title": "Calendar-year returns, past 20 years, 1891 to 2025", "x": list(rolling_years.index),
             "series": [{"name": "Correlation", "data": values(rolling_years)}], "format": "ratio"},
        ],
    }

    # 2. what the bond did when shares fell
    rows = {}
    for name, (a, z) in PERIODS.items():
        x = monthly.loc[a:z]
        worst = x[x["shares"] <= x["shares"].quantile(0.2)]
        rows[name] = {"worst": worst["bonds"].mean(), "all": x["bonds"].mean(), "shares": worst["shares"].mean(), "gain": (worst["bonds"] > 0).mean(), "n": len(worst)}
    falls = pd.DataFrame(rows).T
    facts["falls"] = falls.round(4).to_dict("index")
    out["sbc-falls"] = {
        "type": "tabs",
        "title": "Ten-year US government bonds in the worst months for shares",
        "subtitle": "The fifth of months with the lowest return on US shares in each period, returns before inflation, February 1953 to December 2025",
        "note": [BUILD, AVERAGES, "The last period has 48 months, so its worst fifth is ten months."],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Return", "title": "Average monthly return of the bond", "x": [short(n) for n in falls.index], "format": "percent",
             "series": [{"name": "Worst fifth of months for shares", "data": values(falls["worst"])}, {"name": "All months", "data": values(falls["all"])}]},
            {"type": "bar", "label": "Months with a gain", "title": "Share of the worst months in which the bond had a gain", "x": [short(n) for n in falls.index], "format": "percent", "cards": False,
             "series": [{"name": "Bond gained", "data": values(falls["gain"])}]},
        ],
    }

    # 3. inflation
    edges = [(-1, 0.02, "Below 2%"), (0.02, 0.03, "2% to 3%"), (0.03, 0.04, "3% to 4%"), (0.04, 0.06, "4% to 6%"), (0.06, 1, "Above 6%")]
    buckets = {name: monthly[(monthly["inflation"] >= a) & (monthly["inflation"] < z)] for a, z, name in edges}
    facts["by inflation"] = {k: (corr(v), len(v)) for k, v in buckets.items()}
    facts["below and above 3%"] = {name: {"below": (corr(x[x["inflation"] < 0.03]), int((x["inflation"] < 0.03).sum())), "above": (corr(x[x["inflation"] >= 0.03]), int((x["inflation"] >= 0.03).sum()))}
                                   for name, x in {"all": monthly, **{n: monthly.loc[a:z] for n, (a, z) in PERIODS.items()}}.items()}
    blocks = []
    for start in range(1956, 2026, 5):
        x = monthly.loc[f"{start}-01":f"{start + 4}-12"]
        blocks.append({"name": f"{start} to {start + 4}", "x": round(float(x["inflation"].mean()), 4), "y": corr(x)})
    table = pd.DataFrame(blocks)
    facts["five-year blocks"] = [dict(b) for b in blocks]
    facts["blocks R2"] = round(float(table["x"].corr(table["y"]) ** 2), 3)
    other = {}
    for first in range(1954, 1959):
        spans = [monthly.loc[f"{a}-01":f"{a + 4}-12"] for a in range(first, 2022, 5)]
        points = pd.DataFrame({"x": [x["inflation"].mean() for x in spans], "y": [corr(x) for x in spans]})
        other[first] = round(float(points["x"].corr(points["y"]) ** 2), 3)
    facts["blocks R2 by first year"] = other
    level, spread = monthly["inflation"].rolling(60).mean()[rolling.index], monthly["inflation"].rolling(60).std()[rolling.index]
    facts["R2 rolling"] = {"level": round(float(rolling.corr(level) ** 2), 3), "volatility": round(float(rolling.corr(spread) ** 2), 3)}
    for b in blocks:
        b["pos"] = {"1956 to 1960": "left", "1966 to 1970": "left", "2021 to 2025": "right", "1986 to 1990": "bottom", "2001 to 2005": "right", "2011 to 2015": "right", "2016 to 2020": "right"}.get(b["name"], "top")
        b["name"] = short(b["name"])
    out["sbc-inflation"] = {
        "type": "tabs",
        "title": "Correlation between US shares and bonds by rate of inflation",
        "subtitle": "Correlation of monthly returns before inflation, United States, consumer price inflation over 12 months, February 1953 to December 2025",
        "note": [BUILD, AVERAGES, "In the first tab every month is put in a group by the inflation of the 12 months up to it, and the correlation is taken over all months in the group. The groups have 125 to 276 months.",
                 "In the second tab average inflation explains 33% of the differences in correlation. With periods that start in another year it is between 24% and 49%."],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "By inflation", "title": "All months, grouped by inflation", "x": list(buckets), "format": "ratio", "cards": False,
             "series": [{"name": "Correlation", "data": [corr(v) for v in buckets.values()]}]},
            {"type": "scatter", "label": "Five-year periods", "title": "Fourteen periods of five years, 1956 to 2025", "xname": "Average inflation", "yname": "Correlation",
             "xformat": "percent", "yformat": "ratio", "points": blocks},
        ],
    }

    # 4. real yields and expected inflation
    recent = Economics(start_date="2002-12-01", end_date="2025-12-31")
    tenor = ("United States", "10Y")
    yields = pd.DataFrame({"Real yield": recent.get_real_yield_curve(countries="United States")[tenor],
                           "Expected inflation": recent.get_breakeven_inflation_expectations(countries="United States")[tenor]}).astype(float).dropna()
    yields["Nominal yield"] = yields.sum(axis=1)
    by_month = yields.groupby(yields.index.astype(str).str[:7]).mean()
    changes = by_month.diff().join(monthly["shares"]).dropna()
    parts = changes[["Real yield", "Expected inflation", "Nominal yield"]]
    for a, z in (("2003-02", "2008-08"), ("2008-09", "2021-12")):
        facts[f"parts corr {a} {z}"] = changes.loc[a:z].corr()["shares"].round(3).to_dict()
    for a, z in (("2003-02", "2021-12"), ("2022-01", "2025-12")):
        x = changes.loc[a:z]
        facts[f"parts {a} {z}"] = {"corr": x.corr()["shares"].round(4).to_dict(), "beta: bp per 1% fall or rise in shares": {c: round(float(x[c].cov(x["shares"]) / x["shares"].var() * 100), 3) for c in parts},
                                   "change in yield": {c: round(float(by_month[c][z] - by_month[c][{"2003-02": "2003-01", "2022-01": "2021-12"}[a]]), 4) for c in parts}, "n": len(x), "start": x.index[0]}
    rolled = pd.DataFrame({c: changes[c].rolling(36).corr(changes["shares"]) for c in ("Expected inflation", "Real yield")}).dropna()
    facts["parts rolling"] = {"first": (rolled.index[0], rolled.iloc[0].to_dict()), "end": rolled.iloc[-1].to_dict(), "min": rolled.min().to_dict(), "argmin": rolled.idxmin().to_dict()}
    out["sbc-parts"] = {
        "type": "line",
        "title": "US shares against the two parts of the ten-year yield",
        "subtitle": "Correlation of the monthly return of US shares with the monthly change in each part, past 36 months, January 2006 to December 2025",
        "x": list(rolled.index),
        "series": [{"name": c, "data": values(rolled[c])} for c in rolled],
        "format": "ratio",
        "note": ["The real yield is the yield on ten-year inflation-linked Treasury bonds. Expected inflation is the ordinary ten-year yield minus that real yield, which also holds a premium for inflation risk and for the lower liquidity of linkers.",
                 "Bond prices move against yields. A positive correlation with a yield means that the bond gained in the months in which shares fell."],
        "source": SOURCE_REAL,
    }

    # 5. other markets
    world = Economics(start_date="1960-01-01", end_date="2025-12-31")
    chosen = ["Australia", "Canada", "France", "Germany", "Ireland", "Netherlands", "New Zealand", "South Africa", "Switzerland", "United Kingdom", "United States"]
    share_prices, long_rates, cpi = world.get_share_prices(countries=chosen, period="monthly"), world.get_long_term_interest_rate(countries=chosen, period="monthly"), world.get_consumer_price_index(countries=chosen, period="monthly")
    for frame in (share_prices, long_rates, cpi):
        frame.index = frame.index.astype(str)
    spans = {"1971 to 1999": ("1971-02", "1999-12"), "2000 to 2021": PERIODS["2000 to 2021"], "2022 to 2025": PERIODS["2022 to 2025"]}
    market_rows, cpi_rows = {}, {}
    for country in chosen:
        x = pd.DataFrame({"shares": share_prices[country].astype(float).pct_change(), "bonds": bond_returns(long_rates[country].astype(float))}).dropna()
        market_rows[country] = {n: corr(x.loc[a:z]) for n, (a, z) in spans.items()}
        c = cpi[country].astype(float).dropna()
        cpi_rows[country] = {n: round(float((c.loc[:z].iloc[-1] / c.loc[:a].iloc[-1]) ** (12 / (pd.Period(c.loc[:z].index[-1], "M") - pd.Period(c.loc[:a].index[-1], "M")).n) - 1), 4) if len(c.loc[:a]) else None for n, (a, z) in spans.items()}
        facts.setdefault("market n", {})[country] = {n: len(x.loc[a:z]) for n, (a, z) in spans.items()}
    markets = pd.DataFrame(market_rows).T.sort_values("2000 to 2021")
    facts["markets"], facts["market inflation"] = markets.to_dict("index"), cpi_rows
    facts["market medians"] = {"corr": markets.median().round(3).to_dict(), "inflation": pd.DataFrame(cpi_rows).T.astype(float).median().round(4).to_dict()}
    history = Economics(start_date="1870-01-01", end_date="2020-12-31")
    equity, bonds, equity_real = (history.get_long_run_asset_returns(asset_class=a, real=r, accept_licence=True).astype(float) for a, r in (("equity", False), ("bonds", False), ("equity", True)))
    eras = {"1871 to 1913": (1871, 1913), "1914 to 1945": (1914, 1945), "1946 to 1965": (1946, 1965), "1966 to 1999": (1966, 1999), "2000 to 2020": (2000, 2020)}
    era_rows = {}
    for name, (a, z) in eras.items():
        each, inflation, drop = {}, [], 0
        for country in equity:
            pair = pd.DataFrame({"s": equity[country], "b": bonds[country], "i": (1 + equity[country]) / (1 + equity_real[country]) - 1})
            pair.index = [int(str(y)[:4]) for y in pair.index]
            pair = pair.loc[a:z].dropna()
            calm = pair[pair["i"].abs() < 0.5]
            drop += len(pair) - len(calm)
            if len(calm) >= 10:
                each[country] = calm["s"].corr(calm["b"])
            inflation += list(calm["i"])
        each = pd.Series(each)
        era_rows[name] = {"average": each.mean(), "median": each.median(), "positive": int((each > 0).sum()), "markets": len(each), "median inflation": float(np.median(inflation)), "dropped": drop, "US": each.get("United States")}
    facts["eras"] = {k: {a: round(float(b), 3) for a, b in v.items()} for k, v in era_rows.items()}
    out["sbc-markets"] = {
        "type": "tabs",
        "title": "Correlation between shares and government bonds in other markets",
        "subtitle": "Domestic shares and ten-year government bonds, returns in local currency before inflation, to December 2025 (monthly) and 2020 (yearly)",
        "note": ["First tab: OECD share prices (without dividends) and long-term interest rates, both averages of a month, with the bond calculated from the rate as for the United States. These are the eleven markets with both series from January 1971 or earlier.",
                 "Second tab: calendar-year returns from the Macrohistory Database, one correlation per country and period, averaged over the countries with at least ten years of data in that period. Years in which prices rose by more than 50% are left out, because in those years the currency moves both returns."],
        "source": f"{SOURCE_OECD}; {SOURCE_JST}",
        "tabs": [
            {"type": "bar", "label": "Eleven markets", "title": "Monthly returns, February 1971 to December 2025", "x": list(markets.index), "format": "ratio",
             "series": [{"name": c, "data": values(markets[c])} for c in markets]},
            {"type": "bar", "label": "Since 1871", "title": "Yearly returns, average over up to 16 markets, 1871 to 2020", "x": ["1871-1913", "1914-45", "1946-65", "1966-99", "2000-20"], "format": "ratio", "cards": False,
             "series": [{"name": "Average correlation", "data": values([v["average"] for v in era_rows.values()])}]},
        ],
    }

    # what the correlation does to a 60/40 portfolio, at the volatilities of 2000 to 2021
    x = monthly.loc["2000-01":"2021-12"]
    s, b = x["shares"].std() * 12**0.5, x["bonds"].std() * 12**0.5
    facts["60/40 volatility"] = {r: round(float(np.sqrt(0.36 * s**2 + 0.16 * b**2 + 0.48 * r * s * b)), 4) for r in (corr(x), 0, facts["1966 to 1999"]["corr"], facts["2022 to 2025"]["corr"])}

    # month-end and daily closes
    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
    if key:
        toolkit = Toolkit(["^GSPC", "^TNX"], api_key=key, start_date="1962-01-01", end_date="2025-12-31", progress_bar=False)
        close = toolkit.get_historical_data()["Close"][["^GSPC", "^TNX"]].dropna()
        close.index = close.index.astype(str)
        last = close.groupby(close.index.str[:7]).last()
        ends = pd.DataFrame({"shares": last["^GSPC"].pct_change(), "bonds": bond_returns(last["^TNX"] / 100)}).dropna()
        days = pd.DataFrame({"shares": close["^GSPC"].pct_change(), "bonds": -close["^TNX"].diff()}).dropna()
        facts["closes"] = {"first": close.index[0], "month-end": {n: (corr(ends.loc[a:z]), len(ends.loc[a:z])) for n, (a, z) in PERIODS.items()},
                           "daily": {n: (corr(days.loc[a:f"{z}-31"]), len(days.loc[a:f"{z}-31"])) for n, (a, z) in PERIODS.items()}}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
