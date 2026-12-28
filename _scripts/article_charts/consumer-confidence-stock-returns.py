"""The charts of /articles/consumer-confidence-stock-returns.

Writes assets/data/article-charts/consumer-confidence-stock-returns.json and nothing else. The data comes through
the Finance Toolkit: the OECD Consumer Confidence Index of the United States (get_consumer_confidence_index,
monthly from 1960, built from the University of Michigan's survey), Robert Shiller's monthly S&P 500 data with
dividends reinvested and adjusted for inflation (get_shiller_stock_market_data), the NBER recession months
(get_recession_indicator) and Kenneth French's six portfolios formed on size and book-to-market
(get_fama_and_french_portfolios).

The forward return of a month is the real total return of the S&P 500 over the next 12 months (or the next 60,
per year), from Shiller's monthly level of that month. The lowest and highest tenth of months are set on the
whole sample 1960 to 2025 (hindsight) or, in the real-time check, on the months up to and including that month,
with at least ten years of history. An episode is a run of months in the lowest tenth, with gaps of up to 12
months bridged; the episode of 2025 has no 12-month outcome yet and is left out of the averages.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/consumer-confidence-stock-returns.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "consumer-confidence-stock-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

CC_SOURCE = "OECD, Consumer Confidence Index (University of Michigan survey); Robert Shiller, US stock market data; NBER recession dates via FRED; data to 31 December 2025"
RETURN_SOURCE = "OECD, Consumer Confidence Index (University of Michigan survey); Robert Shiller, US stock market data; data to 31 December 2025"
SIZE_SOURCE = "OECD, Consumer Confidence Index (University of Michigan survey); Kenneth French, Data Library, six portfolios formed on size and book-to-market; data to 31 December 2025"

END = "2025-12"
PUBLISHED = "2003-12"  # Fisher and Statman, Journal of Portfolio Management, autumn 2003


def values(series, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def monthly(series):
    series = series.copy()
    series.index = pd.PeriodIndex(pd.to_datetime(series.index.astype(str)), freq="M")
    return series.groupby(level=0).max()


def load():
    economics = Economics(start_date="1959-01-01", end_date="2025-12-31")
    confidence = economics.get_consumer_confidence_index()["United States"].loc["1960-01":END].dropna()
    shiller = economics.get_shiller_stock_market_data()
    level = shiller["Real Total Return Price"].loc["1959-01":END]
    recession = monthly(economics.get_recession_indicator()["United States"]).loc["1960-01":END].round()
    toolkit = Toolkit(["AAPL"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1959-01-01", end_date="2025-12-31")
    six = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly").loc["1959-01":END]
    return confidence, level, recession, six


def forward(level, months):
    """The return over the next `months` months from each month's level."""
    return level.shift(-months) / level - 1


def episodes(confidence, cut):
    """Runs of months in the lowest tenth, gaps of up to 12 months bridged."""
    runs, current = [], []
    for month in confidence.index[confidence <= cut]:
        if current and (month - current[-1]).n > 12:
            runs.append(current)
            current = []
        current.append(month)
    if current:
        runs.append(current)
    return runs


def charts():
    out, numbers = {}, {}
    confidence, level, recession, six = load()
    months = confidence.index
    f12 = forward(level, 12).reindex(months)
    f60 = ((level.shift(-60) / level) ** (1 / 5) - 1).reindex(months)
    past12 = (level / level.shift(12) - 1).reindex(months)

    # 1. confidence and the stock market's past year
    flag = recession.reindex(months).fillna(0)
    bands, start = [], None
    for m, v in flag.items():
        if v == 1 and start is None:
            start = m
        if v == 0 and start is not None:
            bands.append({"from": str(start), "to": str(m - 1)})
            start = None
    together = pd.concat([confidence.diff(12), past12], axis=1).dropna().corr().iloc[0, 1]
    numbers["corr_12m_changes"] = together
    numbers["cc_max"] = (str(confidence.idxmax()), confidence.max())
    numbers["cc_min"] = (str(confidence.idxmin()), confidence.min())
    numbers["past12_2025-11"] = past12["2025-11"]
    out["ccr-mood"] = {
        "type": "line",
        "title": "US consumer confidence and the stock market",
        "subtitle": "Consumer Confidence Index (long-run average = 100, left) and the S&P 500's real total return over the previous 12 months (right), monthly, 1960 to 2025",
        "x": [str(m) for m in months],
        "series": [
            {"name": "Consumer confidence", "data": values(confidence, 2)},
            {"name": "S&P 500, past 12 months", "data": values(past12, 4), "axis": 1},
        ],
        "format": "number",
        "format2": "percent",
        "bands": bands,
        "markers": [
            {"x": "2000-02", "label": "Dot-com peak"},
            {"x": "2009-02", "label": "Financial crisis"},
            {"x": "2022-07", "label": "Inflation"},
            {"x": "2025-11", "label": "Record low"},
        ],
        "note": [
            "The OECD builds its Consumer Confidence Index for the United States from the University of Michigan's survey of consumers, smoothed and rescaled so that its long-run average is 100. The rescaling is re-estimated as new months arrive, so earlier values change a little with each release. Before 1978 the Michigan survey was quarterly or less often, and the months in between are filled in.",
            f"The return is Shiller's S&P 500 with dividends reinvested, adjusted for US consumer prices. Over 1961 to 2025 the change in confidence over 12 months and the market's return over the same 12 months had a correlation of {together:.2f}. Shaded months are NBER recessions.",
        ],
        "source": CC_SOURCE,
    }

    # 2. returns after low, middle and high confidence (the cut-offs set on the whole sample)
    frame = pd.DataFrame({"cc": confidence, "f12": f12, "f60": f60})
    low_cut, high_cut = confidence.quantile(0.1), confidence.quantile(0.9)
    groups = {
        "Lowest tenth": frame.cc <= low_cut,
        "Middle": (frame.cc > low_cut) & (frame.cc < high_cut),
        "Highest tenth": frame.cc >= high_cut,
        "All months": frame.cc.notna(),
    }
    g12 = {k: frame.loc[m, "f12"].mean() for k, m in groups.items()}
    g60 = {k: frame.loc[m, "f60"].mean() for k, m in groups.items()}
    numbers["low_cut"], numbers["high_cut"] = low_cut, high_cut
    numbers["after_12m"] = g12
    numbers["after_5y"] = g60
    numbers["low_positive_share"] = (frame.loc[groups["Lowest tenth"], "f12"].dropna() > 0).mean()
    numbers["all_positive_share"] = (frame.f12.dropna() > 0).mean()
    without = frame.drop(frame.loc["1996":"2001"].index)
    numbers["high_5y_without_1996_2001"] = without.loc[without.cc >= high_cut, "f60"].mean()
    numbers["all_5y_without_1996_2001"] = without.f60.mean()
    out["ccr-after"] = {
        "type": "tabs",
        "title": "S&P 500 returns after low and high consumer confidence",
        "tabs": [
            {
                "label": "Next 12 months",
                "type": "bar",
                "title": "S&P 500 returns after low and high consumer confidence",
                "subtitle": "Average real total return over the next 12 months, by the level of confidence in the month, 1960 to 2024",
                "x": list(g12),
                "series": [{"name": "Next 12 months", "data": values(pd.Series(g12), 4)}],
                "format": "percent",
                "source": RETURN_SOURCE,
            },
            {
                "label": "Next five years",
                "type": "bar",
                "title": "S&P 500 returns after low and high consumer confidence",
                "subtitle": "Average real total return a year over the next five years, by the level of confidence in the month, 1960 to 2020",
                "x": list(g60),
                "series": [{"name": "Next five years, a year", "data": values(pd.Series(g60), 4)}],
                "format": "percent",
                "source": RETURN_SOURCE,
            },
        ],
        "note": [
            f"The lowest tenth are the months with the index at or below {low_cut:.1f}, the highest tenth those at or above {high_cut:.1f}, both set on all months from 1960 to 2025. Returns start from Shiller's level of the month itself. The last months with a full 12-month outcome are in 2024, with a full five-year outcome in 2020.",
            "The returns of neighbouring months overlap, so the months in the lowest tenth come from only seven spells. Allowing for that, the gap between the lowest tenth and all months over the next 12 months could simply be chance (a t-value of 1.8 with Newey-West errors of 12 lags). The level of confidence on its own has no relation with the next 12 months (t-value -0.3).",
            f"Without the months of 1996 to 2001 the highest tenth earned {numbers['high_5y_without_1996_2001']:.1%} a year over the next five years, against {numbers['all_5y_without_1996_2001']:.1%} for all months.",
        ],
        "source": RETURN_SOURCE,
    }

    # 3. the lowest month against the first month of each episode
    labels, first, lowest, rows = [], [], [], []
    for run in episodes(confidence, low_cut):
        span = confidence.loc[run[0] : run[-1]]
        bottom = span.idxmin()
        if pd.isna(f12.get(bottom)):
            numbers["open_episode"] = (str(run[0]), str(bottom), span.min())
            continue
        labels.append(str(bottom.year))
        first.append(f12[run[0]])
        lowest.append(f12[bottom])
        rows.append((str(run[0]), str(bottom), f12[run[0]], f12[bottom], past12[bottom]))
    numbers["episodes"] = rows
    numbers["avg_first"] = sum(first) / len(first)
    numbers["avg_lowest"] = sum(lowest) / len(lowest)
    out["ccr-bottom"] = {
        "type": "bar",
        "title": "S&P 500 returns after each spell of low consumer confidence",
        "subtitle": "Real total return over the next 12 months, from the first month in the lowest tenth and from the lowest month, 1974 to 2023",
        "xname": "Year of the lowest month",
        "x": labels,
        "series": [
            {"name": "From the first low month", "data": values(pd.Series(first), 4)},
            {"name": "From the lowest month", "data": values(pd.Series(lowest), 4)},
        ],
        "format": "percent",
        "note": [
            "A spell is a run of months with confidence in its lowest tenth of 1960 to 2025, with gaps of up to 12 months bridged. The spell of 1979 to 1980 had its lowest month in May 1980 and the one of 2008 to 2009 in February 2009.",
            f"The spell that began in February 2025 had its lowest month in November 2025, the lowest reading since 1960, and has no 12-month outcome in the data. On average the next 12 months returned {numbers['avg_first']:.1%} from the first month of a spell and {numbers['avg_lowest']:.1%} from its lowest month.",
        ],
        "source": RETURN_SOURCE,
    }

    # 4. the checks: real-time cut-off, before and after the paper, small and large companies
    real_cut = confidence.expanding(120).quantile(0.1)
    live = pd.DataFrame({"cc": confidence, "cut": real_cut, "f12": f12, "f12_late": (level.shift(-13) / level.shift(-1) - 1).reindex(months)}).dropna()
    rt_low = live.loc[live.cc <= live.cut]
    numbers["realtime"] = {"low": rt_low.f12.mean(), "low_late": rt_low.f12_late.mean(), "all": live.f12.mean(), "n": len(rt_low), "years": sorted(set(rt_low.index.year))}
    numbers["hindsight_since_1970"] = frame.loc["1970":].loc[lambda d: d.cc <= low_cut, "f12"].mean()
    numbers["hindsight_late"] = frame.assign(late=(level.shift(-13) / level.shift(-1) - 1).reindex(months)).loc[lambda d: d.cc <= low_cut, "late"].mean()

    periods = {}
    for name, (a, b) in {"1960 to 2003": ("1960", "2003"), "2004 to 2025": ("2004", "2025")}.items():
        part = frame.loc[a:b].dropna(subset=["f12"])
        periods[name] = (part.loc[part.cc <= low_cut, "f12"].mean(), part.f12.mean(), int((part.cc <= low_cut).sum()))
    numbers["periods"] = periods

    small = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1)
    big = six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)
    sizes = pd.DataFrame({"cc": confidence, "small": forward((1 + small).cumprod(), 12).reindex(months), "big": forward((1 + big).cumprod(), 12).reindex(months)}).dropna()
    sizes["gap"] = sizes.small - sizes.big
    size_rows = {}
    for name, (a, b) in {"1960 to 2003": ("1960", "2003"), "2004 to 2025": ("2004", "2025")}.items():
        part = sizes.loc[a:b]
        size_rows[name] = (part.loc[part.cc <= low_cut, "gap"].mean(), part.gap.mean())
    numbers["sizes"] = size_rows
    numbers["sizes_all"] = (sizes.loc[sizes.cc <= low_cut, "gap"].mean(), sizes.gap.mean())

    out["ccr-checks"] = {
        "type": "tabs",
        "title": "Checks of the returns after low consumer confidence",
        "tabs": [
            {
                "label": "Known at the time",
                "type": "bar",
                "title": "S&P 500 returns after low confidence, with hindsight and in real time",
                "subtitle": "Average real total return over the next 12 months, 1970 to 2024",
                "x": ["Lowest tenth, set afterwards", "Lowest tenth, known at the time", "All months"],
                "series": [{"name": "Next 12 months", "data": values(pd.Series([numbers["hindsight_since_1970"], numbers["realtime"]["low"], live.f12.mean()]), 4)}],
                "format": "percent",
                "source": RETURN_SOURCE,
            },
            {
                "label": "Before and after 2003",
                "type": "bar",
                "title": "S&P 500 returns after low confidence, before and after the paper",
                "subtitle": "Average real total return over the next 12 months, 1960 to 2003 and 2004 to 2024",
                "x": list(periods),
                "series": [
                    {"name": "After the lowest tenth", "data": values(pd.Series([v[0] for v in periods.values()]), 4)},
                    {"name": "All months", "data": values(pd.Series([v[1] for v in periods.values()]), 4)},
                ],
                "format": "percent",
                "source": RETURN_SOURCE,
            },
            {
                "label": "Small companies",
                "type": "bar",
                "title": "Small against large US companies after low confidence",
                "subtitle": "Average return of small minus large companies over the next 12 months, 1960 to 2003 and 2004 to 2024, nominal",
                "x": list(size_rows),
                "series": [
                    {"name": "After the lowest tenth", "data": values(pd.Series([v[0] for v in size_rows.values()]), 4)},
                    {"name": "All months", "data": values(pd.Series([v[1] for v in size_rows.values()]), 4)},
                ],
                "format": "percent",
                "source": SIZE_SOURCE,
            },
        ],
        "note": [
            f"Known at the time: a month counts as low when confidence is at or below the lowest tenth of all months from 1960 up to that month, with at least ten years of history, so the test starts in 1970. Starting the returns a month later, when the survey is known, gives {numbers['realtime']['low_late']:.1%} instead of {numbers['realtime']['low']:.1%}.",
            "Before and after 2003: the cut-off is the lowest tenth of 1960 to 2025. Kenneth Fisher and Meir Statman published their paper in the autumn of 2003.",
            "Small companies: the average of French's three small portfolios minus the average of his three large ones, split at the median market value of the NYSE, value-weighted and before inflation.",
        ],
        "source": RETURN_SOURCE,
    }
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    for key, value in numbers.items():
        print(key, value)
