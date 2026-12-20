"""The charts of /articles/equal-weight-vs-cap-weight.

Writes assets/data/article-charts/equal-weight-vs-cap-weight.json and nothing else. Everything comes through the
Finance Toolkit:

- Kenneth French's six portfolios formed on size and book-to-market, equal- and value-weighted
  (`toolkit.performance.get_fama_and_french_portfolios`), and his factors and market return
  (`toolkit.performance.get_factor_returns`), July 1926 to December 2025;
- the total returns (adjusted closes) of RSP, the equal-weight S&P 500 fund, and SPY from June 2003;
- the members of the S&P 500 at every month-end (`Discovery.get_index_constituents`, kept in MEMBERS) and the
  daily adjusted closes of every company that was a member from 1990, fetched in groups of 40 and kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/equal-weight-vs-cap-weight.py

"Equal-weighted large stocks" is the average of French's three big portfolios (above the NYSE median size: growth,
neutral and value), each equal-weighted; the cap-weighted market is French's market return (Mkt-RF plus RF). The
rebuilt S&P 500 equal weight holds every member of the month before that has prices, equally weighted and
rebalanced monthly; FinancialModelingPrep has no prices for about two thirds of the companies that were members in
1990 and later left, which is the survivor trap of the article.
"""

import glob
import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "equal-weight-vs-cap-weight"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("EQW_CACHE", "/root/.cache/website-tools/equal-weight"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
FRENCH = "Kenneth French Data Library, portfolios formed on size and book-to-market; data to 31 December 2025"
FUNDS = "Daily adjusted prices of RSP and SPY via FinancialModelingPrep; data to 31 December 2025"
BIG = ["BIG LoBM", "ME2 BM2", "BIG HiBM"]
BORROWED = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]  # symbols whose price history belongs to a later company
PRICE_ERRORS = [("1997-02-19", "VZ"), ("1995-05-22", "AN")]


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def cagr(returns):
    returns = returns.dropna()
    return (1 + returns).prod() ** (12 / len(returns)) - 1


def french():
    """Equal-weighted large US stocks, the cap-weighted market and the factors, monthly from July 1926."""
    path = CACHE / "french.pkl"
    if not path.exists():
        from financetoolkit import Toolkit

        toolkit = Toolkit(["SPY"], api_key=KEY, start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
        equal = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_book_to_market_6", weighting="equal", period="monthly")
        factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"], period="monthly")
        pd.to_pickle({"equal": equal, "factors": factors}, path)
    data = pd.read_pickle(path)
    frame = pd.DataFrame({
        "Equal": data["equal"][BIG].mean(axis=1),
        "Market": data["factors"]["Mkt-RF"] + data["factors"]["RF"],
    }).join(data["factors"])
    frame.index = frame.index.astype(str)
    return frame.loc["1926-07":"2025-12"].dropna(subset=["Equal", "Market"])


def funds():
    """Monthly total returns of RSP and SPY from June 2003, its first full month."""
    path = CACHE / "funds.pkl"
    if not path.exists():
        from financetoolkit import Toolkit

        toolkit = Toolkit(["RSP", "SPY"], api_key=KEY, start_date="2003-05-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
        pd.to_pickle(toolkit.get_historical_data(period="daily")["Adj Close"], path)
    close = pd.read_pickle(path)
    if hasattr(close.index, "to_timestamp"):
        close.index = close.index.to_timestamp()
    monthly = close.sort_index().resample("ME").last().pct_change()
    monthly.index = monthly.index.strftime("%Y-%m")
    return monthly.loc["2003-06":"2025-12"]


def rebuilt():
    """The S&P 500 rebuilt with equal weights from the members that have prices, monthly from 1990."""
    members = json.loads((CACHE / "members.json").read_text())
    tickers = sorted(set().union(*[set(v) for v in members.values()]))
    parts = []
    for i in range(0, len(tickers), 40):
        path = CACHE / f"prices_{i:05d}.pkl"
        if not path.exists():
            from financetoolkit import Toolkit

            toolkit = Toolkit(tickers[i : i + 40], api_key=KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            pd.to_pickle({"Close": toolkit.get_historical_data(period="daily")["Adj Close"].astype("float32")}, path)
        parts.append(pd.read_pickle(path)["Close"])
    close = pd.concat(parts, axis=1)
    close = close.loc[:, ~close.columns.duplicated()].astype("float64")
    if hasattr(close.index, "to_timestamp"):
        close.index = close.index.to_timestamp()
    returns = close.sort_index().pct_change(fill_method=None).loc["1989-12-01":"2025-12-31"]

    # keep each company's returns while it was a member (and the month after), and drop price errors
    month = returns.index.to_period("M")
    member = pd.DataFrame(False, index=pd.period_range("1989-12", "2025-12", freq="M"), columns=returns.columns)
    for key, names in members.items():
        member.loc[pd.Period(key), [t for t in names if t in returns.columns]] = True
    keep = member | member.shift(1, fill_value=False)
    returns = returns.where(keep.loc[month].set_axis(returns.index))
    big = returns.abs() > 0.25
    stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
    price = (1 + returns.fillna(0)).cumprod()
    undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
    returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
    splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
    returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
    flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
    returns = returns.where(~flat.loc[month].set_axis(returns.index))
    returns = returns.drop(columns=[t for t in BORROWED if t in returns.columns])
    for day, ticker in PRICE_ERRORS:
        returns.loc[day, ticker] = np.nan

    # each month: the members at the end of the month before, equally weighted
    grouped = returns.groupby(returns.index.to_period("M"))
    monthly, counted = (1 + returns.fillna(0)).groupby(returns.index.to_period("M")).prod() - 1, grouped.count()
    rows = {}
    for m in pd.period_range("1990-01", "2025-12", freq="M"):
        names = [t for t in members.get(str(m - 1), []) if t in monthly.columns and counted.at[m, t] > 0]
        rows[str(m)] = {"Rebuilt": monthly.loc[m, names].mean(), "Covered": len(names) / len(members[str(m - 1)])}
    return pd.DataFrame(rows).T


def yearly(frame):
    return (1 + frame).groupby(frame.index.str[:4].astype(int)).prod() - 1


def main():
    ff = french()
    fund = funds()
    rebuild = rebuilt()

    # 1. growth of $1 since July 1926, at every year-end
    growth = (1 + ff[["Equal", "Market"]]).cumprod()
    growth_year = growth[growth.index.str.endswith("-12")]
    full = {"equal": cagr(ff["Equal"]), "market": cagr(ff["Market"])}
    vol = ff[["Equal", "Market"]].std() * np.sqrt(12)
    sharpe = {c: (ff[c] - ff["RF"]).mean() * 12 / vol[c] for c in ["Equal", "Market"]}

    # 2. the lead over rolling ten-year windows and each calendar year
    ten = (growth / growth.shift(120)) ** 0.1 - 1
    gap10 = (ten["Equal"] - ten["Market"]).dropna()
    gap10_year = gap10[gap10.index.str.endswith("-12")]
    years = yearly(ff[["Equal", "Market"]]).loc[1927:]
    gap_year = years["Equal"] - years["Market"]
    periods = {
        "1926-2002": ("1926-07", "2002-12"), "2003-2025": ("2003-01", "2025-12"), "1926-1949": ("1926-07", "1949-12"),
        "1950-2002": ("1950-01", "2002-12"), "1990-2013": ("1990-01", "2013-12"), "2014-2025": ("2014-01", "2025-12"),
        "1990-2025": ("1990-01", "2025-12"),
    }
    by_period = {k: cagr(ff.loc[a:b, "Equal"]) - cagr(ff.loc[a:b, "Market"]) for k, (a, b) in periods.items()}
    without_1933 = ff[~ff.index.str.startswith("1933")]

    # 3. where the lead came from: the gap regressed on the market, size and value factors, July 1963 on
    x = ff.loc["1963-07":].copy()
    x["Gap"] = x["Equal"] - x["Market"]
    cols = ["Mkt-RF", "SMB", "HML"]
    fit = sm.OLS(x["Gap"], sm.add_constant(x[cols])).fit(cov_type="HAC", cov_kwds={"maxlags": 6})
    parts = {c: fit.params[c] * x[c].mean() * 12 for c in cols}
    parts["Unexplained"] = fit.params["const"] * 12
    gap_avg = x["Gap"].mean() * 12

    # 4. the fund against the cap-weighted fund
    fund_growth = (1 + fund).cumprod()
    fund_years = yearly(fund).loc[2004:2025]
    fund_gap = fund_years["RSP"] - fund_years["SPY"]
    fund_vol = fund.std() * np.sqrt(12)
    falls = {k: ((1 + fund.loc[a:b]).prod() - 1).to_dict() for k, (a, b) in
             {"2008": ("2007-10", "2009-02"), "2020": ("2020-01", "2020-03"), "2022": ("2022-01", "2022-09")}.items()}

    # 5. the survivor trap: the rebuilt index against the full-history proxy, 1990 to 2006 and 2010 to 2025
    joined = rebuild.join(ff[["Equal", "Market"]]).join(fund)
    trap = {
        "rebuilt 1990-2006": cagr(joined.loc["1990-01":"2006-12", "Rebuilt"]),
        "proxy 1990-2006": cagr(joined.loc["1990-01":"2006-12", "Equal"]),
        "covered 1990": joined.loc["1990-01":"1990-12", "Covered"].mean(),
        "covered 2010": joined.loc["2010-01":"2010-12", "Covered"].mean(),
        "rebuilt 2010-2025": cagr(joined.loc["2010-01":"2025-12", "Rebuilt"]),
        "RSP 2010-2025": cagr(joined.loc["2010-01":"2025-12", "RSP"]),
    }

    stats = {
        "full": {k: r(v) for k, v in full.items()}, "volatility": vol.round(4).to_dict(),
        "sharpe": {k: r(v, 2) for k, v in sharpe.items()},
        "growth of 1": growth.iloc[-1].round(0).to_dict(),
        "years ahead": f"{int((gap_year > 0).sum())} of {len(gap_year)}",
        "ten-year windows ahead": r((gap10 > 0).mean(), 3), "ten-year min": [gap10.idxmin(), r(gap10.min())],
        "best years": gap_year.nlargest(3).round(3).to_dict(), "worst years": gap_year.nsmallest(3).round(3).to_dict(),
        "by period": {k: r(v) for k, v in by_period.items()},
        "without 1933": r(cagr(without_1933["Equal"]) - cagr(without_1933["Market"])),
        "regression": {"average gap": r(gap_avg), "parts": {k: r(v) for k, v in parts.items()},
                       "betas": fit.params.round(3).to_dict(), "t": fit.tvalues.round(2).to_dict(), "r2": r(fit.rsquared, 2)},
        "fund": {"cagr": {c: r(cagr(fund[c])) for c in fund}, "volatility": fund_vol.round(4).to_dict(),
                 "growth": fund_growth.iloc[-1].round(2).to_dict(),
                 "2003-2013": {c: r(cagr(fund.loc[:"2013-12", c])) for c in fund},
                 "2014-2025": {c: r(cagr(fund.loc["2014-01":, c])) for c in fund},
                 "years ahead": f"{int((fund_gap > 0).sum())} of {len(fund_gap)}", "gap": fund_gap.round(3).to_dict(),
                 "falls": {k: {c: r(v, 3) for c, v in d.items()} for k, d in falls.items()}},
        "trap": {k: r(v) for k, v in trap.items()},
    }
    print(json.dumps(stats, indent=1, default=str))

    code_note = "Equal-weighted large stocks: the average of Kenneth French's three big portfolios (companies above the NYSE median size, split into growth, neutral and value), each with equal weights and rebalanced every June; the market: French's cap-weighted return of all NYSE, AMEX and NASDAQ stocks."
    charts = {
        "eqw-century": {
            "type": "line", "title": "Growth of $1 in equal-weighted large US stocks and the cap-weighted market",
            "subtitle": "Total return in dollars, July 1926 = $1, December of each year, log scale, 1926 to 2025",
            "source": FRENCH, "format": "usd", "log": True,
            "x": [i[:4] for i in growth_year.index],
            "series": [
                {"name": "Equal-weighted large stocks", "data": [r(v, 2) for v in growth_year["Equal"]]},
                {"name": "Cap-weighted market", "data": [r(v, 2) for v in growth_year["Market"]]},
            ],
            "note": [
                code_note,
                f"Over the whole period the equal-weighted large stocks returned {full['equal']:.1%} a year and the market {full['market']:.1%}. Their volatility was {vol['Equal']:.1%} a year against {vol['Market']:.1%}.",
            ],
        },
        "eqw-waves": {
            "type": "tabs", "title": "Return of equal-weighted large US stocks minus that of the cap-weighted market",
            "source": FRENCH,
            "tabs": [
                {"label": "Ten-year windows", "type": "line", "format": "percent", "area": True,
                 "subtitle": "Compounded return per year over the ten years to each month, percentage points, June 1936 to December 2025",
                 "x": list(gap10.index),
                 "series": [{"name": "Lead of equal weight", "data": [r(v) for v in gap10]}],
                 "markers": [{"x": "1999-12", "label": "Dot-com boom"}, {"x": "2024-06", "label": "Largest firms lead"}]},
                {"label": "Each year", "type": "bar", "format": "percent",
                 "subtitle": "Calendar-year return, percentage points, 1927 to 2025",
                 "x": [str(i) for i in gap_year.index],
                 "series": [{"name": "Lead of equal weight", "data": [r(v) for v in gap_year]}],
                 "markers": [{"x": "1933", "label": "Banks and gold, 1933"}, {"x": "2009", "label": "2009 rebound"}]},
            ],
            "note": [f"Equal weight was ahead in {stats['years ahead']} calendar years and in {gap10.gt(0).mean():.0%} of the rolling ten-year windows (monthly, from June 1936). " + code_note],
        },
        "eqw-tilts": {
            "type": "bar", "title": "Where the lead of equal-weighted large US stocks came from",
            "subtitle": "Average yearly return over the cap-weighted market, percentage points, July 1963 to December 2025",
            "source": FRENCH + " and Fama-French factors", "format": "percent",
            "x": ["More market risk", "Smaller companies", "Cheaper companies", "Not explained", "Total lead"],
            "series": [{"name": "Percentage points a year", "data": [r(parts["Mkt-RF"]), r(parts["SMB"]), r(parts["HML"]), r(parts["Unexplained"]), r(gap_avg)]}],
            "note": [
                f"The monthly return of the equal-weighted large stocks minus that of the market, regressed on the market, size (SMB) and value (HML) factors of Fama and French, July 1963 to December 2025 (R² {fit.rsquared:.2f}). Each part is the factor's beta times its average return; the betas are {fit.params['Mkt-RF']:.2f}, {fit.params['SMB']:.2f} and {fit.params['HML']:.2f}.",
                f"The part not explained, {parts['Unexplained']:.1%} a year, has a t-value of {fit.tvalues['const']:.1f} (Newey-West, six lags): it could be chance. The average is arithmetic, so it is larger than the compounded gap.",
            ],
        },
        "eqw-fund": {
            "type": "tabs", "title": "The equal-weight S&P 500 fund against the cap-weighted S&P 500 fund", "source": FUNDS,
            "tabs": [
                {"label": "Growth of $1", "type": "line", "format": "usd",
                 "subtitle": "Total return with dividends reinvested, after fund costs, end of May 2003 = $1, monthly, 2003 to 2025",
                 "x": list(fund_growth.index),
                 "series": [{"name": "Equal weight (RSP)", "data": [r(v, 3) for v in fund_growth["RSP"]]},
                            {"name": "Cap weight (SPY)", "data": [r(v, 3) for v in fund_growth["SPY"]]}],
                 "markers": [{"x": "2009-02", "label": "Financial crisis low"}, {"x": "2020-03", "label": "Covid crash"}]},
                {"label": "Each year", "type": "bar", "format": "percent",
                 "subtitle": "Calendar-year total return of RSP minus SPY, percentage points, 2004 to 2025",
                 "x": [str(i) for i in fund_gap.index],
                 "series": [{"name": "Lead of equal weight", "data": [r(v) for v in fund_gap]}]},
            ],
            "note": [
                f"RSP follows the S&P 500 Equal Weight Index, which holds the same companies as the S&P 500 at equal weights and rebalances every quarter; SPY follows the S&P 500. Adjusted closes include dividends and are after each fund's costs.",
                f"Volatility of monthly returns, annualised: RSP {fund_vol['RSP']:.1%}, SPY {fund_vol['SPY']:.1%}.",
            ],
        },
        "eqw-trap": {
            "type": "bar", "title": "Lead of equal weight over the cap-weighted market, by period and test",
            "subtitle": "Compounded return per year minus that of the cap-weighted market, percentage points",
            "source": FRENCH + "; " + FUNDS.replace("; data to 31 December 2025", "") + "; data to 31 December 2025",
            "format": "percent",
            "x": ["1926 to 2002", "2003 to 2025", "1926 to 2025 without 1933", "Fund, 2003 to 2025"],
            "series": [{"name": "Lead of equal weight", "data": [r(by_period["1926-2002"]), r(by_period["2003-2025"]), r(stats["without 1933"]), r(cagr(fund["RSP"]) - cagr(fund["SPY"]))]}],
            "note": [
                "The first three bars are the equal-weighted large stocks against the market; the last is RSP against SPY from June 2003, after fund costs. The S&P 500 Equal Weight Index was launched in January 2003 and RSP that April.",
                f"A rebuild of the equal-weight S&P 500 from the members that still have price data returned {trap['rebuilt 1990-2006']:.1%} a year from 1990 to 2006, against {trap['proxy 1990-2006']:.1%} for the equal-weighted large stocks: only about {trap['covered 1990']:.0%} of the 1990 members have prices. From 2010, with {trap['covered 2010']:.0%} of members covered, the rebuild returned {trap['rebuilt 2010-2025']:.1%} and RSP {trap['RSP 2010-2025']:.1%}.",
            ],
        },
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
