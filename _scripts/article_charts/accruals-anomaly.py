"""The charts of /articles/accruals-anomaly.

Writes assets/data/article-charts/accruals-anomaly.json and nothing else. The members of the S&P 500 at every
month-end and their daily returns (adjusted for splits and dividends, cleaned of the same price errors) are those of
/articles/lottery-stocks-skewness, kept in RETURNS_CACHE by `_scripts/article_charts/lottery-stocks-skewness.py`
(run that first on a new machine); the sectors come from the company profiles that
`_scripts/article_charts/altman-z-score-test.py` keeps in PROFILE_CACHE, and the sales growth from the Beneish
M-Score inputs that `_scripts/article_charts/beneish-m-score-test.py` keeps in BMS_CACHE. The accruals ratios
(`toolkit.models.get_accruals_ratio`) and the return on assets (`toolkit.ratios.get_return_on_assets`) of every
company that was ever a member are kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/accruals-anomaly.py

The accruals are Sloan's (1996) balance sheet accruals over the average total assets, on the yearly accounts (fiscal
years 1990 to 2024; 1990 to 2023 for the returns, as 2024 has no full year of returns before the end of 2025). Each
ratio counts from 1 May of the next year, for a company that was a member at the end of April and has prices in the
month before. Financial companies and real estate are left out, as in Sloan (1996). The return over the year from
1 May is set against the equally weighted average member over the same days.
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

SLUG = "accruals-anomaly"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("ACR_CACHE", "/root/.cache/website-tools/accruals-anomaly"))
RETURNS_CACHE = Path(os.environ.get("ACR_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
PROFILE_CACHE = Path(os.environ.get("ACR_PROFILE_CACHE", "/root/.cache/website-tools/altman-z-score"))
BMS_CACHE = Path(os.environ.get("ACR_BMS_CACHE", "/root/.cache/website-tools/beneish-m-score"))
SOURCE = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate"]
FIFTHS = ["Lowest", "2", "3", "4", "Highest"]
SLOAN, BROAD = "Balance Sheet Accruals Ratio", "Cash Flow Accruals Ratio"


def load_accruals(tickers):
    """The accruals ratios and the return on assets of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (CACHE / "a").mkdir(parents=True, exist_ok=True)
    accruals, roa = [], []
    for i in range(0, len(tickers), 40):
        path = CACHE / "a" / f"a_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
            pd.to_pickle({"accruals": toolkit.models.get_accruals_ratio(),
                          "roa": toolkit.ratios.get_return_on_assets()}, path)
        result = pd.read_pickle(path)
        accruals.append(result["accruals"])
        roa.append(result["roa"])
    accruals = pd.concat(accruals)
    accruals = accruals[~accruals.index.duplicated()]
    accruals.columns = [int(str(c)) for c in accruals.columns]
    roa = pd.concat(roa)
    roa = roa[~roa.index.duplicated()]
    roa.columns = [int(str(c)) for c in roa.columns]
    return accruals, roa


def load_growth():
    parts = [pd.read_pickle(path)["eight"] for path in sorted(glob.glob(str(BMS_CACHE / "m" / "m_*.pkl")))]
    frame = pd.concat(parts)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(c)) for c in frame.columns]
    return frame.xs("Sales Growth Index", level=1)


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
    accruals, roa = load_accruals(tickers)
    sloan = accruals.xs(SLOAN, level=1)
    broad = accruals.xs(BROAD, level=1)
    sector = load_sectors()
    growth = load_growth()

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
            value = get(sloan, ticker, year)
            if pd.isna(value):
                continue
            if not isinstance(sector.get(ticker), str) or not sector.get(ticker) or sector.get(ticker) in LEFT_OUT:
                continue
            if ticker not in returns.columns or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
                continue
            own = (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 if full else np.nan
            rows.append({
                "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Accruals": value,
                "Broad": get(broad, ticker, year), "ROA": get(roa, ticker, year), "ROA next": get(roa, ticker, year + 1),
                "SGI": get(growth, ticker, year), "Return": own, "Average": market,
            })
    study = pd.DataFrame(rows)
    study["Excess"] = study["Return"] - study["Average"]
    study["Cash"] = study["ROA"] - study["Accruals"]
    study["Fifth"] = study.groupby("Year")["Accruals"].transform(fifths)
    return study


def t_value(gap):
    gap = gap.dropna()
    return gap.mean() / gap.std() * np.sqrt(len(gap))


def fifth_gap(frame, column="Accruals", by="Year"):
    """Highest minus lowest fifth per year, and the average excess return per year and fifth."""
    fifth = frame.groupby(by)[column].transform(fifths)
    per_year = frame.assign(F=fifth).groupby(["Year", "F"])["Excess"].mean().unstack()
    return per_year[5] - per_year[1], per_year


def main():
    study = build_study()
    returns = study.dropna(subset=["Excess"])

    # profit next year: within each fifth of return on assets, accruals above or below the median of that fifth
    profit = study.dropna(subset=["ROA", "ROA next"]).copy()
    profit["Fell"] = profit["ROA next"] < profit["ROA"]
    profit["ROA fifth"] = profit.groupby("Year")["ROA"].transform(fifths)
    profit["High"] = profit.groupby(["Year", "ROA fifth"])["Accruals"].transform(lambda a: a > a.median())
    fell = profit.groupby(["ROA fifth", "High"])["Fell"].mean().unstack()
    fell_by_accrual_fifth = profit.groupby("Fifth")["Fell"].mean()
    roa_by_fifth = profit.groupby("Fifth")["ROA"].median()

    # Sloan's persistence regression: return on assets next year on its accrual and cash parts (1% tails clipped)
    clipped = profit[["ROA", "ROA next", "Accruals"]].apply(lambda c: c.clip(*c.quantile([0.01, 0.99])))
    x = np.c_[np.ones(len(clipped)), clipped["Accruals"], clipped["ROA"] - clipped["Accruals"]]
    persistence = np.linalg.lstsq(x, clipped["ROA next"], rcond=None)[0]

    # returns: highest minus lowest fifth per year, shown as lowest minus highest (Sloan's hedge)
    gap, per_fifth = fifth_gap(returns)
    spread = -gap
    before, after = spread.loc[:2001], spread.loc[2002:]
    fifths_before, fifths_after = per_fifth.loc[:2001].mean(), per_fifth.loc[2002:].mean()

    # sensitivity checks
    def split(series):
        return [round(series.loc[:2001].mean(), 4), round(series.loc[2002:].mean(), 4)]

    def within_sector(frame, column="Accruals"):
        rank = frame.groupby(["Year", "Sector"])[column].transform(
            lambda v: fifths(v) if v.notna().sum() >= 10 else pd.Series(np.nan, index=v.index))
        per = frame.assign(F=rank).dropna(subset=["F"]).groupby(["Year", "F"])["Excess"].mean().unstack()
        return per[1] - per[5]

    sector_spread = within_sector(returns)
    broad_gap, _ = fifth_gap(returns.dropna(subset=["Broad"]), "Broad")
    broad_spread = -broad_gap
    growth = study.groupby("Year")["SGI"].transform(fifths)
    slow = returns[growth.loc[returns.index] < 5]
    slow_gap, _ = fifth_gap(slow)
    slow_spread = -slow_gap
    no_dotcom = spread.drop([1998, 1999, 2000])

    stats = {
        "company-years": len(study), "companies": study["Ticker"].nunique(), "return company-years": len(returns),
        "per year": returns.groupby("Year").size().agg(["min", "max"]).to_dict(),
        "extreme accruals": [round(study["Accruals"].min(), 1), round(study["Accruals"].max(), 1), int((study["Accruals"].abs() > 1).sum())],
        "median accruals": round(study["Accruals"].median(), 4),
        "fell by roa fifth": fell.round(3).to_dict(), "fell high vs low": [round(fell[True].mean(), 3), round(fell[False].mean(), 3)],
        "fell by accrual fifth": fell_by_accrual_fifth.round(3).to_dict(), "median roa by accrual fifth": roa_by_fifth.round(4).to_dict(),
        "persistence (const, accruals, cash)": persistence.round(3).tolist(),
        "fifths": per_fifth.mean().round(4).to_dict(), "spread": [round(spread.mean(), 4), round(t_value(spread), 2), len(spread)],
        "before": [round(before.mean(), 4), round(t_value(before), 2), len(before), int((before > 0).sum())],
        "after": [round(after.mean(), 4), round(t_value(after), 2), len(after), int((after > 0).sum())],
        "1990-1995": round(spread.loc[:1995].mean(), 4), "1996-2001": round(spread.loc[1996:2001].mean(), 4),
        "fifths before": fifths_before.round(4).to_dict(), "fifths after": fifths_after.round(4).to_dict(),
        "without 1998-2000 before": [round(no_dotcom.loc[:2001].mean(), 4), round(t_value(no_dotcom.loc[:2001]), 2)],
        "within sector": split(sector_spread) + [round(t_value(sector_spread.loc[:2001]), 2)],
        "cash flow accruals": split(broad_spread) + [round(broad_spread.mean(), 4), round(t_value(broad_spread), 2)],
        "without fastest growers": split(slow_spread),
        "highest fifth in fastest growth": round((growth[study["Fifth"] == 5] == 5).mean(), 3),
        "lowest fifth in fastest growth": round((growth[study["Fifth"] == 1] == 5).mean(), 3),
        "technology share": [round((study.loc[study["Fifth"] == 5, "Sector"] == "Technology").mean(), 3), round((study["Sector"] == "Technology").mean(), 3)],
        "spread by year": spread.round(3).to_dict(),
    }
    print(json.dumps(stats, indent=1, default=str))

    charts = {}
    charts["acr-profit"] = {
        "title": "Return on assets lower the next year, by level of accruals",
        "subtitle": "share of S&P 500 non-financial members whose return on assets fell in the next fiscal year, by fifth of return on assets, with accruals above or below the median of that fifth, fiscal years 1990 to 2024",
        "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": ["Lowest", "2", "3", "4", "Highest"],
        "xname": "Return on assets, fifth",
        "series": [{"name": "Low accruals", "data": [round(fell.loc[k, False], 4) for k in range(1, 6)]},
                   {"name": "High accruals", "data": [round(fell.loc[k, True], 4) for k in range(1, 6)]}],
        "note": [
            "Accruals are Sloan's (1996): the change in current assets other than cash, minus the change in current liabilities other than short-term debt and taxes payable, minus depreciation, over the average total assets of the year. Return on assets is net income over the average total assets.",
            f"The companies are first sorted into fifths on their return on assets within each fiscal year, and then split at the median accruals of their fifth into low and high accruals, so the comparison is between companies with about the same profit. Across the five groups, {fell[True].mean():.0%} of the companies with high accruals saw their return on assets fall the next year, against {fell[False].mean():.0%} of those with low accruals. Companies without accounts for the next year, for example after a takeover, are left out.",
            f"In Sloan's regression of next year's return on assets on its two parts, one point of accruals carried over as {persistence[1]:.2f} points and one point of cash flow as {persistence[2]:.2f} (1% tails clipped). Sloan found 0.765 and 0.855 for 1962 to 1991.",
        ],
    }
    charts["acr-returns"] = {
        "title": "Return in the year after the accounts, by accruals fifth",
        "subtitle": "average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 1990 to 2023",
        "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS, "xname": "Accruals, fifth",
        "series": [{"name": "1990 to 2023", "data": [round(per_fifth.mean()[k], 4) for k in range(1, 6)]}],
        "note": [
            f"The fifths are formed on the accruals ratio among the members of each fiscal year and averaged per year, so a year with few companies counts as much as one with many. Averaged over {len(spread)} years, the lowest fifth beat the highest by {spread.mean() * 100:.1f} percentage points a year (t-value {t_value(spread):.1f}), a difference that could be chance.",
            "A company without prices in the year, for example after a takeover, earns the average member for the missing days.",
        ],
    }
    charts["acr-years"] = {
        "title": "Lowest minus highest accruals fifth, by year",
        "type": "tabs",
        "tabs": [
            {"label": "By year", "title": "Lowest minus highest accruals fifth, by year",
             "subtitle": "average return against the average member of the fifth with the lowest accruals minus that of the highest, by fiscal year of the accounts, 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": [str(y) for y in spread.index],
             "series": [{"name": "Lowest minus highest", "data": [round(v, 4) for v in spread]}],
             "markers": [{"x": "1996", "label": "Sloan (1996)"}]},
            {"label": "Before and after 2002", "title": "Return against the average member, by accruals fifth, before and after 2002",
             "subtitle": "average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 1990 to 2001 and 2002 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS, "xname": "Accruals, fifth",
             "series": [{"name": "1990 to 2001", "data": [round(fifths_before[k], 4) for k in range(1, 6)]},
                        {"name": "2002 to 2023", "data": [round(fifths_after[k], 4) for k in range(1, 6)]}]},
        ],
        "note": [
            "Each bar is the return over the year from 1 May after the fiscal year: the bar of 2001 runs from May 2002 to April 2003.",
            f"Fiscal years 1990 to 2001: {before.mean() * 100:.1f} percentage points a year (t-value {t_value(before):.1f}, positive in {int((before > 0).sum())} of {len(before)} years); 2002 to 2023: {after.mean() * 100:.1f} points (t-value {t_value(after):.1f}). Without the fiscal years 1998 to 2000 the early gap is {no_dotcom.loc[:2001].mean() * 100:.1f} points. Sloan (1996) found 10.4% a year for the lowest minus the highest tenth of all NYSE and AMEX companies from 1962 to 1991, in size-adjusted returns.",
        ],
    }
    checks = [("Baseline", spread), ("By sector", sector_spread),
              ("Cash flow", broad_spread), ("No fast growers", slow_spread)]
    charts["acr-checks"] = {
        "title": "Lowest minus highest accruals fifth, four ways",
        "subtitle": "average return against the average member of the fifth with the lowest accruals minus that of the highest, fiscal years 1990 to 2001 and 2002 to 2023",
        "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": [name for name, _ in checks],
        "series": [{"name": "1990 to 2001", "data": [split(series)[0] for _, series in checks]},
                   {"name": "2002 to 2023", "data": [split(series)[1] for _, series in checks]}],
        "note": [
            "Baseline: Sloan's balance sheet accruals, sorted among all members of the year. By sector: the fifths are formed within each sector with at least ten companies in the year. Cash flow: accruals as net income minus the operating and the investing cash flow, over the average total assets, the broad measure that avoids the errors Hribar and Collins (2002) found in balance sheet accruals after takeovers and sales of businesses. No fast growers: the fifth of companies with the fastest sales growth in the year is left out before sorting.",
            f"The highest accruals fifth held {(growth[study['Fifth'] == 5] == 5).mean():.0%} fast growers, against {(growth[study['Fifth'] == 1] == 5).mean():.0%} in the lowest fifth, and {(study.loc[study['Fifth'] == 5, 'Sector'] == 'Technology').mean():.0%} technology companies, against {(study['Sector'] == 'Technology').mean():.0%} of all company-years.",
        ],
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))


if __name__ == "__main__":
    main()
