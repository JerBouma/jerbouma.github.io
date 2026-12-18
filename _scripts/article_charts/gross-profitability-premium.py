"""The charts of /articles/gross-profitability-premium.

Writes assets/data/article-charts/gross-profitability-premium.json and nothing else. The members of the S&P 500 at
every month-end and their daily returns (adjusted for splits and dividends, cleaned of the same price errors) are
those of /articles/lottery-stocks-skewness, kept in RETURNS_CACHE by `_scripts/article_charts/lottery-stocks-skewness.py`
(run that first on a new machine); the sectors come from the company profiles that
`_scripts/article_charts/altman-z-score-test.py` keeps in PROFILE_CACHE, the return on assets from
`_scripts/article_charts/accruals-anomaly.py` (ROA_CACHE) and the price-to-book ratios from
`_scripts/article_charts/piotroski-f-score-test.py` (PB_CACHE). The gross profitability
(`toolkit.ratios.get_gross_profitability`) and the gross margin (`toolkit.ratios.get_gross_margin`) of every company
that was ever a member are kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gross-profitability-premium.py

Gross profitability is Novy-Marx's (2013) gross profit (revenue minus cost of goods sold) over the total assets at the
end of the fiscal year, on the yearly accounts (fiscal years 1990 to 2023; 2024 has no full year of returns before the
end of 2025). Each ratio counts from 1 May of the next year, for a company that was a member at the end of April and
has prices in the month before. Financial companies and real estate are left out, as in Novy-Marx (2013). The return
over the year from 1 May is set against the equally weighted average member over the same days.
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

SLUG = "gross-profitability-premium"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("GPR_CACHE", "/root/.cache/website-tools/gross-profitability"))
RETURNS_CACHE = Path(os.environ.get("GPR_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
PROFILE_CACHE = Path(os.environ.get("GPR_PROFILE_CACHE", "/root/.cache/website-tools/altman-z-score"))
ROA_CACHE = Path(os.environ.get("GPR_ROA_CACHE", "/root/.cache/website-tools/accruals-anomaly"))
PB_CACHE = Path(os.environ.get("GPR_PB_CACHE", "/root/.cache/website-tools/piotroski-f-score"))
SOURCE = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate"]
FIFTHS = ["Lowest", "2", "3", "4", "Highest"]
LAST_IN_PAPER = 2009  # Novy-Marx's returns run to December 2010; fiscal year 2009 is followed from May 2010


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(c)) for c in frame.columns]
    return frame


def load_gross(tickers):
    """The gross profitability and the gross margin of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (CACHE / "g").mkdir(parents=True, exist_ok=True)
    gpa, margin = [], []
    for i in range(0, len(tickers), 40):
        path = CACHE / "g" / f"g_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
            pd.to_pickle({"gpa": toolkit.ratios.get_gross_profitability(),
                          "gm": toolkit.ratios.get_gross_margin()}, path)
        result = pd.read_pickle(path)
        if "gpa" in result:
            gpa.append(result["gpa"])
        if "gm" in result:
            margin.append(result["gm"])
    return by_year(gpa), by_year(margin)


def load_roa():
    return by_year([pd.read_pickle(path)["roa"] for path in sorted(glob.glob(str(ROA_CACHE / "a" / "a_*.pkl")))])


def load_pb():
    return by_year([pd.read_pickle(path)["pb"] for path in sorted(glob.glob(str(PB_CACHE / "f" / "f_*.pkl")))
                    if "pb" in pd.read_pickle(path)])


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


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


def build_study():
    members = json.loads((RETURNS_CACHE / "members.json").read_text())
    returns = load_returns()
    tickers = sorted(set().union(*[set(v) for v in members.values()]))
    gpa, margin = load_gross(tickers)
    roa, pb = load_roa(), load_pb()
    sector = load_sectors()

    month = returns.index.to_period("M") - 1
    mask = pd.DataFrame({m: returns.columns.isin(members.get(str(m), [])) for m in month.unique()}, index=returns.columns).T
    average = returns.where(mask.loc[month].to_numpy()).mean(axis=1).fillna(0)

    def get(frame, ticker, year):
        return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan

    rows = []
    for year in range(1990, 2025):
        i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
        full = len(returns) - i >= 252
        market = (1 + average.iloc[i : i + 252]).prod() - 1
        for ticker in members.get(f"{year + 1}-04", []):
            value = get(gpa, ticker, year)
            if pd.isna(value) or not np.isfinite(value):
                continue
            if not isinstance(sector.get(ticker), str) or not sector.get(ticker) or sector.get(ticker) in LEFT_OUT:
                continue
            if ticker not in returns.columns or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
                continue
            own = (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 if full else np.nan
            ratio = get(pb, ticker, year)
            rows.append({
                "Ticker": ticker, "Year": year, "Sector": sector[ticker], "GPA": value,
                "GPA next": get(gpa, ticker, year + 1), "Margin": get(margin, ticker, year),
                "ROA": get(roa, ticker, year), "BM": 1 / ratio if ratio and ratio > 0 else np.nan,
                "Return": own, "Average": market,
            })
    study = pd.DataFrame(rows)
    study["Excess"] = study["Return"] - study["Average"]
    study["Fifth"] = study.groupby("Year")["GPA"].transform(fifths)
    return study


def t_value(gap):
    gap = gap.dropna()
    return gap.mean() / gap.std() * np.sqrt(len(gap))


def fifth_gap(frame, column="GPA"):
    """Highest minus lowest fifth per year, and the average excess return per year and fifth."""
    frame = frame.dropna(subset=[column])
    fifth = frame.groupby("Year")[column].transform(fifths)
    per_year = frame.assign(F=fifth).groupby(["Year", "F"])["Excess"].mean().unstack()
    return per_year[5] - per_year[1], per_year


def within_sector(frame, column="GPA"):
    rank = frame.groupby(["Year", "Sector"])[column].transform(
        lambda v: fifths(v) if v.notna().sum() >= 10 else pd.Series(np.nan, index=v.index))
    per = frame.assign(F=rank).dropna(subset=["F"]).groupby(["Year", "F"])["Excess"].mean().unstack()
    return per[5] - per[1]


def combined(frame, share=0.3):
    """Novy-Marx's large-cap strategy: rank on gross profitability and book-to-market, add the ranks, and take the
    companies with the highest combined rank minus those with the lowest."""
    frame = frame.dropna(subset=["GPA", "BM"])
    score = frame.groupby("Year")["GPA"].rank(pct=True) + frame.groupby("Year")["BM"].rank(pct=True)
    pct = score.groupby(frame["Year"]).rank(pct=True)
    high = frame[pct > 1 - share].groupby("Year")["Excess"].mean()
    low = frame[pct <= share].groupby("Year")["Excess"].mean()
    return high - low, high, low


def main():
    study = build_study()
    returns = study.dropna(subset=["Excess"])

    gap, per_fifth = fifth_gap(returns)
    roa_gap, roa_fifth = fifth_gap(returns, "ROA")
    value_gap, value_fifth = fifth_gap(returns, "BM")
    both = returns.dropna(subset=["GPA", "BM"])
    gap_b, _ = fifth_gap(both)
    value_b, _ = fifth_gap(both, "BM")
    mix = (gap_b + value_b) / 2
    combo, combo_high, combo_low = combined(returns)
    sector_gap = within_sector(returns)
    margin_gap, _ = fifth_gap(returns, "Margin")
    bm_by_fifth = study.groupby("Fifth")["BM"].median()
    gpa_by_fifth = study.groupby("Fifth")["GPA"].median()
    persistence = study.dropna(subset=["GPA next"]).groupby("Year").apply(
        lambda f: f["GPA"].rank().corr(f["GPA next"].rank())).mean()
    stay = study.dropna(subset=["GPA next"]).copy()
    stay["Next fifth"] = stay.groupby("Year")["GPA next"].transform(fifths)
    top_stays = (stay.loc[stay["Fifth"] == 5, "Next fifth"] == 5).mean()
    sector_top = study[study["Fifth"] == 5]["Sector"].value_counts(normalize=True).round(3).head(6).to_dict()
    sector_bottom = study[study["Fifth"] == 1]["Sector"].value_counts(normalize=True).round(3).head(6).to_dict()
    sector_median = study.groupby("Sector")["GPA"].median().sort_values().round(3).to_dict()
    ex = study[(study["Year"] == 2023)].sort_values("GPA")[["Ticker", "GPA", "Sector"]]

    def split(series, cut=LAST_IN_PAPER):
        return [round(series.loc[:cut].mean(), 4), round(t_value(series.loc[:cut]), 2),
                round(series.loc[cut + 1 :].mean(), 4), round(t_value(series.loc[cut + 1 :]), 2)]

    stats = {
        "company-years": len(study), "companies": study["Ticker"].nunique(), "return company-years": len(returns),
        "per year": returns.groupby("Year").size().agg(["min", "max"]).to_dict(),
        "median gpa by fifth": gpa_by_fifth.round(3).to_dict(), "median bm by fifth": bm_by_fifth.round(3).to_dict(),
        "rank persistence": round(persistence, 3), "top fifth stays top": round(top_stays, 3),
        "fifths": per_fifth.mean().round(4).to_dict(), "gap": [round(gap.mean(), 4), round(t_value(gap), 2), len(gap), int((gap > 0).sum())],
        "roa fifths": roa_fifth.mean().round(4).to_dict(), "roa gap": [round(roa_gap.mean(), 4), round(t_value(roa_gap), 2)],
        "value fifths": value_fifth.mean().round(4).to_dict(), "value gap": [round(value_gap.mean(), 4), round(t_value(value_gap), 2)],
        "same sample gp/value": [round(gap_b.mean(), 4), round(value_b.mean(), 4), round(gap_b.std(), 4), round(value_b.std(), 4)],
        "corr gp value": round(gap_b.corr(value_b), 3),
        "mix": [round(mix.mean(), 4), round(mix.std(), 4), round(t_value(mix), 2), int((mix > 0).sum()), len(mix)],
        "sharpe-like gp/value/mix": [round(gap_b.mean() / gap_b.std(), 2), round(value_b.mean() / value_b.std(), 2), round(mix.mean() / mix.std(), 2)],
        "combo 30%": [round(combo.mean(), 4), round(combo.std(), 4), round(t_value(combo), 2), round(combo_high.mean(), 4), round(combo_low.mean(), 4)],
        "gap split (to FY2009, from FY2010)": split(gap), "value split": split(value_b), "mix split": split(mix),
        "combo split": split(combo), "roa split": split(roa_gap),
        "gap split 2012": split(gap, 2011),
        "within sector": [round(sector_gap.mean(), 4), round(t_value(sector_gap), 2)] + split(sector_gap),
        "margin gap": [round(margin_gap.mean(), 4), round(t_value(margin_gap), 2)],
        "sector top": sector_top, "sector bottom": sector_bottom, "sector median": sector_median,
        "gap without 1999-2000": [round(gap.drop([1999, 2000], errors="ignore").mean(), 4)],
        "gap by year": gap.round(3).to_dict(), "value by year": value_b.round(3).to_dict(),
        "2023 lowest": ex.head(5).values.tolist(), "2023 highest": ex.tail(8).values.tolist(),
    }
    for key, value in stats.items():
        print(key, json.dumps(value, default=str))

    years = [str(y) for y in gap.index]
    before, after = f"1990 to {LAST_IN_PAPER}", f"{LAST_IN_PAPER + 1} to 2023"
    charts = {}
    charts["gpr-fifths"] = {
        "title": "Return in the year after the accounts, by gross profitability fifth",
        "type": "tabs",
        "tabs": [
            {"label": "Return", "title": "Return in the year after the accounts, by gross profitability fifth",
             "subtitle": "S&P 500 non-financial members, average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS, "xname": "Gross profitability, fifth",
             "series": [{"name": "1990 to 2023", "data": [round(per_fifth.mean()[k], 4) for k in range(1, 6)]}]},
            {"label": "Price to book", "title": "Price-to-book ratio, by gross profitability fifth",
             "subtitle": "S&P 500 non-financial members, median price-to-book ratio at the end of the fiscal year, fiscal years 1990 to 2024",
             "source": SOURCE, "type": "bar", "format": "number", "digits": 1, "x": FIFTHS, "xname": "Gross profitability, fifth",
             "series": [{"name": "Median price to book", "data": [round(1 / bm_by_fifth[k], 2) for k in range(1, 6)]}]},
        ],
        "note": [
            "Gross profitability is Novy-Marx's (2013) measure: revenue minus the cost of goods sold, over the total assets at the end of the fiscal year. The fifths are formed among the members of each fiscal year and averaged per year, so a year with few companies counts as much as one with many.",
            f"Averaged over {len(gap)} years, the most profitable fifth beat the least profitable by {gap.mean() * 100:.1f} percentage points a year (t-value {t_value(gap):.1f}, ahead in {int((gap > 0).sum())} of {len(gap)} years), a difference that could be chance. Novy-Marx found 0.26% a month (about 3 points a year, t-value 1.9) among the largest US stocks from 1963 to 2010, also short of the usual bar.",
            "A company without prices in the year, for example after a takeover, earns the average member for the missing days. The price-to-book ratio is the median within each fifth, on positive book values only.",
        ],
    }
    charts["gpr-value"] = {
        "title": "Most minus least profitable fifth, and value minus growth, by year",
        "subtitle": "S&P 500 non-financial members, return against the average member of the highest fifth minus the lowest, on gross profitability and on book-to-market, by fiscal year of the accounts, 1990 to 2023",
        "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": years,
        "series": [{"name": "Profitability", "data": [round(v, 4) for v in gap_b]},
                   {"name": "Value", "data": [round(v, 4) for v in value_b]}],
        "note": [
            f"Each bar is the return over the year from 1 May after the fiscal year: the bars of 2008 run from May 2009 to April 2010. Value is the fifth with the highest book-to-market ratio (one over price to book at the end of the fiscal year) minus the fifth with the lowest. Both use the companies with a positive book value.",
            f"The correlation between the two yearly gaps is {gap_b.corr(value_b):.2f}; Novy-Marx found -0.57 for all US stocks and -0.58 for the largest. A half-half mix of the two earned {mix.mean() * 100:.1f} points a year with a standard deviation of {mix.std() * 100:.1f} points, against {gap_b.std() * 100:.1f} for profitability alone and {value_b.std() * 100:.1f} for value alone.",
        ],
    }
    splits = [("Profitability", gap), ("Value", value_b), ("Combined", combo)]
    charts["gpr-years"] = {
        "title": "Profitability and value combined, by year",
        "type": "tabs",
        "tabs": [
            {"label": "By year", "title": "Profitability and value combined, by year",
             "subtitle": "S&P 500 non-financial members, return against the average member of the 30% with the highest combined rank on gross profitability and book-to-market minus the 30% with the lowest, by fiscal year of the accounts, 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": [str(y) for y in combo.index],
             "series": [{"name": "Highest minus lowest combined rank", "data": [round(v, 4) for v in combo]}],
             "markers": [{"x": str(LAST_IN_PAPER + 1), "label": "After his sample"}]},
            {"label": "Before and after", "title": "Profitability, value and both combined, before and after his sample",
             "subtitle": f"S&P 500 non-financial members, average yearly return against the average member of the highest minus the lowest fifth (profitability, value) and of the highest minus the lowest 30% of the combined rank, fiscal years {before} and {after}",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": [name for name, _ in splits],
             "series": [{"name": before, "data": [split(series)[0] for _, series in splits]},
                        {"name": after, "data": [split(series)[2] for _, series in splits]}]},
        ],
        "note": [
            "The combined rank follows Novy-Marx's strategy for the 500 largest stocks: each year the members are ranked on gross profitability and on book-to-market, the two ranks are added, and the 30% with the highest sum are set against the 30% with the lowest. Profitability and value are the highest minus the lowest fifth.",
            f"Novy-Marx's returns run to December 2010, so fiscal year {LAST_IN_PAPER}, followed from May {LAST_IN_PAPER + 1}, is the last one inside his sample. Fiscal years {before}: combined {split(combo)[0] * 100:.1f} points a year (t-value {split(combo)[1]:.1f}), value {split(value_b)[0] * 100:.1f}, profitability {split(gap)[0] * 100:.1f}. Fiscal years {after}: combined {split(combo)[2] * 100:.1f}, value {split(value_b)[2] * 100:.1f}, profitability {split(gap)[2] * 100:.1f} (t-value {split(gap)[3]:.1f}). His own combined strategy earned 0.62% a month from 1963 to 2010.",
        ],
    }
    checks = [("Gross profit", gap), ("Within sector", sector_gap), ("Gross margin", margin_gap), ("Net profit", roa_gap)]
    order = sorted(sector_median, key=sector_median.get, reverse=True)
    charts["gpr-checks"] = {
        "title": "Most minus least profitable fifth, four ways",
        "type": "tabs",
        "tabs": [
            {"label": "Four sorts", "title": "Most minus least profitable fifth, four ways",
             "subtitle": "S&P 500 non-financial members, average yearly return against the average member of the highest fifth minus the lowest, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": [name for name, _ in checks],
             "series": [{"name": "1990 to 2023", "data": [round(series.mean(), 4) for _, series in checks]}]},
            {"label": "By sector", "title": "Gross profitability by sector",
             "subtitle": "S&P 500 non-financial members, median gross profit over total assets, fiscal years 1990 to 2024",
             "source": SOURCE, "type": "hbar", "format": "percent", "digits": 0, "x": order,
             "series": [{"name": "Median gross profitability", "data": [sector_median[s] for s in order]}]},
        ],
        "note": [
            "Gross profit: the fifths on gross profit over total assets among all members of the year. Within sector: the fifths are formed within each sector with at least ten companies in the year. Gross margin: gross profit over revenue. Net profit: the return on assets, net income over the average total assets.",
            f"Utilities were {sector_bottom.get('Utilities', 0):.0%} of the least profitable fifth, and consumer companies (cyclical and defensive) {sector_top.get('Consumer Cyclical', 0) + sector_top.get('Consumer Defensive', 0):.0%} of the most profitable. {top_stays:.0%} of the companies in the most profitable fifth were there again the next year. Within sectors the gap is {sector_gap.mean() * 100:.1f} points a year; Novy-Marx found the measure stronger, not weaker, after taking out the industry average, in all US stocks from 1963 to 2010.",
        ],
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))
    return study, returns


if __name__ == "__main__":
    main()
