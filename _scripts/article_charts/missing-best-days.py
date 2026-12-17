"""The charts of /articles/missing-best-days.

Writes assets/data/article-charts/missing-best-days.json and nothing else. The daily returns of the
US stock market and of Treasury bills, and those of Europe, Japan and Asia Pacific ex Japan, come from
Kenneth French's factor files through the Finance Toolkit's loader:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/missing-best-days.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "missing-best-days"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
SOURCE = "Kenneth French Data Library, US stock market and Treasury bill returns, data to 31 December 2025"
PERIOD = "July 1926 to December 2025"
REGIONS = {"Europe": "Europe", "Japan": "Japan", "Asia Pacific ex Japan": "Asia_Pacific_ex_Japan"}
DAYS = [0, 5, 10, 20, 30, 50, 100]
HOLD, BEST, WORST, BOTH = "Held every day", "Without the best days", "Without the worst days", "Without both"
SELLER, MIX = "Out a month after a 3% fall", "Fixed mix"
FALL, MONTH = -0.03, 21


def french(name: str) -> tuple[pd.Series, pd.Series]:
    data = obtain_fama_and_french_dataset(KEN_FRENCH_URL + name)
    data = data[~data.index.duplicated()].loc[:END]
    return data["Mkt-RF"] + data["RF"], data["RF"]


def yearly(returns: pd.Series) -> float:
    years = ((returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1) / 365.25
    return (1 + returns).prod() ** (1 / years) - 1


def leave_out(market: pd.Series, bills: pd.Series, n: int, which: str) -> pd.Series:
    """The market, with Treasury bills on its n best days, n worst days or both."""
    out = market.copy()
    if n == 0:
        return out
    if which in (BEST, BOTH):
        best = market.nlargest(n).index
        out[best] = bills[best]
    if which in (WORST, BOTH):
        worst = market.nsmallest(n).index
        out[worst] = bills[worst]
    return out


def table(market, bills, n=10) -> dict:
    return {HOLD: yearly(market), **{w: yearly(leave_out(market, bills, n, w)) for w in (BEST, WORST, BOTH)}}


def largest_fall(returns) -> float:
    value = (1 + returns).cumprod()
    return float((value / value.cummax() - 1).min())


def chart(kind, label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def charts():
    out, facts = {}, {}
    market, bills = french("F-F_Research_Data_Factors_daily_CSV.zip")
    assert str(market.index[0]) == "1926-07-01" and str(market.index[-1]) == END
    facts["days"] = len(market)
    facts["hold"] = {"return": yearly(market), "100": 100 * (1 + market).prod(), "bills": yearly(bills), "volatility": market.std() * 252**0.5}

    # 1. the return per year without the best days, the worst days or both
    periods = {"1926 to 2025": (None, None), "2006 to 2025": ("2006-01-01", END)}
    tabs = []
    for label, (a, z) in periods.items():
        m, b = market.loc[a:z], bills.loc[a:z]
        frame = pd.DataFrame({w: [yearly(leave_out(m, b, n, w)) for n in DAYS] for w in (BEST, WORST, BOTH)}, index=DAYS)
        facts[f"days {label}"] = {"n": len(m), **frame.T.to_dict(), "100": {w: 100 * (1 + leave_out(m, b, 10, w)).prod() for w in (HOLD, BEST, WORST, BOTH)}}
        subtitle = f"Compound return per year with dividends, Treasury bills on the days left out, {PERIOD if a is None else 'January 2006 to December 2025'}"
        tabs.append(chart("line", label, "Return per year without the best days, the worst days or both", frame, subtitle=subtitle, xname="Days left out", directLabels=False))
    rng = np.random.default_rng(1926)
    random10 = []
    for _ in range(2000):
        pick = market.index[rng.choice(len(market), 10, replace=False)]
        other = market.copy()
        other[pick] = bills[pick]
        random10.append(yearly(other))
    facts["random 10"] = {"mean": float(np.mean(random10)), "5%": float(np.percentile(random10, 5)), "95%": float(np.percentile(random10, 95))}
    out["mbd-days"] = {
        "type": "tabs", "title": "US shares without their best and worst days", "source": SOURCE,
        "note": [f"Returns include dividends and are before costs, taxes and inflation. On each day left out the money earns the Treasury bill rate of that day. Held every day, the US stock market returned {facts['hold']['return']:.1%} a year from {PERIOD}.",
                 "The best and worst days are ranked over the whole period of each tab, so the second tab has its own list.",
                 f"Leaving out 10 days picked at random instead, the return was between {facts['random 10']['5%']:.1%} and {facts['random 10']['95%']:.1%} a year in 90% of 2,000 draws."],
        "tabs": tabs,
    }

    # 2. when the best and worst days came
    best, worst = market.nlargest(50).index, market.nsmallest(50).index
    position = pd.Series(np.arange(len(market)), index=market.index)
    bp, wp = position[best].to_numpy(), position[worst].to_numpy()
    near = {k: float(np.mean([(np.abs(wp - p) <= k).any() for p in bp])) for k in (5, 10, 21)}
    # the same share for an ordinary day: how many of all days lie within 5 trading days of one of the 50 worst
    allp = position.to_numpy()
    ordinary = {k: float(np.mean([(np.abs(wp - p) <= k).any() for p in allp])) for k in (5, 10, 21)}
    years = range(1926, 2026)
    count = pd.DataFrame({"50 best days": pd.Series([d.year for d in best]).value_counts(), "50 worst days": pd.Series([d.year for d in worst]).value_counts()}).reindex(years).fillna(0)
    volatility = market.rolling(21).std().shift(1) * 252**0.5
    tenth = pd.qcut(volatility.dropna(), 10, labels=False)
    names = ["Calmest tenth", *[f"{i}th" if i > 3 else {2: "2nd", 3: "3rd"}[i] for i in range(2, 10)], "Most volatile tenth"]
    by_tenth = pd.DataFrame({"50 best days": tenth.reindex(best).value_counts(), "50 worst days": tenth.reindex(worst).value_counts()}).reindex(range(10)).fillna(0)
    by_tenth.index = names
    value = (1 + market).cumprod()
    below = (value < value.rolling(200).mean()).shift(1).loc["1927-05-01":].astype(bool)
    facts["cluster"] = {"near": near, "ordinary": ordinary, "by year": {str(y): r for y, r in count[count.sum(axis=1) > 0].T.to_dict().items()},
                        "by tenth": by_tenth.T.to_dict(), "below all": float(below.mean()), "below best": float(below.reindex(best).mean()), "below worst": float(below.reindex(worst).mean()),
                        "best10 below": float(below.reindex(market.nlargest(10).index).mean()),
                        "decade": {"best": pd.Series([d.year // 10 * 10 for d in best]).value_counts().sort_index().to_dict(), "worst": pd.Series([d.year // 10 * 10 for d in worst]).value_counts().sort_index().to_dict()},
                        "best": {str(d): float(market[d]) for d in market.nlargest(12).index}, "worst": {str(d): float(market[d]) for d in market.nsmallest(12).index}}
    marks = [{"x": "1929", "label": "1929 crash"}, {"x": "1987", "label": "Black Monday"}, {"x": "2008", "label": "Lehman"}, {"x": "2020", "label": "Pandemic"}]
    out["mbd-cluster"] = {
        "type": "tabs", "title": "When the 50 best and 50 worst days came", "source": SOURCE,
        "note": [f"The best and worst days are the 50 highest and 50 lowest daily returns of the US stock market with dividends, {PERIOD}, out of {len(market):,} trading days.",
                 f"{near[5]:.0%} of the best days came within five trading days of one of the worst, before or after. For an ordinary day that share is {ordinary[5]:.1%}.",
                 "In the second tab every day is put in a tenth by the volatility of the 21 trading days before it, so each tenth holds the same number of days."],
        "tabs": [chart("bar", "By year", "Number of the 50 best and 50 worst days in each year", count, "number", 0, subtitle=f"US stock market with dividends, {PERIOD}", markers=marks),
                 chart("bar", "By volatility", "Number of the 50 best and 50 worst days by the volatility of the month before", by_tenth, "number", 0, subtitle=f"Tenths of all trading days by the volatility of the past 21 days, {PERIOD}", xname="Volatility of the month before")],
    }

    # 3. a seller who steps out for a month after a fall of 3% in a day
    falls = np.where(market.to_numpy() <= FALL)[0]
    out_of = np.zeros(len(market))
    for p in falls:
        out_of[p + 1:p + 1 + MONTH] = 1
    out_of = pd.Series(out_of, index=market.index)
    seller = market * (1 - out_of) + bills * out_of
    share = 1 - out_of.mean()
    mix = share * market + (1 - share) * bills
    three = np.zeros(len(market))
    for p in falls:
        three[p + 1:p + 1 + 3 * MONTH] = 1
    three = pd.Series(three, index=market.index)
    seller3 = market * (1 - three) + bills * three
    frame = pd.DataFrame({HOLD: market, SELLER: seller, MIX: mix})
    worth = 100 * (1 + frame).cumprod()
    month = worth.index.asfreq("M")
    parts = {"Up to 1986": ("1926-07-01", "1986-12-31"), "From 1987": ("1987-01-01", END)}
    split = pd.DataFrame({k: {c: yearly(frame[c].loc[a:z]) for c in frame} for k, (a, z) in parts.items()}).T
    facts["seller"] = {"falls": len(falls), "out": float(out_of.mean()), "share": share,
                       "best50 missed": float(out_of[best].mean()), "worst50 missed": float(out_of[worst].mean()),
                       "best10 missed": float(out_of[market.nlargest(10).index].mean()), "worst10 missed": float(out_of[market.nsmallest(10).index].mean()),
                       **{c: {"return": yearly(frame[c]), "volatility": frame[c].std() * 252**0.5, "fall": largest_fall(frame[c])} for c in frame},
                       "split": split.T.to_dict(), "three months": {"return": yearly(seller3), "split": {k: yearly(seller3.loc[a:z]) for k, (a, z) in parts.items()}, "best50 missed": float(three[best].mean())},
                       "t": {k: float((lambda d: d.mean() / d.std() * len(d) ** 0.5)((np.log1p(seller) - np.log1p(market)).loc[a:z])) for k, (a, z) in parts.items()},
                       "costs": {"all": yearly(seller - out_of.diff().abs().fillna(0) * 0.001), **{k: yearly((seller - out_of.diff().abs().fillna(0) * 0.001).loc[a:z]) for k, (a, z) in parts.items()}},
                       "falls per period": {k: int(((market.loc[a:z]) <= FALL).sum()) for k, (a, z) in parts.items()}}
    out["mbd-seller"] = {
        "type": "tabs", "title": "Stepping out after a bad day against holding US shares", "source": SOURCE,
        "note": [f"The seller holds Treasury bills for 21 trading days, about a month, after every day on which the US stock market fell 3% or more, and the market on all other days. That happened on {len(falls)} days, and the seller was out of the market {out_of.mean():.0%} of the time.",
                 f"The fixed mix holds {share:.0%} shares and {1 - share:.0%} Treasury bills every day, the same average amount in shares as the seller.",
                 f"Returns include dividends and are before costs, taxes and inflation. The lines show the last day of each month. With 0.1% per trade the seller returns {facts['seller']['costs']['all']:.1%} a year, {facts['seller']['costs']['Up to 1986']:.1%} up to 1986 and {facts['seller']['costs']['From 1987']:.1%} from 1987.",
                 f"The gap with holding has a t-value of {facts['seller']['t']['Up to 1986']:.1f} up to 1986 and {facts['seller']['t']['From 1987']:.1f} from 1987, so both could be chance."],
        "tabs": [chart("line", "Value of $100", "Value of $100", worth.groupby(month).last(), "price", 2, subtitle=f"Dividends reinvested, logarithmic scale, end of month, {PERIOD}", log=True,
                       markers=[{"x": "1987-10", "label": "Black Monday"}]),
                 chart("bar", "Before and after 1987", "Return per year before and after 1987", split, subtitle="Compound return per year with dividends, July 1926 to December 1986 and January 1987 to December 2025")],
    }

    # 4. the checks: after Estrada's sample, and in other markets
    after = {"1926 to 2006": ("1926-07-01", "2006-12-31"), "2007 to 2025": ("2007-01-01", END)}
    by_period = pd.DataFrame({k: table(market.loc[a:z], bills.loc[a:z]) for k, (a, z) in after.items()}).T
    since = "1990-07-02"
    regions = {"United States": table(market.loc[since:], bills.loc[since:])}
    region50 = {"United States": table(market.loc[since:], bills.loc[since:], 50)}
    for name, file in REGIONS.items():
        m, b = french(f"{file}_3_Factors_Daily_CSV.zip")
        m, b = m.loc[since:], b.loc[since:]
        assert str(m.index[0]) == since
        regions[name], region50[name] = table(m, b), table(m, b, 50)
    regions, region50 = pd.DataFrame(regions).T, pd.DataFrame(region50).T
    facts["checks"] = {"period": by_period.T.to_dict(), "regions": regions.T.to_dict(), "regions 50": region50.T.to_dict()}
    out["mbd-checks"] = {
        "type": "tabs", "title": "Ten days left out, in other periods and other markets", "source": "Kenneth French Data Library, stock market and Treasury bill returns, data to 31 December 2025",
        "note": ["The best and worst ten days are ranked within each period and each market. On the days left out the money earns the US Treasury bill rate of that day.",
                 "The other markets are Kenneth French's market returns in US dollars, with dividends, from July 1990, when his daily data for them starts."],
        "tabs": [chart("bar", "Before and after 2006", "Return per year without ten days, before and after 2006", by_period, subtitle="US stock market, compound return per year with dividends, July 1926 to December 2006 and January 2007 to December 2025"),
                 chart("bar", "Other markets", "Return per year without ten days, in four markets", regions, subtitle="Compound return per year with dividends in US dollars, July 1990 to December 2025")],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=float))
