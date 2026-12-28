"""The charts of /articles/dividend-aristocrats-performance.

Writes assets/data/article-charts/dividend-aristocrats-performance.json and nothing else.

The S&P 500 members at every month-end and their daily prices (adjusted for splits and dividends) are the cache of
/articles/equal-weight-vs-cap-weight (`/root/.cache/website-tools/equal-weight`, from Discovery.get_index_constituents
and Toolkit.get_historical_data). The dividends of every company that was ever a member, from 1960, and the daily
prices of the ProShares S&P 500 Dividend Aristocrats ETF (NOBL) come from Toolkit.get_dividend_calendar and
Toolkit.get_historical_data, and the Fama-French factors from toolkit.performance.get_factor_returns; they are kept in
CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python /root/.cache/website-tools/dividend-aristocrats/fetch.py
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dividend-aristocrats-performance.py

Every January from 1997 the members of the end of December that raised their dividend in each of the 25 calendar
years before (split-adjusted, special dividends left out) are the aristocrats of that year, held equally weighted for
twelve months. A year counts as a raise when the dividends of the year add up to more than those of the year before,
or when the average payment times the usual number of payments a year (the median of the five years before) does, so
that a payment that falls just before or after New Year doesn't break a streak. A year with more than one payment
fewer than usual is never a raise. A special dividend is a payment more than 1.5 times both the payment before and
the one after.
"""

import glob
import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "dividend-aristocrats-performance"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHES = Path("/root/.cache/website-tools")
EW = CACHES / "equal-weight"
CACHE = CACHES / "dividend-aristocrats"

END = "data to 31 December 2025"
MEMBERS = f"S&P 500 members, dividends and daily prices via FinancialModelingPrep; {END}"
FUND = f"ProShares S&P 500 Dividend Aristocrats ETF (NOBL), Invesco S&P 500 Equal Weight ETF (RSP) and the S&P 500 total return index, daily prices via FinancialModelingPrep; {END}"
FIRST, LAST = 1997, 2025


def rnd(x, digits=4):
    return None if pd.isna(x) or np.isinf(x) else round(float(x), digits)


def per_year(r) -> float:
    r = r.dropna()
    return float((1 + r).prod() ** (12 / len(r)) - 1)


def t_value(r) -> float:
    r = r.dropna()
    return float(r.mean() / r.std() * np.sqrt(len(r)))


def monthly(series) -> pd.Series:
    if hasattr(series.index, "to_timestamp"):
        series.index = series.index.to_timestamp()
    out = series.astype("float64").resample("ME").last()
    out.index = out.index.to_period("M")
    return out


# ---------- data ----------

members = json.loads((EW / "members.json").read_text())

parts = [pd.read_pickle(f)["Close"] for f in sorted(glob.glob(str(EW / "prices_*.pkl")))]
prices = pd.concat(parts, axis=1)
prices = prices.loc[:, ~prices.columns.duplicated()]
prices = monthly(prices)
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95))

index = {}
for name, file in [("RSP", EW / "idx_RSP.pkl"), ("NOBL", CACHE / "etf_NOBL.pkl")]:
    index[name] = monthly(pd.read_pickle(file)["Adj Close"]).pct_change(fill_method=None)
# the S&P 500 total return index at month-ends from December 1996, as the Toolkit gives it
sp500 = pd.read_pickle(CACHE / "idx_SP500TR_monthly.pkl")["Adj Close"]
sp500.index = pd.PeriodIndex(sp500.index, freq="M")
index["S&P 500"] = sp500.astype("float64").pct_change(fill_method=None)
index = pd.DataFrame(index)

factors = pd.read_pickle(CACHE / "factors.pkl")
if not isinstance(factors.index, pd.PeriodIndex):
    factors.index = pd.PeriodIndex(factors.index, freq="M")

dividends = pd.concat([pd.read_pickle(f) for f in sorted(glob.glob(str(CACHE / "div_*.pkl")))]).reset_index()
dividends.columns = ["Ticker", "Ex"] + dividends.columns[2:].tolist()
if hasattr(dividends["Ex"].dtype, "freq"):
    dividends["Ex"] = dividends["Ex"].dt.to_timestamp()
dividends["Ex"] = pd.to_datetime(dividends["Ex"])
dividends = dividends[dividends["Adj Dividend"] > 0].groupby(["Ticker", "Ex"], as_index=False)["Adj Dividend"].sum()

yearly, first_payment = {}, {}
for ticker, g in dividends.groupby("Ticker"):
    paid = g["Adj Dividend"]
    special = (paid > 1.5 * paid.shift(1)) & (paid > 1.5 * paid.shift(-1))
    regular = g[~special]
    yearly[ticker] = regular.groupby(regular["Ex"].dt.year)["Adj Dividend"].agg(["sum", "count"])
    first_payment[ticker] = g["Ex"].min()


def raised(s: pd.DataFrame, year: int) -> bool:
    usual = float(s["count"].reindex(range(year - 5, year)).dropna().median())
    before, this = s.loc[year - 1], s.loc[year]
    if this["count"] < usual - 1:
        return False
    rate = lambda row: row["sum"] / row["count"] * usual
    return bool(this["sum"] > before["sum"] * (1 + 1e-6) or rate(this) > rate(before) * (1 + 1e-6))


def streak_members(year: int, years: int) -> list:
    """Members at the end of the year before that raised their dividend in each of the `years` years before."""
    out = []
    for ticker in members.get(f"{year - 1}-12", []):
        if ticker not in yearly or first_payment[ticker] > pd.Timestamp(f"{year - years - 1}-01-31"):
            continue
        s = yearly[ticker]
        if not all(y in s.index for y in range(year - years - 1, year)):
            continue
        if all(raised(s, y) for y in range(year - years, year)):
            out.append(ticker)
    return sorted(out)


aristocrats = {year: streak_members(year, 25) for year in range(FIRST, LAST + 1)}
ten_year = {year: streak_members(year, 10) for year in range(FIRST, LAST + 1)}

rows, counts = {}, {}
for year in range(FIRST, LAST + 1):
    a25 = [t for t in aristocrats[year] if t in returns.columns]
    a10 = [t for t in ten_year[year] if t in returns.columns]
    hindsight = [t for t in aristocrats[LAST] if t in returns.columns]
    for month in pd.period_range(f"{year}-01", f"{year}-12", freq="M"):
        rows[month] = {
            "Aristocrats": returns.loc[month, a25].mean(),
            "Ten-year raisers": returns.loc[month, a10].mean(),
            "2025 list held back": returns.loc[month, hindsight].mean(),
        }
    counts[year] = {"25 years": int(returns.loc[f"{year}-01", a25].notna().sum()), "10 years": int(returns.loc[f"{year}-01", a10].notna().sum())}
groups = pd.DataFrame(rows).T.astype(float).join(index)
groups = groups.loc[f"{FIRST}-01":f"{LAST}-12"]

facts = {"counts": counts, "lists": {str(y): aristocrats[y] for y in (1997, 2005, 2013, 2025)}}
out = {}

# ---------- 1. the fund since its start ----------
fund = groups.loc["2013-11":, ["NOBL", "RSP", "S&P 500"]]
value = (1 + fund).cumprod()
value.loc[pd.Period("2013-10", "M")] = 1.0
value = value.sort_index()
out["dar-fund"] = {
    "type": "line",
    "title": "Value of $1 in the Dividend Aristocrats fund, the equal-weight S&P 500 and the S&P 500",
    "subtitle": "Total return in US dollars, before taxes, end of October 2013 = $1, monthly, to December 2025",
    "source": FUND,
    "format": "price",
    "x": [str(i) for i in value.index],
    "series": [
        {"name": "Dividend Aristocrats fund", "data": [rnd(v, 3) for v in value["NOBL"]]},
        {"name": "S&P 500 equal weight", "data": [rnd(v, 3) for v in value["RSP"]]},
        {"name": "S&P 500", "data": [rnd(v, 3) for v in value["S&P 500"]]},
    ],
    "note": [
        "The fund started trading on 9 October 2013, so its first full month is November 2013. The two funds' returns are after their fees, 0.35% a year for the Dividend Aristocrats fund; the S&P 500 is the index itself, with no fee.",
        "The fund holds the S&P 500 Dividend Aristocrats, members of the S&P 500 that raised their dividend every year for at least 25 years, each with about the same weight. The equal-weight fund holds every member of the S&P 500 the same way, so it shows what equal weighting alone did.",
    ],
}
facts["fund"] = {k: per_year(fund[k]) for k in fund}
facts["fund_value"] = value.iloc[-1].to_dict()
facts["rebuilt_vs_fund"] = {
    "rebuilt": per_year(groups.loc["2013-11":, "Aristocrats"]),
    "corr": float(groups.loc["2013-11":, ["Aristocrats", "NOBL"]].corr().iloc[0, 1]),
}
gap = groups.loc["2013-11":]
facts["fund_t"] = {
    "NOBL-SP": t_value(gap["NOBL"] - gap["S&P 500"]),
    "NOBL-RSP": t_value(gap["NOBL"] - gap["RSP"]),
    "RSP-SP": t_value(gap["RSP"] - gap["S&P 500"]),
}

# ---------- 2. the long run from 1997 ----------
long = groups[["Aristocrats", "Ten-year raisers", "S&P 500"]]
value = (1 + long).cumprod()
value.loc[pd.Period("1996-12", "M")] = 1.0
value = value.sort_index()
periods = {"1997 to Oct 2013": ("1997-01", "2013-10"), "Nov 2013 to 2025": ("2013-11", "2025-12"), "1997 to 2025": ("1997-01", "2025-12")}
per_period = pd.DataFrame({name: long.loc[a:b].apply(per_year) for name, (a, b) in periods.items()}).T
out["dar-long"] = {
    "type": "tabs",
    "title": "The rebuilt Dividend Aristocrats against the S&P 500 since 1997",
    "source": MEMBERS,
    "note": [
        "Every January the members of the S&P 500 at the end of December that raised their dividend in each of the 25 calendar years before, split-adjusted and without special dividends, held with equal weights for the year. The ten-year raisers are the members with a streak of at least ten years. The S&P 500 is the total return index, weighted by market value.",
        "The dividend history in the data starts in 1970 for the oldest companies and in the 1980s for many others, so the rebuilt group holds only six to 14 companies until 2008, against about 56 in 2025. The early years rest on a handful of names.",
    ],
    "tabs": [
        {
            "label": "Value of $1",
            "type": "line",
            "title": "Value of $1 in the rebuilt Dividend Aristocrats, the ten-year raisers and the S&P 500",
            "subtitle": "Total return in US dollars, before costs and taxes, end of 1996 = $1, monthly, log scale",
            "format": "price",
            "log": True,
            "min": 0.5,
            "max": 50,
            "x": [str(i) for i in value.index],
            "series": [{"name": c, "data": [rnd(v, 3) for v in value[c]]} for c in value],
            "markers": [{"x": "2000-03", "label": "Dot-com peak"}, {"x": "2013-10", "label": "Fund starts"}],
        },
        {
            "label": "Return per year",
            "type": "bar",
            "title": "Return per year of the rebuilt Dividend Aristocrats, the ten-year raisers and the S&P 500",
            "subtitle": "Compound total return per year, before costs and taxes, by period",
            "format": "percent",
            "x": list(per_period.index),
            "series": [{"name": c, "data": [rnd(v) for v in per_period[c]]} for c in per_period],
        },
        {
            "label": "Companies in the group",
            "type": "bar",
            "title": "Number of companies in the rebuilt Dividend Aristocrats",
            "subtitle": "Members of the S&P 500 with a 25-year streak of dividend raises and a price, each January, 1997 to 2025",
            "format": "number",
            "x": [str(y) for y in counts],
            "series": [{"name": "Companies", "data": [counts[y]["25 years"] for y in counts]}],
        },
    ],
}
facts["per_period"] = per_period.to_dict()
facts["long_value"] = value.iloc[-1].to_dict()
facts["long_t"] = {name: t_value((long["Aristocrats"] - long["S&P 500"]).loc[a:b]) for name, (a, b) in periods.items()}
yr = groups.groupby(groups.index.year).apply(lambda s: (1 + s).prod() - 1)
facts["years_beat"] = int((yr["Aristocrats"] > yr["S&P 500"]).sum())
facts["yearly_gap"] = (yr["Aristocrats"] - yr["S&P 500"]).round(3).to_dict()

# ---------- 3. the sell-offs ----------
episodes = {
    "Dot-com\nbust": ("2000-01", "2002-12"),
    "Financial\ncrisis": ("2007-11", "2009-02"),
    "Pandemic": ("2020-01", "2020-03"),
    "Rate rises": ("2022-01", "2022-12"),
}
falls = pd.DataFrame({name: groups.loc[a:b, ["Aristocrats", "Ten-year raisers", "S&P 500"]].apply(lambda r: (1 + r).prod() - 1) for name, (a, b) in episodes.items()}).T
risk = groups[["Aristocrats", "Ten-year raisers", "S&P 500"]]
drawdown = (1 + risk).cumprod().pipe(lambda v: v / v.cummax() - 1)
out["dar-falls"] = {
    "type": "tabs",
    "title": "The rebuilt Dividend Aristocrats in four US sell-offs",
    "source": MEMBERS,
    "note": [
        "Total return over each period, before costs and taxes, from the last month-end before it to the last month-end in it: the dot-com bust from January 2000 to December 2002, the financial crisis from November 2007 to February 2009 (the S&P 500's peak month to its low month, by month-end prices), the pandemic from January to March 2020 and the rate rises from January to December 2022.",
        "In the financial crisis the 25-year group held 14 companies, so one or two of them move its result by several points.",
    ],
    "tabs": [
        {
            "label": "Four sell-offs",
            "type": "bar",
            "title": "Total return of the rebuilt Dividend Aristocrats, the ten-year raisers and the S&P 500 in four sell-offs",
            "subtitle": "Total return over each period, before costs and taxes",
            "format": "percent",
            "x": list(falls.index),
            "series": [{"name": c, "data": [rnd(v) for v in falls[c]]} for c in falls],
        },
        {
            "label": "Fall from the peak",
            "type": "line",
            "title": "Fall from the previous peak of the rebuilt Dividend Aristocrats, the ten-year raisers and the S&P 500",
            "subtitle": "Total return, before costs and taxes, monthly, 1997 to 2025",
            "format": "percent",
            "x": [str(i) for i in drawdown.index],
            "series": [{"name": c, "data": [rnd(v) for v in drawdown[c]]} for c in drawdown],
            "markers": [{"x": "2009-02", "label": "Financial crisis"}, {"x": "2020-03", "label": "Pandemic"}],
        },
    ],
}
facts["falls"] = falls.to_dict()
facts["max_drawdown"] = drawdown.min().to_dict()
facts["vol"] = (risk.std() * np.sqrt(12)).to_dict()
facts["beta"] = {c: float(risk[[c, "S&P 500"]].dropna().cov().iloc[0, 1] / risk["S&P 500"].var()) for c in risk}

# ---------- 4. what the group is: factor exposures ----------
names = {"Mkt-RF": "Market", "SMB": "Small companies", "HML": "Value", "RMW": "Profitability", "CMA": "Low investment", "MOM": "Momentum"}
f = factors.loc[f"{FIRST}-01":f"{LAST}-12"]
y = (groups["Aristocrats"] - f["RF"]).dropna()
X = sm.add_constant(f.loc[y.index, list(names)])
model = sm.OLS(y, X).fit()
ci = model.conf_int()
capm = sm.OLS(y, sm.add_constant(f.loc[y.index, ["Mkt-RF"]])).fit()
y_fund = (groups["NOBL"] - f["RF"]).dropna()
model_fund = sm.OLS(y_fund, sm.add_constant(f.loc[y_fund.index, list(names)])).fit()
out["dar-factors"] = {
    "type": "coef",
    "title": "Exposure of the rebuilt Dividend Aristocrats to the Fama-French factors and momentum",
    "subtitle": "Coefficients of a regression of monthly returns above the T-bill rate on six factors, 1997 to 2025, with 95% confidence intervals",
    "source": f"S&P 500 members, dividends and daily prices via FinancialModelingPrep; Kenneth French Data Library, US research factors; {END}",
    "x": list(names.values()),
    "coef": [rnd(model.params[k], 3) for k in names],
    "low": [rnd(ci.loc[k, 0], 3) for k in names],
    "high": [rnd(ci.loc[k, 1], 3) for k in names],
    "p": [rnd(model.pvalues[k], 4) for k in names],
    "note": [
        f"A coefficient of 1 on the market means the group moves one for one with the US market; the other factors are long-short returns, so a positive coefficient means the group behaves like the long side: small companies, cheap ones (value), profitable ones and companies that invest little. The six factors explain {model.rsquared:.0%} of the group's monthly moves.",
        f"What is left after the factors, the alpha, is {model.params['const'] * 12:.1%} a year, an amount that could simply be chance (t-value {model.tvalues['const']:.1f}). Against the market alone the alpha is {capm.params['const'] * 12:.1%} a year (t-value {capm.tvalues['const']:.1f}), with a beta of {capm.params['Mkt-RF']:.2f}. The Dividend Aristocrats fund, from November 2013, leans the same way: towards profitable companies that invest little, with less than the market\'s risk.",
    ],
}
facts["factors"] = {k: [float(model.params[k]), float(model.tvalues[k])] for k in ["const", *names]}
facts["capm"] = [float(capm.params["const"] * 12), float(capm.tvalues["const"]), float(capm.params["Mkt-RF"])]
facts["fund_factors"] = {k: float(v) for k, v in model_fund.params.items()} | {"t_const": float(model_fund.tvalues["const"])}
facts["r2"] = float(model.rsquared)

# ---------- 5. hindsight ----------
hind = groups[["Aristocrats", "2025 list held back", "S&P 500"]]
value = (1 + hind).cumprod()
value.loc[pd.Period("1996-12", "M")] = 1.0
value = value.sort_index()
gap_years = yr[["Aristocrats", "S&P 500"]]
out["dar-hindsight"] = {
    "type": "tabs",
    "title": "Picking the Dividend Aristocrats with hindsight and without it",
    "source": MEMBERS,
    "note": [
        "The 2025 list held back is the 56 companies of the rebuilt group of January 2025, with equal weights, in every year from 1997 that they have a price; it uses knowledge nobody had in 1997. The rebuilt group is chosen each January from what was known then.",
        "Leaving out 2000 to 2002, the years of the dot-com bust, the rebuilt group earned {:.1%} a year against {:.1%} for the S&P 500.".format(
            per_year(groups.loc[~groups.index.year.isin([2000, 2001, 2002]), "Aristocrats"]),
            per_year(groups.loc[~groups.index.year.isin([2000, 2001, 2002]), "S&P 500"]),
        ),
    ],
    "tabs": [
        {
            "label": "Value of $1",
            "type": "line",
            "title": "Value of $1 in the 2025 list held back to 1997, the rebuilt Dividend Aristocrats and the S&P 500",
            "subtitle": "Total return in US dollars, before costs and taxes, end of 1996 = $1, monthly, log scale",
            "format": "price",
            "log": True,
            "min": 0.5,
            "max": 50,
            "x": [str(i) for i in value.index],
            "series": [{"name": c, "data": [rnd(v, 3) for v in value[c]]} for c in value],
        },
        {
            "label": "Year by year",
            "type": "bar",
            "title": "Return of the rebuilt Dividend Aristocrats minus the S&P 500 in every year",
            "subtitle": "Calendar-year total return, percentage points, before costs and taxes, 1997 to 2025",
            "format": "percent",
            "x": [str(i) for i in gap_years.index],
            "series": [{"name": "Aristocrats minus S&P 500", "data": [rnd(v) for v in gap_years["Aristocrats"] - gap_years["S&P 500"]]}],
            "markers": [{"x": "2000", "label": "Dot-com bust"}],
        },
    ],
}
facts["hindsight"] = {c: per_year(hind[c]) for c in hind}
facts["hindsight_value"] = value.iloc[-1].to_dict()
facts["no_dotcom"] = {c: per_year(groups.loc[~groups.index.year.isin([2000, 2001, 2002]), c]) for c in ["Aristocrats", "Ten-year raisers", "S&P 500"]}

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
if __name__ == "__main__":
    print(json.dumps(facts, indent=1, default=str))
