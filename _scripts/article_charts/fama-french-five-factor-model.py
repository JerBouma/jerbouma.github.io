"""The charts of /articles/fama-french-five-factor-model.

Writes assets/data/article-charts/fama-french-five-factor-model.json and nothing else. Everything comes through the
Finance Toolkit:

- the five Fama/French factors and the one-month Treasury bill rate, US and Developed ex US, compounded to months
  (`toolkit.performance.get_factor_returns`);
- Kenneth French's 49 US industry portfolios and his six portfolios formed on size and prior return, value-weighted,
  compounded to months (`toolkit.performance.get_fama_and_french_portfolios`);
- the five-factor regression of daily returns of the 30 Dow Jones stocks and three Russell style ETFs
  (`toolkit.performance.get_fama_and_french_model`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/fama-french-five-factor-model.py

The R squared is the share of the variance of a portfolio's monthly excess return that the factors explain in an
ordinary least squares regression. An alpha is the regression's intercept times 12. The part of a factor left
unexplained is its return minus the fitted exposure to the other factors, with the exposures estimated on July 1963
to December 2013, the sample of Fama and French (2015), and kept fixed afterwards.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "fama-french-five-factor-model"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "data to 31 December 2025"
FACTORS = "Kenneth French Data Library, Fama/French 5 factors (2x3)"
FIVE = ["Mkt-RF", "SMB", "HML", "RMW", "CMA"]
MODELS = {"Market alone": ["Mkt-RF"], "Three factors": ["Mkt-RF", "SMB", "HML"], "Five factors": FIVE}
PAPER_END = "2013-12"
NAMES = {
    "Agric": "Agriculture", "Food": "Food products", "Soda": "Candy and soda", "Beer": "Beer and liquor",
    "Smoke": "Tobacco", "Toys": "Recreation", "Fun": "Entertainment", "Books": "Printing and publishing",
    "Hshld": "Consumer goods", "Clths": "Apparel", "Hlth": "Healthcare", "MedEq": "Medical equipment",
    "Drugs": "Pharmaceuticals", "Chems": "Chemicals", "Rubbr": "Rubber and plastics", "Txtls": "Textiles",
    "BldMt": "Construction materials", "Cnstr": "Construction", "Steel": "Steel", "FabPr": "Fabricated products",
    "Mach": "Machinery", "ElcEq": "Electrical equipment", "Autos": "Cars and trucks", "Aero": "Aircraft",
    "Ships": "Ships and railroad equipment", "Guns": "Defence", "Gold": "Precious metals", "Mines": "Mining",
    "Coal": "Coal", "Oil": "Oil and gas", "Util": "Utilities", "Telcm": "Communication",
    "PerSv": "Personal services", "BusSv": "Business services", "Hardw": "Computers", "Softw": "Software",
    "Chips": "Electronic equipment", "LabEq": "Measuring equipment", "Paper": "Business supplies",
    "Boxes": "Shipping containers", "Trans": "Transportation", "Whlsl": "Wholesale", "Rtail": "Retail",
    "Meals": "Restaurants and hotels", "Banks": "Banking", "Insur": "Insurance", "RlEst": "Real estate",
    "Fin": "Trading", "Other": "Other",
}
DOW = "AAPL AMGN AMZN AXP BA CAT CRM CSCO CVX DIS GS HD HON IBM JNJ JPM KO MCD MMM MRK MSFT NKE NVDA PG SHW TRV UNH V VZ WMT".split()
ETFS = {"IWM": "IWM (small caps)", "IWD": "IWD (value)", "IWF": "IWF (growth)"}


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def months(frame):
    frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    return frame.loc["1963-07":"2025-12"]


def load():
    from financetoolkit import Toolkit

    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "FINANCIAL_MODELING_PREP_KEY")
    toolkit = Toolkit(["SPY"], api_key=key, start_date="1963-07-01", end_date="2025-12-31", benchmark_ticker=None)
    factors = months(toolkit.performance.get_factor_returns(FIVE + ["RF"], period="monthly"))
    abroad = months(toolkit.performance.get_factor_returns(FIVE + ["RF"], region="Developed ex US", period="monthly"))
    industries = months(toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly"))
    momentum = months(toolkit.performance.get_fama_and_french_portfolios("size_momentum_6", period="monthly", long_short=True))

    shares = Toolkit(DOW + list(ETFS), api_key=key, start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)
    five = shares.performance.get_fama_and_french_model(period="all")
    market = shares.performance.get_fama_and_french_model(period="all", factors_to_calculate=["Mkt-RF"])
    fit = pd.DataFrame({
        "Market alone": market.xs("R Squared", axis=1, level=1).iloc[0],
        "Five factors": five.xs("R Squared", axis=1, level=1).iloc[0],
    })
    return factors, abroad, industries, momentum, fit


def ols(y, x):
    data = pd.concat([y, x], axis=1).dropna()
    return sm.OLS(data.iloc[:, 0], sm.add_constant(data.iloc[:, 1:])).fit()


def grs(excess, factors):
    """Gibbons, Ross and Shanken (1989) on a balanced panel of monthly excess returns."""
    T, N = excess.shape
    L = factors.shape[1]
    X = np.column_stack([np.ones(T), factors])
    coef = np.linalg.lstsq(X, excess, rcond=None)[0]
    resid = excess - X @ coef
    alpha = coef[0]
    sigma = resid.T @ resid / (T - L - 1)
    mean = factors.mean(0)
    omega = np.atleast_2d(np.cov(factors, rowvar=False))
    value = (T - N - L) / N * (alpha @ np.linalg.solve(sigma, alpha)) / (1 + mean @ np.linalg.solve(omega, mean))
    return value, 1 - stats.f.cdf(value, N, T - N - L)


def unexplained(target, others, factors):
    """The target's return minus its exposure to the other factors, estimated to December 2013."""
    fitted = ols(target.loc[:PAPER_END], factors[others].loc[:PAPER_END])
    betas = fitted.params.drop("const")
    return target - factors[others] @ betas, fitted


def grow(series):
    return (1 + series).cumprod()


def main():
    factors, abroad, industries, momentum, fit = load()
    excess = industries.sub(factors["RF"], axis=0)
    charts = {}

    # 1. share of monthly moves explained, rolling ten years, median of the industries
    rolling = {}
    for name, columns in MODELS.items():
        values = {}
        for end in range(119, len(excess)):
            window = slice(end - 119, end + 1)
            r2 = []
            for industry in excess.columns:
                y = excess[industry].iloc[window]
                if y.isna().any():
                    continue
                r2.append(ols(y, factors[columns].iloc[window]).rsquared)
            values[excess.index[end]] = np.median(r2)
        rolling[name] = pd.Series(values)
    full = pd.DataFrame({name: [ols(excess[c], factors[cols]).rsquared for c in excess.columns] for name, cols in MODELS.items()}, index=excess.columns)
    print("Median R2, July 1963 to December 2025:", full.median().round(3).to_dict())
    print("Rolling ten-year median R2, first and last:", {k: (r(v.iloc[0], 3), r(v.iloc[-1], 3)) for k, v in rolling.items()})
    by_industry = full.sort_values("Five factors", ascending=False)
    print("Highest and lowest:", by_industry["Five factors"].round(2).head(3).to_dict(), by_industry["Five factors"].round(2).tail(3).to_dict())
    print("Gain of five factors over the market alone, median:", r((full["Five factors"] - full["Market alone"]).median(), 3))
    x = [str(p) for p in rolling["Market alone"].index]
    charts["ff5-r2"] = {
        "type": "tabs",
        "title": "Share of the monthly moves of US industries explained by the factors",
        "source": f"{FACTORS}; 49 industry portfolios; {END}",
        "tabs": [
            {
                "label": "Over time",
                "type": "line",
                "subtitle": "Median R squared of 49 industries, regressions on the ten years to each month, 1973 to 2025",
                "format": "percent",
                "x": x,
                "series": [{"name": name, "data": [r(v, 4) for v in series.values]} for name, series in rolling.items()],
            },
            {
                "label": "By industry",
                "type": "bar",
                "subtitle": "R squared of each industry's monthly excess return, July 1963 to December 2025",
                "format": "percent",
                "x": [NAMES[c] for c in by_industry.index],
                "series": [{"name": name, "data": [r(v, 4) for v in by_industry[name]]} for name in ["Market alone", "Five factors"]],
            },
        ],
        "note": [
            "The R squared is the share of the ups and downs of an industry's monthly return above the Treasury bill rate that a regression on the factors explains. The market alone is the CAPM, the three factors add size (SMB) and value (HML), the five factors also profitability (RMW) and investment (CMA). All three models use the SMB of the five-factor file.",
            f"Over the whole period the median industry had {full['Market alone'].median():.0%} explained by the market alone, {full['Three factors'].median():.0%} by three factors and {full['Five factors'].median():.0%} by five. Healthcare starts in July 1969 and software in July 1965, so they join the rolling median ten years later.",
        ],
    }

    # 2. value once the other four factors are known
    value_left, value_fit = unexplained(factors["HML"], ["Mkt-RF", "SMB", "RMW", "CMA"], factors)
    after = slice("2014-01", "2025-12")
    print("HML a year to 2013:", r(factors["HML"].loc[:PAPER_END].mean() * 12), "left:", r(value_left.loc[:PAPER_END].mean() * 12), "t", r(value_fit.tvalues["const"], 2), "R2", r(value_fit.rsquared, 2))
    print("HML a year 2014-2025:", r(factors["HML"].loc[after].mean() * 12), "left:", r(value_left.loc[after].mean() * 12), "t", r(ols(value_left.loc[after], pd.DataFrame(index=value_left.loc[after].index)).tvalues.iloc[0], 2))
    abroad_fit = ols(abroad["HML"], abroad[["Mkt-RF", "SMB", "RMW", "CMA"]])
    abroad_late = ols(abroad["HML"].loc[after], abroad[["Mkt-RF", "SMB", "RMW", "CMA"]].loc[after])
    print("Developed ex US from", abroad["HML"].dropna().index[0], "HML a year:", r(abroad["HML"].mean() * 12), "alpha:", r(abroad_fit.params["const"] * 12), "t", r(abroad_fit.tvalues["const"], 2))
    print("Developed ex US 2014-2025 HML a year:", r(abroad["HML"].loc[after].mean() * 12), "alpha:", r(abroad_late.params["const"] * 12), "t", r(abroad_late.tvalues["const"], 2))
    for name, (a, b) in {"US": (factors["HML"], value_left)}.items():
        print(name, "value of one dollar end 2013:", r(grow(a).loc[PAPER_END], 2), r(grow(b).loc[PAPER_END], 2), "end 2025:", r(grow(a).iloc[-1], 2), r(grow(b).iloc[-1], 2))
    charts["ff5-value"] = {
        "type": "line",
        "title": "The US value factor and the part the other four factors leave unexplained",
        "subtitle": "Value of one dollar, July 1963 to December 2025, log scale",
        "source": f"{FACTORS}; {END}",
        "format": "price",
        "log": True,
        "x": [str(p) for p in factors.index],
        "series": [
            {"name": "Value factor", "data": [r(v, 4) for v in grow(factors["HML"])]},
            {"name": "Left unexplained", "data": [r(v, 4) for v in grow(value_left)]},
        ],
        "markers": [{"x": "2014-01", "label": "After the paper's data"}],
        "note": [
            "The value factor (HML) is the return of cheap shares minus expensive ones, by book-to-market. The part left unexplained is its return minus its exposure to the market, size, profitability and investment factors, estimated on July 1963 to December 2013 and kept fixed after that, so the years from 2014 are a test on data the estimate did not see.",
            f"To December 2013 value earned {factors['HML'].loc[:PAPER_END].mean() * 12:.1%} a year and the part left unexplained {value_left.loc[:PAPER_END].mean() * 12:.1%} (t-value {value_fit.tvalues['const']:.1f}); from 2014 {factors['HML'].loc[after].mean() * 12:.1%} and {value_left.loc[after].mean() * 12:.1%}. Averages a year are monthly averages times 12.",
        ],
    }

    # 3. momentum
    wml = momentum["WML"]
    mom_left, mom_fit = unexplained(wml, FIVE, factors)
    capm_mom = ols(wml, factors[["Mkt-RF"]])
    full_mom = ols(wml, factors[FIVE])
    print("WML a year:", r(wml.mean() * 12), "alpha 5F full:", r(full_mom.params["const"] * 12), "t", r(full_mom.tvalues["const"], 2), "CAPM:", r(capm_mom.params["const"] * 12), "R2 5F:", r(full_mom.rsquared, 3))
    print("WML to 2013:", r(wml.loc[:PAPER_END].mean() * 12), "left:", r(mom_left.loc[:PAPER_END].mean() * 12), "2014-2025:", r(wml.loc[after].mean() * 12), "left:", r(mom_left.loc[after].mean() * 12))
    late = ols(wml.loc[after], factors[FIVE].loc[after])
    print("WML 5F alpha 2014-2025:", r(late.params["const"] * 12), "t", r(late.tvalues["const"], 2))
    print("one dollar end 2025:", r(grow(wml).iloc[-1], 1), r(grow(mom_left).iloc[-1], 1), "2009 fall:", r(grow(wml).loc["2009-02"] / grow(wml).loc["2009-09"], 2), r(grow(wml).loc["2009-09"] / grow(wml).loc["2009-02"] - 1, 3))
    charts["ff5-momentum"] = {
        "type": "line",
        "title": "The US momentum factor and the part the five factors leave unexplained",
        "subtitle": "Value of one dollar, July 1963 to December 2025, log scale",
        "source": f"{FACTORS}; 6 portfolios formed on size and prior (2-12) return; {END}",
        "format": "price",
        "log": True,
        "x": [str(p) for p in factors.index],
        "series": [
            {"name": "Momentum factor", "data": [r(v, 4) for v in grow(wml)]},
            {"name": "Left unexplained", "data": [r(v, 4) for v in grow(mom_left)]},
        ],
        "markers": [{"x": "2009-03", "label": "2009 rebound"}],
        "note": [
            "The momentum factor (WML) is the return of the shares that rose most over the past year, leaving out the last month, minus that of the shares that fell most, the average of the small and the big portfolios as Fama and French build it. The part left unexplained is its return minus its exposure to the five factors, estimated on July 1963 to December 2013 and kept fixed after that.",
            f"Momentum earned {wml.mean() * 12:.1%} a year; against the five factors its alpha was {full_mom.params['const'] * 12:.1%} (t-value {full_mom.tvalues['const']:.1f}), and the five factors explain {full_mom.rsquared:.0%} of its monthly moves. From 2014 the alpha was {late.params['const'] * 12:.1%} a year (t-value {late.tvalues['const']:.1f}).",
        ],
    }

    # 4. industries: what is left in average returns
    balanced = excess.loc["1969-07":].dropna(axis=1)
    rows = {}
    for label, span in [("July 1963 to December 2025", slice(None, None)), ("2014 to 2025", after)]:
        alphas = pd.DataFrame({name: [ols(excess[c].loc[span], factors[cols].loc[span]).params["const"] * 12 for c in excess.columns] for name, cols in MODELS.items()}, index=excess.columns)
        t5 = pd.Series([ols(excess[c].loc[span], factors[FIVE].loc[span]).tvalues["const"] for c in excess.columns], index=excess.columns)
        tm = pd.Series([ols(excess[c].loc[span], factors[["Mkt-RF"]].loc[span]).tvalues["const"] for c in excess.columns], index=excess.columns)
        spread = (excess.loc[span].mean() * 12 - (excess.loc[span].mean() * 12).mean()).abs().mean()
        tests = {name: grs(balanced.loc[span].values, factors[cols].loc[balanced.loc[span].index].values) for name, cols in MODELS.items()}
        rows[label] = (alphas, t5, tm, spread, tests)
        print(label, "average miss:", alphas.abs().mean().round(4).to_dict(), "spread of average returns:", r(spread), "|t|>2 five:", int((t5.abs() > 2).sum()), "market:", int((tm.abs() > 2).sum()), "GRS:", {k: (r(v[0], 2), r(v[1], 4)) for k, v in tests.items()})
    alphas = rows["July 1963 to December 2025"][0]
    tabs = []
    for name in ["Five factors", "Market alone"]:
        order = alphas[name].sort_values(ascending=False)
        tabs.append({
            "label": name,
            "type": "hbar",
            "subtitle": f"Alpha of each US industry against {name.lower()}: average excess return left unexplained, a year, July 1963 to December 2025",
            "format": "percent",
            "x": [NAMES[c] for c in order.index],
            "series": [{"name": name, "data": [r(v, 4) for v in order]}],
        })
    full_rows, late_rows = rows["July 1963 to December 2025"], rows["2014 to 2025"]
    charts["ff5-industries"] = {
        "type": "tabs",
        "title": "What the market alone and the five factors leave unexplained in US industry returns",
        "source": f"{FACTORS}; 49 industry portfolios; {END}",
        "tabs": tabs,
        "note": [
            f"An alpha is the intercept of the regression of an industry's monthly excess return on the factors, times 12. From July 1963 the average industry missed by {full_rows[0]['Market alone'].abs().mean():.1%} a year with the market alone and {full_rows[0]['Five factors'].abs().mean():.1%} with five factors, while the average returns of the industries were on average {full_rows[3]:.1%} a year away from their mean. From 2014 the misses were {late_rows[0]['Market alone'].abs().mean():.1%} and {late_rows[0]['Five factors'].abs().mean():.1%}.",
            f"The Gibbons, Ross and Shanken test on the 47 industries with data from July 1969 rejects that all alphas are zero for five factors (GRS {full_rows[4]['Five factors'][0]:.2f}, p-value below 0.001) but not for the market alone (GRS {full_rows[4]['Market alone'][0]:.2f}, p-value {full_rows[4]['Market alone'][1]:.3f}). On 2014 to 2025 it rejects neither (p-values {late_rows[4]['Market alone'][1]:.2f} and {late_rows[4]['Five factors'][1]:.2f}). The test needs every industry in every month, so healthcare and software are left out of it.",
        ],
    }

    # 5. single shares against style funds, daily returns
    fit = fit.sort_values("Five factors", ascending=False)
    labels = [ETFS.get(t, t) for t in fit.index]
    shares = fit.loc[DOW]
    print("Daily R2 2016-2025, Dow median:", shares.median().round(3).to_dict(), "min:", shares["Five factors"].idxmin(), r(shares["Five factors"].min(), 3), "max:", shares["Five factors"].idxmax(), r(shares["Five factors"].max(), 3))
    print("ETFs:", fit.loc[list(ETFS)].round(3).to_dict())
    charts["ff5-shares"] = {
        "type": "hbar",
        "title": "Share of the daily moves of Dow Jones stocks and style ETFs explained by the five factors",
        "subtitle": "R squared of daily excess returns on the five factors, January 2016 to December 2025",
        "source": f"{FACTORS}, daily; daily prices via FinancialModelingPrep; {END}",
        "format": "percent",
        "x": labels,
        "highlight": [i for i, t in enumerate(fit.index) if t in ETFS],
        "series": [{"name": "Five factors", "data": [r(v, 4) for v in fit["Five factors"]]}],
        "note": [
            f"The 30 stocks are the members of the Dow Jones Industrial Average at the end of 2025, so the list only holds companies that were large at that date. The median stock had {shares['Market alone'].median():.0%} of its daily moves explained by the market alone and {shares['Five factors'].median():.0%} by five factors; the three ETFs, in orange, {fit.loc[list(ETFS), 'Market alone'].min():.0%} to {fit.loc[list(ETFS), 'Market alone'].max():.0%} by the market alone.",
            "These are daily returns, which carry more noise than the monthly returns of the industry portfolios, so the figures are not comparable with the other charts of this article.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
