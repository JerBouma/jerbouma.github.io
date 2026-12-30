"""The charts of /articles/january-barometer.

Writes assets/data/article-charts/january-barometer.json and nothing else. Index prices come through the
Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these indices start
much later; Robert Shiller's data and Kenneth French's factors come through the Finance Toolkit as well.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/january-barometer.py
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

SLUG = "january-barometer"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (month-end prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_SP_SHILLER = "S&P Dow Jones Indices, S&P 500 (month-end prices) via Yahoo Finance; Robert Shiller, U.S. stock market data (S&P Composite, monthly average prices); data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (S&P Dow Jones Indices, TSX, FTSE Russell, Deutsche Börse, Euronext, SIX, BME, Nikkei, Hang Seng Indexes, Korea Exchange, BSE) via Yahoo Finance, month-end prices, data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily); S&P Dow Jones Indices, S&P 500 via Yahoo Finance; data to 31 December 2025"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MARKETS = {
    "^GSPTSE": "S&P/TSX",
    "^FTSE": "FTSE 100",
    "^GDAXI": "DAX",
    "^FCHI": "CAC 40",
    "^AEX": "AEX",
    "^SSMI": "SMI",
    "^IBEX": "IBEX 35",
    "^N225": "Nikkei 225",
    "^HSI": "Hang Seng",
    "^KS11": "KOSPI",
    "^BSESN": "Sensex",
    "^AXJO": "S&P/ASX 200",
}
PERIODS = {"1928 to 1949": (1928, 1949), "1950 to 1971": (1950, 1971), "1972 to 2005": (1972, 2005), "2006 to 2025": (2006, 2025)}
COST = 0.0025  # assumed cost per switch, out of the market at the end of January and back in at the end of December


def values(series, digits: int = 5) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt="percent", **extra) -> dict:
    spec = {"type": kind, "title": title, "x": [str(label) for label in x], "series": series, "format": fmt}
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def welch_t(a: pd.Series, b: pd.Series) -> float:
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def by_year(close: pd.Series, first: int, last: int, rest_from: int = 1) -> pd.DataFrame:
    """January's change (December to January) and the change over the rest of the year per calendar year.

    rest_from=1 measures the rest of the year from the end of January; rest_from=2 from the end of February,
    which keeps monthly averages (Shiller) from carrying part of January into the rest of the year."""
    close = close.dropna()
    rows = []
    for year in range(first, last + 1):
        try:
            december = close.loc[f"{year - 1}-12"]
            january = close.loc[f"{year}-01"]
            start_rest = close.loc[f"{year}-{rest_from:02d}"]
            end = close.loc[f"{year}-12"]
        except KeyError:
            continue
        rows.append((year, january / december - 1, end / start_rest - 1, end / december - 1))
    return pd.DataFrame(rows, columns=["Year", "January", "Rest", "Full year"]).set_index("Year")


def per_year(returns) -> float:
    returns = pd.Series(returns)
    return (1 + returns).prod() ** (1 / len(returns)) - 1


def charts() -> dict:
    out = {}

    toolkit = Toolkit(["^GSPC", *MARKETS], start_date="1920-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="monthly")["Close"]

    sp = by_year(close["^GSPC"], 1928, 2025)
    up = sp["January"] > 0

    # --- how often the barometer called the year, against saying "up" every year ---
    def calls(df: pd.DataFrame) -> dict:
        signal = df["January"] > 0
        return {
            "barometer_year": (signal == (df["Full year"] > 0)).mean(),
            "always_year": (df["Full year"] > 0).mean(),
            "barometer_rest": (signal == (df["Rest"] > 0)).mean(),
            "always_rest": (df["Rest"] > 0).mean(),
        }

    spans = {"1928 to 2025": sp, "1950 to 2025": sp.loc[1950:]}
    c = {k: calls(v) for k, v in spans.items()}
    since_1950 = sp.loc[1950:]
    big = since_1950[since_1950["Full year"].abs() >= 0.05]
    big_hit = ((big["January"] > 0) == (big["Full year"] > 0)).mean()
    out["jbm-calls"] = {
        "type": "tabs",
        "title": "Years called right",
        "subtitle": "Share of years in which the sign of the S&P 500's January price change matched the full year or February to December, against saying 'up' every year, 1928 to 2025",
        "note": [
            f"From 1928 to 2025 the S&P 500 rose in {up.sum()} Januaries and fell in {(~up).sum()}. A call is right when January and the period after it moved the same way. 'Always up' is the share of years the index rose.",
            f"The full year includes January itself, so part of every call is January agreeing with itself. From February to December, the months the barometer is meant to forecast, it was right in {c['1928 to 2025']['barometer_rest']:.0%} of years from 1928 and {c['1950 to 2025']['barometer_rest']:.0%} from 1950, against {c['1928 to 2025']['always_rest']:.0%} and {c['1950 to 2025']['always_rest']:.0%} for saying 'up' every year.",
            f"The Stock Trader's Almanac counts only 'major errors' and sets aside flat years. Leaving out the years since 1950 in which the index moved less than 5% either way, the barometer called {big_hit:.0%} of the remaining {len(big)} years right.",
        ],
        "source": SOURCE_SP,
        "tabs": [
            tab(
                label,
                chart(
                    "bar",
                    "Years called right",
                    ["The full year", "February to December"],
                    [
                        {"name": "January barometer", "data": values([c[label]["barometer_year"], c[label]["barometer_rest"]], 4)},
                        {"name": "Always up", "data": values([c[label]["always_year"], c[label]["always_rest"]], 4)},
                    ],
                ),
            )
            for label in spans
        ],
    }

    # --- February to December after up and down Januaries, per period, and before 1928 ---
    rows = {}
    for label, (a, b) in {"1928 to 2025": (1928, 2025), "1950 to 2025": (1950, 2025), "1950 to 2005": (1950, 2005), **PERIODS}.items():
        x = sp.loc[a:b]
        s = x["January"] > 0
        rows[label] = {"up": x["Rest"][s].mean(), "down": x["Rest"][~s].mean(), "n_up": int(s.sum()), "n_down": int((~s).sum()), "t": welch_t(x["Rest"][s], x["Rest"][~s])}
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    sh = by_year(shiller["Price"], 1872, 1927, rest_from=2)
    sh_raw = by_year(shiller["Price"], 1872, 1927)
    sh_rows = {}
    for label, (a, b) in {"1872 to 1899": (1872, 1899), "1900 to 1927": (1900, 1927), "1872 to 1927": (1872, 1927)}.items():
        x = sh.loc[a:b]
        s = x["January"] > 0
        sh_rows[label] = {"up": x["Rest"][s].mean(), "down": x["Rest"][~s].mean(), "n_up": int(s.sum()), "n_down": int((~s).sum()), "t": welch_t(x["Rest"][s], x["Rest"][~s])}
    raw_s = sh_raw["January"] > 0
    out["jbm-periods"] = {
        "type": "tabs",
        "title": "The rest of the year after up and down Januaries",
        "subtitle": "Average price change of the S&P 500 from the end of January to the end of December after a January rise and after a January fall, per period, 1928 to 2025; and in Shiller's data, 1872 to 1927",
        "note": [
            "The periods start at the first year of the Stock Trader's Almanac's count (1950), the year Yale Hirsch devised the barometer (1972) and the year Cooper, McConnell and Ovtchinnikov published their test (2006). "
            + "; ".join(f"{k}: {v['up']:.1%} after {v['n_up']} up Januaries, {v['down']:.1%} after {v['n_down']} down ones (t-value {v['t']:.1f})" for k, v in rows.items())
            + ".",
            "Shiller's prices are averages over each month, which carries part of a January move into February. So in his data the rest of the year runs from the end of February to December, leaving February out: "
            + "; ".join(f"{k}: {v['up']:.1%} after {v['n_up']} up Januaries, {v['down']:.1%} after {v['n_down']} down ones (t-value {v['t']:.1f})" for k, v in sh_rows.items())
            + f". Measured from January, as for the S&P 500, the gap in 1872 to 1927 was {sh_raw['Rest'][raw_s].mean():.1%} against {sh_raw['Rest'][~raw_s].mean():.1%} (t-value {welch_t(sh_raw['Rest'][raw_s], sh_raw['Rest'][~raw_s]):.1f}).",
            "A t-value of 2 or more marks a gap too large to be chance. Returns are price changes without dividends.",
        ],
        "source": SOURCE_SP_SHILLER,
        "tabs": [
            tab(
                "S&P 500, 1928 to 2025",
                chart(
                    "bar",
                    "February to December",
                    [k.replace(" to ", " to\n") for k in PERIODS],
                    [
                        {"name": "After an up January", "data": values([rows[k]["up"] for k in PERIODS], 4)},
                        {"name": "After a down January", "data": values([rows[k]["down"] for k in PERIODS], 4)},
                    ],
                ),
            ),
            tab(
                "Shiller, 1872 to 1927",
                chart(
                    "bar",
                    "March to December",
                    [k.replace(" to ", " to\n") for k in sh_rows],
                    [
                        {"name": "After an up January", "data": values([v["up"] for v in sh_rows.values()], 4)},
                        {"name": "After a down January", "data": values([v["down"] for v in sh_rows.values()], 4)},
                    ],
                ),
            ),
        ],
    }

    # --- every calendar month as a signal for the eleven months after it ---
    monthly = close["^GSPC"].pct_change().loc["1928-01":"2025-12"]
    next_eleven = np.expm1(np.log1p(monthly)[::-1].rolling(11).sum()[::-1].shift(-1))
    month_tabs, month_t = [], {}
    for label, first in {"1928 to 2025": "1928-01", "1950 to 2025": "1950-01"}.items():
        gaps, ts = [], []
        for m in range(1, 13):
            sel = (monthly.index.month == m) & (monthly.index >= pd.Period(first, freq="M")) & next_eleven.notna()
            r, f = monthly[sel], next_eleven[sel]
            gaps.append(f[r > 0].mean() - f[r <= 0].mean())
            ts.append(welch_t(f[r > 0], f[r <= 0]))
        month_t[label] = ts
        month_tabs.append(tab(label, chart("bar", "After an up month minus after a down month", MONTHS, [{"name": "Next eleven months", "data": values(gaps, 4)}])))
    out["jbm-months"] = {
        "type": "tabs",
        "title": "Each month as a signal for the eleven months after it",
        "subtitle": "Average S&P 500 price change over the eleven months after a month that rose, minus after a month that fell, per calendar month, 1928 to 2025",
        "note": [
            "For January the eleven months after it are February to December; for April, May to the next March. The last months of 2025 have no full eleven months after them and are left out.",
            "t-values of the gap per month, January to December: 1928 to 2025, " + ", ".join(f"{t:.1f}" for t in month_t["1928 to 2025"]) + "; 1950 to 2025, " + ", ".join(f"{t:.1f}" for t in month_t["1950 to 2025"]) + ". Testing twelve months and picking the best makes one value near 2 likely by chance alone.",
        ],
        "source": SOURCE_SP,
        "tabs": month_tabs,
    }

    # --- other markets, each over its own full history ---
    market_rows = []
    for ticker, name in MARKETS.items():
        s = close[ticker].dropna()
        df = by_year(s, s.index[0].year + 1, 2025)
        sig = df["January"] > 0
        market_rows.append(
            {
                "name": name,
                "from": int(df.index[0]),
                "gap": df["Rest"][sig].mean() - df["Rest"][~sig].mean(),
                "t": welch_t(df["Rest"][sig], df["Rest"][~sig]),
                "hit": (sig == (df["Rest"] > 0)).mean(),
                "always": (df["Rest"] > 0).mean(),
            }
        )
    markets = pd.DataFrame(market_rows).sort_values("gap", ascending=False)
    out["jbm-markets"] = chart(
        "hbar",
        "The rest of the year after an up January minus after a down January",
        markets["name"],
        [{"name": "Gap", "data": values(markets["gap"], 4)}],
        subtitle="Average price change from the end of January to the end of December after a January rise, minus after a January fall, twelve stock indices, from the first full year of each index's history to 2025",
        note=[
            "First year per index: " + ", ".join(f"{r['name']} {r['from']}" for r in market_rows) + ".",
            "t-values: " + ", ".join(f"{r['name']} {r['t']:.1f}" for r in market_rows) + ". None reaches 2.",
            f"Share of years in which the January sign matched February to December, against saying 'up' every year: "
            + ", ".join(f"{r['name']} {r['hit']:.0%} against {r['always']:.0%}" for r in market_rows)
            + ". Returns are price changes in each index's own currency, apart from the DAX, which reinvests dividends.",
        ],
        source=SOURCE_MARKETS,
    )

    # --- moving to Treasury bills after a down January ---
    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
    ft = Toolkit(["SPY"], api_key=key, benchmark_ticker=None) if key else Toolkit(["SPY"], benchmark_ticker=None)
    factors = ft.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
    month = factors.index.asfreq("M") if isinstance(factors.index, pd.PeriodIndex) else factors.index.to_period("M")
    market = (1 + factors["Mkt-RF"] + factors["RF"]).groupby(month).prod() - 1
    bills = (1 + factors["RF"]).groupby(month).prod() - 1
    rows = []
    for year in range(1928, 2026):
        m, b = market.loc[str(year)], bills.loc[str(year)]
        rows.append((year, m.iloc[0], (1 + m.iloc[1:]).prod() - 1, (1 + b.iloc[1:]).prod() - 1, (1 + b).prod() - 1))
    fr = pd.DataFrame(rows, columns=["Year", "January", "Rest", "Bills rest", "Bills year"]).set_index("Year")
    fr["Signal"] = up.reindex(fr.index)
    fr["Held"] = (1 + fr["January"]) * (1 + fr["Rest"]) - 1
    fr["Switch"] = (1 + fr["January"]) * (1 + np.where(fr["Signal"], fr["Rest"], fr["Bills rest"])) - 1
    fr["Switch after costs"] = (1 + fr["January"]) * (1 + np.where(fr["Signal"], fr["Rest"], fr["Bills rest"] - 2 * COST)) - 1
    fr["Excess"] = fr["Rest"] - fr["Bills rest"]

    stats, cash_tabs = {}, []
    for label, first in {"1928 to 2025": 1928, "1950 to 2025": 1950, "2006 to 2025": 2006}.items():
        x = fr.loc[first:]
        sig = x["Signal"]
        sharpe = {k: (x[k] - x["Bills year"]).mean() / x[k].std() for k in ["Held", "Switch"]}
        stats[label] = {
            "held": per_year(x["Held"]),
            "switch": per_year(x["Switch"]),
            "costs": per_year(x["Switch after costs"]),
            "vol_held": x["Held"].std(),
            "vol_switch": x["Switch"].std(),
            "sharpe_held": sharpe["Held"],
            "sharpe_switch": sharpe["Switch"],
            "beat_after_down": (x["Excess"][~sig] > 0).mean(),
            "excess_up": x["Excess"][sig].mean(),
            "excess_down": x["Excess"][~sig].mean(),
            "t": welch_t(x["Excess"][sig], x["Excess"][~sig]),
            "n_down": int((~sig).sum()),
        }
        growth = pd.DataFrame({"Held all year": (1 + x["Held"]).cumprod(), "Bills after a down January": (1 + x["Switch"]).cumprod()})
        growth.loc[first - 1] = 1.0
        growth = growth.sort_index()
        markers = [{"x": str(y), "label": str(y)} for y in (1974, 2009) if y >= first]
        spec = chart(
            "line",
            "Growth of $1",
            growth.index,
            [{"name": col, "data": values(growth[col], 4)} for col in growth.columns],
            fmt="number",
            log=True,
        )
        if markers:
            spec["markers"] = markers
        cash_tabs.append(tab(label, spec))
    s = stats
    out["jbm-cash"] = {
        "type": "tabs",
        "title": "Holding the market, or moving to bills after a down January",
        "subtitle": "Growth of $1 in the US stock market held all year, and with Treasury bills from February to December after a fall of the S&P 500 in January, with dividends, end of year, 1927 to 2025 (log scale)",
        "note": [
            "; ".join(f"{k}: held all year {v['held']:.1%} a year, bills after a down January {v['switch']:.1%}, {v['costs']:.1%} after costs" for k, v in s.items())
            + f". The costs are an assumed {COST:.2%} per switch, out at the end of January and back in at the end of December.",
            "Volatility of the yearly return, held against switching: " + "; ".join(f"{k} {v['vol_held']:.0%} against {v['vol_switch']:.0%}, Sharpe ratio {v['sharpe_held']:.2f} against {v['sharpe_switch']:.2f}" for k, v in s.items()) + ".",
            "February to December return above bills after up and down Januaries: " + "; ".join(f"{k} {v['excess_up']:.1%} against {v['excess_down']:.1%} (t-value {v['t']:.1f}), the market beat bills after {v['beat_after_down']:.0%} of the {v['n_down']} down Januaries" for k, v in s.items()) + ". The signal is the S&P 500's January price change; the returns are Kenneth French's value-weighted US market with dividends and the one-month Treasury bill.",
        ],
        "source": SOURCE_FRENCH,
        "tabs": cash_tabs,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT} ({len(data['charts'])} charts)")


if __name__ == "__main__":
    main()
