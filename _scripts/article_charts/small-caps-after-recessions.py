"""The charts of /articles/small-caps-after-recessions.

Writes assets/data/article-charts/small-caps-after-recessions.json and nothing else. Everything comes through the
Finance Toolkit:

- Kenneth French's six US portfolios formed on size and book-to-market, daily from July 1926, value- and
  equal-weighted, compounded to months (`toolkit.performance.get_fama_and_french_portfolios`);
- the market return and the one-month Treasury bill rate of the Fama/French factors (`get_factor_returns`);
- the NBER recession indicator, monthly (`Economics.get_recession_indicator`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/small-caps-after-recessions.py

Small shares are the average of the three small portfolios, large shares that of the three big ones, as in Fama and
French's SMB. A recession runs from the month after the NBER peak to the trough month; the year after it is the 12
months after the trough month. The lead of small shares over a window is the compounded return of small shares minus
that of large shares over the same months.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "small-caps-after-recessions"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
FRENCH = "Kenneth French Data Library, 6 portfolios formed on size and book-to-market; NBER business cycle dates"
END = "data to 31 December 2025"
SMALL = ["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]
BIG = ["BIG LoBM", "ME2 BM2", "BIG HiBM"]
# NBER Business Cycle Dating Committee announcements of the troughs since it began announcing them
ANNOUNCED = {"1980-07": "1981-07", "1982-11": "1983-07", "1991-03": "1992-12", "2001-11": "2003-07", "2009-06": "2010-09", "2020-04": "2021-07"}
BANZ = "1981-03"


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def load():
    from financetoolkit import Economics, Toolkit

    toolkit = Toolkit(["SPY"], api_key=os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "FINANCIAL_MODELING_PREP_KEY"), start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None)
    value = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
    equal = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", weighting="equal", period="monthly")
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
    recession = Economics(start_date="1926-01-01", end_date="2025-12-31").get_recession_indicator()["United States"]
    for frame in (value, equal, factors):
        frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    recession.index = recession.index.asfreq("M")
    return value.loc[:"2025-12"], equal.loc[:"2025-12"], factors.loc[:"2025-12"], recession.loc["1926-07":"2025-12"]


def spells(recession):
    out, months = [], list(recession.index)
    flags = recession.values
    i = 0
    while i < len(flags):
        if flags[i] == 1:
            j = i
            while j + 1 < len(flags) and flags[j + 1] == 1:
                j += 1
            out.append((months[i] - 1, months[j]))
            i = j + 1
        else:
            i += 1
    return out


def grow(series, start, end):
    return (1 + series.loc[start:end]).prod() - 1


def lead(small, big, start, end):
    return grow(small, start, end) - grow(big, start, end)


def forward(series):
    return ((1 + series).rolling(12).apply(np.prod, raw=True) - 1).shift(-12)


def main():
    value, equal, factors, recession = load()
    small, big = value[SMALL].mean(axis=1), value[BIG].mean(axis=1)
    small_eq, big_eq = equal[SMALL].mean(axis=1), equal[BIG].mean(axis=1)
    premium = small - big
    market = factors["Mkt-RF"] + factors["RF"]
    cycles = spells(recession)
    troughs = [t for _, t in cycles]
    labels = [t.strftime("%b %Y") for t in troughs]

    first = [lead(small, big, t + 1, t + 12) for t in troughs]
    second = [lead(small, big, t + 13, t + 24) for t in troughs]
    during = [lead(small, big, max(p, pd.Period("1926-06", "M")) + 1, t) for p, t in cycles]
    first_eq = [lead(small_eq, big_eq, t + 1, t + 12) for t in troughs]
    market_first = [grow(market, t + 1, t + 12) for t in troughs]
    small_first = [grow(small, t + 1, t + 12) for t in troughs]
    big_first = [grow(big, t + 1, t + 12) for t in troughs]

    every = (forward(small) - forward(big)).dropna()
    base = (every > 0).mean()
    print("troughs", labels)
    print("first year lead", np.round(first, 3))
    print("mean", np.mean(first), "median", np.median(first), "ahead", sum(x > 0 for x in first), "of", len(first))
    print("without 1933 mean", np.mean([x for x, t in zip(first, troughs) if str(t) != "1933-03"]), "median", np.median([x for x, t in zip(first, troughs) if str(t) != "1933-03"]))
    print("any 12 months: ahead", base, "mean", every.mean(), "median", every.median())
    print("binomial", stats.binomtest(sum(x > 0 for x in first), len(first), base, alternative="greater").pvalue)
    rng = np.random.default_rng(1)
    draws = np.array([rng.choice(every.values, len(first), replace=False).mean() for _ in range(20000)])
    print("random draws mean >= observed", (draws >= np.mean(first)).mean())
    without = [x for x, t in zip(first, troughs) if str(t) != "1933-03"]
    draws15 = np.array([rng.choice(every.values, len(without), replace=False).mean() for _ in range(20000)])
    print("without 1933 random draws", (draws15 >= np.mean(without)).mean())
    print("second year lead", np.round(second, 3), "median", np.median(second), "ahead", sum(x > 0 for x in second))
    print("during recession lead", np.round(during, 3), "mean", np.mean(during), "behind", sum(x < 0 for x in during))
    print("equal-weighted first year", np.round(first_eq, 3), "median", np.median(first_eq), "ahead", sum(x > 0 for x in first_eq))
    print("small first year median", np.median(small_first), "big", np.median(big_first), "market", np.round(market_first, 3))
    for a, b in zip(first[:3], [lead(small, big, troughs[i] + 1, troughs[i] + 12) for i in range(3)]):
        assert abs(a - b) < 1e-12

    # market exposure: the premium against the market, and other strong years
    X = np.column_stack([np.ones(len(premium)), factors["Mkt-RF"].values])
    beta = np.linalg.lstsq(X, premium.values, rcond=None)[0][1]
    print("beta of premium on market", beta)
    near = pd.Series(False, index=premium.index)
    for t in troughs:
        near.loc[t - 6 : t + 12] = True
    strong = forward(market)
    mask = (strong >= 0.2) & (~near) & strong.notna()
    other = every.reindex(strong.index)[mask].dropna()
    print("other strong years", len(other), "ahead", (other > 0).mean(), "median", other.median(), "mean", other.mean())
    inwin = pd.Series(False, index=premium.index)
    for t in troughs:
        inwin.loc[t + 1 : t + 12] = True
    excess = premium - beta * factors["Mkt-RF"]
    print("market-adjusted premium a year: in", excess[inwin].mean() * 12, "out", excess[~inwin].mean() * 12)

    # the premium inside and outside the years after troughs
    for name, m in [("all", slice(None)), ("before Banz", premium.index < pd.Period(BANZ, "M")), ("after Banz", premium.index >= pd.Period(BANZ, "M"))]:
        p, w = premium[m], inwin[m]
        tin = p[w].mean() / (p[w].std() / np.sqrt(w.sum()))
        print(name, "a year all", p.mean() * 12, "in", p[w].mean() * 12, "out", p[~w].mean() * 12, "months in", int(w.sum()), "of", len(p), "t in", tin)
    growth_all = (1 + premium).cumprod()
    growth_in = (1 + premium.where(inwin, 0)).cumprod()
    growth_out = (1 + premium.where(~inwin, 0)).cumprod()
    print("growth of $1: all", growth_all.iloc[-1], "in", growth_in.iloc[-1], "out", growth_out.iloc[-1])
    print("all 1983 peak", growth_all.loc[:"1984-12"].max(), growth_all.loc[:"1984-12"].idxmax())

    # announcements
    late = []
    for t, a in ANNOUNCED.items():
        t, a = pd.Period(t, "M"), pd.Period(a, "M")
        late.append({"trough": t, "months": (a - t).n, "after_trough": lead(small, big, t + 1, t + 12), "after_news": lead(small, big, a + 1, a + 12)})
    late = pd.DataFrame(late)
    print(late.round(3))
    print("after news mean", late.after_news.mean(), "median", late.after_news.median(), "after trough median", late.after_trough.median())

    # median path from 12 months before to 24 months after the trough, trough month = 100
    steps = list(range(-12, 25))
    paths_s, paths_b = [], []
    for t in troughs:
        lvl_s = (1 + small.loc[t - 11 : t + 24]).cumprod()
        lvl_b = (1 + big.loc[t - 11 : t + 24]).cumprod()
        s = [1.0] + list(lvl_s.values)
        b = [1.0] + list(lvl_b.values)
        paths_s.append(np.array(s) / s[12] * 100)
        paths_b.append(np.array(b) / b[12] * 100)
    med_s, med_b = np.median(paths_s, axis=0), np.median(paths_b, axis=0)
    print("median path at -12", med_s[0], med_b[0], "+12", med_s[24], med_b[24], "+24", med_s[-1], med_b[-1])

    charts = {}
    charts["sar-path"] = {
        "type": "line",
        "title": "Small and large US shares around the end of a recession",
        "subtitle": "Median total return of 16 recessions since 1927, month the recession ended (NBER trough) = 100",
        "source": f"{FRENCH}; {END}",
        "format": "number",
        "xname": "Months from the end of the recession",
        "x": [str(s) for s in steps],
        "series": [{"name": "Small shares", "data": [r(v, 1) for v in med_s]}, {"name": "Large shares", "data": [r(v, 1) for v in med_b]}],
        "markers": [{"x": "0", "label": "Recession ends"}],
        "note": [
            "Small and large shares are the averages of Kenneth French's three small and three large portfolios on size and book-to-market, value-weighted, with dividends. The split between small and large is the median market value of NYSE shares, set every June.",
            "Each month is the median of the 16 recessions with a trough from November 1927 to April 2020, so the line is not the path of any one recession. The median is used because the recovery from March 1933 would dominate an average.",
        ],
    }
    charts["sar-each"] = {
        "type": "tabs",
        "title": "Lead of small over large US shares after each recession",
        "source": f"{FRENCH}; {END}",
        "tabs": [
            {"label": "First year", "type": "bar", "subtitle": "Return of small minus large shares in the 12 months after the NBER trough, percentage points", "format": "percent", "x": labels, "series": [{"name": "Lead of small shares", "data": [r(v) for v in first]}]},
            {"label": "Second year", "type": "bar", "subtitle": "Return of small minus large shares in months 13 to 24 after the NBER trough, percentage points", "format": "percent", "x": labels, "series": [{"name": "Lead of small shares", "data": [r(v) for v in second]}]},
        ],
        "note": [
            f"The first year is the 12 months after the trough month: for the trough of April 2020, May 2020 to April 2021. Small shares were ahead after {sum(x > 0 for x in first)} of the {len(first)} troughs, against {base:.0%} of all 12-month spans from July 1926; a run that regular comes up by chance about {stats.binomtest(sum(x > 0 for x in first), len(first), base, alternative='greater').pvalue:.1%} of the time (binomial test).",
            f"The median lead was {np.median(first) * 100:.1f} percentage points, the average {np.mean(first) * 100:.1f}, and {np.mean(without) * 100:.1f} without the year after March 1933, when small shares rose {small_first[1]:.0%} and large ones {big_first[1]:.0%}. Of random draws of 15 other 12-month spans, {(draws15 >= np.mean(without)).mean():.0%} averaged as much.",
        ],
    }
    POS = {"1970": "left", "1991": "left", "2009": "top", "1949": "bottom", "1938": "bottom", "1945": "top"}
    points = [{"name": t.strftime("%Y"), "x": r(m), "y": r(l), **({"pos": POS[t.strftime("%Y")]} if t.strftime("%Y") in POS else {})} for t, m, l in zip(troughs, market_first, first)]
    charts["sar-market"] = {
        "type": "scatter",
        "title": "The market and the lead of small shares after each recession",
        "xname": "Return of the US market",
        "yname": "Lead of small shares",
        "xformat": "percent",
        "yformat": "percent",
        "subtitle": "12 months after each NBER trough since 1927: return of the US market and of small minus large shares",
        "source": f"{FRENCH}; {END}",
        "highlight": troughs.index(pd.Period("2001-11", "M")),
        "points": points,
        "note": [
            f"The market is the value-weighted return of all US shares in the Fama/French factors, with dividends. Over the whole sample the size premium moved {beta:.2f} times the market's excess return in a month, so a 30% market year on its own would add about {beta * 30:.0f} percentage points to small shares' lead.",
            f"In the {len(other)} other 12-month spans in which the market rose 20% or more, away from a trough (from 6 months before it to 12 after), small shares were ahead {(other > 0).mean():.0%} of the time, by {other.median() * 100:.1f} percentage points in the median.",
        ],
    }
    months = [str(m) for m in premium.index]
    charts["sar-split"] = {
        "type": "line",
        "title": "The US size premium inside and outside the year after a recession",
        "subtitle": "Value of one dollar in small minus large shares, July 1926 to December 2025, log scale",
        "source": f"{FRENCH}; {END}",
        "format": "price",
        "log": True,
        "x": months,
        "series": [
            {"name": "Every month", "data": [r(v, 3) for v in growth_all]},
            {"name": "After recessions", "data": [r(v, 3) for v in growth_in]},
            {"name": "Other months", "data": [r(v, 3) for v in growth_out]},
        ],
        "markers": [{"x": "1981-03", "label": "Banz's paper"}],
        "note": [
            f"The year after a recession is the 12 months after each of the 16 NBER troughs, {int(inwin.sum())} of the {len(premium)} months. In those months the premium averaged {premium[inwin].mean() * 12:.1%} a year, in the other months {premium[~inwin].mean() * 12:.1%}; after March 1981 {premium[inwin & (premium.index >= pd.Period(BANZ, 'M'))].mean() * 12:.1%} against {premium[~inwin & (premium.index >= pd.Period(BANZ, 'M'))].mean() * 12:.1%}.",
            "Averages a year are monthly averages times 12. Each line holds the premium in its own months and stands still in the others. Before March 1981 one dollar grew to {:.2f} in the years after a recession and to {:.2f} in the other months; from March 1981 to {:.2f} and {:.2f}.".format(*[(1 + premium[w & m]).prod() for m in (premium.index < pd.Period(BANZ, "M"), premium.index >= pd.Period(BANZ, "M")) for w in (inwin, ~inwin)]),
        ],
    }
    charts["sar-late"] = {
        "type": "bar",
        "title": "Lead of small shares after the end of a recession and after its announcement",
        "subtitle": "Return of small minus large US shares in the 12 months after the trough and after the NBER announced it, recessions since 1980",
        "source": f"{FRENCH}; NBER Business Cycle Dating Committee announcements; {END}",
        "format": "percent",
        "cards": False,
        "x": [t.strftime("%Y") for t in late.trough],
        "series": [{"name": "After the trough", "data": [r(v) for v in late.after_trough]}, {"name": "After the announcement", "data": [r(v) for v in late.after_news]}],
        "note": [
            "The NBER's Business Cycle Dating Committee has announced its peaks and troughs since 1980, each time long after the date it names: from 8 to 21 months after these troughs. The window after the announcement starts the month after the announcement month.",
        ],
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
