"""The charts of /articles/sixty-forty-portfolio.

Writes assets/data/article-charts/sixty-forty-portfolio.json and nothing else. Shiller's data and the
Macrohistory Database come through the Finance Toolkit without a key; the Macrohistory Database needs
its non-commercial licence accepted.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sixty-forty-portfolio.py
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

SLUG = "sixty-forty-portfolio"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2024"
SOURCE_JST = "Jordà-Schularick-Taylor Macrohistory Database (release 6), CC BY-NC-SA 4.0, data to 2020"
BUILD = (
    "Shares are Shiller's total return price of the S&P Composite index, with dividends reinvested. The bond is a "
    "ten-year US government bond bought at par at the yield of the month, held for one month and sold at the next "
    "month's yield. The 60/40 portfolio is brought back to its mix every month. No costs or taxes."
)
AVERAGES = (
    "Shiller's prices are averages of the daily closes in a month, so the returns differ from those between two "
    "month-ends. The bond yield is a yearly series before 1953, which makes bonds look calmer in those years than they were."
)


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def bond_returns(rate: pd.Series, years: int = 10) -> pd.Series:
    """Monthly return of a par bond of a fixed maturity, rolled every month."""
    before, left = rate.shift(1), 12 * years - 1
    discount = (1 + rate / 12) ** -left
    return ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)


def yearly(index) -> float:
    return round(float((index.iloc[-1] / index.iloc[0]) ** (12 / (len(index) - 1)) - 1), 4)


def drawdown(index: pd.Series) -> pd.Series:
    return index / index.cummax() - 1


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1870-01-01", end_date="2024-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2024-12"]
    shiller.index = shiller.index.astype(str)
    prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
    deflator = prices / prices.iloc[0]
    shares = (shiller["Real Total Return Price"] * prices).pct_change().fillna(0)
    bonds = bond_returns(rate)

    def build(weight=0.6, bond=bonds):
        return (1 + weight * shares + (1 - weight) * bond).cumprod()

    nominal = pd.DataFrame({"US shares": build(1), "60/40": build(), "Ten-year bonds": build(0)})
    real = nominal.div(deflator, axis=0)

    # 1. the record
    periods = {"all": ("1871-01", "2024-12"), "to 1959": ("1871-01", "1959-12"), "from 1960": ("1959-12", "2024-12"),
               "to 1981": ("1871-01", "1981-12"), "1981-2021": ("1981-12", "2021-12"), "1926-1993 nominal": ("1925-12", "1993-12")}
    for name, (a, z) in periods.items():
        facts[f"yearly return, {name}"] = {c: yearly((nominal if "nominal" in name else real).loc[a:z, c]) for c in real}
    facts["volatility"] = {c: round(float(real[c].pct_change().std() * 12**0.5), 4) for c in real}
    facts["end value"] = real.iloc[-1].round(0).to_dict()
    for years in (10, 20):
        rolling = (real.shift(-12 * years) / real).dropna()
        facts[f"{years}-year periods"] = {c: {"lost": round(float((rolling[c] < 1).mean()), 4), "worst": round(float(rolling[c].min() ** (1 / years) - 1), 4), "from": rolling[c].idxmin()} for c in real} | {
            "60/40 ahead of shares": round(float((rolling["60/40"] > rolling["US shares"]).mean()), 4), "n": len(rolling)}
    moves = nominal[["US shares", "Ten-year bonds"]].pct_change().dropna()
    for a, z in (("1871-02", "2024-12"), ("1960-01", "2024-12"), ("1983-01", "2004-12")):
        cov, w = np.cov(moves.loc[a:z].T), np.array([0.6, 0.4])
        facts[f"share of variance from shares {a} {z}"] = round(float(w[0] * (cov @ w)[0] / (w @ cov @ w)), 4)
    out["sf-record"] = {
        "type": "line",
        "title": "Value of $1 in US shares, bonds and a 60/40 portfolio",
        "subtitle": "Value after inflation of $1 invested in January 1871, dividends and coupons reinvested, logarithmic scale, monthly, January 1871 to December 2024",
        "x": list(real.index),
        "series": [{"name": c, "data": values(real[c], 3)} for c in real],
        "format": "price",
        "log": True,
        "note": [BUILD, AVERAGES],
        "source": SOURCE,
    }

    # 2. the years in which both legs fell
    decembers = [m for m in real.index if m.endswith("-12")]
    by_year, by_year_nominal = real.loc[decembers].pct_change().dropna(), nominal.loc[decembers].pct_change().dropna()
    inflation = prices.loc[decembers].pct_change().dropna()
    for frame in (by_year, by_year_nominal, inflation):
        frame.index = [m[:4] for m in frame.index]

    def fell(frame):
        return (frame["US shares"] < 0) & (frame["Ten-year bonds"] < 0)

    both, both_nominal = fell(by_year), fell(by_year_nominal)
    shares_fell = by_year["US shares"] < 0
    facts["years"] = {"total": len(by_year), "both real": int(both.sum()), "both nominal": int(both_nominal.sum()), "shares fell": int(shares_fell.sum()),
                      "shares fell nominal": int((by_year_nominal["US shares"] < 0).sum()), "60/40 fell": int((by_year["60/40"] < 0).sum())}
    facts["averages when both fell"] = by_year[both].mean().round(4).to_dict()
    facts["averages when only shares fell"] = by_year[shares_fell & ~both].mean().round(4).to_dict()
    high = inflation > 0.04
    facts["inflation above 4%"] = {"years": int(high.sum()), "both": int(both[high].sum()), "60/40": round(float(by_year["60/40"][high].mean()), 4)}
    facts["inflation 4% or less"] = {"years": int((~high).sum()), "both": int(both[~high].sum()), "60/40": round(float(by_year["60/40"][~high].mean()), 4)}
    facts["both fell"] = {y: (*(round(float(v) * 100, 1) for v in by_year.loc[y]), round(float(inflation[y]) * 100, 1)) for y in by_year.index[both]}
    facts["both fell nominal"] = {y: [round(float(v) * 100, 1) for v in by_year_nominal.loc[y]] for y in by_year.index[both_nominal]}
    facts["worst 60/40 years"] = by_year["60/40"].nsmallest(5).round(4).to_dict()
    facts["both fell from 1914"] = (int(both.loc["1914":].sum()), len(both.loc["1914":]))
    facts["both fell by period"] = {"to 1959": (int(both.loc[:"1959"].sum()), len(both.loc[:"1959"])), "from 1960": (int(both.loc["1960":].sum()), len(both.loc["1960":]))}
    rolling, rolling_nominal = real.pct_change(12).dropna(), nominal.pct_change(12).dropna()
    facts["12-month periods"] = {"n": len(rolling), "both real": round(float(fell(rolling).mean()), 4), "both nominal": round(float(fell(rolling_nominal).mean()), 4)}
    facts["2022 by mix"] = {w: round(float((build(w) / deflator)["2022-12"] / (build(w) / deflator)["2021-12"] - 1), 4) for w in (0, 0.2, 0.4, 0.6, 0.8, 1)}

    def years_panel(label, title, frame, chosen):
        return {"type": "bar", "label": label, "title": title, "x": list(frame.index[chosen]), "format": "percent",
                "series": [{"name": c, "data": values(frame[c][chosen])} for c in ("US shares", "Ten-year bonds")]}

    out["sf-both"] = {
        "type": "tabs",
        "title": "Calendar years in which US shares and bonds both lost money",
        "subtitle": "Total return in the calendar year, December to December, every year from 1872 to 2024 in which both were negative",
        "note": [BUILD, AVERAGES, "Consumer prices before 1913 are an estimate based largely on wholesale prices, which moved more than the prices households paid. The real returns of 1887, 1899 and 1902 are less certain for that reason."],
        "source": SOURCE,
        "tabs": [years_panel("After inflation", "Return after inflation", by_year, both), years_panel("Before inflation", "Return before inflation", by_year_nominal, both_nominal)],
    }

    # 3. the falls from the peak
    falls = pd.DataFrame({"After inflation": drawdown(real["60/40"]), "Before inflation": drawdown(nominal["60/40"])})
    for name, frame in (("real", real), ("nominal", nominal)):
        depth = drawdown(frame["60/40"])
        below = depth < 0
        episodes = []
        for _, spell in depth[below].groupby((below != below.shift()).cumsum()[below]):
            position = depth.index.get_loc(spell.index[0])
            after = position + len(spell)
            peak, low = depth.index[position - 1], spell.idxmin()
            episodes.append({"peak": peak, "low": low, "new high": depth.index[after] if after < len(depth) else None, "60/40": round(float(spell.min()), 4),
                             "shares": round(float(frame["US shares"][low] / frame["US shares"][peak] - 1), 4), "bonds": round(float(frame["Ten-year bonds"][low] / frame["Ten-year bonds"][peak] - 1), 4),
                             "nominal": round(float(nominal["60/40"][low] / nominal["60/40"][peak] - 1), 4), "prices": round(float(prices[low] / prices[peak] - 1), 4), "months": after - position + 1})
        facts[f"falls {name}"] = sorted(episodes, key=lambda e: e["60/40"])[:6]
    facts["months more than 20% down"] = (falls < -0.2).mean().round(4).to_dict()
    facts["shares alone"] = {"real": round(float(drawdown(real["US shares"]).min()), 4), "bonds real": round(float(drawdown(real["Ten-year bonds"]).min()), 4)}
    out["sf-falls"] = {
        "type": "line",
        "title": "Fall of a US 60/40 portfolio from its earlier high",
        "subtitle": "Distance below the highest value reached before, after and before inflation, monthly, January 1871 to December 2024",
        "x": list(falls.index),
        "series": [{"name": c, "data": values(falls[c])} for c in falls],
        "format": "percent",
        "directLabels": False,
        "note": [BUILD, AVERAGES],
        "source": SOURCE,
    }

    # 4. sixteen markets
    frames = {}
    for real_terms in (True, False):
        for asset in ("equity", "bonds"):
            frame = economics.get_long_run_asset_returns(asset_class=asset, real=real_terms, accept_licence=True).astype(float)
            frame.index = [int(str(year)[:4]) for year in frame.index]
            frames[asset, real_terms] = frame.loc[1871:2020]
    rows = {}
    for country in frames["equity", True]:
        pair = pd.DataFrame({"s": frames["equity", True][country], "b": frames["bonds", True][country], "sn": frames["equity", False][country], "bn": frames["bonds", False][country]}).dropna()
        mixed = 0.6 * pair["s"] + 0.4 * pair["b"]
        value = np.r_[1, (1 + mixed).cumprod()]
        rows[country] = {"years": len(pair), "from": pair.index[0], "return": (1 + mixed).prod() ** (1 / len(pair)) - 1, "shares": (1 + pair["s"]).prod() ** (1 / len(pair)) - 1,
                         "both": ((pair["s"] < 0) & (pair["b"] < 0)).mean(), "both nominal": ((pair["sn"] < 0) & (pair["bn"] < 0)).mean(), "fall": (value / np.maximum.accumulate(value) - 1).min()}
    markets = pd.DataFrame(rows).T.astype(float)
    facts["markets"] = markets.round(4).to_dict("index")
    count = markets["years"]
    facts["markets together"] = {"years": int(count.sum()), "both real": round(float((markets["both"] * count).sum() / count.sum()), 4), "both nominal": round(float((markets["both nominal"] * count).sum() / count.sum()), 4),
                                 "median return": round(float(markets["return"].median()), 4), "median fall": round(float(markets["fall"].median()), 4), "fell by more than half": int((markets["fall"] < -0.5).sum())}

    def market_panel(label, title, column, ascending=False):
        ordered = markets[column].sort_values(ascending=ascending)
        return {"type": "hbar", "label": label, "title": title, "x": list(ordered.index), "series": [{"name": label, "data": values(ordered)}],
                "format": "percent", "highlight": list(ordered.index).index("United States")}

    out["sf-markets"] = {
        "type": "tabs",
        "title": "A 60/40 portfolio of domestic shares and government bonds in 16 markets",
        "subtitle": "Yearly returns after inflation, from the start of each series (1871 to 1900) to 2020, 60% shares and 40% government bonds, rebalanced every year",
        "note": ["Years without a return for shares or bonds are left out, 19 in total, among them years around the world wars in which a market was closed. The compounded returns skip those years, so the true results of Belgium, Germany, Spain and Japan were probably worse.",
                 "Each country is measured after its own consumer prices and in its own currency."],
        "source": SOURCE_JST,
        "tabs": [market_panel("Return", "Yearly return after inflation", "return"), market_panel("Both fell", "Share of years in which shares and bonds both lost money after inflation", "both")],
    }

    # where it misleads
    five = build(bond=bond_returns(rate, 5)) / deflator
    five_bond = (build(0, bond_returns(rate, 5)) / deflator).loc[decembers].pct_change().dropna()
    five_bond.index = by_year.index
    facts["five-year bond"] = {"yearly return": yearly(five), "deepest": round(float(drawdown(five).min()), 4), "both fell": int(((five_bond < 0) & shares_fell).sum())}
    facts["after a yearly cost of 1%"] = yearly(real["60/40"] * 0.99 ** (np.arange(len(real)) / 12))
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
