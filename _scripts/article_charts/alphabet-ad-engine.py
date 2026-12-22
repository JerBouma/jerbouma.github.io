"""The charts of /articles/alphabet-ad-engine.

Writes assets/data/article-charts/alphabet-ad-engine.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/alphabet-ad-engine.py

Daily prices come from Yahoo Finance through the Toolkit, yearly statements and the revenue
split by type from FinancialModelingPrep. Alphabet's and Snap's fiscal years are calendar years.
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

SLUG = "alphabet-ad-engine"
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


def prices(ticker, key, start, end, benchmark="^GSPC") -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    frame = pd.concat({"close": history["Close"][ticker], "bench": history["Close"]["Benchmark"]}, axis=1).astype(float)
    frame.index = frame.index.astype(str)
    return frame.loc[start:end]


def statements(ticker, key, start) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=END, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    return pd.DataFrame({"revenue": income["Revenue"], "operating": income["Operating Income"], "net": income["Net Income"]})


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. yearly revenue, 2004 to 2015 and 2004 to 2025
    yearly = statements("GOOGL", key, "2000-01-01")
    yearly["margin"] = yearly["operating"] / yearly["revenue"]
    revenue = yearly[["revenue"]].loc["2004":"2025"] / 1e9
    out["gad-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Google (Alphabet)",
        "subtitle": "Billions of dollars per year, 2004 to 2015 and 2004 to 2025",
        "note": [
            "Google's year is the calendar year. Alphabet became the parent company of Google in October 2015 and reports the same accounts under its own name from then on.",
            "Revenue is all of the company's sales, advertising and the rest. Until 2015 advertising was about nine tenths of it.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "2004 to 2015", revenue.loc["2004":"2015"], {"revenue": "Revenue"}, "number", 3, markers=[{"x": "2004", "label": "Listing"}]), "label": "2004 to 2015"},
            {**chart("bar", "2004 to 2025", revenue, {"revenue": "Revenue"}, "number", 3, markers=[{"x": "2004", "label": "Listing"}]), "label": "2004 to 2025"},
        ],
    }
    facts["yearly bn"] = (yearly[["revenue", "operating", "net"]].loc["2002":"2025"] / 1e9).round(3).to_dict()
    facts["growth %"] = (yearly["revenue"].pct_change() * 100).round(1).loc["2003":"2025"].to_dict()
    facts["margin %"] = (yearly["margin"] * 100).round(1).loc["2002":"2025"].to_dict()

    # 2. share price against the S&P 500 from the first day of trading, log scale on the long tab
    daily = prices("GOOGL", key, "2004-08-18", END)
    bench_base = daily.loc["2004-08-18", "bench"]
    daily = daily.dropna()
    first = daily["close"].iloc[0]
    rebased = pd.DataFrame({"close": daily["close"] / first * 100, "bench": daily["bench"] / bench_base * 100})
    peak = daily.loc[:"2008-12-31", "close"].idxmax()
    low = daily.loc["2008-01-01":"2009-12-31", "close"].idxmin()
    names = {"close": "Google (Alphabet)", "bench": "S&P 500"}
    out["gad-price"] = {
        "type": "tabs",
        "title": "Share price of Google (Alphabet) and the S&P 500",
        "subtitle": "Daily closing price, first close on 19 August 2004 = 100, S&P 500 on 18 August 2004 = 100",
        "note": [
            "Prices are adjusted for the share splits of 2014 and 2022 and are without dividends; Alphabet paid its first dividend in June 2024. The line is the class A share (GOOGL).",
            "Google sold its shares at $85 in the auction and closed its first day at about $100, which is the start of the line.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "19 August 2004 to 31 December 2009", rebased.loc[:"2009-12-31"], names, "number", 1, markers=[{"x": peak, "label": "Peak"}, {"x": low, "label": "Low"}]), "label": "2004 to 2009"},
            {**chart("line", "19 August 2004 to 31 December 2025, log scale", rebased, names, "number", 1, markers=[{"x": peak, "label": "2007 peak"}], log=True), "label": "2004 to 2025"},
        ],
    }

    def at(day):
        return daily.loc[:day].iloc[-1]

    returns = daily["close"].pct_change()
    facts["price"] = {
        "first close": first,
        "split factor vs $100.34 first close": round(100.335 / first, 2),
        "peak": {"day": peak, "close": daily.loc[peak, "close"]},
        "low": {"day": low, "close": daily.loc[low, "close"], "vs peak %": round((daily.loc[low, "close"] / daily.loc[peak, "close"] - 1) * 100, 1)},
        "bench peak->low %": round((daily.loc[low, "bench"] / daily.loc[peak, "bench"] - 1) * 100, 1),
        "back above 2007 peak": daily.loc[low:].index[daily.loc[low:, "close"] > daily.loc[peak, "close"]][0],
        "end 2015": at("2015-12-31").round(3).to_dict(),
        "end 2025": daily.iloc[-1].round(3).to_dict(),
        "x end vs first close": round(daily.iloc[-1]["close"] / first, 1),
        "bench x end": round(daily.iloc[-1]["bench"] / bench_base, 2),
        "record": {"day": daily["close"].idxmax(), "close": daily["close"].max()},
        "day moves %": {d: round(returns.loc[d] * 100, 1) for d in ["2015-07-17", "2015-08-11", "2023-02-08", "2023-02-09", "2024-08-05", "2025-09-03"]},
        "2022-11-29": at("2022-11-29").round(3).to_dict(),
        "low 2022-23": {"day": daily.loc["2022-11-01":"2023-12-31", "close"].idxmin(), "close": daily.loc["2022-11-01":"2023-12-31", "close"].min()},
    }

    # 3. operating margin, 2004 to 2025
    margin = yearly[["margin"]].loc["2004":"2025"]
    out["gad-margin"] = {
        "title": "Operating margin of Google (Alphabet)",
        "subtitle": "Operating income as a share of revenue, 2004 to 2025",
        "note": [
            "Operating income is revenue minus the costs of running the business, before interest and tax. From 2015 it includes the losses of the Other Bets, Alphabet's projects outside Google.",
            "The European Commission's fines (about $2.7 billion in 2017, $5.1 billion in 2018 and $1.7 billion in 2019) are in the costs of those years. In 2021 Alphabet began to write off its servers over longer lives, which lowered its depreciation.",
        ],
        "source": SOURCE,
        **chart("line", "Operating margin of Google (Alphabet)", margin, {"margin": "Operating margin"}, "percent", 4, markers=[{"x": "2008", "label": "Crisis"}, {"x": "2015", "label": "Alphabet"}, {"x": "2023", "label": "Job cuts"}]),
    }

    # 4. revenue by type, 2018 to 2025, and the share price through the chatbot scare
    seg_toolkit = Toolkit(["GOOGL"], api_key=key, start_date="2015-01-01", end_date=END, convert_currency=False, enforce_source="FinancialModelingPrep")
    seg = seg_toolkit.get_revenue_product_segmentation()
    seg = seg.loc[:, [c for c in seg.columns if "2015" <= str(c) <= "2025"]].astype(float)
    seg.columns = [str(c) for c in seg.columns]
    if isinstance(seg.index, pd.MultiIndex):
        seg = seg.droplevel(0)
    parts = pd.DataFrame({
        "search": seg.loc["Google Search & other"],
        "youtube": seg.loc["YouTube ads"],
        "network": seg.loc["Google Network"],
        "subs": seg.loc["Google subscriptions, platforms, and devices"],
        "cloud": seg.loc["Google Cloud"],
    }).loc["2018":"2025"] / 1e9
    ads_2015 = seg.loc["Google properties", "2015"] + seg.loc["Google Network Members' Properties", "2015"]
    ads = parts[["search", "youtube", "network"]].sum(axis=1)
    total = yearly["revenue"].loc["2018":"2025"] / 1e9
    scare = prices("GOOGL", key, "2022-11-29", END)
    scare_base = scare.iloc[0]
    scare = scare.dropna()
    scare_rebased = pd.DataFrame({"close": scare["close"] / scare_base["close"] * 100, "bench": scare["bench"] / scare_base["bench"] * 100}).loc["2022-11-30":]
    out["gad-search"] = {
        "type": "tabs",
        "title": "Revenue by type and share price of Alphabet",
        "subtitle": "Revenue in billions of dollars per year, 2018 to 2025; daily closing price against the S&P 500, 29 November 2022 = 100, to 31 December 2025",
        "note": [
            "Search and other is the advertising on Google's search results, Maps, Gmail and Play; Network is the ads Google places on other sites and apps. Subscriptions, platforms and devices covers YouTube's paid plans, the Play store's fees and the Pixel phones. Alphabet's small gains on currency hedges and the Other Bets are left out, so the parts add up to a little less than total revenue.",
            "ChatGPT was released on 30 November 2022, so the price line starts the day before. Prices are without dividends.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {**chart("bar", "Revenue by type, 2018 to 2025", parts, {"search": "Search and other", "youtube": "YouTube ads", "network": "Network", "subs": "Subscriptions and devices", "cloud": "Cloud"}, "number", 3, stack=True), "label": "Revenue by type"},
            {**chart("line", "29 November 2022 to 31 December 2025", scare_rebased, {"close": "Alphabet", "bench": "S&P 500"}, "number", 1, markers=[{"x": "2023-02-08", "label": "Bard demo"}, {"x": "2024-08-05", "label": "Monopoly ruling"}, {"x": "2025-09-03", "label": "Remedies"}]), "label": "Share price"},
        ],
    }
    facts["segments bn"] = parts.round(3).to_dict()
    facts["ad share of revenue %"] = {"2015": round(ads_2015 / yearly.loc["2015", "revenue"] * 100, 1), **(ads / total * 100).round(1).to_dict()}
    facts["ads bn"] = {"2015": round(ads_2015 / 1e9, 3), **ads.round(3).to_dict()}
    facts["search growth %"] = (parts["search"].pct_change() * 100).round(1).to_dict()
    facts["scare"] = {
        "low": {"day": scare_rebased["close"].idxmin(), "value": round(scare_rebased["close"].min(), 1)},
        "end 2023": scare_rebased.loc[:"2023-12-31"].iloc[-1].round(1).to_dict(),
        "end 2024": scare_rebased.loc[:"2024-12-31"].iloc[-1].round(1).to_dict(),
        "end 2025": scare_rebased.iloc[-1].round(1).to_dict(),
    }

    # 5. Then and Now: Snap after Apple's App Tracking Transparency
    s_daily = prices("SNAP", key, "2021-01-04", END)
    s_daily = s_daily.dropna()
    record = s_daily["close"].idxmax()
    s_rebased = pd.DataFrame({"close": s_daily["close"] / s_daily.loc[record, "close"] * 100, "bench": s_daily["bench"] / s_daily.loc[record, "bench"] * 100})
    s_years = statements("SNAP", key, "2017-01-01").loc["2019":"2025"] / 1e9
    s_ret = s_daily["close"].pct_change()
    out["gad-snap"] = {
        "type": "tabs",
        "title": "Share price, revenue and operating income of Snap",
        "subtitle": "Daily closing price against the S&P 500, 24 September 2021 = 100, 4 January 2021 to 31 December 2025; revenue and operating income in billions of dollars per year, 2019 to 2025",
        "note": [
            "Apple's App Tracking Transparency came with iOS 14.5 on 26 April 2021: apps had to ask each iPhone user for permission to track them across other companies' apps and sites. Snap's record close was on 24 September 2021.",
            "Prices are without dividends; Snap paid none. Operating income is revenue minus the costs of running the business, before interest and tax.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "4 January 2021 to 31 December 2025", s_rebased, {"close": "Snap", "bench": "S&P 500"}, "number", 1, markers=[{"x": "2021-04-26", "label": "iOS 14.5"}, {"x": "2021-10-22", "label": "Results"}, {"x": "2022-05-24", "label": "Warning"}]), "label": "Share price"},
            {**chart("bar", "Revenue and operating income, 2019 to 2025", s_years, {"revenue": "Revenue", "operating": "Operating income"}, "number", 3), "label": "Revenue and operating income"},
        ],
    }
    facts["snap"] = {
        "record": {"day": record, "close": s_daily.loc[record, "close"]},
        "day moves %": {d: round(s_ret.loc[d] * 100, 1) for d in ["2021-10-22", "2022-05-24"]},
        "end 2025": s_daily.iloc[-1].round(2).to_dict(),
        "end vs record %": round((s_daily.iloc[-1]["close"] / s_daily.loc[record, "close"] - 1) * 100, 1),
        "bench vs record day %": round((s_daily.iloc[-1]["bench"] / s_daily.loc[record, "bench"] - 1) * 100, 1),
        "years bn": s_years.round(3).to_dict(),
        "growth %": (s_years["revenue"].pct_change() * 100).round(1).to_dict(),
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
