"""The charts of /articles/yield-curve-inversion-recession.

Writes assets/data/article-charts/yield-curve-inversion-recession.json and nothing else. Everything comes through the
Finance Toolkit's Economics module: the 10-year Treasury yield and the 3-month Treasury bill with the New York Fed's
recession probability, the NBER recession months, the OECD's yield curve slopes and quarterly real GDP growth of
other countries, and Robert Shiller's monthly stock market data.

An inversion is a month in which the monthly average 10-year yield is below the 3-month bill yield (bond-equivalent).
Inverted months less than 12 months apart form one episode, dated by its first inverted month. A hit is an episode
whose first month comes no more than 24 months before the start of a recession. For the other countries a
recession is two or more quarters in a row of falling real GDP, dated from the first month of its first quarter.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/yield-curve-inversion-recession.py
"""

import json
import logging
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "yield-curve-inversion-recession"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_US = "Federal Reserve Board, H.15 (10-year Treasury yield, 3-month Treasury bill), via FRED; NBER US Business Cycle Expansions and Contractions; data to December 2025"
SOURCE_PROB = "Federal Reserve Bank of New York, The Yield Curve as a Leading Indicator (probit coefficients); Federal Reserve Board, H.15; NBER; data to December 2025"
SOURCE_OECD = "OECD, Main Economic Indicators (long-term and short-term interest rates) and Quarterly National Accounts (real GDP); data to December 2025"
SOURCE_STOCKS = "Robert Shiller, U.S. Stock Markets 1871-Present (monthly); Federal Reserve Board, H.15; NBER; data to December 2025"
COUNTRIES = {"Canada": "Canada", "United Kingdom": "United Kingdom", "Germany": "Germany", "France": "France"}
WINDOW = 24  # months from the first inverted month to the start of a recession
GAP = 12  # inverted months closer than this form one episode


def values(series, digits=6):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt, subtitle, source, note=None, **extra):
    spec = {"type": kind, "title": title, "x": list(x), "series": series, "format": fmt, **extra, "subtitle": subtitle}
    if note:
        spec["note"] = note
    spec["source"] = source
    return spec


def episodes(spread):
    """Inverted months less than GAP months apart as [first, last] pairs."""
    spread = spread.dropna()
    found = []
    for month in spread[spread < 0].index:
        if found and (month - found[-1][1]).n <= GAP:
            found[-1][1] = month
        else:
            found.append([month, month])
    return found


def starts_and_ends(flag):
    """First and last month of each run of 1s in a monthly 0/1 series."""
    flag = flag.fillna(0).astype(int)
    starts = list(flag[(flag == 1) & (flag.shift(1, fill_value=0) == 0)].index)
    ends = list(flag[(flag == 1) & (flag.shift(-1, fill_value=0) == 0)].index)
    return list(zip(starts, ends))


def gdp_recessions(growth):
    """Two or more quarters in a row of falling real GDP, as (first month, last month)."""
    growth = growth.dropna()
    falling = (growth < 0).values
    runs, i = [], 0
    while i < len(falling):
        if falling[i]:
            j = i
            while j < len(falling) and falling[j]:
                j += 1
            if j - i >= 2:
                runs.append((growth.index[i].asfreq("M", how="start"), growth.index[j - 1].asfreq("M", how="end")))
            i = j
        else:
            i += 1
    return runs


def score(found, recession_starts, first, last):
    """Hits and false alarms of the episodes, and how many recessions an inversion warned of."""
    hits, misses, open_ = [], [], []
    for a, _ in found:
        if a == first:
            continue  # inverted when the data starts: no first month
        nxt = [r for r in recession_starts if r >= a]
        if nxt and (nxt[0] - a).n <= WINDOW:
            hits.append((str(a), str(nxt[0]), (nxt[0] - a).n))
        elif (last - a).n < WINDOW:
            open_.append(str(a))
        else:
            misses.append(str(a))
    warned = []
    for r in recession_starts:
        if r <= first:
            continue
        warned.append((str(r), any(a < r and ((r - a).n <= WINDOW or a <= r <= b + GAP) for a, b in found)))
    return {"hits": hits, "false_alarms": misses, "too_recent": open_, "recessions_warned": warned}


def bands(periods):
    return [{"from": str(a), "to": str(b)} for a, b in periods]


def charts():
    out, numbers = {}, {}
    economics = Economics(start_date="1953-01-01", end_date="2025-12-31")

    # 1. the US term spread and the NBER recessions, 1962 to 2025
    probability = economics.get_yield_curve_recession_probability()
    probability.index = pd.PeriodIndex(probability.index, freq="M")
    spread = probability["Term Spread"].loc["1962-01":"2025-12"]
    if str(spread.index[0]) != "1962-01" or str(spread.index[-1]) != "2025-12":
        raise SystemExit(f"Incomplete Treasury yields ({spread.index[0]} to {spread.index[-1]}): FRED was not reachable, run again later")
    recession = economics.get_recession_indicator()["United States"]
    recession.index = pd.PeriodIndex(recession.index.to_timestamp() if hasattr(recession.index, "to_timestamp") else recession.index, freq="M")
    recession = recession.loc["1962-01":"2025-12"]
    us_recessions = starts_and_ends(recession)
    recession_starts = [a for a, _ in us_recessions]
    found = episodes(spread)
    us = score(found, recession_starts, spread.index[0], spread.index[-1])
    numbers["us"] = {
        "recessions": [(str(a), str(b)) for a, b in us_recessions],
        "episodes": [(str(a), str(b), (b - a).n + 1, round(float(spread.loc[a:b].min()), 4)) for a, b in found],
        **us,
        "inverted_share": float((spread < 0).mean()),
        "deepest": (str(spread.idxmin()), float(spread.min())),
        "lead_median": float(pd.Series([h[2] for h in us["hits"]]).median()),
        "lead_mean": float(pd.Series([h[2] for h in us["hits"]]).mean()),
    }
    out["yci-spread"] = chart(
        "line", "US term spread", [str(m) for m in spread.index],
        [{"name": "10-year minus 3-month", "data": values(spread)}], "percent",
        "10-year Treasury yield minus the 3-month Treasury bill yield, monthly averages, percentage points, January 1962 to December 2025; NBER recessions shaded",
        SOURCE_US, bands=bands(us_recessions),
        note=[
            "The bill yield is converted from its discount basis to a bond-equivalent yield, as the New York Fed does, so it compares with the 10-year yield.",
            f"The spread was below zero in {numbers['us']['inverted_share']:.0%} of the {len(spread)} months. The deepest inversion was {abs(spread.min()) * 100:.1f} percentage points in {spread.idxmin().strftime('%B %Y')}.",
            "The shaded months follow the NBER's dates from the month after a peak to the trough, as FRED's recession indicator does.",
        ],
    )

    # 2. months from the first inverted month to the recession
    labels = [h[0][:4] for h in us["hits"]]
    out["yci-lead"] = chart(
        "bar", "Months from the first inversion to the recession", labels,
        [{"name": "Months", "data": [h[2] for h in us["hits"]]}], "months",
        "Months from the first month with an inverted US curve (10-year minus 3-month) to the first month of the next NBER recession, inversions from 1962 to 2025",
        SOURCE_US,
        note=[
            "An episode is a run of inverted months less than 12 months apart, dated by its first month. The 1978 episode ran until 1981 and covers the recessions of 1980 and 1981.",
            f"Two episodes had no recession within 24 months: the one starting in {us['false_alarms'][0][:4]} (the next recession began 48 months later) and the one starting in November 2022, with no recession to December 2025.",
        ],
    )

    # 3. the New York Fed's probability, by the month it is calculated
    prob = probability["Recession Probability"].loc["1962-01":"2025-12"]
    after = prob.loc["1996-07":]
    numbers["prob"] = {
        "max_24m_before": {str(r): round(float(prob.loc[r - 24:r - 1].max()), 3) for r in recession_starts},
        "max_1962_1995": (str(prob.loc[:"1996-06"].idxmax()), float(prob.loc[:"1996-06"].max())),
        "max_after_1996": (str(after.idxmax()), float(after.max())),
        "max_1966_1967": float(prob.loc["1966":"1967"].max()),
        "months_above_30_after_1996": int((after > 0.3).sum()),
        "months_above_30_2022_2025": int((prob.loc["2022":"2025"] > 0.3).sum()),
        "max_2022_2025_rank_since": str(prob[prob >= prob.loc["2022":"2025"].max()].index[0]),
    }
    out["yci-prob"] = chart(
        "line", "Probability of a US recession twelve months ahead", [str(m) for m in prob.index],
        [{"name": "Recession probability", "data": values(prob, 4)}], "percent",
        "Probability of a recession twelve months later implied by the 10-year minus 3-month spread, New York Fed probit, by the month it is calculated, January 1962 to December 2025; NBER recessions shaded",
        SOURCE_PROB, bands=bands(us_recessions),
        note=[
            "Probability = N(-0.5333 - 0.6330 x spread in percentage points), with N the standard normal distribution: the coefficients that reproduce the New York Fed's published file. An inverted curve gives a probability above 30%.",
            "The coefficients are fitted on the whole history, so the line before 1996 is a probability that nobody could have calculated at the time.",
        ],
    )

    # 4. other markets: the OECD slope and GDP recessions
    slope = economics.get_yield_curve_slope(countries=list(COUNTRIES), period="monthly")
    slope.index = pd.PeriodIndex(slope.index, freq="M")
    growth = Economics(start_date="1953-01-01", end_date="2025-12-31", quarterly=True).get_gross_domestic_product_growth(countries=list(COUNTRIES))
    tabs, numbers["markets"] = [], {}
    total_hits = total_episodes = total_warned = total_recessions = 0
    for country, label in COUNTRIES.items():
        runs = gdp_recessions(growth[country])
        series = slope[country].dropna()
        first = max(series.index[0], growth[country].dropna().index[0].asfreq("M", how="start"))
        series = series.loc[first:"2025-12"]
        runs = [(a, b) for a, b in runs if b >= first]
        found_c = episodes(series)
        result = score(found_c, [a for a, _ in runs], series.index[0], series.index[-1])
        numbers["markets"][country] = {"from": str(first), "recessions": [(str(a), str(b)) for a, b in runs], **result}
        total_hits += len(result["hits"])
        total_episodes += len(result["hits"]) + len(result["false_alarms"])
        total_warned += sum(w for _, w in result["recessions_warned"])
        total_recessions += len(result["recessions_warned"])
        tabs.append(chart(
            "line", f"{label}: yield curve slope", [str(m) for m in series.index],
            [{"name": "10-year minus 3-month", "data": values(series)}], "percent",
            f"{label}, 10-year government bond yield minus the 3-month interbank rate, monthly averages, percentage points, {series.index[0].strftime('%B %Y')} to December 2025; two or more quarters of falling real GDP shaded",
            SOURCE_OECD, bands=bands([(max(a, first), b) for a, b in runs]), label=label,
        ))
    numbers["markets_total"] = {"hits": total_hits, "episodes": total_episodes, "warned": total_warned, "recessions": total_recessions}
    out["yci-markets"] = {
        "type": "tabs", "title": "Yield curve slope and recessions in four other economies", "tabs": tabs,
        "subtitle": "10-year government bond yield minus the 3-month interbank rate, percentage points; two or more quarters of falling real GDP shaded",
        "note": [
            "The data starts where both the slope and quarterly real GDP are available: Canada from 1961, France from 1980, the United Kingdom from 1986 and Germany from 1991.",
            "Without an official recession dating for every country, a recession here is two or more quarters in a row of falling real GDP, a rule that the NBER does not use. The short rate is the interbank rate, not a Treasury bill.",
        ],
        "source": SOURCE_OECD,
    }

    # 5. US stocks after the curve inverted
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    total = shiller["Real Total Return Price"] * shiller["Consumer Price Index"]
    twelve, to_recession, labels = [], [], []
    for a, _ in found:
        labels.append(str(a.year))
        twelve.append(float(total.loc[a + 12] / total.loc[a] - 1))
        nxt = [r for r in recession_starts if r >= a]
        to_recession.append(float(total.loc[nxt[0]] / total.loc[a] - 1) if nxt and (nxt[0] - a).n <= WINDOW else None)
    every_month = (total.shift(-12) / total - 1).loc["1962-01":"2024-12"]
    numbers["stocks"] = {
        "twelve": dict(zip(labels, [round(v, 4) for v in twelve])),
        "to_recession": dict(zip(labels, [None if v is None else round(v, 4) for v in to_recession])),
        "twelve_mean": float(pd.Series(twelve).mean()), "twelve_median": float(pd.Series(twelve).median()),
        "twelve_up": int((pd.Series(twelve) > 0).sum()),
        "every_month_mean": float(every_month.mean()), "every_month_up": float((every_month > 0).mean()),
        "to_recession_up": int(sum(1 for v in to_recession if v is not None and v > 0)),
    }
    gap = pd.Series(twelve) - numbers["stocks"]["every_month_mean"]
    numbers["stocks"]["gap_t"] = t_value = float(gap.mean() / (gap.std() / len(gap) ** 0.5))
    out["yci-stocks"] = chart(
        "bar", "US stocks after the curve inverted", labels,
        [{"name": "Next 12 months", "data": values(twelve, 4)},
         {"name": "Until the recession", "data": values(to_recession, 4)}],
        "percent",
        "Total return of the S&P Composite index with dividends, from the first month of each inversion episode, 1966 to 2022, monthly averages",
        SOURCE_STOCKS,
        note=[
            f"Over every 12-month window from January 1962 to December 2025 the index returned {numbers['stocks']['every_month_mean']:.1%} on average. The gap with the average after the nine inversions has a t-value of {t_value:.1f}, short of the 2.3 that nine cases need to be statistically significant at the 5% level.",
            "Shiller's prices are monthly averages of daily closes, so the returns run from one monthly average to another. The 1966 and 2022 episodes had no recession within 24 months and have no second bar.",
        ],
    )
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=str))
