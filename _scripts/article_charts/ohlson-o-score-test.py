"""The charts of /articles/ohlson-o-score-test.

Writes assets/data/article-charts/ohlson-o-score-test.json and nothing else. The members of the S&P 500 at every
month-end (December 1989 to November 2025) and the daily prices adjusted for splits and dividends are those of
/articles/equal-weight-sp500, kept in PRICES_CACHE. The Altman Z-Score (original and non-manufacturing) and the
company profiles are those of /articles/altman-z-score-test, kept in ALTMAN_CACHE. The Ohlson O-Score of every
company that was ever a member comes from `toolkit.models.get_ohlson_o_score` and is kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ohlson-o-score-test.py

The returns are cleaned of the same price errors as in the Altman article and the sample is built the same way, so
both scores are tested on the same company-years: each score of a fiscal year counts from 1 May of the next year, for a
company that was a member at the end of April and has prices in the month before. Banks, insurers, other financial
companies, real estate and utilities are left out. A collapse is a fall of 80% or more in the total return within the
two years after that date.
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

SLUG = "ohlson-o-score-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("OHS_CACHE", "/root/.cache/website-tools/ohlson-o-score"))
PRICES_CACHE = Path(os.environ.get("OHS_PRICES_CACHE", "/root/.cache/website-tools/equal-weight"))
ALTMAN_CACHE = Path(os.environ.get("OHS_ALTMAN_CACHE", "/root/.cache/website-tools/altman-z-score"))
SOURCE = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate", "Utilities"]
CUTOFF = 0.038
COEFFICIENTS = {
    "Log of Total Assets": -0.407, "Total Liabilities to Total Assets": 6.03, "Working Capital to Total Assets": -1.43,
    "Current Liabilities to Current Assets": 0.0757, "Negative Equity Indicator": -1.72,
    "Net Income to Total Assets": -2.37, "Funds from Operations to Total Liabilities": -1.83,
    "Negative Income Indicator": 0.285, "Change in Net Income": -0.521,
}
PROFIT_TERMS = ["Net Income to Total Assets", "Funds from Operations to Total Liabilities", "Negative Income Indicator", "Change in Net Income"]
TERM_NAMES = {
    "Total Liabilities to Total Assets": "Debts over assets", "Funds from Operations to Total Liabilities": "Cash flow over debts",
    "Log of Total Assets": "Size", "Negative Equity Indicator": "Debts above assets (yes/no)",
    "Working Capital to Total Assets": "Working capital over assets", "Net Income to Total Assets": "Net income over assets",
    "Change in Net Income": "Change in net income", "Negative Income Indicator": "Two years of losses (yes/no)",
    "Current Liabilities to Current Assets": "Current debts over current assets",
}
FIFTHS = ["Safest", "2", "3", "4", "Riskiest"]


def load_ohlson(tickers):
    """The Ohlson O-Score and its nine terms of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (CACHE / "o").mkdir(parents=True, exist_ok=True)
    frames = []
    for i in range(0, len(tickers), 40):
        path = CACHE / "o" / f"o_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            pd.to_pickle({"o": toolkit.models.get_ohlson_o_score()}, path)
        frames.append(pd.read_pickle(path)["o"])
    o = pd.concat(frames)
    o = o[~o.index.duplicated()]
    o = o.stack().unstack(level=1)
    o.index = pd.MultiIndex.from_tuples([(t, int(str(y))) for t, y in o.index], names=["Ticker", "Year"])
    return o


def load_altman():
    """The original and non-manufacturing Altman Z-Score and the sector of every ticker."""
    original, non_manufacturing, profiles = [], [], []
    for path in sorted(glob.glob(str(ALTMAN_CACHE / "z" / "z_*.pkl"))):
        result = pd.read_pickle(path)
        if "original" in result:
            original.append(result["original"])
        if "non-manufacturing" in result:
            non_manufacturing.append(result["non-manufacturing"])
        if result.get("profile") is not None:
            profiles.append(result["profile"].T)

    def score(frames):
        frame = pd.concat(frames)
        frame = frame[~frame.index.duplicated()].xs("Altman Z-Score", level=1)
        frame.columns = [int(str(c)) for c in frame.columns]
        frame = frame.stack()
        frame.index.names = ["Ticker", "Year"]
        return frame

    profiles = pd.concat(profiles)
    profiles = profiles[~profiles.index.duplicated()]
    return score(original), score(non_manufacturing), profiles["Sector"]


def load_returns():
    """Daily returns of every member, kept after it left the index, with the price errors of the Altman article removed."""
    prices = pd.concat([pd.read_pickle(path)["Close"] for path in sorted(glob.glob(str(PRICES_CACHE / "prices_*.pkl")))], axis=1)
    prices = prices.loc[:, ~prices.columns.duplicated()].astype(float)
    if hasattr(prices.index, "to_timestamp"):
        prices.index = prices.index.to_timestamp()
    returns = prices.sort_index().pct_change(fill_method=None).loc["1989-12-01":"2025-12-31"]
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
        if ticker in returns.columns:
            returns.loc[day, ticker] = np.nan
    return returns


def build_study():
    members = json.loads((PRICES_CACHE / "members.json").read_text())
    returns = load_returns()
    tickers = sorted(set().union(*[set(v) for v in members.values()]))
    z, z2, sector = load_altman()
    o = load_ohlson(tickers)

    month = returns.index.to_period("M") - 1
    mask = pd.DataFrame({m: returns.columns.isin(members.get(str(m), [])) for m in month.unique()}, index=returns.columns).T
    average = returns.where(mask.loc[month].to_numpy()).mean(axis=1).fillna(0)

    rows = []
    for year in range(1990, 2025):
        i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
        for ticker in members.get(f"{year + 1}-04", []):
            if ticker not in returns.columns or not isinstance(sector.get(ticker), str) or not sector.get(ticker):
                continue
            if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a reused symbol
                continue
            two_years = returns[ticker].iloc[i : i + 504]
            last = two_years.last_valid_index()
            path = (1 + two_years.fillna(0)).cumprod().loc[:last] if last is not None else pd.Series(dtype=float)
            one_year = len(returns) - i >= 252
            first = returns[ticker].iloc[i : i + 252]
            last_one = first.last_valid_index()
            path_one = (1 + first.fillna(0)).cumprod().loc[:last_one] if last_one is not None else pd.Series(dtype=float)
            rows.append({
                "Ticker": ticker, "Year": year, "Sector": sector[ticker],
                "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
                "Worst one year": min(path_one.min(), 1) - 1 if len(path_one) and one_year else np.nan,
                "Return": (1 + first.fillna(average.iloc[i : i + 252])).prod() - 1 if one_year else np.nan,
                "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if one_year else np.nan,
            })
    study = pd.DataFrame(rows).set_index(["Ticker", "Year"])
    study = study.join(o).join(z.rename("Z")).join(z2.rename("Z''")).reset_index()
    study = study[~study["Sector"].isin(LEFT_OUT)]
    study = study[study["Ohlson O-Score"].notna() & study["Z"].notna() & study["Z''"].notna()]
    study["Profit part"] = sum(COEFFICIENTS[t] * study[t] for t in PROFIT_TERMS)
    study["Other part"] = study["Ohlson O-Score"] - study["Profit part"]
    study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
    return study


def fifths(values, riskiest_high=True):
    """Fifths of a score, 0 the safest and 4 the riskiest."""
    return pd.qcut(values if riskiest_high else -values, 5, labels=False)


def main():
    study = build_study()
    tested = study[study["Collapse"].notna()].copy()
    tested["Collapse"] = tested["Collapse"].astype(bool)
    rate = tested["Collapse"].mean()

    def by_fifth(frame, column, riskiest_high=True, outcome="Collapse"):
        return frame.groupby(fifths(frame[column], riskiest_high))[outcome].mean().reindex(range(5))

    def caught(column, riskiest_high=True):
        return (fifths(tested[column], riskiest_high)[tested["Collapse"]] == 4).mean()

    flagged = study.groupby("Year")["Ohlson Bankruptcy Probability"].apply(lambda p: (p > CUTOFF).mean())
    o_fifth, z_fifth = by_fifth(tested, "Ohlson O-Score"), by_fifth(tested, "Z", False)
    scores = {
        "Profit terms of the O-Score": caught("Profit part"), "Altman Z-Score": caught("Z", False),
        "Altman Z''-Score, without the share price": caught("Z''", False), "Ohlson O-Score": caught("Ohlson O-Score"),
        "Other terms of the O-Score": caught("Other part"),
    }
    terms = pd.Series({TERM_NAMES[t]: (c * study[t]).std() for t, c in COEFFICIENTS.items()}).sort_values()
    debt_fifth = by_fifth(tested, "Total Liabilities to Total Assets")
    profit_fifth = tested.groupby(pd.qcut(tested["Net Income to Total Assets"], 5, labels=False))["Collapse"].mean()
    early, late = tested[tested["Year"] <= 2007], tested[tested["Year"] >= 2008]
    calm = tested[~tested["Year"].isin([2006, 2007, 2017, 2018])]

    def share_caught(frame, column):
        return (fifths(frame[column])[frame["Collapse"]] == 4).mean()

    def profit_caught(frame):
        return share_caught(frame, "Profit part")

    def o_caught(frame):
        return share_caught(frame, "Ohlson O-Score")
    one = study[study["Worst one year"].notna()].copy()
    one["Fall"] = one["Worst one year"] <= -0.5
    paid = study[study["Return"].notna()].copy()
    paid["Excess"] = paid["Return"] - paid["Average"]
    paid["Fifth"] = paid.groupby("Year")["Ohlson O-Score"].transform(lambda s: pd.qcut(s, 5, labels=False))
    per_year = paid.groupby(["Year", "Fifth"])["Excess"].mean().unstack()
    riskiest_gap = per_year[4]
    t_value = riskiest_gap.mean() / riskiest_gap.std() * np.sqrt(len(riskiest_gap))
    returns = paid.groupby("Fifth")[["Return", "Average"]].mean()
    flag = tested["Ohlson Bankruptcy Probability"] > CUTOFF
    negative = tested["Negative Equity Indicator"] == 1
    loss = tested["Net Income to Total Assets"] < 0
    two_losses = tested["Negative Income Indicator"] == 1

    stats = {
        "company-years": len(tested), "companies": tested["Ticker"].nunique(), "collapses": int(tested["Collapse"].sum()),
        "companies collapsed": tested.loc[tested["Collapse"], "Ticker"].nunique(), "rate": round(rate, 4),
        "O fifths": o_fifth.round(4).tolist(), "Z fifths": z_fifth.round(4).tolist(),
        "caught by riskiest fifth": {k: round(v, 3) for k, v in scores.items()},
        "flagged share": round(flag.mean(), 3), "flagged collapse rate": round(tested.loc[flag, "Collapse"].mean(), 4),
        "flagged count": int(flag.sum()), "flagged with negative equity": round(negative[flag].mean(), 3),
        "flagged with a loss": round(loss[flag].mean(), 3), "flagged per year": flagged.round(3).to_dict(),
        "loss rate": round(tested.loc[loss, "Collapse"].mean(), 4), "profit rate": round(tested.loc[~loss, "Collapse"].mean(), 4),
        "two losses rate": round(tested.loc[two_losses, "Collapse"].mean(), 4), "loss share": round(loss.mean(), 3),
        "negative equity rate": round(tested.loc[negative, "Collapse"].mean(), 4), "negative equity count": int(negative.sum()),
        "negative equity collapses": int(tested.loc[negative, "Collapse"].sum()), "negative equity flagged": round(flag[negative].mean(), 3),
        "profit caught": {"to 2007": round(profit_caught(early), 3), "from 2008": round(profit_caught(late), 3), "calm": round(profit_caught(calm), 3)},
        "O caught": {"to 2007": round(o_caught(early), 3), "from 2008": round(o_caught(late), 3), "calm": round(o_caught(calm), 3)},
        "loss share per year": study.groupby("Year")["Net Income to Total Assets"].apply(lambda x: (x < 0).mean()).round(3).to_dict(),
        "term spread": terms.round(2).to_dict(), "debt fifths": debt_fifth.round(4).tolist(), "profit fifths": profit_fifth.round(4).tolist(),
        "to 2007": {"n": len(early), "collapses": int(early["Collapse"].sum()), "O": by_fifth(early, "Ohlson O-Score").round(4).tolist(), "Z": by_fifth(early, "Z", False).round(4).tolist()},
        "from 2008": {"n": len(late), "collapses": int(late["Collapse"].sum()), "O": by_fifth(late, "Ohlson O-Score").round(4).tolist(), "Z": by_fifth(late, "Z", False).round(4).tolist()},
        "one year fall 50%": {"rate": round(one["Fall"].mean(), 4), "O": by_fifth(one, "Ohlson O-Score", outcome="Fall").round(4).tolist(), "Z": by_fifth(one, "Z", False, "Fall").round(4).tolist()},
        "returns": returns.round(4).to_dict(), "riskiest minus average per year": round(riskiest_gap.mean(), 4), "t": round(t_value, 2), "years": len(riskiest_gap),
        "spearman O Z": round(study[["Ohlson O-Score", "Z"]].corr(method="spearman").iloc[0, 1], 2),
        "YUM": study.loc[study["Ticker"] == "YUM", ["Year", "Ohlson Bankruptcy Probability", "Negative Equity Indicator"]].set_index("Year").loc[2017:2024].round(3).to_dict(),
        "sample per year": study.groupby("Year").size().to_dict(),
    }
    print(json.dumps(stats, indent=1, default=str))

    charts = {}
    charts["ohs-flagged"] = {
        "title": "S&P 500 companies above Ohlson's cut-off",
        "subtitle": "share of the non-financial members, utilities left out, with an Ohlson bankruptcy probability above 3.8% on the annual accounts, fiscal years 1990 to 2024",
        "source": SOURCE, "type": "line", "format": "percent", "digits": 0, "x": [str(y) for y in flagged.index],
        "series": [{"name": "Above 3.8%", "area": True, "data": [round(v, 4) for v in flagged]}],
        "markers": [{"x": "2008", "label": "Financial crisis"}, {"x": "2020", "label": "Pandemic"}],
        "note": [
            "The probability is 1 / (1 + e^-O) of the O-Score of Ohlson's first model (1980), from nine terms of the annual accounts. 3.8% is the cut-off at which the two error rates of his model added up to the least on his own sample: the share of failed companies it missed and the share of healthy companies it flagged.",
            "Size enters as the log of total assets over the US GNP price deflator (1968 = 100). The data has no prices or accounts for many members of the 1990s, so the early years rest on fewer companies.",
        ],
    }
    charts["ohs-collapse"] = {
        "title": "Collapses by fifth of the Ohlson O-Score",
        "type": "tabs",
        "tabs": [
            {"label": "Ohlson O-Score", "title": "Collapses by fifth of the Ohlson O-Score",
             "subtitle": "share of companies whose shares fell 80% or more within two years of the score, S&P 500 non-financial members, utilities left out, fiscal years 1990 to 2022",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS,
             "series": [{"name": "Fell 80% or more", "data": [round(v, 4) for v in o_fifth]}]},
            {"label": "Altman Z-Score", "title": "Collapses by fifth of the Altman Z-Score",
             "subtitle": "the same companies and years, sorted on the original Altman Z-Score (1968), from the highest score to the lowest",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS,
             "series": [{"name": "Fell 80% or more", "data": [round(v, 4) for v in z_fifth]}]},
            {"label": "Return in the year after", "title": "Return in the year after the score, by fifth of the Ohlson O-Score",
             "subtitle": "average return with dividends over the year from 1 May after the fiscal year, against the equally weighted average member, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS,
             "series": [{"name": "Fifth of the O-Score", "data": [round(returns.loc[k, "Return"], 4) for k in range(5)]},
                        {"name": "Average member", "data": [round(returns.loc[k, "Average"], 4) for k in range(5)]}]},
        ],
        "note": [
            f"A collapse is a fall of 80% or more in the share price with dividends at any point in the two years from 1 May of the year after the fiscal year. A company that stopped trading counts at its last price. {int(tested['Collapse'].sum())} collapses in {len(tested):,} company-years, {rate:.1%} on average; both scores are tested on the same company-years.",
            f"Fifths are taken over all company-years for the collapses and within each year for the return. Averaged per year, the riskiest fifth of the O-Score beat the average member by {riskiest_gap.mean() * 100:.1f} percentage points a year over {len(riskiest_gap)} years (t-value {t_value:.1f}), a difference that could be chance.",
        ],
    }
    charts["ohs-parts"] = {
        "title": "Share of all collapses caught by the riskiest fifth of each score",
        "subtitle": "share of the shares that fell 80% or more within two years whose score was in the riskiest fifth, S&P 500 non-financial members, utilities left out, fiscal years 1990 to 2022",
        "source": SOURCE, "type": "hbar", "format": "percent", "digits": 0, "highlight": 0,
        "x": list(scores.keys()), "series": [{"name": "Collapses caught", "data": [round(v, 3) for v in scores.values()]}],
        "note": [
            "A score that knows nothing would catch about 20% of the collapses in its riskiest fifth. The profit terms are the four terms of the O-Score built on net income and cash flow (net income and operating cash flow over assets or debts, two years of losses and the change in net income), with Ohlson's weights; the other terms are size, the three debt and liquidity ratios and the sign for debts above assets.",
            "The Z''-Score is Altman's later version for companies outside manufacturing, with the book value of equity in place of the market value of the shares.",
        ],
    }
    charts["ohs-debt"] = {
        "title": "What moves the Ohlson O-Score",
        "type": "tabs",
        "tabs": [
            {"label": "Weight in the score", "title": "How far each term moves the O-Score",
             "subtitle": "standard deviation of each term times Ohlson's weight, S&P 500 non-financial members, utilities left out, fiscal years 1990 to 2024",
             "source": SOURCE, "type": "hbar", "format": "number", "digits": 2, "highlight": 0,
             "x": list(terms.index[::-1]), "series": [{"name": "Spread in O-Score points", "data": [round(v, 3) for v in terms.values[::-1]]}]},
            {"label": "Collapses by debt", "title": "Collapses by fifth of debts over assets",
             "subtitle": "share of companies whose shares fell 80% or more within two years, from the least indebted fifth to the most, fiscal years 1990 to 2022",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": ["Least debt", "2", "3", "4", "Most debt"],
             "series": [{"name": "Fell 80% or more", "data": [round(v, 4) for v in debt_fifth]}]},
            {"label": "Collapses by profit", "title": "Collapses by fifth of net income over assets",
             "subtitle": "share of companies whose shares fell 80% or more within two years, from the lowest return on assets to the highest, fiscal years 1990 to 2022",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": ["Lowest", "2", "3", "4", "Highest"],
             "series": [{"name": "Fell 80% or more", "data": [round(v, 4) for v in profit_fifth]}]},
        ],
        "note": [
            "Debts are total liabilities, so they include pensions, leases and other obligations next to borrowing. A company whose debts exceed its assets gets a negative sign from Ohlson's model (-1.72) on top of the high debt ratio.",
        ],
    }
    charts["ohs-periods"] = {
        "title": "Collapses by fifth of the O-Score, before and after 2008",
        "type": "tabs",
        "tabs": [
            {"label": "Fiscal years 1990 to 2007", "title": "Collapses by fifth of the O-Score, fiscal years 1990 to 2007",
             "subtitle": "share of companies whose shares fell 80% or more within two years of the score, S&P 500 non-financial members, utilities left out",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS,
             "series": [{"name": "Fell 80% or more", "data": [round(v, 4) for v in by_fifth(early, "Ohlson O-Score")]}]},
            {"label": "Fiscal years 2008 to 2022", "title": "Collapses by fifth of the O-Score, fiscal years 2008 to 2022",
             "subtitle": "share of companies whose shares fell 80% or more within two years of the score, S&P 500 non-financial members, utilities left out",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS,
             "series": [{"name": "Fell 80% or more", "data": [round(v, 4) for v in by_fifth(late, "Ohlson O-Score")]}]},
            {"label": "One year, a fall of half", "title": "Falls of 50% or more within one year, by fifth of the O-Score",
             "subtitle": "share of companies whose shares fell 50% or more within a year of the score, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS,
             "series": [{"name": "Fell 50% or more", "data": [round(v, 4) for v in by_fifth(one, "Ohlson O-Score", outcome="Fall")]}]},
        ],
        "note": [
            f"The profit terms of the O-Score on their own put {profit_caught(early):.0%} of the collapses of fiscal years up to 2007 in their riskiest fifth and {profit_caught(late):.0%} of those from 2008, against {o_caught(early):.0%} and {o_caught(late):.0%} for the whole O-Score. Without the scores of fiscal years 2006, 2007, 2017 and 2018, which run into the falls of 2008 and 2020: {profit_caught(calm):.0%} against {o_caught(calm):.0%}.",
            f"Fifths are taken within each period. Up to 2007: {len(early):,} company-years with {int(early['Collapse'].sum())} collapses; from 2008: {len(late):,} with {int(late['Collapse'].sum())}. The scores of fiscal years 2006 and 2007 are followed through the fall of 2008, those of 2017 and 2018 through March 2020.",
            "Ohlson's first model predicts bankruptcy within one year, so the last tab uses a one-year window, with a fall of half the value as the threshold because few large companies lose 80% in a single year.",
        ],
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))


if __name__ == "__main__":
    main()
