"""The charts of /articles/alibaba-ipo-and-crackdown.

Writes assets/data/article-charts/alibaba-ipo-and-crackdown.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/alibaba-ipo-and-crackdown.py

Alibaba's yearly accounts come from FinancialModelingPrep (BABA) in Chinese yuan; its fiscal year
ends on 31 March, and FinancialModelingPrep labels the year to March 2015 as 2014, so the charts
call it FY2015, as Alibaba does. Prices are the daily closes of the American depositary shares on
the New York Stock Exchange against the S&P 500 (^GSPC), with the offer price of $68 set to 100.
New Oriental Education (EDU) against the S&P 500 is the Then and Now.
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

SLUG = "alibaba-ipo-and-crackdown"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"
OFFER = 68.0


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # yearly accounts, fiscal years to 31 March 2015 to 2025, billions of yuan
    y = toolkit(["BABA"], key, "2014-01-01", "2025-12-31")
    inc = y.get_income_statement().T.astype(float)
    cf = y.get_cash_flow_statement().T.astype(float)
    for frame in (inc, cf):
        frame.index = [f"FY{int(str(p)) + 1}" for p in frame.index]
    years = [f"FY{i}" for i in range(2015, 2026)]
    revenue = inc["Revenue"].loc[years] / 1e9
    growth = (revenue.pct_change() * 100).loc[years[1:]]
    margin = (inc["Operating Income"] / inc["Revenue"] * 100).loc[years]

    # 1. revenue and its growth
    out["bab-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Alibaba",
        "subtitle": "Billions of yuan, fiscal years FY2015 to FY2025",
        "note": [
            "Alibaba's fiscal year ends on 31 March: FY2015 runs from April 2014 to March 2015, so the listing of September 2014 falls in FY2015, and Alibaba booked the record fine of April 2021 in FY2021.",
            "Revenue includes the companies Alibaba bought and added to its accounts along the way, so part of the growth before 2021 came from purchases.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Revenue", "x": years, "series": [
                {"name": "Revenue", "data": values(revenue, 1)},
            ], "format": "number", "markers": [{"x": "FY2021", "label": "Crackdown"}]},
            {"type": "bar", "label": "Growth", "x": years[1:], "series": [
                {"name": "Revenue growth", "data": values(growth / 100, 3)},
            ], "format": "percent", "markers": [{"x": "FY2021", "label": "Crackdown"}]},
        ],
    }
    facts["revenue bn yuan"] = revenue.round(1).to_dict()
    facts["growth %"] = growth.round(1).to_dict()
    facts["operating margin %"] = margin.round(1).to_dict()
    facts["revenue FY2021 / FY2015"] = round(float(revenue["FY2021"] / revenue["FY2015"]), 2)
    facts["avg growth FY2016-FY2021 %"] = round(float(growth.loc["FY2016":"FY2021"].mean()), 1)
    facts["avg growth FY2023-FY2025 %"] = round(float(growth.loc["FY2023":"FY2025"].mean()), 1)
    facts["net income bn yuan"] = (inc["Net Income"].loc[years] / 1e9).round(1).to_dict()
    facts["operating income bn yuan"] = (inc["Operating Income"].loc[years] / 1e9).round(1).to_dict()
    shares = inc["Weighted Average Shares"].loc[years] / 1e9
    facts["weighted shares bn (ADS equivalent)"] = shares.round(3).to_dict()

    # 2. share price against the S&P 500, offer price of $68 = 100
    p = toolkit(["BABA"], key, "2014-09-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["BABA", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    spx_base = close.loc[:"2014-09-18", "Benchmark"].dropna().iloc[-1]
    close = close.loc["2014-09-19":].dropna()
    rebased = pd.DataFrame({"Alibaba": close["BABA"] / OFFER * 100, "S&P 500": close["Benchmark"] / spx_base * 100})
    peak = rebased["Alibaba"].idxmax()
    low = rebased["Alibaba"].loc["2020-11-01":].idxmin()
    w = pd.concat([pd.DataFrame({"Alibaba": [100.0], "S&P 500": [100.0]}, index=["2014-09-18"]), weekly(rebased)])
    for day in [peak, low]:
        if day not in w.index:
            w = pd.concat([w, rebased.loc[[day]]]).sort_index()
    w_short = w.loc[:"2022-12-31"]

    def snap(day):
        return next(d for d in w.index if d >= day)

    markers = [{"x": snap("2020-11-03"), "label": "Ant halted"}, {"x": snap("2021-04-10"), "label": "Fine"}]
    out["bab-price"] = {
        "type": "tabs",
        "title": "Share price of Alibaba against the S&P 500",
        "subtitle": "Offer price of $68 and the S&P 500 on 18 September 2014 = 100",
        "note": [
            "Alibaba's American depositary shares are set to 100 at their offer price of $68, the S&P 500 at its close on 18 September 2014, the day before the shares began to trade. The lines show the last close of each week, plus Alibaba's highest close of October 2020 and its lowest close after it, without dividends.",
            "Alibaba paid its first dividend in January 2024, and the S&P 500 is a price index, so neither line counts dividends.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2014 to 2022", "x": list(w_short.index), "series": [
                {"name": "Alibaba", "data": values(w_short["Alibaba"], 1)},
                {"name": "S&P 500", "data": values(w_short["S&P 500"], 1)},
            ], "format": "number", "markers": markers},
            {"type": "line", "label": "2014 to 2025", "x": list(w.index), "series": [
                {"name": "Alibaba", "data": values(w["Alibaba"], 1)},
                {"name": "S&P 500", "data": values(w["S&P 500"], 1)},
            ], "format": "number", "markers": markers},
        ],
    }
    raw = close["BABA"]
    facts["spx base 2014-09-18"] = round(float(spx_base), 2)
    facts["first close"] = [raw.index[0], raw.iloc[0]]
    facts["peak"] = [peak, raw.loc[peak], rebased.loc[peak].round(1).to_dict()]
    facts["low after peak"] = [low, raw.loc[low], rebased.loc[low].round(1).to_dict(), round(float((raw.loc[low] / raw.loc[peak] - 1) * 100), 1)]
    for d in ["2020-10-23", "2020-11-03", "2020-12-23", "2020-12-24", "2021-04-09", "2021-04-12", "2021-12-31", "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]:
        facts[f"close {d}"] = [raw.loc[:d].index[-1], raw.loc[:d].iloc[-1], rebased.loc[:d].iloc[-1].round(1).to_dict()]
    facts["probe day change %"] = round(float((raw.loc["2020-12-24"] / raw.loc[:"2020-12-23"].iloc[-1] - 1) * 100), 1)
    facts["ant halt day change %"] = round(float((raw.loc["2020-11-03"] / raw.loc[:"2020-11-02"].iloc[-1] - 1) * 100), 1)
    facts["share of days below offer"] = round(float((raw < OFFER).mean() * 100), 1)
    facts["min close 2015-2016"] = [raw.loc[:"2016-12-31"].idxmin(), raw.loc[:"2016-12-31"].min()]
    facts["days below offer"] = [raw[raw < OFFER].index.min(), raw[raw < OFFER].index.max(), int((raw < OFFER).sum())]
    facts["market value $bn: offer (FY2015 shares), peak (FY2021), low (FY2023), end 2025 (FY2025)"] = [
        round(OFFER * shares["FY2015"]), round(raw.loc[peak] * shares["FY2021"]), round(raw.loc[low] * shares["FY2023"]), round(raw.loc["2025-12-31"] * shares["FY2025"])]

    # 3. free cash flow against buybacks and dividends
    fcf = cf["Free Cash Flow"].loc[years] / 1e9
    buybacks = -cf["Common Stock Purchased"].loc[years] / 1e9
    dividends = -cf["Common Dividends Paid"].loc[years] / 1e9
    out["bab-cash"] = {
        "type": "bar",
        "title": "Free cash flow, buybacks and dividends of Alibaba",
        "subtitle": "Billions of yuan, fiscal years FY2015 to FY2025",
        "note": [
            "Free cash flow is the cash from operations minus capital spending, as FinancialModelingPrep reports them. Buybacks are the shares Alibaba bought back in the year, dividends the dividends it paid; the first dividend was paid in FY2024.",
            "Capital spending more than doubled in FY2025, to about 86 billion yuan, which is why free cash flow fell that year.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Free cash flow", "data": values(fcf, 1)},
            {"name": "Buybacks", "data": values(buybacks, 1)},
            {"name": "Dividends", "data": values(dividends, 1)},
        ],
        "format": "number",
        "markers": [{"x": "FY2021", "label": "Crackdown"}],
    }
    facts["fcf"] = fcf.round(1).to_dict()
    facts["buybacks"] = buybacks.round(1).to_dict()
    facts["dividends"] = dividends.round(1).to_dict()
    facts["capex"] = (-cf["Capital Expenditure"].loc[years] / 1e9).round(1).to_dict()
    s = slice("FY2022", "FY2025")
    facts["FY2022-FY2025 fcf, buybacks, dividends"] = [round(float(fcf.loc[s].sum()), 1), round(float(buybacks.loc[s].sum()), 1), round(float(dividends.loc[s].sum()), 1)]
    facts["share returned FY2022-FY2025 %"] = round(float((buybacks.loc[s].sum() + dividends.loc[s].sum()) / fcf.loc[s].sum() * 100), 1)
    facts["share count change FY2021 to FY2025 %"] = round(float((shares["FY2025"] / shares["FY2021"] - 1) * 100), 1)

    # 4. Then and Now: New Oriental against the S&P 500, 31 December 2020 = 100, to 31 May 2024
    e = toolkit(["EDU"], key, "2020-12-01", "2024-05-31", benchmark_ticker="^GSPC")
    ec = e.get_historical_data()["Close"][["EDU", "Benchmark"]].astype(float)
    ec.index = ec.index.astype(str)
    ec = ec.loc["2020-12-31":].dropna()
    er = ec / ec.iloc[0] * 100
    er.columns = ["New Oriental", "S&P 500"]
    ew = weekly(er)
    if er.index[0] not in ew.index:
        ew = pd.concat([er.iloc[[0]], ew])
    elow = er["New Oriental"].idxmin()
    if elow not in ew.index:
        ew = pd.concat([ew, er.loc[[elow]]]).sort_index()
    out["bab-then-now"] = {
        "type": "line",
        "title": "Share price of New Oriental Education against the S&P 500",
        "subtitle": "31 December 2020 = 100, to 31 May 2024",
        "note": [
            "New Oriental's American depositary shares and the S&P 500 are set to 100 at their closes on 31 December 2020. The lines show the last close of each week, plus New Oriental's lowest close, without dividends.",
            "New Oriental changed the number of ordinary shares behind each depositary share in 2022; the earlier prices are adjusted for it, so the line is not affected.",
        ],
        "source": PRICES,
        "x": list(ew.index),
        "series": [
            {"name": "New Oriental", "data": values(ew["New Oriental"], 1)},
            {"name": "S&P 500", "data": values(ew["S&P 500"], 1)},
        ],
        "format": "number",
        "markers": [{"x": next(d for d in ew.index if d >= "2021-07-23"), "label": "Tutoring rules"}],
    }
    eraw = ec["EDU"]
    facts["edu peak"] = [eraw.idxmax(), eraw.max(), round(float(er["New Oriental"].max()), 1)]
    facts["edu low"] = [elow, eraw.loc[elow], round(float(er.loc[elow, "New Oriental"]), 1), round(float((eraw.loc[elow] / eraw.max() - 1) * 100), 1)]
    for d in ["2021-07-22", "2021-07-23", "2021-07-26", "2023-12-29", "2024-05-31"]:
        facts[f"edu {d}"] = [eraw.loc[:d].index[-1], eraw.loc[:d].iloc[-1], er.loc[:d].iloc[-1].round(1).to_dict()]
    facts["edu 2-day change %"] = round(float((eraw.loc["2021-07-26"] / eraw.loc["2021-07-22"] - 1) * 100), 1)
    ei = toolkit(["EDU"], key, "2019-01-01", "2025-12-31").get_income_statement().T.astype(float) / 1e9
    ei.index = [f"FY{int(str(p)) + 1}" for p in ei.index]
    facts["edu revenue $bn (FY to 31 May)"] = ei["Revenue"].round(2).to_dict()
    facts["edu net income $bn"] = ei["Net Income"].round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))
