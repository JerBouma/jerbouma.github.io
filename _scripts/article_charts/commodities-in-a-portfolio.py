"""The charts of /articles/commodities-in-a-portfolio.

Writes assets/data/article-charts/commodities-in-a-portfolio.json and nothing else. US shares, ten-year bond
yields and consumer prices come from Robert Shiller's US stock market data, commodity prices from the World
Bank's monthly commodity prices (The Pink Sheet), and Treasury bill rates, the S&P GSCI and the fund prices
from Yahoo Finance, all through the Finance Toolkit. No key is needed:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/commodities-in-a-portfolio.py

With --facts it also prints the numbers used in the text.
"""

import json
import logging
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "commodities-in-a-portfolio"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SHILLER = "Robert Shiller, US stock market data"
WORLD_BANK = "World Bank, Commodity Price Data (The Pink Sheet)"
YAHOO = "Treasury bill rates via Yahoo Finance"
START, END = "1960-02", "2025-12"
PERIOD = "February 1960 to December 2025"
SHARES = (0.0, 0.05, 0.10, 0.15, 0.20)
NAMES = ["Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
         "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel", "Zinc",
         "Gold", "Platinum", "Silver"]


def rebalanced(prices: pd.DataFrame) -> pd.Series:
    """The value of an equally weighted basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


def load():
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float).loc["1960-01":END]
    commodities = economics.get_commodity_prices(rounding=None)[NAMES].astype(float)
    shiller.index, commodities.index = shiller.index.astype(str), commodities.index.astype(str)
    commodities = commodities.loc["1960-01":END]
    toolkit = Toolkit(["^IRX", "^SPGSCI"], start_date="1960-01-01", end_date="2025-12-31", enforce_source="YahooFinance",
                      benchmark_ticker=None, progress_bar=False)
    daily = toolkit.get_historical_data(period="daily")["Adj Close"]
    daily.index = daily.index.astype(str)
    month_end = daily.groupby(daily.index.str[:7]).last()
    month_average = daily.groupby(daily.index.str[:7]).mean()

    prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
    shares = (shiller["Real Total Return Price"] * prices).pct_change()
    before = rate.shift(1)
    discount = (1 + rate / 12) ** -119
    bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1
    bills = month_end["^IRX"].shift(1) / 100 / 12
    basket = rebalanced(commodities).pct_change()
    r = pd.DataFrame({"shares": shares, "bonds": bonds, "price": basket, "bills": bills, "inflation": prices.pct_change(),
                      "gsci": month_average["^SPGSCI"].pct_change()})
    r["commodities"] = r["price"] + r["bills"]
    r["gsci"] = r["gsci"] + r["bills"]
    return r.loc[START:END], prices


def portfolio(r: pd.DataFrame, share: float, asset: str = "commodities") -> pd.Series:
    """Monthly return after inflation of 60/40 with a share in commodities taken from both, restored every month."""
    mix = (1 - share) * (0.6 * r["shares"] + 0.4 * r["bonds"]) + share * r[asset]
    return (1 + mix) / (1 + r["inflation"]) - 1


def yearly(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


def vol(x):
    return x.std() * np.sqrt(12)


def worst(x):
    wealth = (1 + x).cumprod()
    return (wealth / wealth.cummax() - 1).min()


def label(share):
    return "60/40" if share == 0 else f"{share:.0%} commodities"


def chart(kind, tab, title, frame, fmt="percent", digits=4, **extra) -> dict:
    out = {"type": kind, "label": tab, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
           "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}
    if not tab:
        del out["label"]
    return out


def charts():
    out, facts = {}, {}
    r, cpi = load()
    assert len(r) == 791 and not r.drop(columns="gsci").isna().any().any(), r.drop(columns="gsci").isna().sum()
    source = f"{SHILLER}; {WORLD_BANK}; {YAHOO}, data to 31 December 2025"
    mixes = pd.DataFrame({label(s): portfolio(r, s) for s in SHARES})
    real = (1 + r[["shares", "bonds", "commodities", "price", "bills"]]).div(1 + r["inflation"], axis=0) - 1

    # 1. the whole period
    table = pd.DataFrame({"Return": mixes.apply(yearly), "Volatility": mixes.apply(vol), "Worst fall": mixes.apply(worst)})
    corr = r[["shares", "bonds", "commodities"]].corr()
    price_only = {label(s): {"return": yearly(portfolio(r, s, "price")), "vol": vol(portfolio(r, s, "price")), "fall": worst(portfolio(r, s, "price"))} for s in SHARES}
    thirty = portfolio(r, 0.3)
    facts["whole"] = {"table": table.T.to_dict(), "price only": price_only, "corr": corr.round(3).to_dict(),
                      "alone": {c: {"return": yearly(real[c]), "vol": vol(real[c]), "fall": worst(real[c])} for c in real},
                      "30%": {"return": yearly(thirty), "vol": vol(thirty), "fall": worst(thirty)},
                      "worst fall dates": {c: [str(((1 + mixes[c]).cumprod() / (1 + mixes[c]).cumprod().cummax()).idxmin())] for c in mixes}}
    out["cip-mix"] = {
        "type": "tabs", "title": "A 60/40 portfolio with a share in commodities", "source": source,
        "note": ["The portfolio holds US shares and ten-year US government bonds in a ratio of 60 to 40, with the share in commodities taken from both in that ratio. The mix is restored every month. Returns are after US inflation and before costs and taxes.",
                 "Commodities are an equally weighted basket of 22 World Bank prices, reset to equal weights every December, plus the interest on three-month Treasury bills: what a fully collateralised position in futures would earn if rolling the contracts cost or added nothing. "
                 f"With prices alone, without the interest, the drop in volatility and worst fall was about the same, and the return with a fifth in commodities was {price_only['20% commodities']['return']:.1%} a year against {table.loc['60/40', 'Return']:.1%}.",
                 f"Volatility is the standard deviation of monthly returns times the square root of twelve. The worst fall is the largest drop from a high to a later low. Monthly returns of the basket had a correlation of {corr.loc['shares', 'commodities']:.2f} with shares and {corr.loc['bonds', 'commodities']:.2f} with bonds."],
        "tabs": [chart("bar", "Volatility", "Volatility by share in commodities", table[["Volatility"]], subtitle=f"Volatility per year of returns after inflation, {PERIOD}"),
                 chart("bar", "Worst fall", "Worst fall by share in commodities", table[["Worst fall"]], subtitle=f"Largest drop from a high after inflation, {PERIOD}"),
                 chart("bar", "Return", "Return per year by share in commodities", table[["Return"]], subtitle=f"Compound return per year after US inflation, before the roll, {PERIOD}")],
    }

    # 2. the worst years of 60/40
    calendar = (1 + pd.DataFrame({"60/40": mixes["60/40"], "20% commodities": mixes["20% commodities"], "basket": real["commodities"]})).groupby(r.index.str[:4]).prod() - 1
    bad = calendar[calendar["60/40"] < -0.05]
    facts["years"] = {"bad": bad.round(4).to_dict("index"), "count": len(bad), "helped": int((bad["20% commodities"] > bad["60/40"]).sum()),
                      "basket up": int((bad["basket"] > 0).sum()), "average gap": float((bad["20% commodities"] - bad["60/40"]).mean()),
                      "good years gap": float((calendar.loc[calendar["60/40"] >= -0.05, "20% commodities"] - calendar.loc[calendar["60/40"] >= -0.05, "60/40"]).mean())}
    out["cip-years"] = {
        "type": "bar", "title": "The worst years of a 60/40 portfolio, with and without commodities", "source": source,
        "subtitle": "Calendar years in which 60/40 lost more than 5% after inflation, 1960 to 2025",
        "x": list(bad.index), "format": "percent",
        "series": [{"name": c, "data": [round(float(v), 4) for v in bad[c]]} for c in ("60/40", "20% commodities")],
        "note": [f"The {len(bad)} calendar years from 1960 to 2025 in which the 60/40 portfolio lost more than 5% after US inflation. In {int((bad['20% commodities'] > bad['60/40']).sum())} of them a fifth in commodities made the loss smaller, by {(bad['20% commodities'] - bad['60/40']).mean() * 100:.1f} percentage points on average.",
                 "Commodities are the World Bank basket plus Treasury bill interest, before the roll. The year 1960 runs from February."],
    }

    # 3. correlation with shares over time, and the risk drop before and after 2004
    log = np.log1p(r[["shares", "commodities"]])
    five = log.rolling(60).corr()["commodities"].xs("shares", level=1).dropna()
    def period_stats(a, b):
        part = r.loc[a:b]
        base, with20 = portfolio(part, 0), portfolio(part, 0.2)
        return {"corr": part["shares"].corr(part["commodities"]), "vol 60/40": vol(base), "vol 20%": vol(with20), "fall 60/40": worst(base), "fall 20%": worst(with20),
                "return 60/40": yearly(base), "return 20%": yearly(with20), "price only 20%": yearly(portfolio(part, 0.2, "price"))}
    periods = {"1960-2004": ("1960-02", "2004-12"), "2005-2025": ("2005-01", "2025-12"), "2005-2025 without 2008-2009": None, "2010-2025": ("2010-01", "2025-12"), "1960-1979": ("1960-02", "1979-12"), "1980-2004": ("1980-01", "2004-12")}
    stats = {}
    for name, span in periods.items():
        if span:
            stats[name] = period_stats(*span)
    ex = r.loc["2005-01":"2025-12"]
    ex = ex[~ex.index.str[:4].isin(["2008", "2009"])]
    stats["2005-2025 without 2008-2009"] = {"corr": ex["shares"].corr(ex["commodities"]), "vol 60/40": vol(portfolio(ex, 0)), "vol 20%": vol(portfolio(ex, 0.2))}
    facts["periods"] = stats
    n1, n2 = len(r.loc["1960-02":"2004-12"]), len(r.loc["2005-01":"2025-12"])
    fisher = (np.arctanh(stats["2005-2025"]["corr"]) - np.arctanh(stats["1960-2004"]["corr"])) / np.sqrt(1 / (n1 - 3) + 1 / (n2 - 3))
    facts["fisher z"] = fisher
    facts["five-year corr"] = {"max before 2004": [five.loc[:"2004-12"].idxmax(), five.loc[:"2004-12"].max()], "min before 2004": [five.loc[:"2004-12"].idxmin(), five.loc[:"2004-12"].min()],
                               "2004-06": five.loc["2004-06"], "max after": [five.loc["2005":].idxmax(), five.loc["2005":].max()], "2025-12": five.loc["2025-12"],
                               "average before 2005": five.loc[:"2004-12"].mean(), "average 2010-2025": five.loc["2010":].mean(), "min after 2010": [five.loc["2010":].idxmin(), five.loc["2010":].min()]}
    drop = pd.DataFrame({"60/40": [stats["1960-2004"]["vol 60/40"], stats["2005-2025"]["vol 60/40"]],
                         "20% commodities": [stats["1960-2004"]["vol 20%"], stats["2005-2025"]["vol 20%"]]}, index=["1960 to 2004", "2005 to 2025"])
    out["cip-corr"] = {
        "type": "tabs", "title": "Commodities and US shares", "source": source,
        "note": ["The correlation of monthly returns over the past five years, from -1 (opposite moves) through 0 (no relation) to 1 (the same moves). The first span runs from February 1960 to January 1965.",
                 f"The rise from {stats['1960-2004']['corr']:.2f} over February 1960 to December 2004 to {stats['2005-2025']['corr']:.2f} over January 2005 to December 2025 is too large to be chance (a Fisher z-test gives z = {fisher:.1f}). "
                 f"Without 2008 and 2009 the correlation from 2005 to 2025 was {stats['2005-2025 without 2008-2009']['corr']:.2f}, against {stats['2005-2025']['corr']:.2f} with them and {stats['1960-2004']['corr']:.2f} from 1960 to 2004.",
                 "Commodities are the World Bank basket plus Treasury bill interest, before the roll. Volatility is that of monthly returns after inflation, times the square root of twelve."],
        "tabs": [chart("line", "Correlation", "Correlation of commodities with US shares", five.to_frame("Correlation"), fmt="ratio", digits=3,
                       subtitle="Correlation of monthly returns over the past five years, January 1965 to December 2025",
                       markers=[{"x": "2004-06", "label": "Gorton and Rouwenhorst"}, {"x": "2008-09", "label": "Lehman Brothers"}]),
                 chart("bar", "Volatility before and after", "Volatility of 60/40 with and without commodities", drop,
                       subtitle="Volatility per year of returns after inflation, February 1960 to December 2004 and January 2005 to December 2025")],
    }

    # 4. the funds, with month-end prices for every leg
    tk = Toolkit(["SPY", "IEF", "GSG", "DBC"], start_date="2006-06-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    daily = tk.get_historical_data(period="daily")["Adj Close"]
    daily.index = daily.index.astype(str)
    month = daily.groupby(daily.index.str[:7]).last().loc["2006-12":END].pct_change().iloc[1:]
    assert len(month) == 228 and not month.isna().any().any()
    inflation = cpi.pct_change().loc[month.index]

    def fund_mix(fund, share):
        mix = (1 - share) * (0.6 * month["SPY"] + 0.4 * month["IEF"]) + (share * month[fund] if share else 0)
        return (1 + mix) / (1 + inflation) - 1

    rows = {"60/40": fund_mix("GSG", 0), "10% GSG": fund_mix("GSG", 0.1), "20% GSG": fund_mix("GSG", 0.2), "10% DBC": fund_mix("DBC", 0.1), "20% DBC": fund_mix("DBC", 0.2)}
    funds = pd.DataFrame({n: {"Return": yearly(x), "Volatility": vol(x), "Worst fall": worst(x)} for n, x in rows.items()}).T
    alone = {f: (1 + month[f]) / (1 + inflation) - 1 for f in ("GSG", "DBC", "SPY", "IEF")}
    facts["funds"] = {"table": funds.T.to_dict(), "alone": {f: {"return": yearly(x), "vol": vol(x), "fall": worst(x)} for f, x in alone.items()},
                      "corr": month.corr().round(3).to_dict(), "basket same years": period_stats("2007-01", "2025-12")}
    out["cip-funds"] = {
        "type": "tabs", "title": "A 60/40 portfolio of funds with a share in a commodity fund", "source": "Daily fund prices with distributions via Yahoo Finance; Robert Shiller, US stock market data, data to 31 December 2025",
        "note": ["Shares are SPY, an S&P 500 fund, and bonds IEF, a fund of seven- to ten-year US government bonds, in a ratio of 60 to 40. The commodity fund is GSG, which follows the S&P GSCI, or DBC, which follows a basket of 14 commodity futures. All prices are at the end of each month, with distributions reinvested and after the funds' fees. Returns are after US inflation, with the mix restored every month.",
                 f"On its own GSG returned {facts['funds']['alone']['GSG']['return']:.1%} a year after inflation and DBC {facts['funds']['alone']['DBC']['return']:.1%}. Their monthly returns had a correlation of {month['GSG'].corr(month['SPY']):.2f} and {month['DBC'].corr(month['SPY']):.2f} with SPY.",
                 "The comparison starts in December 2006, after GSG's first months of trading in July 2006."],
        "tabs": [chart("bar", "Return", "Return per year", funds[["Return"]], subtitle="Compound return per year after US inflation, January 2007 to December 2025"),
                 chart("bar", "Volatility", "Volatility", funds[["Volatility"]], subtitle="Volatility per year of returns after inflation, January 2007 to December 2025"),
                 chart("bar", "Worst fall", "Worst fall", funds[["Worst fall"]], subtitle="Largest drop from a high after inflation, January 2007 to December 2025")],
    }

    # 5. the checks: without 1973 and 1974, calendar years, and an energy-heavy index
    keep = r[~r.index.str[:4].isin(["1973", "1974"])]
    without = {label(s): {"return": yearly(portfolio(keep, s)), "vol": vol(portfolio(keep, s)), "fall": worst(portfolio(keep, s))} for s in (0, 0.1, 0.2)}
    years = (1 + mixes.loc["1961":]).groupby(mixes.loc["1961":].index.str[:4]).prod() - 1
    gsci_part = r.loc["1984-02":END]
    assert not gsci_part["gsci"].isna().any()
    weights = {"60/40": portfolio(gsci_part, 0), "Equal weights": portfolio(gsci_part, 0.2), "Energy-heavy index": portfolio(gsci_part, 0.2, "gsci")}
    weighting = pd.DataFrame({n: {"Return": yearly(x), "Volatility": vol(x), "Worst fall": worst(x)} for n, x in weights.items()}).T
    checks = pd.DataFrame({
        "All months": [vol(mixes["60/40"]), vol(mixes["10% commodities"]), vol(mixes["20% commodities"])],
        "Without 1973 and 1974": [without[label(s)]["vol"] for s in (0, 0.1, 0.2)],
        "Calendar years": [years["60/40"].std(), years["10% commodities"].std(), years["20% commodities"].std()],
    }, index=["60/40", "10% commodities", "20% commodities"]).T
    facts["checks"] = {"without 1973-74": without, "calendar std": years[["60/40", "10% commodities", "20% commodities"]].std().to_dict(),
                       "calendar worst": years[["60/40", "10% commodities", "20% commodities"]].min().to_dict(),
                       "weighting": weighting.T.to_dict(), "gsci corr shares": gsci_part["shares"].corr(gsci_part["gsci"]), "basket corr shares 1984": gsci_part["shares"].corr(gsci_part["commodities"]),
                       "1973 basket real": float(((1 + real["commodities"]).groupby(r.index.str[:4]).prod() - 1).loc["1973"])}
    out["cip-checks"] = {
        "type": "tabs", "title": "Checks on the result", "source": source.replace("Treasury bill rates via Yahoo Finance", "Treasury bill rates and S&P GSCI via Yahoo Finance"),
        "note": ["Volatility without 1973 and 1974 leaves out the 24 months of those years. Calendar years are the swings of yearly returns from 1961 to 2025, so no monthly averages smooth them.",
                 "The energy-heavy index is the S&P GSCI, averaged over each month like the World Bank prices, plus Treasury bill interest, from February 1984, when its data starts. Both baskets are before the roll and take a fifth of the portfolio."],
        "tabs": [chart("bar", "Volatility", "Volatility of 60/40 with and without commodities", checks, subtitle="Volatility per year after inflation, monthly and calendar-year returns, 1960 to 2025"),
                 chart("bar", "Equal weights or energy", "A fifth in commodities, equal weights or energy-heavy", weighting, subtitle="Return, volatility and worst fall per year after inflation, February 1984 to December 2025")],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    if "--facts" in sys.argv:
        print(json.dumps(facts, indent=1, default=lambda v: round(float(v), 4) if isinstance(v, (float, np.floating)) else str(v)))
