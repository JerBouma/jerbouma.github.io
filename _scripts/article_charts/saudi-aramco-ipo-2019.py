"""The charts of /articles/saudi-aramco-ipo-2019.

Writes assets/data/article-charts/saudi-aramco-ipo-2019.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/saudi-aramco-ipo-2019.py

Saudi Aramco's yearly accounts come from FinancialModelingPrep (2222.SR) in Saudi riyals and are
converted to dollars at the fixed rate of 3.75 riyals to the dollar; the fiscal year is the
calendar year. Prices are daily closes on the Saudi Exchange against the Tadawul All Share Index
(^TASI.SR). FinancialModelingPrep adjusts Aramco's past prices for the bonus shares of 2022 and
2023 (one new share for every ten held, each time), so the offer price of SAR 32 is SAR 32 / 1.21
on the same basis. Porsche AG (P911.DE) against the DAX (^GDAXI) is the Then and Now.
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

SLUG = "saudi-aramco-ipo-2019"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"
SAR_PER_USD = 3.75
BONUS = 1.1 * 1.1  # two bonus issues of one share for every ten held, 2022 and 2023
OFFER = 32.0 / BONUS  # the offer price of SAR 32 on the adjusted basis of the price series
PORSCHE_OFFER = 82.5


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. share price against the Tadawul All Share Index, offer price = 100
    p = toolkit(["2222.SR"], key, "2019-12-01", "2025-12-31", benchmark_ticker="^TASI.SR")
    hist = p.get_historical_data()
    close = hist["Close"][["2222.SR", "Benchmark"]].astype(float)
    adj = hist["Adj Close"]["2222.SR"].astype(float)
    close.index = close.index.astype(str)
    adj.index = adj.index.astype(str)
    tasi_base = close.loc[:"2019-12-10", "Benchmark"].dropna().iloc[-1]
    close = close.loc["2019-12-11":].dropna()
    rebased = pd.DataFrame({"Aramco": close["2222.SR"] / OFFER * 100, "TASI": close["Benchmark"] / tasi_base * 100})
    start = pd.DataFrame({"Aramco": [100.0], "TASI": [100.0]}, index=["2019-12-10"])
    w = pd.concat([start, weekly(rebased)])
    early_high = rebased["Aramco"].loc[:"2019-12-31"].idxmax()
    for day in [early_high, rebased["Aramco"].loc["2022-01-01":"2022-12-31"].idxmax()]:
        if day not in w.index:
            w = pd.concat([w, rebased.loc[[day]]]).sort_index()
    w_short = w.loc[:"2020-12-31"]

    def snap(day):
        return next(d for d in w.index if d >= day)

    out["ara-price"] = {
        "type": "tabs",
        "title": "Share price of Saudi Aramco against the Tadawul All Share Index",
        "subtitle": "Offer price of SAR 32 and the index on 10 December 2019 = 100",
        "note": [
            "Aramco is set to 100 at its offer price of SAR 32, the index at its close on 10 December 2019, the day before the shares began to trade. The lines show the last close of each week, plus Aramco's highest closes of December 2019 and of 2022, without dividends.",
            "The prices are adjusted for the bonus shares of 2022 and 2023, one new share for every ten held each time, so the offer price is compared on the same basis. Aramco is itself the largest company in the index.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2019 to 2020", "x": list(w_short.index), "series": [
                {"name": "Saudi Aramco", "data": values(w_short["Aramco"], 1)},
                {"name": "Tadawul All Share Index", "data": values(w_short["TASI"], 1)},
            ], "format": "number", "markers": [{"x": snap("2020-03-09"), "label": "Oil price war"}]},
            {"type": "line", "label": "2019 to 2025", "x": list(w.index), "series": [
                {"name": "Saudi Aramco", "data": values(w["Aramco"], 1)},
                {"name": "Tadawul All Share Index", "data": values(w["TASI"], 1)},
            ], "format": "number", "markers": [{"x": snap("2020-03-09"), "label": "Oil price war"}, {"x": snap("2022-05-11"), "label": "Passes Apple"}]},
        ],
    }
    raw = close["2222.SR"]
    facts["tasi base 2019-12-10"] = round(float(tasi_base), 2)
    facts["first close (adjusted, x1.21 = quoted)"] = [raw.index[0], raw.iloc[0], round(raw.iloc[0] * BONUS, 2)]
    facts["dec 2019 high"] = [early_high, round(float(raw.loc[early_high]), 2), round(float(raw.loc[early_high] * BONUS), 2)]
    facts["low 2020"] = [raw.loc["2020-01-01":"2020-12-31"].idxmin(), round(float(raw.loc["2020-01-01":"2020-12-31"].min()), 2), round(float(rebased["Aramco"].loc["2020-01-01":"2020-12-31"].min()), 1)]
    hi22 = raw.loc["2022-01-01":"2022-12-31"].idxmax()
    facts["high 2022"] = [hi22, round(float(raw.loc[hi22]), 2), round(float(rebased["Aramco"].loc[hi22]), 1)]
    days = ["2019-12-31", "2020-12-31", "2021-12-31", "2022-05-11", "2022-12-30", "2023-12-31", "2024-12-31", "2025-12-31"]
    facts["rebased"] = {d: rebased.loc[:d].iloc[-1].round(1).to_dict() for d in days}
    facts["share of days below offer"] = round(float((raw < OFFER).mean() * 100), 1)
    first_adj_factor = adj.loc[raw.index[0]] / raw.iloc[0]
    facts["return with dividends from offer to 2025-12-31, %"] = round(float((adj.loc["2025-12-31"] / (OFFER * first_adj_factor) - 1) * 100), 1)
    shares = 200e9 * BONUS
    facts["market value $bn: offer, dec high, 2022 high, end 2025"] = [round(v * shares / SAR_PER_USD / 1e9) for v in [OFFER, raw.loc[early_high], raw.loc[hi22], raw.loc["2025-12-31"]]]

    # yearly accounts, 2017 to 2025, dollars
    y = toolkit(["2222.SR"], key, "2017-01-01", "2025-12-31")
    inc = y.get_income_statement().T.astype(float) / SAR_PER_USD / 1e9
    cf = y.get_cash_flow_statement().T.astype(float) / SAR_PER_USD / 1e9
    bs = y.get_balance_sheet_statement().T.astype(float) / SAR_PER_USD / 1e9
    for frame in (inc, cf, bs):
        frame.index = frame.index.astype(str)
    years = [str(i) for i in range(2017, 2026)]

    # 2. free cash flow against dividends paid, and debt and cash
    out["ara-dividend"] = {
        "type": "tabs",
        "title": "Free cash flow and dividends of Saudi Aramco",
        "subtitle": "Billions of dollars, 2017 to 2025",
        "note": [
            "Free cash flow is the cash from operations minus capital spending, as FinancialModelingPrep reports them; dividends are the dividends paid in the year, so a dividend for the last quarter of one year is paid in the next. Riyals are converted at the fixed rate of 3.75 to the dollar.",
            "The dividends of 2017 to 2019 went almost entirely to the Saudi state, which owned all of Aramco until December 2019. Debt in 2020 includes that of SABIC, which Aramco took over that year, and the part of SABIC's price still to be paid to the Public Investment Fund.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Cash flow and dividends", "x": years, "series": [
                {"name": "Free cash flow", "data": values(cf["Free Cash Flow"].loc[years], 1)},
                {"name": "Dividends paid", "data": values(-cf["Dividends Paid"].loc[years], 1)},
            ], "format": "number", "markers": [{"x": "2020", "label": "Oil price war"}]},
            {"type": "bar", "label": "Debt and cash", "x": years, "series": [
                {"name": "Total debt", "data": values(bs["Total Debt"].loc[years], 1)},
                {"name": "Cash", "data": values(bs["Cash and Cash Equivalents"].loc[years], 1)},
            ], "format": "number", "markers": [{"x": "2020", "label": "SABIC"}]},
        ],
    }
    facts["fcf"] = cf["Free Cash Flow"].loc[years].round(1).to_dict()
    facts["dividends"] = (-cf["Dividends Paid"].loc[years]).round(1).to_dict()
    facts["debt"] = bs["Total Debt"].loc[years].round(1).to_dict()
    facts["cash"] = bs["Cash and Cash Equivalents"].loc[years].round(1).to_dict()
    facts["sum fcf 2020-2025"] = round(float(cf["Free Cash Flow"].loc["2020":"2025"].sum()), 1)
    facts["sum div 2020-2025"] = round(float(-cf["Dividends Paid"].loc["2020":"2025"].sum()), 1)

    # 3. net income and revenue, 2017 to 2025
    out["ara-profit"] = {
        "type": "tabs",
        "title": "Net income and revenue of Saudi Aramco",
        "subtitle": "Billions of dollars, 2017 to 2025",
        "note": [
            "Net income and revenue as FinancialModelingPrep reports them, for the calendar year, converted from riyals at the fixed rate of 3.75 to the dollar. From the middle of 2020 the figures include SABIC, the chemicals company Aramco bought that year.",
            "The chart starts in 2017, the first year with full accounts in this data that are on the same basis as the later ones.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Net income", "x": years, "series": [
                {"name": "Net income", "data": values(inc["Net Income"].loc[years], 1)},
            ], "format": "number", "markers": [{"x": "2020", "label": "Oil price war"}, {"x": "2022", "label": "War in Ukraine"}]},
            {"type": "bar", "label": "Revenue", "x": years, "series": [
                {"name": "Revenue", "data": values(inc["Revenue"].loc[years], 1)},
            ], "format": "number", "markers": [{"x": "2020", "label": "Oil price war"}, {"x": "2022", "label": "War in Ukraine"}]},
        ],
    }
    facts["net income"] = inc["Net Income"].loc[years].round(1).to_dict()
    facts["revenue"] = inc["Revenue"].loc[years].round(1).to_dict()
    facts["net margin %"] = (inc["Net Income"] / inc["Revenue"] * 100).loc[years].round(1).to_dict()

    # 4. Then and Now: Porsche AG against the DAX from its offer price of 82.50 euros
    h = toolkit(["P911.DE"], key, "2022-09-20", "2025-12-31", benchmark_ticker="^GDAXI")
    hh = h.get_historical_data()
    hc = hh["Close"][["P911.DE", "Benchmark"]].astype(float)
    hadj = hh["Adj Close"]["P911.DE"].astype(float)
    hc.index = hc.index.astype(str)
    hadj.index = hadj.index.astype(str)
    dax_base = hc.loc[:"2022-09-28", "Benchmark"].dropna().iloc[-1]
    hc = hc.loc["2022-09-29":].dropna()
    hr = pd.DataFrame({"Porsche": hc["P911.DE"] / PORSCHE_OFFER * 100, "DAX": hc["Benchmark"] / dax_base * 100})
    hw = pd.concat([pd.DataFrame({"Porsche": [100.0], "DAX": [100.0]}, index=["2022-09-28"]), weekly(hr)])
    out["ara-then-now"] = {
        "type": "line",
        "title": "Share price of Porsche AG against the DAX",
        "subtitle": "Offer price of 82.50 euros and the DAX on 28 September 2022 = 100, to 30 December 2025",
        "note": [
            "Porsche AG's preferred shares are set to 100 at their offer price of 82.50 euros, the DAX at its close on 28 September 2022, the day before the shares began to trade. The lines show the last close of each week; the price data start on 30 September 2022.",
            "Porsche's line leaves out its dividends, while the DAX is a performance index that counts the dividends of its companies as reinvested. With its dividends, Porsche was still about two fifths below the offer price at the end of 2025.",
        ],
        "source": PRICES,
        "x": list(hw.index),
        "series": [
            {"name": "Porsche AG", "data": values(hw["Porsche"], 1)},
            {"name": "DAX", "data": values(hw["DAX"], 1)},
        ],
        "format": "number",
    }
    praw = hc["P911.DE"]
    facts["porsche first rows"] = hc.head(3).round(2).to_dict("index")
    facts["porsche high"] = [praw.idxmax(), round(float(praw.max()), 2)]
    facts["porsche end"] = [praw.index[-1], round(float(praw.iloc[-1]), 2), hr.iloc[-1].round(1).to_dict()]
    pf = hadj.loc[praw.index[0]] / praw.iloc[0]
    facts["porsche with dividends from offer, %"] = round(float((hadj.loc[praw.index[-1]] / (PORSCHE_OFFER * pf) - 1) * 100), 1)
    pinc = toolkit(["P911.DE"], key, "2021-01-01", "2025-12-31").get_income_statement().T.astype(float) / 1e9
    pinc.index = pinc.index.astype(str)
    facts["porsche net income bn eur"] = pinc["Net Income"].round(2).to_dict()
    facts["porsche revenue bn eur"] = pinc["Revenue"].round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))
