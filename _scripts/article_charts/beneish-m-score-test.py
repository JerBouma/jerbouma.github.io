"""The charts of /articles/beneish-m-score-test.

Writes assets/data/article-charts/beneish-m-score-test.json and nothing else. The members of the S&P 500 at every
month-end and their daily returns (adjusted for splits and dividends, cleaned of the same price errors) are those of
/articles/lottery-stocks-skewness, kept in RETURNS_CACHE by `_scripts/article_charts/lottery-stocks-skewness.py`
(run that first on a new machine); the sectors come from the company profiles that
`_scripts/article_charts/altman-z-score-test.py` keeps in PROFILE_CACHE, and the return on assets criterion of the
next year from the Piotroski scores that `_scripts/article_charts/piotroski-f-score-test.py` keeps in PIO_CACHE. The
eight-variable and five-variable Beneish M-Score (`toolkit.models.get_beneish_m_score`) of every company that was ever
a member are kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/beneish-m-score-test.py

The scores are yearly (fiscal years 1990 to 2024 for the flags, 1990 to 2023 for the returns, as 2024 has no full year
of returns before the end of 2025). Each score counts from 1 May of the next year, for a company that was a member at
the end of April and has prices in the month before. Financial companies and real estate are left out, as in Beneish
(1999). The return over the year from 1 May is set against the equally weighted average member over the same days.
"""

import glob
import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "beneish-m-score-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("BMS_CACHE", "/root/.cache/website-tools/beneish-m-score"))
RETURNS_CACHE = Path(os.environ.get("BMS_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
PROFILE_CACHE = Path(os.environ.get("BMS_PROFILE_CACHE", "/root/.cache/website-tools/altman-z-score"))
PIO_CACHE = Path(os.environ.get("BMS_PIO_CACHE", "/root/.cache/website-tools/piotroski-f-score"))
SOURCE = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate"]
THRESHOLD = -1.78
WEIGHTS = {"Days Sales in Receivables Index": 0.92, "Gross Margin Index": 0.528, "Asset Quality Index": 0.404,
           "Sales Growth Index": 0.892, "Depreciation Index": 0.115, "SGA Expenses Index": -0.172,
           "Total Accruals to Total Assets": 4.679, "Leverage Index": -0.327}
FIFTHS = ["Lowest", "2", "3", "4", "Highest"]


def load_scores(tickers):
    """The eight- and five-variable Beneish M-Score of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (CACHE / "m").mkdir(parents=True, exist_ok=True)
    eight, five = [], []
    for i in range(0, len(tickers), 40):
        path = CACHE / "m" / f"m_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
            pd.to_pickle({"eight": toolkit.models.get_beneish_m_score(method="eight"),
                          "five": toolkit.models.get_beneish_m_score(method="five")}, path)
        result = pd.read_pickle(path)
        eight.append(result["eight"])
        five.append(result["five"])
    out = []
    for frame in (eight, five):
        frame = pd.concat(frame)
        frame = frame[~frame.index.duplicated()]
        frame.columns = [int(str(c)) for c in frame.columns]
        out.append(frame)
    return out


def load_roa_up():
    """Piotroski's criterion that the return on assets rose against the year before (1 or 0)."""
    parts = [pd.read_pickle(path)["piotroski"] for path in sorted(glob.glob(str(PIO_CACHE / "f" / "f_*.pkl")))]
    scores = pd.concat(parts)
    scores = scores[~scores.index.duplicated()]
    scores.columns = [int(str(c)) for c in scores.columns]
    return scores.xs("Change in Return on Assets Criteria", level=1)


def load_sectors():
    profiles = [pd.read_pickle(path)["profile"].T for path in sorted(glob.glob(str(PROFILE_CACHE / "z" / "z_*.pkl")))]
    profiles = pd.concat(profiles)
    return profiles[~profiles.index.duplicated()]["Sector"]


def load_returns():
    """Daily returns of every member, kept after it left the index, with the price errors of the lottery article removed."""
    parts = [pd.read_pickle(path)["Return"] for path in sorted(glob.glob(str(RETURNS_CACHE / "returns_*.pkl")))]
    returns = pd.concat(parts, axis=1)
    returns = returns.loc[:, ~returns.columns.duplicated()]
    if hasattr(returns.index, "to_timestamp"):
        returns.index = returns.index.to_timestamp()
    returns = returns.loc["1989-12-01":"2025-12-31"]
    month = returns.index.to_period("M")
    big = returns.abs() > 0.25
    stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3  # a jump after a stale week
    price = (1 + returns.fillna(0)).cumprod()
    undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1  # a jump undone within a week
    returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
    splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
    returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
    flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3  # illiquid or wrong listing
    returns = returns.where(~flat.loc[month].set_axis(returns.index))
    returns = returns.drop(columns=[t for t in ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"] if t in returns.columns])
    for day, ticker in [("1997-02-19", "VZ"), ("1995-05-22", "AN")]:
        returns.loc[day, ticker] = np.nan
    return returns


def build_study():
    members = json.loads((RETURNS_CACHE / "members.json").read_text())
    returns = load_returns()
    tickers = sorted(set().union(*[set(v) for v in members.values()]))
    eight, five = load_scores(tickers)
    sector = load_sectors()
    roa_up = load_roa_up()
    score = eight.xs("Beneish M-Score", level=1)
    score5 = five.xs("Beneish M-Score", level=1)
    growth = eight.xs("Sales Growth Index", level=1)

    month = returns.index.to_period("M") - 1
    mask = pd.DataFrame({m: returns.columns.isin(members.get(str(m), [])) for m in month.unique()}, index=returns.columns).T
    average = returns.where(mask.loc[month].to_numpy()).mean(axis=1).fillna(0)

    rows = []
    for year in range(1990, 2025):
        i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
        full = len(returns) - i >= 252
        market = (1 + average.iloc[i : i + 252]).prod() - 1
        for ticker in members.get(f"{year + 1}-04", []):
            if ticker not in score.index or year not in score.columns or pd.isna(score.at[ticker, year]):
                continue
            if not isinstance(sector.get(ticker), str) or not sector.get(ticker) or sector.get(ticker) in LEFT_OUT:
                continue
            if ticker not in returns.columns or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
                continue
            own = (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 if full else np.nan
            rows.append({
                "Ticker": ticker, "Year": year, "Sector": sector[ticker], "M": score.at[ticker, year],
                "M5": score5.at[ticker, year] if ticker in score5.index else np.nan, "SGI": growth.at[ticker, year],
                "Return": own, "Average": market,
                "ROA up next year": roa_up.at[ticker, year + 1] if ticker in roa_up.index and year + 1 in roa_up.columns else np.nan,
            })
    study = pd.DataFrame(rows)
    study["Excess"] = study["Return"] - study["Average"]
    study["Flag"] = study["M"] > THRESHOLD
    study["Fifth"] = study.groupby("Year")["M"].transform(lambda m: pd.qcut(m.rank(method="first"), 5, labels=False)) + 1
    study["Growth fifth"] = study.groupby("Year")["SGI"].transform(lambda g: pd.qcut(g.rank(method="first"), 5, labels=False)) + 1
    # the score with sales growth set to no change (a Sales Growth Index of 1)
    study["M without growth"] = study["M"] - WEIGHTS["Sales Growth Index"] * (study["SGI"] - 1)
    return study, eight


def t_value(gap):
    return gap.mean() / gap.std() * np.sqrt(len(gap))


def flag_gap(frame, column):
    per_year = frame.groupby(["Year", column])["Excess"].mean().unstack()
    return (per_year[True] - per_year[False]).dropna()


def fifth_gap(frame, column="M"):
    fifth = frame.groupby("Year")[column].transform(lambda m: pd.qcut(m.rank(method="first"), 5, labels=False)) + 1
    per_year = frame.assign(F=fifth).groupby(["Year", "F"])["Excess"].mean().unstack()
    return per_year[5] - per_year[1], per_year


def main():
    study, eight = build_study()
    returns = study.dropna(subset=["Excess"])

    flags = study.groupby("Year")["Flag"].mean()
    roa_up = study.groupby("Flag")["ROA up next year"].mean()
    gap, per_fifth = fifth_gap(returns)
    flagged = flag_gap(returns, "Flag")
    per_flag = returns.groupby(["Year", "Flag"])["Excess"].mean().unstack().mean()
    before, after = gap[gap.index <= 2001], gap[gap.index >= 2002]
    fifths_before, fifths_after = per_fifth[per_fifth.index <= 2001].mean(), per_fifth[per_fifth.index >= 2002].mean()
    by_growth = study.groupby("Growth fifth")["Flag"].mean()
    no_growth = returns.assign(F=returns["M without growth"] > THRESHOLD)
    gap_no_growth = flag_gap(no_growth, "F")
    gap_slow = flag_gap(returns[returns["Growth fifth"] < 5], "Flag")
    gap_ng_fifths, _ = fifth_gap(returns, "M without growth")
    five = returns.dropna(subset=["M5"]).assign(F=lambda f: f["M5"] > -2.22)
    gap_five = flag_gap(five, "F")

    # which index drives the extreme scores
    extreme = study[(study["M"] > 5) | (study["M"] < -10)]
    drivers = []
    for ticker, year in zip(extreme["Ticker"], extreme["Year"]):
        values = eight.loc[ticker][year]
        drivers.append(max(WEIGHTS, key=lambda k: abs(WEIGHTS[k] * values[k])))

    stats = {
        "company-years": len(study), "companies": study["Ticker"].nunique(), "flagged": int(study["Flag"].sum()),
        "flag share": round(study["Flag"].mean(), 4), "flags per year": round(study.groupby("Year")["Flag"].sum().mean(), 1),
        "flag share by year": flags.round(3).to_dict(), "return company-years": len(returns),
        "flagged share of top growth fifth": round((study[study["Flag"]]["Growth fifth"] == 5).mean(), 3),
        "flag by growth fifth": by_growth.round(3).to_dict(), "flag share without growth": round((study["M without growth"] > THRESHOLD).mean(), 4),
        "roa up next year": roa_up.round(3).to_dict(),
        "flag sectors": study[study["Flag"]]["Sector"].value_counts(normalize=True).round(3).to_dict(),
        "fifths": per_fifth.mean().round(4).to_dict(), "fifth gap": round(gap.mean(), 4), "t": round(t_value(gap), 2),
        "before": [round(before.mean(), 4), round(t_value(before), 2), len(before)],
        "after": [round(after.mean(), 4), round(t_value(after), 2), len(after)],
        "fifths before": fifths_before.round(4).to_dict(), "fifths after": fifths_after.round(4).to_dict(),
        "flag gap": [round(flagged.mean(), 4), round(t_value(flagged), 2)],
        "flag excess": per_flag.round(4).to_dict(),
        "flag volatility": returns.groupby("Flag")["Return"].std().round(3).to_dict(),
        "flag gap without growth": [round(gap_no_growth.mean(), 4), round(t_value(gap_no_growth), 2)],
        "fifth gap without growth": [round(gap_ng_fifths.mean(), 4), round(t_value(gap_ng_fifths), 2)],
        "flag gap without fastest fifth": [round(gap_slow.mean(), 4), round(t_value(gap_slow), 2)],
        "five-variable": [round((study["M5"] > -2.22).mean(), 4), round(gap_five.mean(), 4), round(t_value(gap_five), 2)],
        "extreme": [len(extreme), pd.Series(drivers).value_counts().to_dict()],
        "gap by year": gap.round(3).to_dict(),
    }
    print(json.dumps(stats, indent=1, default=str))

    charts = {}
    charts["bms-flags"] = {
        "title": "S&P 500 companies flagged by the Beneish M-Score",
        "subtitle": "share of non-financial members with an eight-variable M-Score above -1.78 on the annual accounts, by fiscal year, 1990 to 2024",
        "source": SOURCE, "type": "line", "area": True, "format": "percent", "digits": 0, "x": [str(y) for y in flags.index],
        "series": [{"name": "Flagged", "data": [round(v, 4) for v in flags]}],
        "note": [
            "The M-Score weighs eight changes in the annual accounts against the year before: receivables against sales, the gross margin, the share of assets that are not current assets or property, sales growth, the depreciation rate, overhead costs against sales, debt against assets and accruals (profit minus operating cash flow) against assets (Beneish, 1999).",
            f"{len(study):,} company-years of {study['Ticker'].nunique()} companies, {int(study['Flag'].sum())} of them flagged, about {study.groupby('Year')['Flag'].sum().mean():.0f} a year. Financial companies and real estate are left out, as in Beneish's sample.",
        ],
    }
    charts["bms-profit"] = {
        "title": "Return on assets up in the next year, flagged or not",
        "subtitle": "share of S&P 500 non-financial members whose return on assets rose in the fiscal year after the M-Score, fiscal years 1990 to 2024",
        "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": ["Flagged (above -1.78)", "Not flagged"],
        "series": [{"name": "Return on assets up", "data": [round(roa_up[True], 4), round(roa_up[False], 4)]}],
        "note": ["Return on assets is net income over the total assets at the start of the year, as in the Piotroski F-Score, whose criterion is used here. Companies without accounts for the next year, for example after a takeover, are left out."],
    }
    charts["bms-returns"] = {
        "title": "Return in the year after the Beneish M-Score",
        "type": "tabs",
        "tabs": [
            {"label": "By fifth", "title": "Return against the average member, by M-Score fifth",
             "subtitle": "average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS,
             "series": [{"name": "1990 to 2023", "data": [round(per_fifth.mean()[k], 4) for k in range(1, 6)]}]},
            {"label": "Flagged or not", "title": "Return against the average member, flagged or not",
             "subtitle": "average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": ["Flagged (above -1.78)", "Not flagged"],
             "series": [{"name": "1990 to 2023", "data": [round(per_flag[True], 4), round(per_flag[False], 4)]}]},
        ],
        "note": [
            f"The fifths are formed on the M-Score among the members of each fiscal year. Averaged per fiscal year, the highest fifth trailed the lowest by {-gap.mean() * 100:.1f} percentage points a year over {len(gap)} years (t-value {t_value(gap):.1f}), too large to be chance.",
            f"Averaged per fiscal year, flagged companies trailed the others by {-flagged.mean() * 100:.1f} percentage points a year (t-value {t_value(flagged):.1f}), a difference that could be chance. A company without prices in the year, for example after a takeover, earns the average member for the missing days.",
        ],
    }
    charts["bms-years"] = {
        "title": "Highest minus lowest M-Score fifth, by year",
        "type": "tabs",
        "tabs": [
            {"label": "By year", "title": "Highest minus lowest M-Score fifth, by year",
             "subtitle": "average return against the average member of the fifth with the highest M-Score minus that of the lowest, by fiscal year of the score, 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": [str(y) for y in gap.index],
             "series": [{"name": "Highest minus lowest", "data": [round(v, 4) for v in gap]}],
             "markers": [{"x": "1999", "label": "Beneish (1999)"}, {"x": "2002", "label": "Sarbanes-Oxley"}]},
            {"label": "Before and after 2002", "title": "Return against the average member, by M-Score fifth, before and after 2002",
             "subtitle": "average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 1990 to 2001 and 2002 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS,
             "series": [{"name": "1990 to 2001", "data": [round(fifths_before[k], 4) for k in range(1, 6)]},
                        {"name": "2002 to 2023", "data": [round(fifths_after[k], 4) for k in range(1, 6)]}]},
        ],
        "note": [
            "Each bar is the return over the year from 1 May after the fiscal year: the bar of 2001 runs from May 2002 to April 2003.",
            f"Fiscal years 1990 to 2001: {before.mean() * 100:.1f} percentage points a year (t-value {t_value(before):.1f}); 2002 to 2023: {after.mean() * 100:.1f} points (t-value {t_value(after):.1f}). Beneish, Lee and Nichols (2013) report a similar weakening for flagged companies in all US stocks: they trailed the others by 14.6 percentage points a year from 1993 to 2001 and by 2.7 points from 2002 to 2010, in size-adjusted returns.",
        ],
    }
    charts["bms-growth"] = {
        "title": "Flagged by the M-Score, by sales growth",
        "subtitle": "share of S&P 500 non-financial members with an M-Score above -1.78, by fifth of sales growth against the year before, fiscal years 1990 to 2024",
        "source": SOURCE, "type": "bar", "format": "percent", "digits": 0,
        "x": ["Slowest", "2", "3", "4", "Fastest"],
        "series": [{"name": "Flagged", "data": [round(by_growth[k], 4) for k in range(1, 6)]}],
        "note": [
            f"The fifths are formed on the Sales Growth Index (sales over sales a year earlier) among the members of each fiscal year. {(study[study['Flag']]['Growth fifth'] == 5).mean():.0%} of the flagged company-years are in the fastest-growing fifth.",
            f"With sales growth set to no change in the score, {(study['M without growth'] > THRESHOLD).mean():.1%} of company-years are flagged, and flagged companies earned about the same as the others ({abs(gap_no_growth.mean()) * 100:.1f} percentage points a year, t-value {abs(t_value(gap_no_growth)):.1f}). Sorted into fifths on that score, the highest fifth still trailed the lowest by {-gap_ng_fifths.mean() * 100:.1f} points a year (t-value {t_value(gap_ng_fifths):.1f}).",
        ],
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))


if __name__ == "__main__":
    main()
