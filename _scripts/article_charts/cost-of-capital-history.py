"""The charts of /articles/cost-of-capital-history.

Writes assets/data/article-charts/cost-of-capital-history.json and nothing else.

The weighted average cost of capital (WACC) of US companies as a whole, at the end of every year from 1961 to 2025:

- cost of equity: the 10-year Treasury yield plus Damodaran's implied equity risk premium of the S&P 500, both from
  `Economics.get_implied_equity_risk_premium(period="yearly")`;
- cost of debt: Moody's seasoned Baa corporate bond yield in December (`FixedIncome.get_moodys_corporate_bond_yields`),
  after tax at the effective tax rate of US corporations in the national accounts, taxes on corporate income over
  profits before tax (`Economics.get_corporate_profits(period="yearly")`, taxes = Corporate Profits minus Profits
  After Tax, as the docstring defines them);
- weights: the debt (debt securities and loans, FRED BCNSDODNS) and the market value of the equity
  (FRED BOGZ1LM103181105Q) of US nonfinancial corporate business in the fourth quarter, Federal Reserve Z.1 table
  B.103. They are read straight from FRED until the Finance Toolkit has them as
  `economics.get_corporate_balance_sheet(period="quarterly")` with the columns `Debt` and `Equity`.

Inflation is US CPI from December to December (`Economics.get_consumer_price_index(period="monthly")`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cost-of-capital-history.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
import statsmodels.api as sm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit import Economics, FixedIncome  # noqa: E402

SLUG = "cost-of-capital-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END = 1961, 2025
DAMODARAN = "Aswath Damodaran, implied equity risk premiums (NYU Stern); data to 31 December 2025"
SOURCE_WACC = (
    "Aswath Damodaran (NYU Stern); Moody's Baa yield via FRED; US Bureau of Economic Analysis; "
    "Federal Reserve Z.1 table B.103; data to 31 December 2025"
)
SOURCE_REAL = SOURCE_WACC.replace("; data to", "; US Bureau of Labor Statistics CPI; data to")


def fred(series_id):
    response = requests.get(
        "https://api.stlouisfed.org/fred/series/observations",
        params={"series_id": series_id, "api_key": os.environ["FRED_API_KEY"], "file_type": "json"},
        timeout=60,
    )
    observations = response.json()["observations"]
    return pd.Series(
        {pd.Timestamp(o["date"]): float(o["value"]) for o in observations if o["value"] != "."}, name=series_id
    )


def december(series):
    series.index = series.index.astype(str)
    return pd.Series({int(i[:4]): v for i, v in series.items() if i.endswith("-12")})


def build():
    economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
    erp = economics.get_implied_equity_risk_premium(period="yearly")
    erp.index = erp.index.astype(str).astype(int)

    profits = economics.get_corporate_profits(period="yearly")
    profits.index = profits.index.astype(str).astype(int)
    tax = (profits["Corporate Profits"] - profits["Profits After Tax"]) / profits["Profits Before Tax"]

    cpi = december(economics.get_consumer_price_index(period="monthly")["United States"])
    inflation = cpi.pct_change()

    fixed_income = FixedIncome(start_date="1955-01-01", end_date="2025-12-31", fred_api_key=os.environ["FRED_API_KEY"])
    baa = december(fixed_income.get_moodys_corporate_bond_yields(period="monthly")["Baa"])

    balance = pd.concat([fred("BCNSDODNS").rename("Debt"), fred("BOGZ1LM103181105Q").rename("Equity")], axis=1)
    balance = balance[balance.index.month == 10]
    balance.index = balance.index.year
    debt_share = balance["Debt"] / (balance["Debt"] + balance["Equity"])

    data = pd.DataFrame(
        {
            "Treasury": erp["Treasury Bond Rate"],
            "Premium": erp["Implied Equity Risk Premium"],
            "Premium dividends": erp["Implied Equity Risk Premium (Dividends)"],
            "Baa": baa,
            "Tax": tax,
            "Debt share": debt_share,
            "Inflation": inflation,
        }
    ).loc[START:END]
    data["Cost of equity"] = data["Treasury"] + data["Premium"]
    data["Cost of debt"] = data["Baa"] * (1 - data["Tax"])
    data["WACC"] = (1 - data["Debt share"]) * data["Cost of equity"] + data["Debt share"] * data["Cost of debt"]
    data["Real WACC"] = (1 + data["WACC"]) / (1 + data["Inflation"]) - 1
    fixed_premium = data["Premium"].mean()
    data["WACC fixed premium"] = (1 - data["Debt share"]) * (data["Treasury"] + fixed_premium) + data[
        "Debt share"
    ] * data["Cost of debt"]
    return data, fixed_premium


def slope(frame, y, lo, hi):
    changes = frame.diff().loc[lo:hi].dropna()
    fit = sm.OLS(changes[y], sm.add_constant(changes["Treasury"])).fit(cov_type="HAC", cov_kwds={"maxlags": 2})
    return fit.params["Treasury"], fit.tvalues["Treasury"], fit.rsquared, int(fit.nobs)


def series(frame, column, name=None):
    return {"name": name or column, "data": [None if pd.isna(v) else round(float(v), 4) for v in frame[column]]}


def main():
    data, fixed_premium = build()
    x = [str(year) for year in data.index]

    # the numbers the text uses
    print(data.round(4).to_string())
    print("average implied premium", round(fixed_premium, 4))
    for lo, hi in [(1962, 2025), (1962, 1999), (2000, 2025)]:
        for y in ["Cost of equity", "WACC", "Premium"]:
            print(lo, hi, y, "per point of the Treasury yield", [round(v, 2) for v in slope(data, y, lo, hi)])
    changes = data.diff().loc[1962:2025].dropna()
    after = (changes.index >= 2000).astype(int)
    X = sm.add_constant(pd.DataFrame({"Treasury": changes["Treasury"], "after": after, "Treasury after": changes["Treasury"] * after}))
    fit = sm.OLS(changes["Cost of equity"], X).fit(cov_type="HAC", cov_kwds={"maxlags": 2})
    print("change in the slope after 2000", round(fit.params["Treasury after"], 2), "t", round(fit.tvalues["Treasury after"], 1))
    for lo, hi in [(1961, 1999), (2000, 2025)]:
        part = data.loc[lo:hi]
        print("correlation premium and Treasury", lo, hi, round(part["Premium"].corr(part["Treasury"]), 2))
    for lo, hi in [(1961, 1968), (1969, 1981), (1982, 2007), (2008, 2021), (2022, 2025)]:
        print(lo, hi, (data.loc[lo:hi].mean() * 100).round(1).to_dict())
    # the same with the premium on dividends alone, without buybacks
    dividends = data.assign(**{"Cost of equity": data["Treasury"] + data["Premium dividends"]})
    for lo, hi in [(1962, 1999), (2000, 2025)]:
        print("dividends only", lo, hi, "cost of equity per point", [round(v, 2) for v in slope(dividends, "Cost of equity", lo, hi)])
        part = data.loc[lo - 1 if lo == 1962 else lo : hi]
        print("dividends only correlation", lo, hi, round(part["Premium dividends"].corr(part["Treasury"]), 2))
    print("dividends only 2008-2021 cost of equity", round(dividends.loc[2008:2021, "Cost of equity"].mean(), 4))

    markers = [{"x": "1981", "label": "Rates peak"}, {"x": "2008", "label": "Financial crisis"}]
    charts = {
        "wacc-history": {
            "title": "Cost of capital of US companies",
            "type": "tabs",
            "tabs": [
                {
                    "label": "Cost of capital",
                    "title": "Cost of capital of US companies and its two parts",
                    "subtitle": "Weighted average cost of capital, cost of equity and after-tax cost of debt, US nonfinancial companies, end of each year, 1961 to 2025",
                    "source": SOURCE_WACC,
                    "type": "line",
                    "format": "percent",
                    "digits": 1,
                    "x": x,
                    "series": [series(data, "WACC", "Cost of capital"), series(data, "Cost of equity"), series(data, "Cost of debt", "Cost of debt after tax")],
                    "markers": markers,
                },
                {
                    "label": "Against the Treasury yield",
                    "title": "Cost of capital of US companies and the 10-year Treasury yield",
                    "subtitle": "Weighted average cost of capital of US nonfinancial companies and the 10-year Treasury yield, end of each year, 1961 to 2025",
                    "source": SOURCE_WACC,
                    "type": "line",
                    "format": "percent",
                    "digits": 1,
                    "x": x,
                    "series": [series(data, "WACC", "Cost of capital"), series(data, "Treasury", "10-year Treasury")],
                    "markers": markers,
                },
            ],
            "note": [
                "The cost of equity is the 10-year Treasury yield plus Damodaran's implied equity risk premium of the S&P 500 at the end of the year. The cost of debt is Moody's Baa corporate bond yield in December, after tax at the effective tax rate of US corporations in the national accounts.",
                "The two are weighted by the debt and the market value of the shares of US nonfinancial companies in the Federal Reserve's financial accounts, at the end of each year.",
            ],
        },
        "wacc-premium": {
            "title": "Treasury yield and the implied equity risk premium",
            "type": "line",
            "format": "percent",
            "digits": 1,
            "subtitle": "10-year Treasury yield and Damodaran's implied equity risk premium of the S&P 500, end of each year, 1961 to 2025",
            "source": DAMODARAN,
            "x": x,
            "series": [series(data, "Treasury", "10-year Treasury"), series(data, "Premium", "Implied premium")],
            "markers": [{"x": "2000", "label": "Dot-com peak"}, {"x": "2008", "label": "Financial crisis"}],
            "note": [
                "The implied premium is the return above the Treasury yield that makes the expected cash flows of the S&P 500 (dividends and buybacks, growing at the analysts' expected rate for five years and then at the Treasury yield) equal to the index level.",
                "From 1962 to 1999 a one-point rise in the Treasury yield came with a 1.18-point rise in the cost of equity in the same year (t-value 22.2); from 2000 to 2025 with 0.68 points (t-value 1.9). The difference between the two periods has a t-value of -1.4, so it could be chance; standard errors are Newey-West with two lags.",
            ],
        },
        "wacc-fixed": {
            "title": "Cost of capital with the implied premium and with a fixed premium",
            "type": "line",
            "format": "percent",
            "digits": 1,
            "subtitle": "Weighted average cost of capital of US nonfinancial companies, with the implied equity risk premium of each year and with its 1961 to 2025 average of 4.25%, end of each year, 1961 to 2025",
            "source": SOURCE_WACC,
            "x": x,
            "series": [series(data, "WACC", "Implied premium"), series(data, "WACC fixed premium", "Fixed premium")],
            "markers": [{"x": "2012", "label": "Zero rates"}],
            "note": [
                "Both lines use the same Treasury yield, cost of debt and weights; only the equity risk premium differs. The fixed premium is the average implied premium over 1961 to 2025, so it uses knowledge no one had in the early years.",
            ],
        },
        "wacc-buybacks": {
            "title": "Implied equity risk premium with and without buybacks",
            "type": "line",
            "format": "percent",
            "digits": 1,
            "subtitle": "Damodaran's implied equity risk premium of the S&P 500, with the cash paid out as dividends and buybacks and with dividends alone, end of each year, 1961 to 2025",
            "source": DAMODARAN,
            "x": x,
            "series": [series(data, "Premium", "Dividends and buybacks"), series(data, "Premium dividends", "Dividends alone")],
            "markers": [{"x": "1982", "label": "Buyback rule"}],
            "note": [
                "Damodaran counts buybacks gross, without the new shares companies sell, so the premium with buybacks is too high for what shareholders receive on balance, and the premium on dividends alone too low. With dividends alone, a one-point change in the Treasury yield moved the cost of equity by 1.20 points from 1962 to 1999 (t-value 20.6) and by 0.70 points from 2000 to 2025 (t-value 3.2).",
            ],
        },
        "wacc-traps": {
            "title": "Cost of capital after inflation, and the debt share and tax rate behind it",
            "type": "tabs",
            "tabs": [
                {
                    "label": "After inflation",
                    "title": "Cost of capital of US companies before and after inflation",
                    "subtitle": "Weighted average cost of capital of US nonfinancial companies, and the same after US consumer price inflation of the year (December to December), 1961 to 2025",
                    "source": SOURCE_REAL,
                    "type": "line",
                    "format": "percent",
                    "digits": 1,
                    "x": x,
                    "series": [series(data, "WACC", "Before inflation"), series(data, "Real WACC", "After inflation")],
                    "markers": [{"x": "1974", "label": "Oil shock"}, {"x": "1981", "label": "Rates peak"}],
                },
                {
                    "label": "Debt share and tax rate",
                    "title": "Debt share of US companies and their effective tax rate",
                    "subtitle": "Debt over debt plus the market value of shares, US nonfinancial companies, end of each year, and taxes on corporate income over profits before tax, all US corporations, 1961 to 2025",
                    "source": "Federal Reserve Z.1 table B.103; US Bureau of Economic Analysis, national income and product accounts; data to 31 December 2025",
                    "type": "line",
                    "format": "percent",
                    "digits": 0,
                    "x": x,
                    "series": [series(data, "Debt share"), series(data, "Tax", "Effective tax rate")],
                    "markers": [{"x": "2018", "label": "Tax cut"}],
                },
            ],
            "note": [
                "The cost of capital after inflation uses the inflation of the same year as it happened, not the inflation investors expected, so years of an inflation surprise such as 1974 and 2021 drop below zero.",
                "The debt share uses the market value of the shares, so it falls whenever share prices rise, even when companies borrow more. The effective tax rate is the tax actually paid over profits before tax, lower than the statutory rate.",
            ],
        },
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
