"""The charts of /articles/credit-spreads-recession-signal.

Writes assets/data/article-charts/credit-spreads-recession-signal.json and nothing else. Everything comes through
the Finance Toolkit: the credit spread of Gilchrist and Zakrajšek and its excess bond premium (Federal Reserve
Board, monthly from 1973) and Moody's Baa and Aaa yields through FixedIncome, the US 10-year Treasury yield (OECD)
and the NBER recession months through Economics, and the prices of a high yield fund (VWEHX) and an intermediate
Treasury fund (VFITX) from Yahoo Finance through Toolkit.

A warning is a month in which a spread is at least 0.75 percentage points above its lowest level of the past 12
months, outside a recession. Months that do so within six months of each other are one episode. An episode is
followed by a recession when one starts within 18 months of its first month.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/credit-spreads-recession-signal.py
"""

import json
import logging
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Economics, FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "credit-spreads-recession-signal"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GZ_SOURCE = "Federal Reserve Board, GZ credit spread and excess bond premium (Gilchrist and Zakrajšek); NBER recession dates via FRED; data to 31 December 2025"
BAA_SOURCE = "Moody's corporate bond yields and the US 10-year Treasury yield (OECD), via FRED; NBER recession dates; data to 31 December 2025"
FUND_SOURCE = "Daily fund prices with distributions reinvested via Yahoo Finance; NBER recession dates via FRED; data to 31 December 2025"

THRESHOLD = 0.0075
HORIZON = 18


def values(series, digits=6):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def months(period):
    return pd.Period(period, "M")


def load():
    fixedincome = FixedIncome(start_date="1950-01-01", end_date="2025-12-31")
    economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

    gz = fixedincome.get_excess_bond_premium()
    gz.index = gz.index.astype(str)
    moodys = fixedincome.get_moodys_corporate_bond_yields(period="monthly")
    moodys.index = moodys.index.astype(str)
    treasury = economics.get_long_term_interest_rate(countries="United States", period="monthly")["United States"]
    treasury.index = treasury.index.astype(str)
    recession = economics.get_recession_indicator()["United States"]
    recession.index = recession.index.astype(str).str[:7]

    frame = pd.DataFrame(
        {
            "GZ": gz["GZ Credit Spread"],
            "EBP": gz["Excess Bond Premium"],
            "Baa": moodys["Baa"] - treasury,
            "BaaAaa": moodys["Baa"] - moodys["Aaa"],
            "Recession": recession,
        }
    ).loc["1953-04":"2025-12"]
    frame["Recession"] = frame["Recession"].fillna(0)

    funds = Toolkit(
        ["VWEHX", "VFITX"], start_date="1991-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None
    )
    prices = funds.get_historical_data(period="daily")["Adj Close"].astype(float)
    prices.index = prices.index.astype(str)
    monthly = prices.groupby(prices.index.str[:7]).last()
    return frame, monthly


def recessions(flag):
    index = list(flag.index)
    starts = [index[i] for i in range(1, len(flag)) if flag.iloc[i] == 1 and flag.iloc[i - 1] == 0]
    ends = [index[i - 1] for i in range(1, len(flag)) if flag.iloc[i] == 0 and flag.iloc[i - 1] == 1]
    return list(zip(starts, ends))


def warnings_of(rise, flag, starts, threshold=THRESHOLD, gap=6):
    """The first month of each episode in which the rise is at least the threshold, and what followed."""
    episodes, last = [], None
    for month, value in rise.dropna().items():
        if value >= threshold - 1e-12:
            if last is None or (months(month) - months(last)).n > gap:
                episodes.append(month)
            last = month
    out = []
    for month in episodes:
        if flag.get(month, 0) == 1:
            out.append({"month": month, "outcome": "during"})
            continue
        following = [s for s in starts if 0 < (months(s) - months(month)).n <= HORIZON]
        out.append(
            {"month": month, "outcome": "recession" if following else "false alarm", "lead": (months(following[0]) - months(month)).n if following else None}
        )
    return out


def bands(spans, first):
    return [{"from": s, "to": e} for s, e in spans if e >= first]


def charts():
    out, numbers = {}, {}
    frame, funds = load()
    spans = recessions(frame["Recession"])
    starts = [s for s, _ in spans]

    # 1. the spreads over time, with the recessions shaded
    gz = frame["GZ"].loc["1973-01":]
    baa = frame["Baa"]
    numbers["gz_average"] = gz.mean()
    numbers["gz_peak"] = (gz.idxmax(), gz.max())
    numbers["gz_dec_2025"] = gz.iloc[-1]
    numbers["baa_average"] = baa.mean()
    out["csr-spread"] = {
        "type": "tabs",
        "title": "US corporate credit spreads and recessions",
        "note": [
            "The GZ credit spread of Simon Gilchrist and Egon Zakrajšek is the average spread of the senior unsecured bonds of a large sample of US non-financial companies, each over a synthetic Treasury bond with the same cash flows. The Federal Reserve Board updates it every month.",
            "Moody's Baa yield is the average yield of seasoned corporate bonds with the lowest investment grade rating and maturities of 20 years or more, here minus the OECD's monthly average 10-year Treasury yield. Shaded months are recessions as dated by the NBER, from the month after the peak to the trough.",
        ],
        "source": GZ_SOURCE.replace("; NBER", "; Moody's corporate bond yields and the US 10-year Treasury yield (OECD), via FRED; NBER"),
        "tabs": [
            {
                "label": "Credit spread, 1973 to 2025",
                "type": "line",
                "title": "GZ credit spread of US corporate bonds",
                "subtitle": "Average spread over Treasuries with the same cash flows, monthly, January 1973 to December 2025, percentage points; recessions shaded",
                "x": list(gz.index),
                "series": [{"name": "GZ credit spread", "data": values(gz)}],
                "bands": bands(spans, "1973-01"),
                "format": "percent",
                "source": GZ_SOURCE,
            },
            {
                "label": "Baa bonds, 1953 to 2025",
                "type": "line",
                "title": "Moody's Baa corporate bond yield minus the 10-year Treasury yield",
                "subtitle": "Monthly, April 1953 to December 2025, percentage points; recessions shaded",
                "x": list(baa.index),
                "series": [{"name": "Baa minus 10-year Treasury", "data": values(baa)}],
                "bands": bands(spans, "1953-04"),
                "format": "percent",
                "source": BAA_SOURCE,
            },
        ],
    }

    # 2. how much each spread rose before each recession, and how much more during it
    def before_during(series, first):
        """The largest rise in the two years before a recession (from the end of the one before it, if later),
        and the rise from the month of the peak to the highest level during the recession or the six months after."""
        rows = []
        for k, (start, end) in enumerate(spans):
            i = frame.index.get_loc(start)
            low_i = i - 24
            if k > 0:
                low_i = max(low_i, frame.index.get_loc(spans[k - 1][1]) + 1)
            if low_i < 0 or frame.index[low_i] < first or series.iloc[low_i:i].isna().any():
                continue
            window = series.iloc[low_i:i]
            before = (window - window.cummin()).max()
            last = series.iloc[i - 1]
            j = frame.index.get_loc(end)
            peak = series.iloc[i : j + 7].max()
            rows.append({"start": start, "before": before, "during": peak - last, "last": last, "window_max": window.max(), "peak": peak})
        return pd.DataFrame(rows).set_index("start")

    gz_rows = before_during(frame["GZ"], "1973-01")
    baa_rows = before_during(frame["Baa"], "1953-04")
    numbers["gz_before_during"] = gz_rows.round(4).to_dict("index")
    numbers["baa_before_during"] = baa_rows.round(4).to_dict("index")
    numbers["baa_more_during"] = int((baa_rows["during"] > baa_rows["before"]).sum())
    numbers["gz_more_during"] = int((gz_rows["during"] > gz_rows["before"]).sum())

    def label(start):
        # the year of the NBER peak, the month before the first month of recession
        return str(months(start) - 1)[:4]

    out["csr-before"] = {
        "type": "tabs",
        "title": "Rise of the credit spread before and during US recessions",
        "note": [
            "Each recession is named after the year of its peak, the month the NBER dates as its start. The rise before is the largest rise from a low to a later level within the 24 months before, counted from the end of the previous recession when that is later, so a rise that faded before the recession still counts.",
            "The two years before 1973 are not in the GZ data and the Baa data starts in April 1953, so the recessions that started in November 1973 (GZ) and July 1953 (Baa) are left out.",
        ],
        "source": GZ_SOURCE.replace("; NBER", "; Moody's corporate bond yields and the US 10-year Treasury yield (OECD), via FRED; NBER"),
        "tabs": [
            {
                "label": "Credit spread, 6 recessions",
                "type": "bar",
                "title": "Rise of the GZ credit spread before and during each recession",
                "subtitle": "Percentage points: the largest rise in the two years before the recession, and the rise from the month it began to the peak during the recession or the six months after",
                "x": [label(s) for s in gz_rows.index],
                "series": [
                    {"name": "Before the recession", "data": values(gz_rows["before"])},
                    {"name": "During the recession", "data": values(gz_rows["during"])},
                ],
                "format": "percent",
                "source": GZ_SOURCE,
            },
            {
                "label": "Baa bonds, 10 recessions",
                "type": "bar",
                "title": "Rise of the Baa spread before and during each recession",
                "subtitle": "Percentage points: the largest rise in the two years before the recession, and the rise from the month it began to the peak during the recession or the six months after",
                "x": [label(s) for s in baa_rows.index],
                "series": [
                    {"name": "Before the recession", "data": values(baa_rows["before"])},
                    {"name": "During the recession", "data": values(baa_rows["during"])},
                ],
                "format": "percent",
                "source": BAA_SOURCE,
            },
        ],
    }

    # 3. the warning rule: a rise of three quarters of a point above the low of the past 12 months
    rise = gz - gz.rolling(12).min()
    gz_warnings = warnings_of(rise, frame["Recession"], starts)
    numbers["gz_warnings"] = gz_warnings
    covered = [s for s in starts if s > "1974-01"]
    ahead = [s for s in covered if any(w["outcome"] == "recession" and 0 < (months(s) - months(w["month"])).n <= HORIZON for w in gz_warnings)]
    numbers["gz_recessions_covered"] = covered
    numbers["gz_recessions_ahead"] = ahead

    # the same rule at other thresholds and for the other measures
    def summary(series, threshold, first=None):
        s = series.dropna() if first is None else series.loc[first:].dropna()
        r = s - s.rolling(12).min()
        w = warnings_of(r, frame["Recession"], starts, threshold)
        cov = [x for x in starts if x > r.dropna().index[0]]
        hit = [x for x in cov if any(v["outcome"] == "recession" and 0 < (months(x) - months(v["month"])).n <= HORIZON for v in w)]
        return {
            "recessions": len(cov),
            "ahead": hit,
            "false_alarms": [v["month"] for v in w if v["outcome"] == "false alarm"],
            "during": [v["month"] for v in w if v["outcome"] == "during"],
        }

    numbers["rule_gz"] = {t: summary(frame["GZ"], t, "1973-01") for t in (0.005, 0.0075, 0.01)}
    numbers["rule_baa"] = {t: summary(frame["Baa"], t) for t in (0.005, 0.0075, 0.01)}
    numbers["rule_baa_aaa"] = summary(frame["BaaAaa"], THRESHOLD)
    numbers["rule_ebp"] = {t: summary(frame["EBP"], t, "1973-01") for t in (0.005, 0.0075, 0.01)}

    out["csr-rule"] = {
        "type": "line",
        "title": "Rise of the GZ credit spread above its low of the past 12 months",
        "subtitle": "Monthly, December 1973 to December 2025, percentage points; recessions shaded, warning level of 0.75 points dashed",
        "x": list(rise.dropna().index),
        "series": [
            {"name": "Rise above 12-month low", "data": values(rise.dropna())},
            {"name": "Warning level", "data": [THRESHOLD] * len(rise.dropna()), "reference": True},
        ],
        "bands": bands(spans, "1973-12"),
        "markers": [
            {"x": "1998-08", "label": "Russia, LTCM"},
            {"x": "2011-08", "label": "Euro crisis"},
            {"x": "2015-09", "label": "Oil slump"},
            {"x": "2022-06", "label": "Fed hikes"},
        ],
        "format": "percent",
        "note": [
            "A warning is a month outside a recession in which the spread is at least 0.75 percentage points above its lowest level of the past 12 months; months within six months of each other count as one warning. A warning counts as followed by a recession when one starts within 18 months.",
            "By that rule the spread gave nine warnings from 1974 to 2025. Three were followed by a recession (those starting in March 2001, December 2007 and February 2020), and six were not.",
        ],
        "source": GZ_SOURCE,
    }

    # 4. the high yield market itself: a high yield fund against a Treasury fund
    both = funds.loc["1991-12":, ["VWEHX", "VFITX"]].dropna()
    relative = both["VWEHX"] / both["VFITX"]
    behind = relative / relative.rolling(12, min_periods=1).max() - 1
    fund_rise = -behind
    fund_warnings = warnings_of(fund_rise, frame["Recession"], starts, 0.05)
    numbers["fund_warnings"] = fund_warnings
    numbers["fund_behind_before"] = {s: round(float(behind.loc[str(months(s) - 12) : str(months(s) - 1)].min()), 4) for s in starts if s > "1993-01"}
    numbers["fund_worst"] = (behind.idxmin(), behind.min())
    out["csr-junk"] = {
        "type": "line",
        "title": "High yield fund against a Treasury fund",
        "subtitle": "How far the high yield fund was behind its best lead on the Treasury fund of the past 12 months, monthly, December 1992 to December 2025, %; recessions shaded",
        "x": list(behind.loc["1992-12":].index),
        "series": [{"name": "Behind its best lead", "data": values(behind.loc["1992-12":]), "area": "down"}],
        "bands": bands(spans, "1992-12"),
        "markers": [
            {"x": "1998-08", "label": "Russia, LTCM"},
            {"x": "2011-08", "label": "Euro crisis"},
            {"x": "2015-12", "label": "Oil slump"},
            {"x": "2022-06", "label": "Fed hikes"},
        ],
        "format": "percent",
        "note": [
            "The high yield fund is the Vanguard High-Yield Corporate Fund (VWEHX) and the Treasury fund the Vanguard Intermediate-Term Treasury Fund (VFITX), both with distributions reinvested. The line is the value of the first relative to the second, against its highest point of the past 12 months.",
            "A fall of 5% or more outside a recession happened in eight episodes from 1993 to 2025. Three came before a recession (in 2000, 2007 and at the end of 2018), and five did not (1998, 2010, 2011, 2015 and 2022).",
        ],
        "source": FUND_SOURCE,
    }
    return out, numbers


def main():
    out, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(numbers, indent=1, default=str))


if __name__ == "__main__":
    main()
