"""The charts of /articles/gilead-hepatitis-c-cure.

Writes assets/data/article-charts/gilead-hepatitis-c-cure.json and nothing else.
Prices, statements and sales by product come through the Finance Toolkit and need a
FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gilead-hepatitis-c-cure.py

Gilead Sciences (GILD): the Pharmasset purchase announced on 21 November 2011, Sovaldi approved in
the United States on 6 December 2013, Harvoni on 10 October 2014. Charts: the share price against
the S&P 500 from the deal to the peak of 23 June 2015, hepatitis C sales by product for 2013 to 2017,
revenue, net income, and the share price from the peak (23 June 2015 = 100). Pfizer (PFE) after its
COVID-19 vaccine and pill is the Then and Now, to 31 December 2024.

FinancialModelingPrep has Gilead's sales by product up to 2017 only, so the hepatitis C sales of
2018 and 2019 in the text come from Gilead's annual report for 2019.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "gilead-hepatitis-c-cure"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
HCV = ["Sovaldi", "Harvoni", "Epclusa", "Vosevi"]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def prices(tickers, key, start, end, benchmark="^GSPC"):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    data = toolkit.get_historical_data()["Close"].astype(float)
    data.index = pd.to_datetime(data.index.astype(str))
    return data.sort_index()


def month_end(frame):
    out = frame.groupby(frame.index.to_period("M")).last()
    out.index = out.index.strftime("%Y-%m")
    return out


def income_statement(ticker, key, start, end="2025-12-31"):
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = toolkit.get_income_statement().astype(float)
    income.columns = [str(c) for c in income.columns]
    return income


def snap(frame, day):
    return frame.loc[frame.index[frame.index <= day][-1]]


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    close = prices(["GILD"], key, "2011-01-01", "2025-12-31")
    close = close.rename(columns={"GILD": "Gilead", "Benchmark": "S&P 500"})[["Gilead", "S&P 500"]].dropna()
    gild = close["Gilead"]

    # 1. From the Pharmasset deal to the peak: 18 November 2011 = 100
    peak_day = gild.loc["2013":"2016"].idxmax()
    run = close.loc["2011-11-18":peak_day]
    run_rebased = run / run.iloc[0] * 100
    facts["deal day"] = {
        "close before": round(float(gild.loc["2011-11-18"]), 2),
        "close on": round(float(gild.loc["2011-11-21"]), 2),
        "change": round(float(gild.loc["2011-11-21"] / gild.loc["2011-11-18"] - 1), 4),
        "S&P 500 change": round(float(close["S&P 500"].loc["2011-11-21"] / close["S&P 500"].loc["2011-11-18"] - 1), 4),
    }
    facts["peak"] = {"date": peak_day.strftime("%Y-%m-%d"), "close": round(float(gild.loc[peak_day]), 2)}
    facts["deal to peak multiple"] = (run.iloc[-1] / run.iloc[0]).round(2).to_dict()
    facts["approval day close"] = round(float(gild.loc["2013-12-06"]), 2)
    facts["deal to approval multiple"] = round(float(gild.loc["2013-12-06"] / gild.loc["2011-11-18"]), 2)
    rm = month_end(run_rebased)
    out["hcv-run"] = {
        "type": "line",
        "title": "Share price of Gilead Sciences against the S&P 500",
        "subtitle": "Month-end closes, 18 November 2011 = 100, to 23 June 2015",
        "note": [
            "Both lines are set to 100 on 18 November 2011, the last close before Gilead announced it would buy Pharmasset, and end on 23 June 2015, Gilead's highest close of those years. Prices are adjusted for share splits; dividends are left out.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "x": list(rm.index),
        "series": [{"name": n, "data": values(rm[n], 1)} for n in ["Gilead", "S&P 500"]],
        "format": "number",
        "markers": [
            {"x": "2011-11", "label": "Pharmasset deal"},
            {"x": "2013-12", "label": "Sovaldi approved"},
            {"x": "2014-10", "label": "Harvoni approved"},
        ],
    }

    # 2. Hepatitis C sales by product, 2013 to 2017
    statements = Toolkit(["GILD"], api_key=key, start_date="2012-01-01", end_date="2017-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    products = statements.get_revenue_product_segmentation().astype(float)
    products.columns = [str(c) for c in products.columns]
    hyears = [str(y) for y in range(2013, 2018)]
    hcv = products.loc[HCV, hyears].fillna(0) / 1e9
    facts["hcv by product bn"] = hcv.round(3).to_dict()
    hcv_total = hcv.sum()
    facts["hcv total bn"] = hcv_total.round(3).to_dict()
    out["hcv-sales"] = {
        "type": "bar",
        "title": "Hepatitis C sales of Gilead Sciences by medicine",
        "subtitle": "Billions of US dollars, calendar years, 2013 to 2017",
        "note": [
            "Sales by product as FinancialModelingPrep reports them from Gilead's filings. Sovaldi is sofosbuvir alone; Harvoni (October 2014), Epclusa (June 2016) and Vosevi (July 2017) combine it with other medicines in one pill.",
            "FinancialModelingPrep has no sales by product for Gilead after 2017. Gilead's annual report for 2019 gives hepatitis C sales of $3.7 billion in 2018 and $2.9 billion in 2019.",
        ],
        "source": SOURCE,
        "x": hyears,
        "series": [{"name": n, "data": values(hcv.loc[n], 3)} for n in HCV],
        "format": "number",
        "stack": True,
    }

    # 3. Revenue, 2010 to 2019 and 2005 to 2025, with hepatitis C split out where the data has it
    income = income_statement("GILD", key, "2005-01-01")
    years = [str(y) for y in range(2005, 2026)]
    short = [str(y) for y in range(2010, 2020)]
    revenue = income.loc["Revenue", years] / 1e9
    facts["revenue bn"] = revenue.round(3).to_dict()
    facts["revenue 2015 vs 2013"] = round(float(revenue["2015"] / revenue["2013"]), 2)
    facts["revenue 2019 vs 2015"] = round(float(revenue["2019"] / revenue["2015"] - 1), 3)
    rest = (revenue[hyears] - hcv_total).round(3)
    facts["revenue without hcv bn"] = rest.to_dict()
    out["hcv-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Gilead Sciences",
        "subtitle": "Billions of US dollars, calendar years",
        "note": [
            "Revenue as FinancialModelingPrep reports it, including royalties and contract revenue.",
            "The rise from 2020 includes Veklury, Gilead's COVID-19 medicine, which sold most in 2020 to 2022.",
        ],
        "source": SOURCE + ", data to 31 December 2025",
        "tabs": [
            {"type": "bar", "label": "2010 to 2019", "x": short, "series": [
                {"name": "Revenue", "data": values(revenue[short], 3)},
            ], "format": "number", "markers": [{"x": "2013", "label": "Sovaldi approved"}, {"x": "2015", "label": "Peak"}]},
            {"type": "bar", "label": "2005 to 2025", "x": years, "series": [
                {"name": "Revenue", "data": values(revenue, 3)},
            ], "format": "number", "markers": [{"x": "2013", "label": "Sovaldi approved"}]},
        ],
    }

    # 4. Net income, 2010 to 2019, and the buybacks
    net = income.loc["Net Income", short] / 1e9
    facts["net income bn"] = (income.loc["Net Income", years] / 1e9).round(3).to_dict()
    facts["net margin"] = (income.loc["Net Income", years] / income.loc["Revenue", years]).round(3).to_dict()
    facts["eps diluted"] = income.loc["EPS Diluted", years].round(2).to_dict()
    cash = Toolkit(["GILD"], api_key=key, start_date="2010-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False).get_cash_flow_statement().astype(float)
    cash.columns = [str(c) for c in cash.columns]
    buybacks = -cash.loc["Common Stock Purchased", short] / 1e9
    fcf = cash.loc["Free Cash Flow", short] / 1e9
    facts["buybacks bn"] = buybacks.round(2).to_dict()
    facts["buybacks 2014-2016 bn"] = round(float(buybacks[["2014", "2015", "2016"]].sum()), 1)
    facts["free cash flow bn"] = fcf.round(2).to_dict()
    facts["free cash flow 2014-2016 bn"] = round(float(fcf[["2014", "2015", "2016"]].sum()), 1)
    out["hcv-profit"] = {
        "type": "bar",
        "title": "Net income of Gilead Sciences",
        "subtitle": "Billions of US dollars, calendar years, 2010 to 2019",
        "note": [
            "Net income as FinancialModelingPrep reports it. The low figure of 2017 includes a charge of about $5.8 billion for the US tax reform of December 2017, a tax on profits held abroad. The figures of 2018 and 2019 include write-downs of $820 million and $800 million on research bought with Kite Pharma.",
        ],
        "source": SOURCE,
        "x": short,
        "series": [{"name": "Net income", "data": values(net, 3)}],
        "format": "number",
        "markers": [{"x": "2013", "label": "Sovaldi approved"}],
    }

    # 5. From the peak: 23 June 2015 = 100, daily to 2019 and month-end to 2025
    base = close.loc[peak_day]
    after = close.loc["2015-01-02":"2019-12-31"] / base * 100
    full = month_end(close.loc["2015-01-01":] / base * 100)
    low = gild.loc[peak_day:"2019-12-31"]
    facts["low to 2019"] = {"date": low.idxmin().strftime("%Y-%m-%d"), "close": round(float(low.min()), 2), "vs peak": round(float(low.min() / gild.loc[peak_day] - 1), 3),
                            "S&P 500 vs peak": round(float(close["S&P 500"].loc[low.idxmin()] / close["S&P 500"].loc[peak_day] - 1), 3)}
    low_all = gild.loc[peak_day:]
    facts["low to 2025"] = {"date": low_all.idxmin().strftime("%Y-%m-%d"), "close": round(float(low_all.min()), 2)}
    facts["2015 year end close"] = round(float(snap(gild, "2015-12-31")), 2)
    facts["2015 P/E on diluted EPS"] = round(float(snap(gild, "2015-12-31") / income.loc["EPS Diluted", "2015"]), 1)
    facts["2019 year end vs peak"] = (snap(close, "2019-12-31") / base * 100).round(1).to_dict()
    facts["2025 year end"] = {"date": close.index[-1].strftime("%Y-%m-%d"), "close": round(float(gild.iloc[-1]), 2), **(close.iloc[-1] / base * 100).round(1).to_dict()}
    above = gild.loc[peak_day:].iloc[1:]
    above = above[above > gild.loc[peak_day]]
    facts["first close above peak"] = above.index[0].strftime("%Y-%m-%d") if len(above) else None
    a = after.copy()
    a.index = a.index.strftime("%Y-%m-%d")
    out["hcv-peak"] = {
        "type": "tabs",
        "title": "Share price of Gilead Sciences against the S&P 500",
        "subtitle": "23 June 2015 = 100, Gilead's highest close of those years",
        "note": [
            "Both lines are set to 100 on 23 June 2015. Prices are adjusted for share splits; dividends are left out, and Gilead paid one every quarter from 2015.",
            "The first tab has daily closes from January 2015 to December 2019, the second month-end closes from 2015 to 2025.",
        ],
        "source": "Daily prices via Yahoo Finance, data to 31 December 2025",
        "tabs": [
            {"type": "line", "label": "2015 to 2019", "x": list(a.index), "series": [
                {"name": n, "data": values(a[n], 1)} for n in ["Gilead", "S&P 500"]
            ], "format": "number", "markers": [
                {"x": peak_day.strftime("%Y-%m-%d"), "label": "Peak"},
                {"x": "2017-08-28", "label": "Kite deal"},
            ]},
            {"type": "line", "label": "2015 to 2025", "x": list(full.index), "series": [
                {"name": n, "data": values(full[n], 1)} for n in ["Gilead", "S&P 500"]
            ], "format": "number", "markers": [
                {"x": peak_day.strftime("%Y-%m"), "label": "Peak"},
            ]},
        ],
    }

    # 6. Then and Now: Pfizer, revenue 2019 to 2024 and share price against the S&P 500
    pfe = income_statement("PFE", key, "2018-01-01", "2024-12-31")
    pyears = [str(y) for y in range(2019, 2025)]
    p_rev = pfe.loc["Revenue", pyears] / 1e9
    facts["PFE revenue bn"] = p_rev.round(2).to_dict()
    facts["PFE net income bn"] = (pfe.loc["Net Income", pyears] / 1e9).round(2).to_dict()
    facts["PFE revenue 2023 vs 2022"] = round(float(p_rev["2023"] / p_rev["2022"] - 1), 3)
    pp = prices(["PFE"], key, "2019-12-01", "2024-12-31")
    pp = pp.rename(columns={"PFE": "Pfizer", "Benchmark": "S&P 500"})[["Pfizer", "S&P 500"]].dropna().loc["2019-12-31":]
    p_rebased = pp / pp.iloc[0] * 100
    p_peak = pp["Pfizer"].idxmax()
    facts["PFE peak"] = {"date": p_peak.strftime("%Y-%m-%d"), "close": round(float(pp["Pfizer"].max()), 2)}
    facts["PFE 2024 end vs peak"] = round(float(pp["Pfizer"].iloc[-1] / pp["Pfizer"].max() - 1), 3)
    facts["PFE 2024 end rebased"] = p_rebased.iloc[-1].round(1).to_dict()
    facts["S&P 500 from PFE peak to 2024 end"] = round(float(pp["S&P 500"].iloc[-1] / pp["S&P 500"].loc[p_peak] - 1), 3)
    pm = month_end(p_rebased)
    out["hcv-pfizer"] = {
        "type": "tabs",
        "title": "Revenue and share price of Pfizer",
        "subtitle": "Revenue, 2019 to 2024; share price against the S&P 500, 31 December 2019 = 100",
        "note": [
            "Revenue in billions of US dollars as FinancialModelingPrep reports it, calendar years. Pfizer split off its Upjohn business into Viatris in November 2020.",
            "The share price uses month-end closes, adjusted for share splits, without dividends.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance, data to 31 December 2024",
        "tabs": [
            {"type": "bar", "label": "Revenue, 2019 to 2024", "x": pyears, "series": [
                {"name": "Revenue", "data": values(p_rev, 3)},
            ], "format": "number"},
            {"type": "line", "label": "Share price, 2019 to 2024", "x": list(pm.index), "series": [
                {"name": n, "data": values(pm[n], 1)} for n in ["Pfizer", "S&P 500"]
            ], "format": "number", "markers": [
                {"x": "2020-12", "label": "Vaccine authorised"},
                {"x": p_peak.strftime("%Y-%m"), "label": "Peak"},
                {"x": "2023-12", "label": "Seagen bought"},
            ]},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":"), ensure_ascii=False))
    print(json.dumps(facts, indent=1, default=str))
