"""The charts of /articles/gap-fill-test.

Writes assets/data/article-charts/gap-fill-test.json and nothing else. The daily open, high, low and close
of SPY and six other US index funds come from Yahoo Finance through the Finance Toolkit:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gap-fill-test.py

A gap is the move from the previous close to the open. The previous close is lowered by the dividend on
ex-dividend days, so a fund going ex-dividend does not count as a gap down. A gap is filled the same day
when the day's low (gap up) or high (gap down) reaches the previous close. The mirror level is the price as
far from the open as the previous close, on the other side: it tells how often the day's range alone would
reach a level that far away. Prices are compared with a tolerance of a millionth of the open, so rounding
in the data does not decide a touch.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "gap-fill-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
FUNDS = ["SPY", "IVV", "VOO", "DIA", "QQQ", "IWM", "VTWO"]
SOURCE = "Daily prices of the funds via Yahoo Finance; data to 31 December 2025"
BINS = [0, 0.001, 0.0025, 0.005, 0.01, 1]
BIN_LABELS = ["Under 0.1%", "0.1% to 0.25%", "0.25% to 0.5%", "0.5% to 1%", "1% or more"]
COST = 0.0001  # per round trip


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def tstat(x):
    x = pd.Series(x).dropna()
    return x.mean() / x.std() * len(x) ** 0.5


def per_year(returns):
    days = (returns.index[-1] - returns.index[0]).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


def gaps(prices):
    d = prices.dropna(subset=["Open", "Close"]).copy()
    d = d[(d["Open"] > 0) & (d["High"] >= d["Low"])]
    d["Reference"] = d["Close"].shift(1) - d["Dividends"].fillna(0)
    d["Gap"] = d["Open"] / d["Reference"] - 1
    d = d.dropna(subset=["Gap"])
    d = d[d["Gap"].abs() > 1e-9]
    e = 1e-6 * d["Open"]
    up = d["Gap"] > 0
    distance = (d["Open"] - d["Reference"]).abs()
    d["Filled"] = np.where(up, d["Low"] <= d["Reference"] + e, d["High"] >= d["Reference"] - e).astype(float)
    d["Mirror"] = np.where(up, d["High"] >= d["Open"] + distance - e, d["Low"] <= d["Open"] - distance + e).astype(float)
    # fade the gap at the open, take the profit at the previous close, otherwise close out at the close
    fade_to_close = -np.sign(d["Gap"]) * (d["Close"] / d["Open"] - 1)
    d["Fade"] = np.where(d["Filled"] == 1, distance / d["Open"], fade_to_close)
    return d


def later(d_all, horizon=251):
    """Trading days until the previous close and the mirror level were first reached, for gaps with a year after them."""
    d = d_all.dropna(subset=["Open", "Close"]).copy()
    d = d[(d["Open"] > 0) & (d["High"] >= d["Low"])]
    ref = (d["Close"].shift(1) - d["Dividends"].fillna(0)).values
    low, high, open_ = d["Low"].values, d["High"].values, d["Open"].values
    rows = []
    for i in range(1, len(d) - horizon - 1):
        gap = open_[i] / ref[i] - 1
        if abs(gap) <= 1e-9:
            continue
        distance, e = abs(open_[i] - ref[i]), 1e-6 * open_[i]
        if gap > 0:
            a, b = np.nonzero(low[i:] <= ref[i] + e)[0], np.nonzero(high[i:] >= open_[i] + distance - e)[0]
        else:
            a, b = np.nonzero(high[i:] >= ref[i] - e)[0], np.nonzero(low[i:] <= open_[i] - distance + e)[0]
        rows.append((d.index[i], gap, a[0] if len(a) else 10**9, b[0] if len(b) else 10**9))
    return pd.DataFrame(rows, columns=["Date", "Gap", "Filled", "Mirror"]).set_index("Date")


def main():
    toolkit = Toolkit(FUNDS, api_key=KEY, start_date="1993-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance", progress_bar=False)
    historical = toolkit.get_historical_data(period="daily")
    if hasattr(historical.index, "to_timestamp"):
        historical.index = historical.index.to_timestamp()
    historical = historical.loc[:"2025-12-31"]
    funds = {t: historical.xs(t, axis=1, level=1) for t in FUNDS}
    g = {t: gaps(p) for t, p in funds.items()}
    spy = g["SPY"]
    log = {}

    # 1. the share filled the same day, by the size of the gap
    size = pd.cut(spy["Gap"].abs(), BINS, right=False, labels=BIN_LABELS)
    by_size = spy.groupby(size, observed=True).agg(Days=("Filled", "size"), Filled=("Filled", "mean"), Mirror=("Mirror", "mean"))
    log["by_size"] = by_size.round(3).to_dict()
    log["spy"] = {"days": len(spy), "filled": spy["Filled"].mean(), "mirror": spy["Mirror"].mean(), "t": tstat(spy["Filled"] - spy["Mirror"]),
                  "up share": (spy["Gap"] > 0).mean(), "median gap": spy["Gap"].abs().median(), "1% or more": (spy["Gap"].abs() >= 0.01).mean(),
                  "first": str(spy.index[0].date())}
    up, down = spy[spy["Gap"] > 0], spy[spy["Gap"] < 0]
    log["spy up/down"] = {"up filled": up["Filled"].mean(), "down filled": down["Filled"].mean()}
    size_chart = {
        "type": "bar",
        "title": "Share of SPY's opening gaps filled the same day, by size of the gap",
        "subtitle": "Gap from the previous close to the open, share of days on which the price got back to the previous close, February 1993 to December 2025",
        "source": SOURCE,
        "format": "percent",
        "x": BIN_LABELS,
        "series": [{"name": "Filled the same day", "data": [r(v, 3) for v in by_size["Filled"]]}],
        "note": [
            f"SPY opened away from its previous close on {len(spy):,} of the trading days from February 1993 to December 2025, "
            f"{up.shape[0] / len(spy):.0%} of them higher. The gaps by size: " + ", ".join(f"{k.lower() if k[0] != '1' and k[0] != '0' else k} {v:,} days" for k, v in by_size["Days"].items()) + ".",
            "A gap up is filled when the day's low reaches the previous close, a gap down when the day's high does. The previous close is lowered by the dividend on the day the fund goes ex-dividend.",
        ],
    }

    # 2. filled against the mirror level, by size and by year
    years = spy.groupby(spy.index.year)[["Filled", "Mirror"]].mean()
    log["years filled above mirror"] = int((years["Filled"] > years["Mirror"]).sum())
    log["years"] = len(years)
    across = {}
    for t in FUNDS:
        x = g[t]
        across[t] = {"first": str(x.index[0].date()), "filled": x["Filled"].mean(), "mirror": x["Mirror"].mean(), "t": tstat(x["Filled"] - x["Mirror"]),
                     "from 2008 filled": x.loc["2008":, "Filled"].mean(), "from 2008 mirror": x.loc["2008":, "Mirror"].mean(), "from 2008 t": tstat(x.loc["2008":, "Filled"] - x.loc["2008":, "Mirror"])}
    log["across"] = across
    mirror_chart = {
        "type": "tabs",
        "title": "SPY's opening gaps filled the same day and the mirror level reached",
        "tabs": [
            {
                "label": "By size of the gap",
                "type": "bar",
                "title": "SPY's gaps filled the same day and the mirror level reached, by size of the gap",
                "subtitle": "Share of days, February 1993 to December 2025",
                "format": "percent",
                "x": BIN_LABELS,
                "series": [
                    {"name": "Previous close reached", "data": [r(v, 3) for v in by_size["Filled"]]},
                    {"name": "Mirror level reached", "data": [r(v, 3) for v in by_size["Mirror"]]},
                ],
            },
            {
                "label": "By year",
                "type": "line",
                "title": "SPY's gaps filled the same day and the mirror level reached, by year",
                "subtitle": "Share of the year's days with a gap, 1993 to 2025",
                "format": "percent",
                "x": [str(y) for y in years.index],
                "series": [
                    {"name": "Previous close reached", "data": [r(v, 3) for v in years["Filled"]]},
                    {"name": "Mirror level reached", "data": [r(v, 3) for v in years["Mirror"]]},
                ],
            },
        ],
        "source": SOURCE,
        "note": [
            "The mirror level is as far from the open as the previous close, on the other side: for a gap up of 0.5% it is 0.5% of the previous close above the open. How often the day's high or low reaches it shows how often a move of that size happens anyway, without any pull back to the previous close.",
            f"Over all {len(spy):,} days the previous close was reached on {spy['Filled'].mean():.1%} and the mirror level on {spy['Mirror'].mean():.1%}. The difference has a t-value of {tstat(spy['Filled'] - spy['Mirror']):.1f}, and the previous close was reached more often in {int((years['Filled'] > years['Mirror']).sum())} of the {len(years)} years.",
            "In the other funds, from their first full day of trading: " + "; ".join(f"{t} {v['filled']:.0%} against {v['mirror']:.0%}" for t, v in across.items() if t != "SPY") + ".",
        ],
    }

    # 3. later fills, for gaps with at least a year of trading after them
    lt = later(funds["SPY"])
    days = list(range(0, 252))
    share = {side: {k: [r(((x[k] <= n).mean()), 4) for n in days] for k in ("Filled", "Mirror")} for side, x in (("up", lt[lt["Gap"] > 0]), ("down", lt[lt["Gap"] < 0]))}
    log["later"] = {side: {n: (share[side]["Filled"][n], share[side]["Mirror"][n]) for n in (0, 4, 20, 62, 251)} for side in share}
    log["later all"] = {n: ((lt["Filled"] <= n).mean(), (lt["Mirror"] <= n).mean()) for n in (0, 4, 20, 62, 251)}
    log["later n"] = len(lt)
    log["never filled up"] = int(((lt["Gap"] > 0) & (lt["Filled"] > 10**8)).sum())
    later_chart = {
        "type": "tabs",
        "title": "Share of SPY's opening gaps filled within a number of trading days",
        "tabs": [
            {
                "label": label,
                "type": "line",
                "title": f"Share of SPY's {label.lower()} filled within a number of trading days",
                "subtitle": "Share of gaps whose previous close or mirror level was reached, gaps from February 1993 to December 2024 with a year of trading after them",
                "format": "percent",
                "xname": "Trading days after the gap",
                "x": [str(n) for n in days],
                "series": [
                    {"name": "Previous close reached", "data": share[side]["Filled"]},
                    {"name": "Mirror level reached", "data": share[side]["Mirror"]},
                ],
            }
            for side, label in (("up", "Gaps up"), ("down", "Gaps down"))
        ],
        "source": SOURCE,
        "note": [
            f"Day 0 is the day of the gap itself. Only gaps with at least 252 trading days after them count, {len(lt):,} of them. "
            f"Within 20 trading days, about a month, the previous close was reached after {(lt['Filled'] <= 20).mean():.0%} of all gaps and the mirror level after {(lt['Mirror'] <= 20).mean():.0%}.",
            f"{log['never filled up']} gaps up were never filled by the end of 2025: the fund never traded as low again.",
        ],
    }

    # 4. fading the gap in IVV: sell a gap up (buy a gap down) at the open, take the profit at the previous close, else the close
    ivv = g["IVV"]
    daily = pd.Series(0.0, index=funds["IVV"].dropna(subset=["Open"]).index[1:])
    daily.loc[ivv.index] = ivv["Fade"]
    after_cost = daily.copy()
    after_cost.loc[ivv.index] -= COST
    value = pd.DataFrame({"Before costs": 100 * (1 + daily).cumprod(), "After 0.01% a round trip": 100 * (1 + after_cost).cumprod()})
    monthly = value.resample("ME").last()
    wins, losses = ivv[ivv["Filled"] == 1]["Fade"], ivv[ivv["Filled"] == 0]["Fade"]
    log["ivv"] = {"first": str(ivv.index[0].date()), "hit": ivv["Filled"].mean(), "win": wins.mean(), "loss": losses.mean(), "per day": ivv["Fade"].mean(), "t": tstat(ivv["Fade"]),
                  "per year": per_year(daily), "per year after cost": per_year(after_cost), "end value": value.iloc[-1].to_dict(),
                  "from 2008 per year": per_year(daily.loc["2008":]), "from 2008 hit": ivv.loc["2008":, "Filled"].mean(),
                  "from 2008 win": wins.loc["2008":].mean(), "from 2008 loss": losses.loc["2008":].mean(), "worst fall": (value["Before costs"] / value["Before costs"].cummax() - 1).min()}
    trade_chart = {
        "type": "line",
        "title": "Value of 100 dollars that faded every opening gap of IVV",
        "subtitle": "Sold a gap up and bought a gap down at the open, closed at the previous close or else at the close; month-end values, May 2000 to December 2025",
        "source": "Daily prices of iShares Core S&P 500 ETF (IVV) via Yahoo Finance; data to 31 December 2025",
        "format": "price",
        "x": [d.strftime("%Y-%m") for d in monthly.index],
        "series": [{"name": c, "data": [r(v, 2) for v in monthly[c]]} for c in monthly.columns],
        "markers": [{"x": "2020-03", "label": "Pandemic"}],
        "note": [
            f"The trade is taken on every day IVV opened away from its previous close, {len(ivv):,} days from May 2000. It won on {ivv['Filled'].mean():.0%} of them, on average {wins.mean():.2%}, and lost on the others, on average {abs(losses.mean()):.2%}. "
            f"The average day earned {ivv['Fade'].mean() * 1e4:.1f} basis points before costs, with a t-value of {tstat(ivv['Fade']):.1f}.",
            "Cash between trades earns nothing. The cost of 0.01% for each round trip, in at the open and out the same day, is about the bid-ask spread of the fund for much of the period, without commissions or the price impact of larger orders.",
        ],
    }

    # 5. the same trade in every fund, before and from 2008
    by_fund = {}
    for t in FUNDS:
        x = g[t]
        daily_t = pd.Series(0.0, index=funds[t].dropna(subset=["Open"]).index[1:])
        daily_t.loc[x.index] = x["Fade"]
        early, late = daily_t.loc[:"2007-12-31"], daily_t.loc["2008-01-01":]
        by_fund[t] = {
            "To 2007": per_year(early) if len(early) > 500 else None,
            "From 2008": per_year(late),
            "t to 2007": tstat(x.loc[:"2007", "Fade"]) if len(early) > 500 else None,
            "t from 2008": tstat(x.loc["2008":, "Fade"]),
            "first": str(x.index[0].date()),
        }
    log["by fund"] = by_fund
    # sensitivity: full gaps (the open beyond the previous day's range), and SPY with a trade through the previous close
    p = funds["SPY"]
    prev_high, prev_low = p["High"].shift(1).reindex(spy.index), p["Low"].shift(1).reindex(spy.index)
    full = spy[((spy["Gap"] > 0) & (spy["Open"] > prev_high)) | ((spy["Gap"] < 0) & (spy["Open"] < prev_low))]
    log["full gaps"] = {"days": len(full), "filled": full["Filled"].mean(), "mirror": full["Mirror"].mean(), "t": tstat(full["Filled"] - full["Mirror"])}
    order = ["IVV", "VOO", "DIA", "QQQ", "VTWO", "SPY", "IWM"]
    names = {"SPY": "SPY", "IVV": "IVV", "VOO": "VOO", "DIA": "DIA (Dow)", "QQQ": "QQQ (Nasdaq-100)", "IWM": "IWM (Russell 2000)", "VTWO": "VTWO (Russell 2000)"}
    fund_chart = {
        "type": "bar",
        "title": "Return a year of fading every opening gap, by fund",
        "subtitle": "Sold a gap up and bought a gap down at the open, closed at the previous close or else at the close, before costs, to 2007 and 2008 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": [names[t] for t in order],
        "series": [
            {"name": "To 2007", "data": [r(by_fund[t]["To 2007"]) for t in order]},
            {"name": "2008 to 2025", "data": [r(by_fund[t]["From 2008"]) for t in order]},
        ],
        "note": [
            "IVV, VOO and SPY hold the S&P 500, VTWO and IWM the Russell 2000. Each fund is tested from its first full day of trading: " + ", ".join(f"{t} {v['first'][:4]}" for t, v in by_fund.items()) + ". VOO and VTWO started in 2010.",
            "From 2008 the t-values of the average day are " + ", ".join(f"{t} {v['t from 2008']:.1f}" for t, v in by_fund.items()) + "; to 2007 " + ", ".join(f"{t} {v['t to 2007']:.1f}" for t, v in by_fund.items() if v["t to 2007"] is not None) + ".",
            f"Counting only gaps where the open lay beyond the previous day's high or low, SPY got back to its previous close the same day on {full['Filled'].mean():.0%} of {len(full):,} days and reached the mirror level on {full['Mirror'].mean():.0%}.",
        ],
    }

    charts = {"gfl-size": size_chart, "gfl-mirror": mirror_chart, "gfl-later": later_chart, "gfl-trade": trade_chart, "gfl-funds": fund_chart}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(log, indent=1, default=str))


if __name__ == "__main__":
    main()
