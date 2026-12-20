"""The charts of /articles/oracle-cloud-shift.

Writes assets/data/article-charts/oracle-cloud-shift.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/oracle-cloud-shift.py

Daily prices come from Yahoo Finance through the Toolkit, statements and revenue by business
from FinancialModelingPrep. Oracle's fiscal year ends on 31 May, and FinancialModelingPrep
labels each fiscal year by the calendar year it starts in: "2024" is the year to May 2025,
which Oracle calls fiscal 2025. The script relabels every year to Oracle's own name for it.
Oracle changed how it splits revenue by business from fiscal 2022: before that, cloud services
sat together with licences and licence support in one line.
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

SLUG = "oracle-cloud-shift"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def fiscal(frame: pd.DataFrame) -> pd.DataFrame:
    """FinancialModelingPrep's '2024' is the year to May 2025: relabel it 'FY2025'."""
    frame = frame.copy()
    frame.index = [f"FY{int(str(label)[:4]) + 1}" for label in frame.index]
    return frame


def prices(ticker, key, start, end, benchmark="^GSPC") -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    frame = pd.concat({"close": history["Close"][ticker], "bench": history["Close"]["Benchmark"]}, axis=1).astype(float)
    frame.index = frame.index.astype(str)
    return frame.dropna().loc[:end]


def statements(ticker, key, start, end) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, Toolkit]:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    cash = toolkit.get_cash_flow_statement().T.astype(float)
    for frame in (income, balance, cash):
        frame.index = frame.index.astype(str)
    return income, balance, cash, toolkit


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    income, balance, cash, toolkit = statements("ORCL", key, "2012-01-01", END)

    # 1. revenue by business, fiscal 2013 to 2025, billions of dollars
    segments = toolkit.get_revenue_product_segmentation().T.astype(float)
    segments.index = segments.index.astype(str)
    segments = fiscal(segments.loc["2012":"2024"]) / 1e9
    mix = pd.DataFrame({
        "cloud_license": segments["Cloud And License Business"].fillna(segments["Cloud"] + segments["Software"]),
        "hardware": segments["Hardware Business"].fillna(segments["Hardware"]),
        "services": segments["Services Business"].fillna(segments["Services"]),
    })
    split = segments.loc["FY2022":, ["Cloud", "Software", "Hardware", "Services"]]
    mix_marks = [{"x": "FY2017", "label": "NetSuite"}, {"x": "FY2023", "label": "Cerner"}]
    out["ocs-mix"] = {
        "type": "tabs",
        "title": "Revenue of Oracle by business",
        "subtitle": "Billions of dollars per fiscal year (to 31 May)",
        "note": [
            "Until fiscal 2021 Oracle reported cloud services together with licences and licence support in one line, so the first tab keeps them together for every year. From fiscal 2022 it reports cloud services on their own, shown in the second tab.",
            "NetSuite was bought in November 2016, in fiscal 2017, and Cerner in June 2022, the first month of fiscal 2023; most of Cerner's revenue is in cloud and services.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Fiscal 2013 to 2025", mix, {"cloud_license": "Cloud and licences", "hardware": "Hardware", "services": "Services"}, "number", 2, stack=True, markers=mix_marks), "label": "Fiscal 2013 to 2025"},
            {**chart("bar", "Fiscal 2022 to 2025", split, {"Cloud": "Cloud", "Software": "Licences and support", "Hardware": "Hardware", "Services": "Services"}, "number", 2, stack=True), "label": "Cloud split out, 2022 to 2025"},
        ],
    }
    facts["mix bn"] = mix.round(2).to_dict()
    facts["split bn"] = split.round(2).to_dict()
    facts["cloud share of revenue"] = (split["Cloud"] / split.sum(axis=1)).round(3).to_dict()

    # 2. buybacks, debt and equity, fiscal 2013 to 2025
    years = fiscal(pd.DataFrame({
        "revenue": income["Revenue"],
        "gross": income["Gross Profit"],
        "operating": income["Operating Income"],
        "shares": income["Weighted Average Shares Diluted"],
        "buybacks": -cash["Common Stock Purchased"],
        "dividends": -cash["Dividends Paid"],
        "capex": -cash["Capital Expenditure"],
        "fcf": cash["Free Cash Flow"],
        "debt": balance["Total Debt"],
        "equity": balance["Total Shareholder Equity"],
    }).loc["2012":"2024"])
    bn = years / 1e9
    fin_marks = [{"x": "FY2023", "label": "Cerner"}]
    out["ocs-balance"] = {
        "type": "tabs",
        "title": "Buybacks, debt and equity of Oracle",
        "subtitle": "Billions of dollars per fiscal year (to 31 May); debt and equity at the end of each year",
        "note": [
            "Buybacks are the cash paid for Oracle's own shares in the year. Equity is the shareholders' equity on the balance sheet, which buybacks reduce; it was below zero at the end of fiscal 2022.",
            "Debt is total borrowing including leases, at the end of May of each year.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Buybacks and dividends", bn, {"buybacks": "Buybacks", "dividends": "Dividends"}, "number", 2, stack=True), "label": "Buybacks"},
            {**chart("line", "Debt and shareholders' equity", bn, {"debt": "Debt", "equity": "Equity"}, "number", 2, markers=fin_marks), "label": "Debt and equity"},
        ],
    }
    facts["years bn"] = bn.round(2).to_dict()
    facts["buybacks FY2015-FY2022 bn"] = round(bn.loc["FY2015":"FY2022", "buybacks"].sum(), 1)
    facts["diluted shares change FY2014-FY2022 %"] = round((years.loc["FY2022", "shares"] / years.loc["FY2014", "shares"] - 1) * 100, 1)

    # 3. gross and operating margin
    margins = pd.DataFrame({"gross": years["gross"] / years["revenue"], "operating": years["operating"] / years["revenue"]})
    margin_marks = [{"x": "FY2022", "label": "Lawsuit charge"}, {"x": "FY2023", "label": "Cerner"}]
    out["ocs-margins"] = chart(
        "line", "Gross and operating margin of Oracle", margins, {"gross": "Gross margin", "operating": "Operating margin"}, "percent", 4,
        markers=margin_marks,
        subtitle="Share of revenue per fiscal year (to 31 May), fiscal 2013 to 2025",
        note=[
            "Fiscal 2022 holds $4.7 billion of litigation charges; without them the operating margin of that year would have been about 37%.",
            "Gross margin is revenue minus the cost of delivering it (data centres, hardware, support and service staff) as a share of revenue. Cerner's services and hospital software came in with a lower gross margin than Oracle's licence business.",
        ],
        source=SOURCE,
    )
    facts["margins"] = margins.round(3).to_dict()
    facts["operating margin FY2022 without the 4.7bn charge"] = round((years.loc["FY2022", "operating"] + 4.7e9) / years.loc["FY2022", "revenue"], 3)

    # 4. capital spending and free cash flow
    capex_share = years["capex"] / years["revenue"]
    out["ocs-capex"] = {
        "type": "tabs",
        "title": "Capital spending and free cash flow of Oracle",
        "subtitle": "Billions of dollars per fiscal year (to 31 May), fiscal 2013 to 2025",
        "note": [
            "Capital spending is cash paid for property and equipment, mostly data centres and the chips and servers in them. Free cash flow is the cash from operations minus that spending.",
            "In the six months to November 2025, the first half of fiscal 2026, capital spending was $20.5 billion and free cash flow was negative.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Capital spending and free cash flow", bn, {"capex": "Capital spending", "fcf": "Free cash flow"}, "number", 2), "label": "Billions of dollars"},
            {**chart("bar", "Capital spending as a share of revenue", pd.DataFrame({"share": capex_share}), {"share": "Capital spending / revenue"}, "percent", 4), "label": "Share of revenue"},
        ],
    }
    facts["capex share"] = capex_share.round(3).to_dict()

    # 5. share price against the S&P 500, 2 June 2014 (start of fiscal 2015) = 100
    daily = prices("ORCL", key, "2014-06-02", END)
    rebased = daily / daily.iloc[0] * 100
    peak = daily["close"].idxmax()
    names = {"close": "Oracle", "bench": "S&P 500"}
    marks = [{"x": "2016-11-07", "label": "NetSuite"}, {"x": "2022-06-08", "label": "Cerner"}, {"x": peak, "label": "$455 billion backlog"}]
    out["ocs-price"] = {
        "type": "tabs",
        "title": "Share price of Oracle and the S&P 500",
        "subtitle": "Daily closing price, 2 June 2014 = 100",
        "note": [
            "Both lines are prices without dividends, adjusted for share splits. 2 June 2014 was the first trading day of Oracle's fiscal 2015.",
            "On 10 September 2025, the day after Oracle reported $455 billion of contracted future revenue, its price rose 36%, the largest one-day rise since December 1992.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "June 2014 to May 2022", rebased.loc[:"2022-05-31"], names, "number", 1, markers=marks[:1]), "label": "2014 to 2022"},
            {**chart("line", "June 2014 to December 2025", rebased, names, "number", 1, markers=marks), "label": "2014 to 2025"},
        ],
    }
    facts["price"] = {
        "start": daily.iloc[0].round(2).to_dict(),
        "x at 31 May 2022": (daily.loc[:"2022-05-31"].iloc[-1] / daily.iloc[0]).round(2).to_dict(),
        "peak": {"day": peak, "close": daily.loc[peak, "close"], "x": round(daily.loc[peak, "close"] / daily.iloc[0]["close"], 2), "day rise %": round((daily["close"].pct_change().loc[peak]) * 100, 1)},
        "end": daily.iloc[-1].round(2).to_dict(),
        "end vs peak %": round((daily.iloc[-1]["close"] / daily.loc[peak, "close"] - 1) * 100, 1),
        "x at end": (daily.iloc[-1] / daily.iloc[0]).round(2).to_dict(),
        "11 Dec 2025": daily.loc["2025-12-11", "close"],
    }
    facts["market value at peak bn (diluted shares FY2025)"] = round(daily.loc[peak, "close"] * years.loc["FY2025", "shares"] / 1e9, 0)
    facts["market value at end bn"] = round(daily.iloc[-1]["close"] * years.loc["FY2025", "shares"] / 1e9, 0)

    # 6. Then and Now: CoreWeave from its listing, 28 March 2025 = 100
    cw = prices("CRWV", key, "2025-03-28", END)
    cw_rebased = cw / cw.iloc[0] * 100
    cw_peak = cw["close"].idxmax()
    c_income, c_balance, c_cash, _ = statements("CRWV", key, "2022-01-01", END)
    c_years = (pd.DataFrame({
        "revenue": c_income["Revenue"],
        "capex": -c_cash["Capital Expenditure"],
        "debt": c_balance["Total Debt"],
    }).loc["2023":"2025"] / 1e9)
    out["ocs-then-now"] = {
        "type": "tabs",
        "title": "Share price and accounts of CoreWeave",
        "subtitle": "Daily closing price against the S&P 500, 28 March 2025 = 100; revenue, capital spending and debt in billions of dollars per calendar year",
        "note": [
            "CoreWeave sold its shares at $40 on 27 March 2025 and they closed at $40 on their first day of trading, 28 March. Prices are without dividends; CoreWeave paid none.",
            "Debt is total borrowing including leases at the end of each year.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "28 March to 31 December 2025", cw_rebased, {"close": "CoreWeave", "bench": "S&P 500"}, "number", 1, markers=[{"x": cw_peak, "label": "Record"}]), "label": "Share price, 2025"},
            {**chart("bar", "2023 to 2025", c_years, {"revenue": "Revenue", "capex": "Capital spending", "debt": "Debt"}, "number", 2), "label": "Revenue, spending and debt"},
        ],
    }
    facts["coreweave"] = {
        "peak": {"day": cw_peak, "close": cw.loc[cw_peak, "close"], "x": round(cw.loc[cw_peak, "close"] / cw.iloc[0]["close"], 2)},
        "end": cw.iloc[-1].round(2).to_dict(),
        "x at end": (cw.iloc[-1] / cw.iloc[0]).round(2).to_dict(),
        "end vs peak %": round((cw.iloc[-1]["close"] / cw.loc[cw_peak, "close"] - 1) * 100, 1),
        "years bn": c_years.round(2).to_dict(),
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
