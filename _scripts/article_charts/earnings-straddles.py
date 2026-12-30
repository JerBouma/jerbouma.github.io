"""The charts of /articles/earnings-straddles.

Writes assets/data/article-charts/earnings-straddles.json and nothing else. The earnings release dates of Apple,
Amazon, Alphabet, IBM and Goldman Sachs come from `Toolkit.get_earnings_calendar` (FinancialModelingPrep), their
daily prices from `Toolkit.get_historical_data`, and the Cboe volatility indices of the five shares (^VXAPL,
^VXAZN, ^VXGOG, ^VXIBM, ^VXGS) and the 13-week Treasury bill rate (^IRX) from Yahoo Finance through the Toolkit:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/earnings-straddles.py

The straddle is a 30-day at-the-money call and put on the share, bought at the close of the trading day before
the release date and sold at the close of the trading day after it, both priced with Black-Scholes at that day's
Cboe index of the share, the bill rate and no dividends. When sold it has the same strike and as many fewer days
to run as calendar days passed. Ordinary windows are the same trade on every other trading day that lies more
than six trading days from a release.

Apple, Amazon, Alphabet and IBM report after the close, Goldman Sachs before the open, so the reaction day is the
trading day after the release date for the first four and the release date itself for Goldman Sachs.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.options.pricing import black_scholes_model

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "earnings-straddles"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SHARES = {"AAPL": "^VXAPL", "AMZN": "^VXAZN", "GOOGL": "^VXGOG", "IBM": "^VXIBM", "GS": "^VXGS"}
NAMES = {"AAPL": "Apple", "AMZN": "Amazon", "GOOGL": "Alphabet", "IBM": "IBM", "GS": "Goldman Sachs"}
BEFORE_OPEN = {"GS"}
SOURCE = "Cboe single-stock volatility indices and Treasury bill rate via Yahoo Finance; earnings release dates and daily share prices via FinancialModelingPrep; data to 31 December 2025"


def values(series, digits: int = 6) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def dated(frame):
    frame.index = pd.to_datetime(frame.index.astype(str))
    return frame


def t_value(x: pd.Series) -> float:
    return float(x.mean() / x.std() * np.sqrt(len(x)))


def straddle(price, strike, rate, volatility, years):
    call = black_scholes_model.get_black_scholes(price, strike, rate, volatility, years)
    put = black_scholes_model.get_black_scholes(price, strike, rate, volatility, years, put_option=True)
    return call + put


def load():
    toolkit = Toolkit(list(SHARES), api_key=KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None)
    releases = toolkit.get_earnings_calendar()
    prices = dated(toolkit.get_historical_data()["Close"])
    market = Toolkit([*SHARES.values(), "^IRX"], api_key=KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    indices = dated(market.get_historical_data()["Close"])
    return releases, prices, indices


def main():
    releases, prices, indices = load()
    bill = np.log(1 + indices["^IRX"] / 100)

    events, ordinary, paths, moves, bases = [], [], {}, {}, []
    for ticker, vol_ticker in SHARES.items():
        vol = indices[vol_ticker] / 100
        # a run of five or more unchanged closes is a stale quote (IBM, January to February 2018)
        same = vol.diff() == 0
        run = same.groupby((~same).cumsum()).transform("sum")
        vol = vol.mask(same & (run >= 4))
        data = pd.DataFrame({"price": prices[ticker], "vol": vol, "rate": bill.reindex(prices.index).ffill()}).dropna()
        data = data.loc[:"2025-12-31"]
        days = data.index

        dates = [pd.Timestamp(str(d)) for d in releases.loc[ticker].index]
        day_zero = sorted({days.searchsorted(d) for d in dates if days[0] < d <= pd.Timestamp("2025-12-31")})
        day_zero = [i for i in day_zero if 30 <= i < len(days) - 11]
        near = set()
        for i in day_zero:
            near.update(range(i - 6, i + 7))

        def trade(start, end):
            p0, p1 = data["price"].iloc[start], data["price"].iloc[end]
            passed = (days[end] - days[start]).days
            bought = straddle(p0, p0, data["rate"].iloc[start], data["vol"].iloc[start], 30 / 365)
            sold = straddle(p1, p0, data["rate"].iloc[end], data["vol"].iloc[end], (30 - passed) / 365)
            return sold / bought - 1

        path = []
        implied, actual = [], []
        for i in day_zero:
            reaction = i if ticker in BEFORE_OPEN else i + 1
            # the move priced before the release: the 30-day variance on the day before, minus the variance of
            # a 30-day span without a release (the index about 35 calendar days earlier), plus two ordinary days
            base_day = days.searchsorted(days[i - 1] - pd.Timedelta(days=35))
            before, base = data["vol"].iloc[i - 1], data["vol"].iloc[base_day]
            jump = max(before**2 - base**2, 0) * 30 / 365
            expected = np.sqrt(2 / np.pi) * np.sqrt(jump + base**2 * 2 / 252)
            move = abs(data["price"].iloc[i + 1] / data["price"].iloc[i - 1] - 1)
            bases.append(base)
            implied.append(expected)
            actual.append(move)
            events.append({
                "ticker": ticker,
                "date": days[i],
                "straddle": trade(i - 1, i + 1),
                "three_days": trade(reaction - 3, reaction),
                "reaction_day": trade(reaction - 1, reaction),
                "implied": expected,
                "move": move,
            })
            path.append(data["vol"].iloc[i - 15 : i + 11].to_numpy())
        paths[ticker] = np.nanmean(np.stack(path), axis=0)
        moves[ticker] = (np.mean(implied), np.mean(actual))

        for i in range(31, len(days) - 1, 2):
            if i in near or data["vol"].iloc[i - 1 : i + 2].isna().any():
                continue
            ordinary.append({"ticker": ticker, "date": days[i], "straddle": trade(i - 1, i + 1)})

    events = pd.DataFrame(events)
    ordinary = pd.DataFrame(ordinary)
    events = events[events["date"] >= "2011-01-01"]
    ordinary = ordinary[ordinary["date"] >= "2011-01-01"]
    early = events[events["date"].dt.year <= 2018]
    late = events[events["date"].dt.year >= 2019]
    without_best = events.sort_values("straddle").iloc[:-10]

    out = {}
    x_days = [str(d) for d in range(-15, 11)]
    average_path = np.mean(np.stack(list(paths.values())), axis=0)
    out["esd-vol"] = {
        "type": "tabs",
        "title": "Implied volatility of five large US shares around their earnings releases",
        "tabs": [
            {
                "label": "Average of the five",
                "type": "line",
                "title": "Implied volatility around an earnings release",
                "x": x_days,
                "xname": "Trading days from the release date (0 = release date)",
                "series": [{"name": "Average of the five shares", "data": values(average_path)}],
                "format": "percent",
                "markers": [{"x": "0", "label": "Release"}],
            },
            {
                "label": "By company",
                "type": "line",
                "title": "Implied volatility around an earnings release, by company",
                "x": x_days,
                "xname": "Trading days from the release date (0 = release date)",
                "series": [{"name": NAMES[t], "data": values(p)} for t, p in paths.items()],
                "format": "percent",
                "markers": [{"x": "0", "label": "Release"}],
            },
        ],
        "subtitle": "Average closing level of each share's Cboe volatility index (30-day implied volatility, a year) from 15 trading days before to 10 after its earnings release dates, 2011 to 2025",
        "source": SOURCE,
        "note": [
            f"{len(events)} earnings releases from April 2011 to October 2025, {events.groupby('ticker').size().max()} per company. About 35 calendar days before a release, when the next 30 days held no release, the indices averaged {np.mean(bases):.1%}. The Cboe indices measure the volatility the share's options price over the next 30 calendar days, in the way the VIX does for the S&P 500.",
            "Apple, Amazon, Alphabet and IBM report after the close, so their volatility drops on day 1; Goldman Sachs reports before the open and drops on day 0.",
        ],
    }

    order = sorted(moves, key=lambda t: -moves[t][1])
    implied_all, actual_all = events["implied"].mean(), events["move"].mean()
    out["esd-move"] = {
        "type": "bar",
        "title": "Move priced by options and actual move around earnings releases",
        "x": [NAMES[t] for t in order],
        "series": [
            {"name": "Move priced by options", "data": values([moves[t][0] for t in order])},
            {"name": "Actual move", "data": values([moves[t][1] for t in order])},
        ],
        "format": "percent",
        "cards": False,
        "subtitle": "Average size of the share price change, up or down, from the close before the release date to the close after it, and the size the options priced in beforehand, 2011 to 2025",
        "source": SOURCE,
        "note": [
            "The priced move is the expected size of a normal two-day move with the variance the options held for the release: the 30-day implied variance on the day before, minus the implied variance about 35 calendar days earlier, when the 30 days ahead held no release, plus two ordinary trading days. It uses no prices from after the release.",
            f"All five together: {implied_all:.1%} priced against {actual_all:.1%} actual. The actual move was larger than the priced one in {(events['move'] > events['implied']).mean():.0%} of the releases; with normal moves and a fair price that would be about 42%, so the shares of fewer than half do not by themselves mean options were too dear.",
        ],
    }

    edges = np.arange(-0.5, 1.0001, 0.05)
    labels = [f"{a:.0%}" for a in edges[:-1]] + ["100%+"]

    def histogram(returns):
        counts = np.histogram(returns[returns <= 1.0], bins=edges)[0].tolist()
        counts.append(int((returns > 1.0).sum()))
        return [c / len(returns) for c in counts]

    out["esd-trade"] = {
        "type": "tabs",
        "title": "Return of a straddle held over two days",
        "tabs": [
            {
                "label": "Around earnings releases",
                "type": "bar",
                "title": "Return of a straddle held over an earnings release",
                "x": labels,
                "series": [{"name": "Share of the releases", "data": values(histogram(events["straddle"]))}],
                "format": "percent",
                "cards": False,
            },
            {
                "label": "Ordinary days",
                "type": "bar",
                "title": "Return of a straddle held over two ordinary days",
                "x": labels,
                "series": [{"name": "Share of the two-day windows", "data": values(histogram(ordinary["straddle"]))}],
                "format": "percent",
                "cards": False,
            },
        ],
        "subtitle": "Share of the trades in each band of return (5 percentage points wide, labelled by its lower end), 30-day at-the-money straddle on Apple, Amazon, Alphabet, IBM and Goldman Sachs bought at the close before and sold at the close after, 2011 to 2025",
        "source": SOURCE,
        "note": [
            f"Around releases: {len(events)} trades, an average return of {events['straddle'].mean():.1%} and a median of {events['straddle'].median():.1%}; {(events['straddle'] < 0).mean():.0%} lost money (t-value of the average {t_value(events['straddle']):.1f}). Ordinary days: {len(ordinary):,} trades, an average of {ordinary['straddle'].mean():.1%} and a median of {ordinary['straddle'].median():.1%}; {(ordinary['straddle'] < 0).mean():.0%} lost money.",
            f"The best trade: Alphabet in July 2015, {events.sort_values('straddle').iloc[-1]['straddle']:.0%} on a two-day move of {events.sort_values('straddle').iloc[-1]['move']:.0%}.",
            "Each straddle is priced with Black-Scholes at the share's Cboe volatility index, the 13-week bill rate and no dividends, on both days, not at traded option prices, and without trading costs. The Cboe index sits a little above the at-the-money volatility, but the same index is used to buy and to sell.",
        ],
    }

    checks = [
        ("All, 2011 to 2025", events["straddle"]),
        ("2011 to 2018", early["straddle"]),
        ("2019 to 2025", late["straddle"]),
        ("Three days to the reaction", events["three_days"]),
        ("Reaction day", events["reaction_day"]),
        ("Without the 10 best", without_best["straddle"]),
        ("Ordinary days", ordinary["straddle"]),
    ]
    out["esd-checks"] = {
        "type": "bar",
        "title": "Average return of a straddle around earnings releases, other cuts",
        "x": [label for label, _ in checks],
        "series": [{"name": "Average return on the straddle's price", "data": values([s.mean() for _, s in checks])}],
        "format": "percent",
        "cards": False,
        "subtitle": "Average return of a 30-day at-the-money straddle on Apple, Amazon, Alphabet, IBM and Goldman Sachs, from the close before to the close after the release date unless named otherwise, 2011 to 2025",
        "source": SOURCE,
        "note": [
            "t-values of the averages: " + "; ".join(f"{label} {t_value(s):.1f}" for label, s in checks) + ". I call an average too large to be chance from a t-value of about 2.",
            "The three-day window runs from the close three trading days before the reaction day to the close of the reaction day, the window of Gao, Xing and Zhang. The reaction day is the trading day after the release date for the four companies that report after the close and the release date for Goldman Sachs.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")

    summary = {
        "events": len(events), "first": str(events["date"].min().date()), "last": str(events["date"].max().date()),
        "mean": events["straddle"].mean(), "median": events["straddle"].median(), "lose": (events["straddle"] < 0).mean(),
        "t": t_value(events["straddle"]), "ordinary_mean": ordinary["straddle"].mean(), "ordinary_n": len(ordinary),
        "ordinary_lose": (ordinary["straddle"] < 0).mean(), "ordinary_t": t_value(ordinary["straddle"]),
        "early": early["straddle"].mean(), "early_t": t_value(early["straddle"]), "late": late["straddle"].mean(), "late_t": t_value(late["straddle"]),
        "three_days": events["three_days"].mean(), "three_t": t_value(events["three_days"]),
        "reaction": events["reaction_day"].mean(), "reaction_t": t_value(events["reaction_day"]),
        "without_best": without_best["straddle"].mean(), "implied": implied_all, "actual": actual_all,
        "bigger": (events["move"] > events["implied"]).mean(),
        "by_company": events.groupby("ticker")["straddle"].mean().round(4).to_dict(),
        "moves": {t: (round(a, 4), round(b, 4)) for t, (a, b) in moves.items()},
        "base": float(np.mean(bases)), "vol_peak": float(average_path[14]), "vol_start": float(average_path[0]), "vol_after": float(average_path[16]),
        "best": events.sort_values("straddle").tail(5)[["ticker", "date", "straddle", "move"]].astype(str).values.tolist(),
    }
    print(json.dumps(summary, indent=1, default=str))


if __name__ == "__main__":
    main()
