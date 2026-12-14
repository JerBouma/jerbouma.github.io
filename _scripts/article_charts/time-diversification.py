"""The charts of /articles/time-diversification.

Writes assets/data/article-charts/time-diversification.json and nothing else. Shiller's data and the
Macrohistory Database come through the Finance Toolkit without a key; the Macrohistory Database needs
its non-commercial licence accepted.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/time-diversification.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics
from scipy.stats import norm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "time-diversification"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2025"
SOURCE_JST = "Jordà-Schularick-Taylor Macrohistory Database (release 6), CC BY-NC-SA 4.0, data to 2020"
SHARES = (
    "Shares are Shiller's real total return price of the S&P Composite index: dividends reinvested, after consumer "
    "prices. Holding periods start in every month and run to the same month k years later, so they overlap."
)
BOND = (
    "The bond is a ten-year US government bond bought at par at the yield of the month, held for one month and sold "
    "at the next month's yield with 119 months left, after consumer prices. The yield is the long interest rate in "
    "Shiller's data."
)
HORIZONS = list(range(1, 31))


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def returns_over(log_level: np.ndarray, years: int) -> np.ndarray:
    """Log returns over a number of years, from every month."""
    months = 12 * years
    return log_level[months:] - log_level[:-months]


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
    shiller.index = shiller.index.astype(str)
    months = list(shiller.index)
    prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].iloc[0]

    yield_before, yield_now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
    discount = (1 + yield_now / 12) ** -119
    bond_return = (yield_before / yield_now) * (1 - discount) + discount + yield_before / 12 - 1

    shares = np.log(shiller["Real Total Return Price"].to_numpy())
    price_only = np.log(shiller["Real Price"].to_numpy())
    bonds = np.log(((1 + bond_return.fillna(0)).cumprod() / prices).to_numpy())

    stats = {}
    for k in HORIZONS:
        s, b = returns_over(shares, k), returns_over(bonds, k)
        stats[k] = {
            "periods": len(s),
            "shares loss": (s < 0).mean(),
            "bonds loss": (b < 0).mean(),
            "shares behind bonds": (s < b).mean(),
            "shares worst": np.exp(s.min() / k) - 1,
            "shares best": np.exp(s.max() / k) - 1,
            "bonds worst": np.exp(b.min() / k) - 1,
            "bonds best": np.exp(b.max() / k) - 1,
            "wealth worst": np.exp(s.min()),
            "wealth best": np.exp(s.max()),
            "wealth median": np.exp(np.median(s)),
            "worst start": months[int(s.argmin())],
            "best start": months[int(s.argmax())],
        }
    stats = pd.DataFrame(stats).T
    facts["by horizon"] = {k: {c: (round(float(v), 4) if not isinstance(v, str) else v) for c, v in stats.loc[k].items()} for k in (1, 2, 3, 5, 10, 15, 20, 21, 25, 30)}
    first_safe = next(k for k in HORIZONS if stats.loc[k, "shares loss"] == 0)
    facts["first horizon without a loss"] = first_safe
    twenty = returns_over(shares, 20)
    facts["twenty-year losses"] = [(months[i], months[i + 240], round(float(np.exp(twenty[i] / 20) - 1), 4)) for i in np.where(twenty < 0)[0]]
    x = [str(k) for k in HORIZONS]

    # 1. how often a holding period lost money after inflation
    out["td-loss"] = {
        "type": "line",
        "title": "Share of holding periods that lost money after inflation, US shares and bonds",
        "subtitle": "Share of holding periods of 1 to 30 years, from every month, with a return below zero after inflation, and share in which shares returned less than bonds, January 1871 to December 2025",
        "x": x,
        "xname": "Holding period in years",
        "series": [
            {"name": "Shares lost", "data": values(stats["shares loss"])},
            {"name": "Bonds lost", "data": values(stats["bonds loss"])},
            {"name": "Shares behind bonds", "data": values(stats["shares behind bonds"])},
        ],
        "format": "percent",
        "min": 0,
        "note": [
            SHARES,
            BOND,
            f"Of the {int(stats.loc[20, 'periods']):,} twenty-year periods, one lost money after inflation: June 1901 to June 1921. From {first_safe} years none did.",
        ],
        "source": SOURCE,
    }

    # 2. the worst and best return per year
    def panel(label, column_shares, column_bonds):
        return {
            "type": "line",
            "label": label,
            "title": f"{label} return per year after inflation, by holding period",
            "x": x,
            "xname": "Holding period in years",
            "series": [
                {"name": "Shares", "data": values(stats[column_shares])},
                {"name": "Bonds", "data": values(stats[column_bonds])},
            ],
            "format": "percent",
        }

    out["td-range"] = {
        "type": "tabs",
        "title": "Worst and best return per year of US shares and bonds, by holding period",
        "subtitle": "Lowest and highest return per year after inflation over holding periods of 1 to 30 years from every month, January 1871 to December 2025",
        "note": [
            SHARES + " Shiller's prices are monthly averages of daily closes, which smooths the one-year extremes.",
            BOND,
        ],
        "source": SOURCE,
        "tabs": [panel("Worst", "shares worst", "bonds worst"), panel("Best", "shares best", "bonds best")],
    }

    # 3. what a dollar became: the range widens in money
    one_year_volatility = float(np.std(returns_over(shares, 1), ddof=1))
    facts["one-year volatility"] = round(one_year_volatility, 4)
    # Bodie (1995): a put that makes shares earn at least the riskless rate, as a share of the money invested
    facts["Bodie put cost"] = {k: round(float(norm.cdf(one_year_volatility * np.sqrt(k) / 2) - norm.cdf(-one_year_volatility * np.sqrt(k) / 2)), 4) for k in (1, 5, 10, 20, 30)}
    facts["log-return spread"] = {k: round(float(np.std(returns_over(shares, k), ddof=1)), 3) for k in (1, 10, 20, 30)}
    out["td-wealth"] = {
        "type": "line",
        "title": "What one dollar in US shares became after inflation, worst and best period",
        "subtitle": "Lowest and highest end value of $1 in shares after inflation, with dividends reinvested, over holding periods of 1 to 30 years from every month, January 1871 to December 2025, log scale",
        "x": x,
        "xname": "Holding period in years",
        "series": [
            {"name": "Best period", "data": values(stats["wealth best"], 3)},
            {"name": "Worst period", "data": values(stats["wealth worst"], 3)},
        ],
        "format": "price",
        "log": True,
        "note": [
            SHARES,
            "The gap between the two lines is the range of outcomes in money: $0.42 to $2.51 after one year, $1.76 to $23.86 after 30.",
            "The standard deviation of the log return was {0:.2f} over one year, {1:.2f} over ten, {2:.2f} over 20 and {3:.2f} over 30.".format(*(facts["log-return spread"][k] for k in (1, 10, 20, 30))),
        ],
        "source": SOURCE,
    }

    # 4. sixteen markets in the Macrohistory Database
    equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
    equity.index = [int(str(year)[:4]) for year in equity.index]
    log_returns = np.log1p(equity)
    markets, pooled = {}, {}
    for k in (10, 20, 30):
        windows = log_returns.rolling(k, min_periods=k).sum()
        markets[k] = (windows < 0).sum() / windows.notna().sum()
        stacked = windows.stack()
        pooled[k] = {"loss share": round(float((stacked < 0).mean()), 4), "windows": int(stacked.size),
                     "markets with a loss": int((markets[k] > 0).sum()),
                     "worst": {c: round(float(np.exp(windows[c].min() / k) - 1), 4) for c in windows.columns}}
    facts["average loss in a losing window"] = {}
    for k in (1, 10, 20, 30):
        window = log_returns.rolling(k, min_periods=k).sum().stack()
        facts["average loss in a losing window"][k] = round(float(1 - np.exp(window[window < 0]).mean()), 4)
    facts["markets"] = {k: markets[k].round(3).sort_values(ascending=False).to_dict() for k in (10, 20, 30)}
    facts["pooled"] = pooled
    facts["markets median 20"] = round(float(markets[20].median()), 3)

    def ranked(k: int) -> dict:
        ordered = markets[k].sort_values(ascending=False)
        return {"type": "hbar", "label": f"{k} years", "title": f"Share of {k}-year periods with a loss after inflation",
                "x": list(ordered.index), "series": [{"name": f"{k} years", "data": values(ordered, 3)}],
                "format": "percent", "highlight": list(ordered.index).index("United States")}

    out["td-markets"] = {
        "type": "tabs",
        "title": "Share of long holding periods with a loss after inflation in 16 stock markets",
        "subtitle": "Share of 20-year and 30-year windows of calendar years with a total return on equity below zero after inflation, local currency, from the start of each series to 2020",
        "note": [
            "Returns include dividends and are deflated with each country's consumer prices. The windows overlap by year and only windows without a missing year count.",
            "The size of a loss is the part of the money lost at the end of a window, averaged over all losing windows of the 16 markets: {0:.1%} over one year, {1:.1%} over ten, {2:.1%} over 20 and {3:.1%} over 30.".format(*(facts["average loss in a losing window"][k] for k in (1, 10, 20, 30))),
            "Series start between 1871 and 1900 (Switzerland, Spain and the Netherlands in 1900, Finland in 1896, Japan in 1886).",
        ],
        "source": SOURCE_JST,
        "tabs": [ranked(20), ranked(30)],
    }

    # 5. the twenty-year return per year by starting month: few separate episodes, and dividends
    k = 20
    rolling = pd.DataFrame({
        "shares": np.exp(returns_over(shares, k) / k) - 1,
        "price": np.exp(returns_over(price_only, k) / k) - 1,
        "bonds": np.exp(returns_over(bonds, k) / k) - 1,
    }, index=months[: -12 * k])
    facts["twenty years without dividends"] = {"loss share": round(float((rolling["price"] < 0).mean()), 4), "worst": round(float(rolling["price"].min()), 4),
                                               "thirty-year loss share": round(float((returns_over(price_only, 30) < 0).mean()), 4)}
    for cost in (0.01, 0.02):
        facts[f"twenty years after {cost:.0%} a year"] = round(float((returns_over(shares, k) - k * np.log1p(cost) < 0).mean()), 4)
    facts["separate twenty-year periods"] = (len(shares) - 1) // (12 * k)
    lows = rolling["shares"]
    facts["twenty-year lows by decade"] = {f"{d}s": (lows[lows.index.str[:3] == str(d)[:3]].idxmin(), round(float(lows[lows.index.str[:3] == str(d)[:3]].min()), 4)) for d in range(1870, 2010, 10)}
    for start, end in (("1871-01", "1945-12"), ("1946-01", "2025-12")):
        part = np.log(shiller["Real Total Return Price"].loc[start:end].to_numpy())
        r = returns_over(part, 20)
        facts[f"twenty-year {start[:4]}-{end[:4]}"] = {"loss share": round(float((r < 0).mean()), 4), "worst": round(float(np.exp(r.min() / 20) - 1), 4)}
    out["td-rolling"] = {
        "type": "line",
        "title": "Return per year over the next 20 years after inflation, US shares and bonds",
        "subtitle": "Return per year after inflation over the 20 years from each month, by starting month, January 1871 to December 2005 (periods ending January 1891 to December 2025)",
        "x": list(rolling.index),
        "series": [
            {"name": "Shares with dividends", "data": values(rolling["shares"])},
            {"name": "Shares without dividends", "data": values(rolling["price"])},
            {"name": "Bonds", "data": values(rolling["bonds"])},
        ],
        "format": "percent",
        "note": [
            SHARES + " Without dividends is Shiller's real price, the index level after consumer prices.",
            BOND,
            f"Neighbouring starting months share 239 of their 240 months, so the {len(rolling):,} periods hold {facts['separate twenty-year periods']} separate twenty-year spans.",
        ],
        "source": SOURCE,
    }

    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
