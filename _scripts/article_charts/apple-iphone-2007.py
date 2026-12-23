"""The charts of /articles/apple-iphone-2007.

Writes assets/data/article-charts/apple-iphone-2007.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/apple-iphone-2007.py

Daily prices come from Yahoo Finance through the Toolkit, yearly statements and the revenue
split by product from FinancialModelingPrep. Apple's fiscal year ends on the last Saturday of
September; AbbVie's is the calendar year.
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

SLUG = "apple-iphone-2007"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
# Apple's restated figures for fiscal 2007 to 2009 (US$ billions), from its 10-K/A filed on 25 January 2010,
# which moved the revenue of the iPhone and Apple TV over the years in which they were sold. Other years are as
# FinancialModelingPrep reports them, which match the annual reports.
RESTATED = {"2007": (24.578, 8.152, 4.407), "2008": (37.491, 13.197, 8.327), "2009": (42.905, 17.222, 11.740)}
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


def prices(ticker, key, start, end, benchmark="^GSPC") -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    frame = pd.concat({"close": history["Close"][ticker], "bench": history["Close"]["Benchmark"]}, axis=1).astype(float)
    frame.index = frame.index.astype(str)
    return frame.loc[start:end].dropna()


def statements(ticker, key, start) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=END, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    return pd.DataFrame({
        "revenue": income["Revenue"],
        "gross": income["Gross Profit"],
        "operating": income["Operating Income"],
        "net": income["Net Income"],
    })


def segments(ticker, key, start) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=END, convert_currency=False, enforce_source="FinancialModelingPrep")
    seg = toolkit.get_revenue_product_segmentation().astype(float)
    if isinstance(seg.index, pd.MultiIndex):
        seg = seg.droplevel(0)
    seg.columns = [str(c) for c in seg.columns]
    return seg


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. yearly revenue, fiscal 2000 to 2015 and 2000 to 2025
    yearly = statements("AAPL", key, "1999-01-01")
    for year, (revenue_bn, gross_bn, operating_bn) in RESTATED.items():
        yearly.loc[year, ["revenue", "gross", "operating"]] = [revenue_bn * 1e9, gross_bn * 1e9, operating_bn * 1e9]
    revenue = yearly[["revenue"]].loc["2000":"2025"] / 1e9
    out["iph-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Apple",
        "subtitle": "Billions of dollars per fiscal year (to the end of September), 2000 to 2015 and 2000 to 2025",
        "note": [
            "Apple's fiscal year ends on the last Saturday of September, so fiscal 2007 runs from October 2006 to September 2007 and holds only the first three months of iPhone sales.",
            "Until 2009 Apple booked the money from each iPhone over the two years in which it promised free software updates. It changed this in late 2009, when the accounting rules allowed it, and restated fiscal 2007 to 2009 in its 10-K/A filed on 25 January 2010. Those restated figures are used here, for revenue, gross profit and operating income alike; the other years are as the annual reports give them.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Fiscal 2000 to 2015", revenue.loc["2000":"2015"], {"revenue": "Revenue"}, "number", 3, markers=[{"x": "2007", "label": "iPhone"}]), "label": "2000 to 2015"},
            {**chart("bar", "Fiscal 2000 to 2025", revenue, {"revenue": "Revenue"}, "number", 3, markers=[{"x": "2007", "label": "iPhone"}, {"x": "2016", "label": "First fall"}]), "label": "2000 to 2025"},
        ],
    }
    facts["yearly bn"] = (yearly[["revenue", "gross", "operating", "net"]].loc["2000":"2025"] / 1e9).round(3).to_dict()
    facts["growth %"] = (yearly["revenue"].pct_change() * 100).round(1).loc["2001":"2025"].to_dict()
    facts["revenue x 2006->2015"] = round(yearly.loc["2015", "revenue"] / yearly.loc["2006", "revenue"], 1)
    facts["revenue x 2007->2011"] = round(yearly.loc["2011", "revenue"] / yearly.loc["2007", "revenue"], 1)

    # 2. revenue by product, fiscal 2011 to 2025, and the iPhone's share of it
    seg = segments("AAPL", key, "2009-01-01")
    pick = {
        "iphone": ["iPhone", "iPhone and related products and services"],
        "ipad": ["iPad", "iPad and related products and services"],
        "mac": ["Mac", "Total Mac net sales"],
    }
    parts = pd.DataFrame({name: seg.loc[[r for r in rows if r in seg.index]].sum(min_count=1) for name, rows in pick.items()})
    parts = parts.loc["2011":"2025"]
    parts["other"] = yearly["revenue"].loc["2011":"2025"] - parts.sum(axis=1)
    parts = parts / 1e9
    share = pd.DataFrame({"share": parts["iphone"] / parts.sum(axis=1)})
    names = {"iphone": "iPhone", "ipad": "iPad", "mac": "Mac", "other": "Everything else"}
    out["iph-mix"] = {
        "type": "tabs",
        "title": "Revenue of Apple by product",
        "subtitle": "Billions of dollars per fiscal year (to the end of September), 2011 to 2015 and 2011 to 2025, and the iPhone's share of revenue",
        "note": [
            "iPhone is the sale of the phones themselves; in 2011 Apple also counted their accessories and AppleCare under it. Everything else is total revenue minus iPhone, iPad and Mac: services such as the App Store, iCloud and Apple Music, the iPod, the Watch, AirPods and other accessories.",
            "The split by product starts in fiscal 2011 in this data.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Fiscal 2011 to 2015", parts.loc["2011":"2015"], names, "number", 3, stack=True), "label": "2011 to 2015"},
            {**chart("bar", "Fiscal 2011 to 2025", parts, names, "number", 3, stack=True), "label": "2011 to 2025"},
            {**chart("line", "iPhone as a share of revenue, fiscal 2011 to 2025", share, {"share": "iPhone share of revenue"}, "percent", 4, markers=[{"x": "2015", "label": "iPhone 6"}]), "label": "iPhone share"},
        ],
    }
    facts["segments bn"] = parts.round(3).to_dict()
    facts["iphone share %"] = (share["share"] * 100).round(1).to_dict()
    facts["other share %"] = (parts["other"] / parts.sum(axis=1) * 100).round(1).to_dict()
    facts["iphone growth %"] = (parts["iphone"].pct_change() * 100).round(1).to_dict()
    services = seg.loc["Service"] / 1e9 if "Service" in seg.index else None
    if services is not None:
        facts["services bn"] = services.dropna().round(3).to_dict()
        facts["services share %"] = (services.dropna() / (yearly["revenue"] / 1e9) * 100).dropna().round(1).to_dict()

    # 3. gross and operating margin, fiscal 2000 to 2015 and 2000 to 2025
    margins = pd.DataFrame({
        "gross": yearly["gross"] / yearly["revenue"],
        "operating": yearly["operating"] / yearly["revenue"],
    }).loc["2000":"2025"]
    mnames = {"gross": "Gross margin", "operating": "Operating margin"}
    out["iph-margin"] = {
        "type": "tabs",
        "title": "Gross and operating margin of Apple",
        "subtitle": "Share of revenue per fiscal year (to the end of September), 2000 to 2015 and 2000 to 2025",
        "note": [
            "The gross margin is revenue minus the cost of making and delivering what was sold, as a share of revenue. The operating margin also takes off research, marketing and the other costs of running the company, before interest and tax.",
            "Fiscal 2001 and 2003 were loss-making at the operating level, so their operating margin is around or below zero.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("line", "Fiscal 2000 to 2015", margins.loc["2000":"2015"], mnames, "percent", 4, markers=[{"x": "2007", "label": "iPhone"}, {"x": "2012", "label": "Peak"}]), "label": "2000 to 2015"},
            {**chart("line", "Fiscal 2000 to 2025", margins, mnames, "percent", 4, markers=[{"x": "2007", "label": "iPhone"}, {"x": "2012", "label": "Peak"}]), "label": "2000 to 2025"},
        ],
    }
    facts["margins %"] = (margins * 100).round(1).to_dict()

    # 4. share price against the S&P 500 from the day before the iPhone was shown
    daily = prices("AAPL", key, "2007-01-08", END)
    base = daily.loc["2007-01-08"]
    rebased = daily / base * 100
    pnames = {"close": "Apple", "bench": "S&P 500"}
    peak08 = daily.loc["2007-01-08":"2008-06-30", "close"].idxmax()
    low08 = daily.loc[peak08:"2009-06-30", "close"].idxmin()
    peak12 = daily.loc["2012-01-01":"2012-12-31", "close"].idxmax()
    low13 = daily.loc[peak12:"2013-12-31", "close"].idxmin()
    peak15 = daily.loc["2015-01-01":"2015-12-31", "close"].idxmax()
    low16 = daily.loc[peak15:"2016-12-31", "close"].idxmin()
    out["iph-price"] = {
        "type": "tabs",
        "title": "Share price of Apple and the S&P 500",
        "subtitle": "Daily closing price, 8 January 2007 = 100, to 31 December 2015 and to 31 December 2025",
        "note": [
            "Steve Jobs showed the iPhone on 9 January 2007, so the lines start at the close of the day before. Prices are adjusted for the share splits of 2014 and 2020 and are without dividends; Apple paid dividends again from August 2012.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "8 January 2007 to 31 December 2015", rebased.loc[:"2015-12-31"], pnames, "number", 1, markers=[{"x": "2007-06-29", "label": "On sale"}, {"x": "2008-07-11", "label": "iPhone 3G"}, {"x": peak12, "label": "2012 peak"}]), "label": "2007 to 2015"},
            {**chart("line", "8 January 2007 to 31 December 2025, log scale", rebased, pnames, "number", 1, markers=[{"x": "2007-06-29", "label": "On sale"}, {"x": peak12, "label": "2012 peak"}], log=True), "label": "2007 to 2025"},
        ],
    }
    returns = daily["close"].pct_change()

    def at(day):
        return rebased.loc[:day].iloc[-1].round(1).to_dict()

    facts["price"] = {
        "9 Jan 2007 move %": round(returns.loc["2007-01-09"] * 100, 1),
        "bench 9 Jan 2007 move %": round(daily["bench"].pct_change().loc["2007-01-09"] * 100, 2),
        "29 Jun 2007": at("2007-06-29"),
        "end 2007": at("2007-12-31"),
        "peak 07/08": {"day": peak08, "x": at(peak08)},
        "low 08/09": {"day": low08, "x": at(low08), "fall %": round((daily.loc[low08, "close"] / daily.loc[peak08, "close"] - 1) * 100, 1), "bench fall %": round((daily.loc[low08, "bench"] / daily.loc[peak08, "bench"] - 1) * 100, 1)},
        "peak 2012": {"day": peak12, "x": at(peak12)},
        "low 2013": {"day": low13, "x": at(low13), "fall %": round((daily.loc[low13, "close"] / daily.loc[peak12, "close"] - 1) * 100, 1)},
        "peak 2015": {"day": peak15, "x": at(peak15)},
        "low 2016": {"day": low16, "x": at(low16), "fall %": round((daily.loc[low16, "close"] / daily.loc[peak15, "close"] - 1) * 100, 1)},
        "end 2015": at("2015-12-31"),
        "end 2025": at("2025-12-31"),
        "close end 2025": round(daily.iloc[-1]["close"], 2),
    }

    # 5. Then and Now: AbbVie and Humira
    a_seg = segments("ABBV", key, "2012-01-01")
    a_years = statements("ABBV", key, "2012-01-01")
    humira_row = [r for r in a_seg.index if r.replace(" ", "").upper() == "HUMIRA"][0]
    newer = [r for r in a_seg.index if r.upper() in ("SKYRIZI", "RINVOQ")]
    a_parts = pd.DataFrame({
        "humira": a_seg.loc[humira_row],
        "newer": a_seg.loc[newer].sum(min_count=1),
    }).loc["2014":"2025"]
    a_parts["newer"] = a_parts["newer"].fillna(0)
    a_parts["other"] = a_years["revenue"].loc["2014":"2025"] - a_parts["humira"] - a_parts["newer"]
    a_parts = a_parts / 1e9
    a_share = pd.DataFrame({"share": a_parts["humira"] / a_parts.sum(axis=1)})
    a_daily = prices("ABBV", key, "2013-01-02", END)
    a_rebased = a_daily / a_daily.loc["2022-12-30"] * 100
    out["iph-humira"] = {
        "type": "tabs",
        "title": "Revenue of AbbVie by product and its share price",
        "subtitle": "Billions of dollars per year, 2014 to 2025; Humira's share of revenue; daily closing price against the S&P 500, 30 December 2022 = 100, 2 January 2013 to 31 December 2025",
        "note": [
            "Skyrizi and Rinvoq are the two newer drugs for the same kinds of illness as Humira, approved in 2019. The rest is total revenue minus these three, and includes the Botox and other medicines AbbVie took over with Allergan in May 2020.",
            "The first copies of Humira in the United States, made by other companies, went on sale on 31 January 2023. Prices are without dividends.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {**chart("bar", "Revenue by product, 2014 to 2025", a_parts, {"humira": "Humira", "newer": "Skyrizi and Rinvoq", "other": "All other"}, "number", 3, stack=True, markers=[{"x": "2023", "label": "US copies"}]), "label": "Revenue by product"},
            {**chart("line", "Humira as a share of revenue, 2014 to 2025", a_share, {"share": "Humira share of revenue"}, "percent", 4, markers=[{"x": "2020", "label": "Allergan"}, {"x": "2023", "label": "US copies"}]), "label": "Humira share"},
            {**chart("line", "2 January 2013 to 31 December 2025", a_rebased, {"close": "AbbVie", "bench": "S&P 500"}, "number", 1, markers=[{"x": "2023-01-31", "label": "US copies"}]), "label": "Share price"},
        ],
    }
    facts["abbvie"] = {
        "parts bn": a_parts.round(3).to_dict(),
        "humira share %": (a_share["share"] * 100).round(1).to_dict(),
        "revenue bn": (a_years["revenue"].loc["2014":"2025"] / 1e9).round(3).to_dict(),
        "operating margin %": (a_years["operating"] / a_years["revenue"] * 100).loc["2014":"2025"].round(1).to_dict(),
        "price end 2025 vs end 2022": a_rebased.iloc[-1].round(1).to_dict(),
        "price end 2018 vs end 2022": a_rebased.loc[:"2018-12-31"].iloc[-1].round(1).to_dict(),
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))
