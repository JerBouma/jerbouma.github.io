"""The charts of /articles/modigliani-miller-theorem-test.

Writes assets/data/article-charts/modigliani-miller-theorem-test.json and nothing else.

The S&P 500 members at every month-end and their daily returns (adjusted for splits and dividends, cleaned of price
errors) are those of /articles/lottery-stocks-skewness, kept in RETURNS_CACHE by
`_scripts/article_charts/lottery-stocks-skewness.py`; sectors come from the company profiles that
`_scripts/article_charts/altman-z-score-test.py` keeps in PROFILE_CACHE; total debt, lease liabilities, cash, total
assets and operating income from the statements that `_scripts/article_charts/interest-coverage-and-rates.py` keeps in
STATEMENT_CACHE. The market capitalisation at every fiscal year-end (`toolkit.ratios.get_market_cap()`) and the daily
S&P 500 index (^GSPC) are kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/modigliani-miller-theorem-test.py

A company counts for fiscal year Y when it was a member at the end of April of Y + 1, outside financial companies and
real estate, with a market value and debt in the data. Leverage is debt over debt plus the market value of the equity,
both at the fiscal year-end, with debt the total debt minus lease liabilities. The equity beta is the slope of the
company's daily returns on those of the S&P 500 over the 252 trading days from 1 May of Y + 1 (at least 150 days); the
asset beta removes the debt with Hamada's formula at the statutory federal tax rate (35% to fiscal 2017, 21% after).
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

SLUG = "modigliani-miller-theorem-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("MM_CACHE", "/root/.cache/website-tools/modigliani-miller"))
RETURNS_CACHE = Path(os.environ.get("MM_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
PROFILE_CACHE = Path(os.environ.get("MM_PROFILE_CACHE", "/root/.cache/website-tools/altman-z-score"))
STATEMENT_CACHE = Path(os.environ.get("MM_STATEMENT_CACHE", "/root/.cache/website-tools/interest-coverage"))
SOURCE = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate"]
FIFTHS = ["Least debt", "2", "3", "4", "Most debt"]
PRICE_ERRORS = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(column)[:4]) for column in frame.columns]
    return frame.loc[:, ~frame.columns.duplicated()]


def fetch_market_caps():
    """Market capitalisation at every fiscal year-end of every company that was ever a member, 40 at a time."""
    from financetoolkit import Toolkit

    members = json.loads((RETURNS_CACHE / "members.json").read_text())
    tickers = sorted(set().union(*[set(value) for value in members.values()]))
    (CACHE / "m").mkdir(parents=True, exist_ok=True)
    for i in range(0, len(tickers), 40):
        path = CACHE / "m" / f"m_{i:05d}.pkl"
        if path.exists():
            continue
        toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                          start_date="1986-01-01", end_date="2025-12-31", benchmark_ticker=None)
        pd.to_pickle({"mc": toolkit.ratios.get_market_cap(), "dmc": toolkit.ratios.get_debt_to_market_cap_ratio()}, path)
    if not (CACHE / "gspc.pkl").exists():
        index = Toolkit(["^GSPC"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1995-01-01",
                        end_date="2025-12-31", benchmark_ticker=None)
        index.get_historical_data(period="daily")["Return"].to_pickle(CACHE / "gspc.pkl")


def load():
    market_cap = by_year(pd.concat([pd.read_pickle(p)["mc"] for p in sorted(glob.glob(str(CACHE / "m" / "m_*.pkl")))]))
    statements = [pd.read_pickle(p) for p in sorted(glob.glob(str(STATEMENT_CACHE / "s" / "s_*.pkl")))]
    income = by_year(pd.concat([s["inc"] for s in statements]))
    balance = by_year(pd.concat([s["bs"] for s in statements]))
    profiles = pd.concat([pd.read_pickle(p)["profile"].T for p in sorted(glob.glob(str(PROFILE_CACHE / "z" / "z_*.pkl")))])
    sector = profiles[~profiles.index.duplicated()]["Sector"]
    members = json.loads((RETURNS_CACHE / "members.json").read_text())

    returns = pd.read_pickle(RETURNS_CACHE / "panel_clean.pkl")
    returns.index = pd.to_datetime(returns.index)
    returns = returns.loc["1999-01-01":"2025-12-31"].drop(columns=PRICE_ERRORS, errors="ignore")
    index = pd.read_pickle(CACHE / "gspc.pkl")
    index.index = index.index.to_timestamp() if isinstance(index.index, pd.PeriodIndex) else pd.to_datetime(index.index)
    index = index.reindex(returns.index)

    items = {"debt": balance.xs("Total Debt", level=1), "leases": balance.xs("Capital Lease Obligations", level=1),
             "cash": balance.xs("Cash and Short Term Investments", level=1), "assets": balance.xs("Total Assets", level=1),
             "ebit": income.xs("Operating Income", level=1), "equity": market_cap}

    def get(name, ticker, year):
        frame = items[name]
        return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan

    rows = []
    for year in range(2000, 2025):
        for ticker in members.get(f"{year + 1}-04", []):
            if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", *LEFT_OUT]:
                continue
            gross = get("debt", ticker, year)
            rows.append({"Ticker": ticker, "Year": year, "Sector": sector.get(ticker), "Gross": gross,
                         "Debt": gross - np.nan_to_num(get("leases", ticker, year)), "Equity": get("equity", ticker, year),
                         "Cash": get("cash", ticker, year), "Assets": get("assets", ticker, year),
                         "EBIT": get("ebit", ticker, year)})
    study = pd.DataFrame(rows)
    study = study[(study["Equity"] > 0) & (study["Debt"] >= 0)].copy()
    study["Leverage"] = study["Debt"] / (study["Debt"] + study["Equity"])
    study["Gross leverage"] = study["Gross"] / (study["Gross"] + study["Equity"])
    study["Tax"] = np.where(study["Year"] <= 2017, 0.35, 0.21)

    # the equity beta and volatility over the 252 trading days from 1 May after the fiscal year
    betas, vols = [], []
    for ticker, year in zip(study["Ticker"], study["Year"]):
        i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
        if ticker not in returns.columns or year > 2023:
            betas.append(np.nan), vols.append(np.nan)
            continue
        own, market = returns[ticker].iloc[i : i + 252], index.iloc[i : i + 252]
        ok = own.notna() & market.notna()
        if ok.sum() < 150:
            betas.append(np.nan), vols.append(np.nan)
            continue
        betas.append(np.cov(own[ok], market[ok])[0, 1] / np.var(market[ok], ddof=1))
        vols.append(own[ok].std() * np.sqrt(252))
    study["Beta"], study["Volatility"] = betas, vols
    study["Asset beta"] = study["Beta"] / (1 + (1 - study["Tax"]) * study["Debt"] / study["Equity"])
    return study, returns, members


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


def fifths_in_sector(values):
    return fifths(values) if len(values) >= 10 else pd.Series(np.nan, index=values.index)


def excess_returns(study, returns, members):
    """The return over the year from 1 May after the fiscal year, minus that of the equally weighted average member."""
    returns = returns.loc["2000-12-01":"2025-12-31"]
    previous = returns.index.to_period("M") - 1
    member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), []))) for m in previous.unique()},
                          index=returns.columns).T
    average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)
    excess = {}
    for ticker, year in zip(study["Ticker"], study["Year"]):
        if year > 2023 or ticker not in returns.columns:
            continue
        i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        own = (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1
        excess[(ticker, year)] = own - ((1 + average.iloc[i : i + 252]).prod() - 1)
    return pd.Series([excess.get(key, np.nan) for key in zip(study["Ticker"], study["Year"])], index=study.index)


def within_company(study):
    """Leverage, beta and the Hamada prediction against each company's own average, with the year's average removed."""
    frame = study.dropna(subset=["Beta"]).copy()
    frame = frame[frame.groupby("Ticker")["Year"].transform("size") >= 8]
    average_asset_beta = frame.groupby("Ticker")["Asset beta"].transform("mean")
    frame["Formula"] = average_asset_beta * (1 + (1 - frame["Tax"]) * frame["Debt"] / frame["Equity"])
    # volatility of the shares if the business volatility stays at its average and the debt carries no risk
    asset_volatility = (frame["Volatility"] * frame["Equity"] / (frame["Debt"] + frame["Equity"])).groupby(frame["Ticker"]).transform("mean")
    frame["Volatility formula"] = asset_volatility * (frame["Debt"] + frame["Equity"]) / frame["Equity"]
    for column in ["Leverage", "Beta", "Formula", "Volatility", "Volatility formula"]:
        frame[column + " gap"] = frame[column] - frame.groupby("Ticker")[column].transform("mean")
        frame[column + " gap"] -= frame.groupby("Year")[column + " gap"].transform("mean")
    frame["Fifth"] = fifths(frame["Leverage gap"])
    return frame


def r(value, digits=4):
    return None if value is None or not np.isfinite(value) else round(float(value), digits)


def build():
    if not (CACHE / "m").exists() or not (CACHE / "gspc.pkl").exists():
        fetch_market_caps()
    study, returns, members = load()
    charts, check = {}, {}

    # 1. equity and asset beta by fifth on leverage, all companies and within sectors
    betas = study.dropna(subset=["Beta"]).copy()
    betas["Fifth"] = betas.groupby("Year")["Leverage"].transform(fifths)
    betas["Sector fifth"] = betas.groupby(["Year", "Sector"])["Leverage"].transform(fifths_in_sector)
    tabs = []
    for label, column in [("All companies", "Fifth"), ("Within each sector", "Sector fifth")]:
        medians = betas.groupby(column)[["Leverage", "Beta", "Asset beta"]].median()
        check[label] = medians.round(3).to_dict()
        tabs.append({"label": label, "type": "bar", "x": FIFTHS, "format": "ratio",
                     "subtitle": "Median beta of the shares and of the business (asset beta) by fifth on leverage, S&P 500 members outside financials and real estate, fiscal years 2000 to 2023" + (", fifths formed within each sector" if column == "Sector fifth" else ""),
                     "series": [{"name": "Shares (equity beta)", "data": [r(v, 3) for v in medians["Beta"]]},
                                {"name": "Business (asset beta)", "data": [r(v, 3) for v in medians["Asset beta"]]}]})
    leverage = betas.groupby("Fifth")["Leverage"].median()
    charts["mm-beta"] = {
        "type": "tabs", "title": "Beta of the shares and of the business by leverage",
        "source": SOURCE, "tabs": tabs,
        "note": [f"Leverage is debt without lease liabilities over debt plus the market value of the shares, at the fiscal year-end. The median leverage runs from {leverage.iloc[0]:.0%} in the fifth with the least debt to {leverage.iloc[-1]:.0%} in the fifth with the most.",
                 "The beta of the shares is measured on daily returns against the S&P 500 over the year from 1 May after the fiscal year. The asset beta removes the debt with Hamada's formula, at a tax rate of 35% to fiscal 2017 and 21% after, and assumes the debt itself carries no market risk."],
    }

    # 2. within a company: measured change in beta against the change the formula predicts
    frame = within_company(study)
    slope = np.polyfit(frame["Leverage gap"], frame["Beta gap"], 1)[0]
    slope_formula = np.polyfit(frame["Leverage gap"], frame["Formula gap"], 1)[0]
    slope_vol = np.polyfit(frame["Leverage gap"], frame["Volatility gap"], 1)[0]
    slope_vol_formula = np.polyfit(frame["Leverage gap"], frame["Volatility formula gap"], 1)[0]
    import statsmodels.api as sm

    fit = sm.OLS(frame["Beta gap"], sm.add_constant(frame["Leverage gap"])).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(frame["Ticker"])[0]})
    halves = {}
    for name, part in [("2000-2011", study[study["Year"] <= 2011]), ("2012-2023", study[study["Year"] >= 2012])]:
        sub = within_company(part)
        halves[name] = (r(np.polyfit(sub["Leverage gap"], sub["Beta gap"], 1)[0], 3),
                        r(np.polyfit(sub["Leverage gap"], sub["Formula gap"], 1)[0], 3))
    by_fifth = frame.groupby("Fifth")[["Leverage gap", "Beta gap", "Formula gap"]].mean()
    check["within"] = {"slope": r(slope, 3), "formula": r(slope_formula, 3), "t": r(fit.tvalues.iloc[1], 2),
                       "volatility slope": r(slope_vol, 3), "volatility formula": r(slope_vol_formula, 3), "companies": int(frame["Ticker"].nunique()),
                       "observations": len(frame), "halves": halves, "fifths": by_fifth.round(3).to_dict()}
    charts["mm-within"] = {
        "type": "bar", "title": "Change in the beta of a company's shares when its leverage changes",
        "subtitle": "Beta against the company's own average by fifth on the company's leverage against its own average, from its years with the least to the most debt, measured and as Hamada's formula predicts, S&P 500 members outside financials and real estate, fiscal years 2000 to 2023",
        "source": SOURCE, "format": "ratio",
        "x": FIFTHS,
        "series": [{"name": "Measured", "data": [r(v, 3) for v in by_fifth["Beta gap"]]},
                   {"name": "Formula", "data": [r(v, 3) for v in by_fifth["Formula gap"]]}],
        "note": [f"Each company with at least eight years in the sample ({frame['Ticker'].nunique()} companies) is compared with itself: its leverage and beta in a year minus its own average, with the average of all companies in that year taken off, so a market-wide swing doesn't count. In its fifth with the least debt a company's leverage was about {abs(by_fifth['Leverage gap'].iloc[0]) * 100:.0f} percentage points below its own average, and in its fifth with the most about {by_fifth['Leverage gap'].iloc[-1] * 100:.0f} points above.",
                 f"The formula relevers the company's average asset beta at that year's leverage. Ten percentage points more leverage raised the measured beta by about {slope / 10:.2f} and the formula's by about {slope_formula / 10:.2f}. The measured rise is too large to be chance (t-value {fit.tvalues.iloc[1]:.1f}, standard errors clustered by company). Volatility shows the same: it rose by {slope_vol / 10:.3f} for ten points, against {slope_vol_formula / 10:.3f} if the business stayed as volatile and the debt carried no risk. In the first twelve fiscal years the beta rose by about {halves['2000-2011'][0] / 10:.3f} for ten points (formula {halves['2000-2011'][1] / 10:.2f}), in the last twelve by about {halves['2012-2023'][0] / 10:.2f} (formula {halves['2012-2023'][1] / 10:.2f})."],
    }

    # 3. returns by fifth on leverage
    study["Excess"] = excess_returns(study, returns, members)
    priced = study.dropna(subset=["Excess"]).copy()
    priced["Fifth"] = priced.groupby("Year")["Leverage"].transform(fifths)
    priced["Sector fifth"] = priced.groupby(["Year", "Sector"])["Leverage"].transform(fifths_in_sector)
    by_year = priced.groupby(["Year", "Fifth"])["Excess"].mean().unstack()
    spread = by_year[5] - by_year[1]
    by_sector = priced.groupby(["Year", "Sector fifth"])["Excess"].mean().unstack()
    spread_sector = by_sector[5] - by_sector[1]

    def t(series):
        return series.mean() / series.std() * np.sqrt(len(series))

    check["returns"] = {"fifths": by_year.mean().round(4).to_dict(), "spread": r(spread.mean()), "t": r(t(spread), 2),
                        "sector spread": r(spread_sector.mean()), "sector t": r(t(spread_sector), 2),
                        "2000-2011": r(spread.loc[:2011].mean()), "2012-2023": r(spread.loc[2012:].mean()),
                        "without 2008": r(spread.drop(2008).mean()), "years": len(spread)}
    charts["mm-returns"] = {
        "type": "tabs", "title": "Return of the shares by leverage", "source": SOURCE,
        "tabs": [
            {"label": "By fifth", "type": "bar", "x": FIFTHS, "format": "percent",
             "subtitle": "Average return over the year from 1 May after the fiscal year, minus that of the equally weighted average member, by fifth on leverage, S&P 500 members outside financials and real estate, fiscal years 2000 to 2023",
             "series": [{"name": "Return against the average member", "data": [r(v) for v in by_year.mean()]}]},
            {"label": "Each year", "type": "bar", "x": [f"{y + 1}-{str(y + 2)[2:]}" for y in spread.index], "format": "percent",
             "subtitle": "Return of the fifth with the most debt minus that of the fifth with the least, over the year from 1 May, May 2001 to April 2025",
             "series": [{"name": "Most minus least debt", "data": [r(v) for v in spread]}]},
        ],
        "note": [f"The fifth with the most debt beat the fifth with the least by {spread.mean():.1%} a year on average (t-value {t(spread):.1f}), which could simply be chance; within each sector the gap was {spread_sector.mean():.1%} (t-value {t(spread_sector):.1f}). It was {spread.loc[:2011].mean():+.1%} a year in the first twelve years and {spread.loc[2012:].mean():+.1%} in the last twelve.",
                 "A company that leaves the index during the year keeps its own return while it trades; the days after its last price take the return of the average member."],
    }

    # 4. value: operating profit over enterprise value by fifth within sectors, and book leverage over time
    study["Enterprise value"] = study["Equity"] + study["Debt"] - study["Cash"].fillna(0)
    study["Yield"] = study["EBIT"] / study["Enterprise value"]
    valued = study[(study["Enterprise value"] > 0) & study["Yield"].notna()].copy()
    valued["Sector fifth"] = valued.groupby(["Year", "Sector"])["Leverage"].transform(fifths_in_sector)
    before = valued[valued["Year"] <= 2017].groupby("Sector fifth")["Yield"].median()
    after = valued[valued["Year"] >= 2018].groupby("Sector fifth")["Yield"].median()
    overall = valued.groupby("Sector fifth")["Yield"].median()
    study["Book leverage"] = study["Debt"] / study["Assets"]
    book = study[study["Assets"] > 0].groupby("Year")["Book leverage"].median()
    market = study.groupby("Year")["Leverage"].median()
    gross = study.groupby("Year")["Gross leverage"].median()
    check["value"] = {"all": overall.round(4).to_dict(), "before": before.round(4).to_dict(), "after": after.round(4).to_dict(),
                      "book": book.round(3).to_dict(), "market": market.round(3).to_dict(), "gross": gross.round(3).to_dict()}
    years = [str(y) for y in book.index]
    charts["mm-value"] = {
        "type": "bar", "title": "Operating profit over enterprise value by leverage",
        "subtitle": "Median operating profit over enterprise value by fifth on leverage within each sector, S&P 500 members outside financials and real estate, fiscal years 2000 to 2017 and 2018 to 2024",
        "source": SOURCE, "format": "percent", "x": FIFTHS,
        "series": [{"name": "2000 to 2017", "data": [r(v) for v in before]},
                   {"name": "2018 to 2024", "data": [r(v) for v in after]}],
        "note": ["Enterprise value is the market value of the shares plus debt without lease liabilities minus cash and short-term investments, at the fiscal year-end; operating profit is that of the same fiscal year. A lower ratio means investors paid more for each dollar of operating profit.",
                 "The Tax Cuts and Jobs Act, signed in December 2017, cut the federal corporate tax rate from 35% to 21% from 2018 and capped the deduction for interest."],
    }

    # 5. the traps: market against book leverage, and leases
    charts["mm-traps"] = {
        "type": "tabs", "title": "Leverage at market and book value, with and without leases", "source": SOURCE,
        "tabs": [
            {"label": "Market and book", "type": "line", "x": years, "format": "percent",
             "subtitle": "Median debt without lease liabilities over debt plus the market value of the shares, and over total assets, S&P 500 members outside financials and real estate, fiscal years 2000 to 2024",
             "series": [{"name": "Market leverage", "data": [r(v) for v in market]},
                        {"name": "Debt over assets", "data": [r(v) for v in book]}],
             "markers": [{"x": "2008", "label": "Financial crisis"}, {"x": "2017", "label": "Tax cut"}]},
            {"label": "With and without leases", "type": "line", "x": years, "format": "percent",
             "subtitle": "Median market leverage with and without lease liabilities counted as debt, S&P 500 members outside financials and real estate, fiscal years 2000 to 2024",
             "series": [{"name": "Without leases", "data": [r(v) for v in market]},
                        {"name": "With leases", "data": [r(v) for v in gross]}],
             "markers": [{"x": "2019", "label": "Leases on the balance sheet"}]},
        ],
        "note": ["From fiscal 2019 US companies carry their operating leases on the balance sheet (ASC 842), and the data counts part of them in total debt. Leverage elsewhere in the article leaves lease liabilities out."],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    sector_medians = betas.groupby("Sector")[["Leverage", "Beta", "Asset beta"]].median().sort_values("Leverage").round(3)
    check["sectors"] = sector_medians.to_dict()
    check["sample"] = {"companies": int(study["Ticker"].nunique()), "per year": study.groupby("Year").size().agg(["min", "max"]).tolist(),
                       "beta observations": int(betas.shape[0])}
    print(json.dumps(check, indent=1, default=str))


if __name__ == "__main__":
    build()
