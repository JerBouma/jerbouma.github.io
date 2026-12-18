"""The charts of /articles/piotroski-f-score-test.

Writes assets/data/article-charts/piotroski-f-score-test.json and nothing else. The members of the S&P 500 at every
month-end and their daily returns (adjusted for splits and dividends, cleaned of the same price errors) are those of
/articles/lottery-stocks-skewness, kept in RETURNS_CACHE by `_scripts/article_charts/lottery-stocks-skewness.py`
(run that first on a new machine); the sectors come from the company profiles that
`_scripts/article_charts/altman-z-score-test.py` keeps in PROFILE_CACHE. The Piotroski F-Score with its nine
criteria (`toolkit.models.get_piotroski_score`) and the price-to-book ratio at the end of each fiscal year
(`toolkit.ratios.get_price_to_book_ratio`) of every company that was ever a member are kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/piotroski-f-score-test.py

The scores are yearly (fiscal years 1990 to 2023; 2024 has no full year of returns before the end of 2025). Each
score counts from 1 May of the next year, when the annual report of almost every company is out, for a company that
was a member at the end of April and has prices in the month before. Financial companies and real estate are left
out, as is each company's first scored year after 1990 (the year before may be missing from the statements). The
value fifth is the fifth of those companies with the highest book-to-market ratio (one over price to book, positive
book value only) in that fiscal year. The return over the year from 1 May is set against the equally weighted
average member over the same days.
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

SLUG = "piotroski-f-score-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("PIO_CACHE", "/root/.cache/website-tools/piotroski-f-score"))
RETURNS_CACHE = Path(os.environ.get("PIO_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
PROFILE_CACHE = Path(os.environ.get("PIO_PROFILE_CACHE", "/root/.cache/website-tools/altman-z-score"))
SOURCE = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate"]
GROUPS = ["Low", "Middle", "High"]
LABELS = {"Low": "Low (0 to 3)", "Middle": "Middle (4 to 7)", "High": "High (8 or 9)"}


def load_scores(tickers):
    """The Piotroski F-Score with its criteria and the price-to-book ratio of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (CACHE / "f").mkdir(parents=True, exist_ok=True)
    scores, ratios = [], []
    for i in range(0, len(tickers), 40):
        path = CACHE / "f" / f"f_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
            pd.to_pickle({"piotroski": toolkit.models.get_piotroski_score(),
                          "pb": toolkit.ratios.get_price_to_book_ratio()}, path)
        result = pd.read_pickle(path)
        scores.append(result["piotroski"])
        ratios.append(result["pb"])
    scores = pd.concat(scores)
    scores = scores[~scores.index.duplicated()]
    scores.columns = [int(str(c)) for c in scores.columns]
    ratios = pd.concat(ratios)
    ratios = ratios[~ratios.index.duplicated()]
    ratios.columns = [int(str(c)) for c in ratios.columns]
    return scores, ratios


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
    criteria, ratios = load_scores(tickers)
    sector = load_sectors()
    score = criteria.xs("Piotroski Score", level=1)
    profitable = criteria.xs("Return on Assets Criteria", level=1)
    improving = criteria.xs("Change in Return on Assets Criteria", level=1)

    # the equally weighted average member each day (members at the end of the month before)
    month = returns.index.to_period("M") - 1
    mask = pd.DataFrame({m: returns.columns.isin(members.get(str(m), [])) for m in month.unique()}, index=returns.columns).T
    average = returns.where(mask.loc[month].to_numpy()).mean(axis=1).fillna(0)

    rows = []
    for year in range(1990, 2025):
        i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
        if len(returns) - i < 252:
            continue
        market = (1 + average.iloc[i : i + 252]).prod() - 1
        for ticker in members.get(f"{year + 1}-04", []):
            if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
                continue
            if not isinstance(sector.get(ticker), str) or not sector.get(ticker) or sector.get(ticker) in LEFT_OUT:
                continue
            if year == score.loc[ticker].first_valid_index() and year > 1990:  # the year before may be missing
                continue
            if criteria.loc[ticker][year].isna().any():
                continue
            if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a reused symbol
                continue
            own = (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1
            pb = ratios.at[ticker, year] if ticker in ratios.index and year in ratios.columns else np.nan
            rows.append({
                "Ticker": ticker, "Year": year, "Sector": sector[ticker], "F": score.at[ticker, year], "PB": pb,
                "Return": own, "Average": market,
                "Profit next year": profitable.at[ticker, year + 1] if year + 1 in profitable.columns else np.nan,
                "Better next year": improving.at[ticker, year + 1] if year + 1 in improving.columns else np.nan,
            })
    study = pd.DataFrame(rows)
    study["Excess"] = study["Return"] - study["Average"]
    study["BM"] = np.where(study["PB"] > 0, 1 / study["PB"], np.nan)
    study["Value"] = study.groupby("Year")["BM"].transform(lambda bm: bm.rank(pct=True) > 0.8)
    study["Group"] = pd.cut(study["F"], [-1, 3, 7, 9], labels=GROUPS)
    return study


def yearly_gap(frame, low=3, high=8):
    """The average excess return of the high scores minus that of the low scores, per fiscal year."""
    group = np.where(frame["F"] <= low, "Low", np.where(frame["F"] >= high, "High", None))
    per_year = frame.assign(G=group).dropna(subset=["G"]).groupby(["Year", "G"])["Excess"].mean().unstack()
    return (per_year["High"] - per_year["Low"]).dropna()


def per_year_means(frame):
    """The average return against the average member per group, averaged over the fiscal years that have both a low and a high score."""
    per_year = frame.groupby(["Year", "Group"], observed=True)["Excess"].mean().unstack()
    return per_year.dropna(subset=["Low", "High"]).mean()


def t_value(gap):
    return gap.mean() / gap.std() * np.sqrt(len(gap))


def main():
    study = build_study()
    value = study[study["Value"]]

    shares = pd.DataFrame({
        "All": study["F"].value_counts(normalize=True).reindex(range(10), fill_value=0),
        "Value": value["F"].value_counts(normalize=True).reindex(range(10), fill_value=0),
    })
    profit = pd.DataFrame({
        "All": study.groupby("Group", observed=True)["Profit next year"].mean(),
        "Value": value.groupby("Group", observed=True)["Profit next year"].mean(),
    })
    better = pd.DataFrame({
        "All": study.groupby("Group", observed=True)["Better next year"].mean(),
        "Value": value.groupby("Group", observed=True)["Better next year"].mean(),
    })
    excess = pd.DataFrame({"All": per_year_means(study), "Value": per_year_means(value)})
    pooled = value.groupby("Group", observed=True)["Excess"].mean()
    buckets = pd.cut(value["F"], [-1, 2, 3, 4, 5, 6, 7, 9], labels=["0 to 2", "3", "4", "5", "6", "7", "8 or 9"])
    by_score = value.groupby(buckets, observed=True)["Excess"].agg(["mean", "count"])
    gap = yearly_gap(value)
    gap_all = yearly_gap(study)
    spread = value.groupby("Group", observed=True)["Excess"].quantile([0.1, 0.5, 0.9]).unstack()
    volatility = value.groupby("Group", observed=True)["Return"].std()
    halves = {"to 1999": gap[gap.index < 2000], "from 2000": gap[gap.index >= 2000]}

    stats = {
        "company-years": len(study), "companies": study["Ticker"].nunique(), "value company-years": len(value),
        "years": f"{study['Year'].min()}-{study['Year'].max()}",
        "counts": study["Group"].value_counts().to_dict(), "value counts": value["Group"].value_counts().to_dict(),
        "share by score": shares.round(4).to_dict(), "profit next year": profit.round(3).to_dict(), "better next year": better.round(3).to_dict(),
        "excess": excess.round(4).to_dict(), "value fifth excess": round(value["Excess"].mean(), 4), "pooled value": pooled.round(4).to_dict(),
        "by score": by_score.round(4).to_dict(),
        "gap value": round(gap.mean(), 4), "t value": round(t_value(gap), 2), "gap years": len(gap),
        "gap positive years": int((gap > 0).sum()),
        "gap all": round(gap_all.mean(), 4), "t all": round(t_value(gap_all), 2),
        "halves": {k: [round(v.mean(), 4), round(t_value(v), 2), len(v)] for k, v in halves.items()},
        "alternatives": {f"{lo} vs {hi}": [round(yearly_gap(value, lo, hi).mean(), 4), round(t_value(yearly_gap(value, lo, hi)), 2)]
                         for lo, hi in [(1, 8), (2, 8), (3, 7), (4, 7)]},
        "without 2008": [round(gap.drop(2008).mean(), 4), round(t_value(gap.drop(2008)), 2)],
        "2008": value[value["Year"] == 2008].groupby("Group", observed=True)["Excess"].mean().round(3).to_dict(),
        "spread": spread.round(3).to_dict(), "volatility": volatility.round(3).to_dict(),
        "per year value": value.groupby(["Year", "Group"], observed=True)["Excess"].mean().unstack().round(3).to_dict(),
        "per year counts": value.groupby(["Year", "Group"], observed=True).size().unstack().describe().round(1).to_dict(),
    }
    print(json.dumps(stats, indent=1, default=str))

    charts = {}
    charts["pio-scores"] = {
        "title": "S&P 500 companies by Piotroski F-Score",
        "subtitle": "share of company-years with each score on the annual accounts, all non-financial members and the value fifth, fiscal years 1990 to 2023",
        "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": [str(s) for s in range(10)],
        "series": [{"name": "All members", "data": [round(v, 4) for v in shares["All"]]},
                   {"name": "Value fifth", "data": [round(v, 4) for v in shares["Value"]]}],
        "note": [
            "The F-Score adds one point for each of nine signals in the annual accounts: a profit, a positive operating cash flow, a higher return on assets than a year earlier, cash flow above profit, less long-term debt, a higher current ratio, no new shares, a higher gross margin and a higher asset turnover (Piotroski, 2000).",
            f"The value fifth is the fifth of the members with the highest book-to-market ratio in each fiscal year. {len(study):,} company-years of {study['Ticker'].nunique()} companies, {len(value):,} of them in the value fifth.",
        ],
    }
    charts["pio-profit"] = {
        "title": "The accounts in the year after the Piotroski F-Score",
        "type": "tabs",
        "tabs": [
            {"label": "Profitable", "title": "Profitable in the next year, by F-Score group",
             "subtitle": "share of companies with a net profit in the fiscal year after the score, S&P 500 non-financial members, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": [LABELS[g] for g in GROUPS],
             "series": [{"name": "All members", "data": [round(profit.loc[g, "All"], 4) for g in GROUPS]},
                        {"name": "Value fifth", "data": [round(profit.loc[g, "Value"], 4) for g in GROUPS]}]},
            {"label": "Return on assets up", "title": "Return on assets up in the next year, by F-Score group",
             "subtitle": "share of companies whose return on assets rose in the fiscal year after the score, S&P 500 non-financial members, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": [LABELS[g] for g in GROUPS],
             "series": [{"name": "All members", "data": [round(better.loc[g, "All"], 4) for g in GROUPS]},
                        {"name": "Value fifth", "data": [round(better.loc[g, "Value"], 4) for g in GROUPS]}]},
        ],
        "note": ["A net profit and a rise in the return on assets are two of Piotroski's nine signals, here measured in the year after the score. Companies without accounts for the next year, for example after a takeover, are left out of this chart."],
    }
    charts["pio-returns"] = {
        "title": "Return in the year after the Piotroski F-Score",
        "type": "tabs",
        "tabs": [
            {"label": "Value fifth", "title": "Return against the average member in the value fifth, by F-Score group",
             "subtitle": "average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": [LABELS[g] for g in GROUPS],
             "series": [{"name": "Value fifth", "data": [round(excess.loc[g, "Value"], 4) for g in GROUPS]}]},
            {"label": "All members", "title": "Return against the average member, all members, by F-Score group",
             "subtitle": "average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": [LABELS[g] for g in GROUPS],
             "series": [{"name": "All members", "data": [round(excess.loc[g, "All"], 4) for g in GROUPS]}]},
        ],
        "note": [
            f"Piotroski's high group scores 8 or 9 and his low group 0 or 1. In the S&P 500 a score of 0 or 1 is rare ({int((value['F'] <= 1).sum())} company-years in the value fifth), so the low group here is 0 to 3.",
            f"Each group's return is averaged per fiscal year first and then over the {len(gap)} years that have both a low and a high score in the value fifth, so a year with many companies counts as much as one with few. High minus low: {gap.mean() * 100:.1f} percentage points a year (t-value {t_value(gap):.1f}); among all members {gap_all.mean() * 100:.1f} points (t-value {t_value(gap_all):.1f}). Both differences could be chance.",
            f"Pooled over all company-years instead, low scores in the value fifth earned {pooled['Low']:+.1%} against the average member and high scores {pooled['High']:+.1%}, because a few years with many low scores and large rebounds, such as the scores of 1990 and 2008, then weigh more.",
            f"A company without prices in the year, for example after a takeover, earns the average member for the missing days. The value fifth holds on average {value.groupby(['Year', 'Group'], observed=True).size().unstack()['High'].mean():.0f} high and {value.groupby(['Year', 'Group'], observed=True).size().unstack()['Low'].mean():.0f} low scores per fiscal year.",
        ],
    }
    charts["pio-years"] = {
        "title": "High minus low Piotroski F-Score, by year",
        "subtitle": "average return against the average member of the value fifth companies scoring 8 or 9, minus that of those scoring 0 to 3, by fiscal year of the score, 1990 to 2023",
        "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": [str(y) for y in gap.index],
        "series": [{"name": "High minus low", "data": [round(v, 4) for v in gap]}],
        "markers": [{"x": "2000", "label": "Paper published"}, {"x": "2008", "label": "2009 rebound"}],
        "note": [
            f"Each bar is the return over the year from 1 May after the fiscal year: the bar of 2008 runs from May 2009 to April 2010, the rebound after the financial crisis, when low scores in the value fifth beat the average member by {value[(value['Year'] == 2008) & (value['Group'] == 'Low')]['Excess'].mean():.0%}.",
            f"Fiscal years to 1999: {halves['to 1999'].mean() * 100:.1f} percentage points a year (t-value {t_value(halves['to 1999']):.1f}); from 2000: {halves['from 2000'].mean() * 100:.1f} points (t-value {t_value(halves['from 2000']):.1f}). Without 2008: {gap.drop(2008).mean() * 100:.1f} points. Other cut-offs: 0 to 2 against 8 or 9 {yearly_gap(value, 2, 8).mean() * 100:.1f} points, 0 to 3 against 7 to 9 {yearly_gap(value, 3, 7).mean() * 100:.1f} points. Fiscal year 1994 has no low score in the value fifth.",
        ],
    }
    charts["pio-spread"] = {
        "title": "Spread of returns in the value fifth, by Piotroski F-Score group",
        "subtitle": "return against the average member over the year after the score: the 10th percentile, the median and the 90th percentile, fiscal years 1990 to 2023",
        "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": [LABELS[g] for g in GROUPS],
        "series": [{"name": "Worst tenth", "data": [round(spread.loc[g, 0.1], 4) for g in GROUPS]},
                   {"name": "Median", "data": [round(spread.loc[g, 0.5], 4) for g in GROUPS]},
                   {"name": "Best tenth", "data": [round(spread.loc[g, 0.9], 4) for g in GROUPS]}],
        "note": [f"Standard deviation of the one-year returns: {volatility['Low']:.0%} for low scores, {volatility['High']:.0%} for high scores."],
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))


if __name__ == "__main__":
    main()
