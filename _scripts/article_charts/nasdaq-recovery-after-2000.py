"""The charts of /articles/nasdaq-recovery-after-2000.

Writes assets/data/article-charts/nasdaq-recovery-after-2000.json and nothing else. Prices come through the
Finance Toolkit: the Nasdaq Composite and the SPDR S&P 500 ETF (SPY) from FinancialModelingPrep, the Invesco QQQ
Trust (the Nasdaq-100 fund) and the Vanguard Total Bond Market Index Fund (VBMFX) from Yahoo Finance
(enforce_source="YahooFinance"), because FinancialModelingPrep's QQQ history misses 2000 to 2006. The funds use
adjusted closes, so dividends and interest are reinvested. Consumer prices are the CPI in Robert Shiller's
monthly data (economics.get_shiller_stock_market_data). Every comparison starts at the close of 10 March 2000,
the record close of the Nasdaq Composite. A key is read from the environment when it is there.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nasdaq-recovery-after-2000.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "nasdaq-recovery-after-2000"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

START, END = "1998-01-01", "2025-12-31"
PEAK = pd.Timestamp("2000-03-10")
SOURCE_IX = "Nasdaq, Nasdaq Composite (daily closes) via FinancialModelingPrep; consumer prices from Robert Shiller's US stock market data, data to 31 December 2025"
SOURCE_FUNDS = "Invesco QQQ Trust and Vanguard Total Bond Market Index Fund via Yahoo Finance, SPDR S&P 500 ETF via FinancialModelingPrep (daily adjusted closes), data to 31 December 2025"
SOURCE_GAP = "Invesco QQQ Trust via Yahoo Finance, SPDR S&P 500 ETF via FinancialModelingPrep (daily adjusted closes), data to 31 December 2025"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def closes(ticker: str, yahoo: bool = False) -> pd.Series:
    kwargs = {"enforce_source": "YahooFinance"} if yahoo else {}
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date=START, end_date=END, benchmark_ticker=None, **kwargs)
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    return close.sort_index()


def weekly(series: pd.Series) -> pd.Series:
    """Last close of each week, with the record day itself kept as the first point."""
    out = series.resample("W-FRI").last().dropna()
    out = out[out.index > PEAK]
    return pd.concat([series.loc[[PEAK]], out])


def day(d) -> str:
    return f"{d.day} {d:%B %Y}"


def first_and_last(series: pd.Series, level: float) -> tuple:
    after = series.loc[PEAK:].iloc[1:]
    above = after >= level
    return after[above].index[0], after[~above].index[-1]


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1997-01-01", end_date=END)
    cpi = economics.get_shiller_stock_market_data(rounding=None)["Consumer Price Index"]
    cpi.index = pd.PeriodIndex(cpi.index.astype(str), freq="M")

    ixic = closes("^IXIC")
    ndx = closes("^NDX")
    qqq = closes("QQQ", yahoo=True)
    bonds = closes("VBMFX", yahoo=True)
    spy = closes("SPY")

    def real(series: pd.Series) -> pd.Series:
        return series / cpi.reindex(series.index.to_period("M")).to_numpy()

    # 1. the Nasdaq Composite from its record, in dollars and after inflation (10 March 2000 = 100)
    nominal = ixic.loc[PEAK:] / ixic.loc[PEAK] * 100
    after_inflation = real(ixic).loc[PEAK:] / real(ixic).loc[PEAK] * 100
    back_nominal, last_below_nominal = first_and_last(nominal, 100)
    back_real, last_below_real = first_and_last(after_inflation, 100)
    low = nominal.loc[:"2003"].min() / 100 - 1
    nominal_w, real_w = weekly(nominal), weekly(after_inflation)

    def first_back_after_2003(series: pd.Series) -> pd.Timestamp:
        rebased = series.loc[PEAK:] / series.loc[PEAK]
        later = rebased.loc["2003":]
        return later[later >= 1].index[0]

    ndx_back, qqq_back = first_back_after_2003(ndx), first_back_after_2003(qqq)
    qqq_back_real = first_back_after_2003(real(qqq))
    x = [d.strftime("%Y-%m-%d") for d in nominal_w.index]
    out["nqr-index"] = {
        "type": "tabs", "title": "The Nasdaq Composite after its record of March 2000",
        "tabs": [
            {"label": "In dollars", "type": "line", "title": "The Nasdaq Composite after its record of March 2000", "x": x,
             "series": [{"name": "Nasdaq Composite", "data": values(nominal_w, 2)}], "format": "number",
             "subtitle": "Weekly close, 10 March 2000 = 100, log scale, 2000 to 2025", "log": True,
             "markers": [{"x": "2000-03-10", "label": "Record"}, {"x": "2002-10-11", "label": "Low"}, {"x": back_nominal.strftime("%Y-%m-%d") if back_nominal.strftime("%Y-%m-%d") in x else nominal_w.index[nominal_w.index >= back_nominal][0].strftime("%Y-%m-%d"), "label": "Back at the record"}]},
            {"label": "After inflation", "type": "line", "title": "The Nasdaq Composite after its record of March 2000, after inflation", "x": x,
             "series": [{"name": "Nasdaq Composite", "data": values(real_w.reindex(nominal_w.index), 2)}], "format": "number",
             "subtitle": "Weekly close after US inflation, 10 March 2000 = 100, log scale, 2000 to 2025", "log": True,
             "markers": [{"x": "2000-03-10", "label": "Record"}, {"x": nominal_w.index[nominal_w.index >= back_real][0].strftime("%Y-%m-%d"), "label": "Back after inflation"}]},
        ],
        "source": SOURCE_IX,
        "note": [
            f"The Composite closed at {ixic.loc[PEAK]:,.2f} on 10 March 2000 and at {ixic.loc['2002'].min():,.2f} on 9 October 2002, {abs(low):.1%} lower. "
            f"It first closed above the record on {day(back_nominal)}, and for the last time below it on {day(last_below_nominal)}.",
            f"After inflation it was first back on {day(back_real)} and for the last time below on {day(last_below_real)}, in the crash of the pandemic. "
            "The index is deflated with the monthly consumer price index, so a whole month shares one price level. The Composite is a price index: dividends are not in it.",
            f"Dividends, like for like: the Nasdaq-100 index, a price index, first closed above its level of 10 March 2000 again on {day(ndx_back)}; the Invesco QQQ Trust, which follows it with dividends reinvested, on {day(qqq_back)}. "
            f"After inflation, the fund with dividends was first back on {day(qqq_back_real)}.",
        ],
    }
    facts = {"back_nominal": back_nominal, "last_below_nominal": last_below_nominal, "back_real": back_real, "last_below_real": last_below_real, "low": low,
             "ixic_end": ixic.iloc[-1] / ixic.loc[PEAK],
             "ndx_back": ndx_back, "qqq_back": qqq_back, "qqq_back_real": qqq_back_real}

    # 2. $100 in the Nasdaq-100 fund, the S&P 500 fund and the bond fund on 10 March 2000
    funds = pd.DataFrame({"QQQ": qqq, "SPY": spy, "VBMFX": bonds}).loc[PEAK:].ffill().dropna()
    growth = funds / funds.iloc[0] * 100
    growth_w = weekly(growth)
    xw = [d.strftime("%Y-%m-%d") for d in growth_w.index]
    qqq_vs_bonds = growth["QQQ"] / growth["VBMFX"]
    spy_vs_bonds = growth["SPY"] / growth["VBMFX"]
    qqq_last_behind = qqq_vs_bonds[qqq_vs_bonds < 1].index[-1]
    spy_last_behind = spy_vs_bonds[spy_vs_bonds < 1].index[-1]
    qqq_first_ahead = qqq_vs_bonds.loc["2003":][qqq_vs_bonds.loc["2003":] >= 1].index[0]
    spy_first_ahead = spy_vs_bonds.loc["2003":][spy_vs_bonds.loc["2003":] >= 1].index[0]
    mark = lambda d: growth_w.index[growth_w.index >= d][0].strftime("%Y-%m-%d")
    q_back, q_last = first_and_last(growth["QQQ"], 100)
    qr = real(funds["QQQ"]); qr = qr / qr.iloc[0] * 100
    q_back_real, q_last_real = first_and_last(qr, 100)
    years = (funds.index[-1] - PEAK).days / 365.25
    annual = (growth.iloc[-1] / 100) ** (1 / years) - 1
    annual_real = {t: (real(funds[t]).iloc[-1] / real(funds[t]).iloc[0]) ** (1 / years) - 1 for t in funds}
    out["nqr-bonds"] = {
        "type": "tabs", "title": "Shares and bonds bought on 10 March 2000",
        "tabs": [
            {"label": "Nasdaq-100 fund", "type": "line", "title": "Nasdaq-100 fund and bond fund bought on 10 March 2000", "x": xw,
             "series": [{"name": "Nasdaq-100 fund", "data": values(growth_w["QQQ"], 1)}, {"name": "Bond fund", "data": values(growth_w["VBMFX"], 1)}],
             "format": "usd", "subtitle": "Value of $100 invested on 10 March 2000, with dividends and interest, weekly",
             "markers": [{"x": mark(qqq_first_ahead), "label": "Passes bonds"}]},
            {"label": "S&P 500 fund", "type": "line", "title": "S&P 500 fund and bond fund bought on 10 March 2000", "x": xw,
             "series": [{"name": "S&P 500 fund", "data": values(growth_w["SPY"], 1)}, {"name": "Bond fund", "data": values(growth_w["VBMFX"], 1)}],
             "format": "usd", "subtitle": "Value of $100 invested on 10 March 2000, with dividends and interest, weekly",
             "markers": [{"x": mark(spy_first_ahead), "label": "Passes bonds"}, {"x": mark(spy_last_behind), "label": "Pandemic crash"}]},
        ],
        "source": SOURCE_FUNDS,
        "note": [
            "The Nasdaq-100 fund is the Invesco QQQ Trust, which holds the 100 largest non-financial companies of the Nasdaq; the S&P 500 fund is the SPDR S&P 500 ETF; "
            "the bond fund is the Vanguard Total Bond Market Index Fund, which holds US Treasury, agency, mortgage and investment-grade company bonds. All three after their fees.",
            f"$100 on 10 March 2000 grew to ${growth['QQQ'].iloc[-1]:.0f} in the Nasdaq-100 fund, ${growth['SPY'].iloc[-1]:.0f} in the S&P 500 fund and ${growth['VBMFX'].iloc[-1]:.0f} in the bond fund by 31 December 2025: "
            f"{annual['QQQ']:.1%}, {annual['SPY']:.1%} and {annual['VBMFX']:.1%} a year, or {annual_real['QQQ']:.1%}, {annual_real['SPY']:.1%} and {annual_real['VBMFX']:.1%} after inflation.",
            f"After 2002 the Nasdaq-100 fund first passed the bond fund on {day(qqq_first_ahead)} and was behind it for the last time on {day(qqq_last_behind)}. "
            f"The S&P 500 fund first passed it on {day(spy_first_ahead)}, fell back behind on a few days in 2017 and in the crash of March and April 2020, and was behind for the last time on {day(spy_last_behind)}. "
            f"With dividends the Nasdaq-100 fund was for the last time below its value of 10 March 2000 on {day(q_last)}, and after inflation on {day(q_last_real)}. The fund reached its own record two weeks after the Composite, on 27 March 2000.",
        ],
    }
    facts.update({"qqq_first_ahead": qqq_first_ahead, "spy_first_ahead": spy_first_ahead, "qqq_last_behind": qqq_last_behind, "spy_last_behind": spy_last_behind, "growth_end": growth.iloc[-1], "annual": annual, "annual_real": annual_real,
                  "q_back": q_back, "q_last": q_last, "q_back_real": q_back_real, "q_last_real": q_last_real})

    # 3. the Nasdaq-100 fund against the S&P 500 fund
    ratio = growth["QQQ"] / growth["SPY"] * 100
    ratio_w = weekly(ratio)
    out["nqr-gap"] = {
        "type": "line", "title": "The Nasdaq-100 fund against the S&P 500 fund, bought on 10 March 2000", "x": [d.strftime("%Y-%m-%d") for d in ratio_w.index],
        "series": [{"name": "Nasdaq-100 fund", "data": values(ratio_w, 1)}], "format": "usd", "area": True,
        "subtitle": "Nasdaq-100 fund per $100 in the S&P 500 fund, both bought on 10 March 2000, weekly",
        "markers": [{"x": ratio_w.idxmin().strftime("%Y-%m-%d"), "label": "Widest gap"}],
        "source": SOURCE_GAP,
        "note": [
            f"A value of $100 means both funds had grown the same since 10 March 2000. The gap was widest on {day(ratio.idxmin())}, at ${ratio.min():.0f}, "
            f"and at the end of December 2025 it stood at ${ratio.iloc[-1]:.0f}. From the widest gap onwards the Nasdaq-100 fund grew about {ratio.iloc[-1] / ratio.min():.1f} times as much as the S&P 500 fund, and it never made up the difference: its highest value after 2002 was ${ratio.loc['2003':].max():.0f}.",
            "Both funds include dividends. The Nasdaq-100 fund also held many of the largest companies of the S&P 500, so the comparison is a narrow, technology-heavy index against the broad market, not technology against the rest.",
        ],
    }
    facts.update({"ratio_min": ratio.min(), "ratio_min_date": ratio.idxmin(), "ratio_end": ratio.iloc[-1], "ratio_max_after": ratio.loc["2003":].max()})

    # 4. the starting month: return a year to December 2025 by month of purchase
    month_end = pd.DataFrame({"QQQ": qqq, "SPY": spy, "VBMFX": bonds}).ffill().resample("ME").last().loc["1999-03":"2003-12"]
    last = pd.DataFrame({"QQQ": qqq, "SPY": spy, "VBMFX": bonds}).ffill().iloc[-1]
    end_day = qqq.index[-1]
    yrs = pd.Series([(end_day - d).days / 365.25 for d in month_end.index], index=month_end.index)
    by_start = (last / month_end).pow(1 / yrs, axis=0) - 1
    xs = [d.strftime("%Y-%m") for d in by_start.index]
    assert list(by_start.index[by_start["QQQ"] < by_start["SPY"]].strftime("%Y-%m")) == ["2000-02", "2000-03"]
    out["nqr-start"] = {
        "type": "line", "title": "Return to December 2025 by month of purchase", "x": xs,
        "series": [{"name": "Nasdaq-100 fund", "data": values(by_start["QQQ"])}, {"name": "S&P 500 fund", "data": values(by_start["SPY"])}, {"name": "Bond fund", "data": values(by_start["VBMFX"])}],
        "format": "percent",
        "subtitle": "Return a year to 31 December 2025, with dividends, by month of purchase",
        "markers": [{"x": "2000-03", "label": "Record"}],
        "source": SOURCE_FUNDS,
        "note": [
            f"Bought at the end of March 1999, a year before the record, the Nasdaq-100 fund returned {by_start.loc['1999-03', 'QQQ'].iloc[0]:.1%} a year to December 2025 and the S&P 500 fund {by_start.loc['1999-03', 'SPY'].iloc[0]:.1%}. "
            f"Bought at the end of March 2000, {by_start.loc['2000-03', 'QQQ'].iloc[0]:.1%} and {by_start.loc['2000-03', 'SPY'].iloc[0]:.1%}; at the end of March 2001, {by_start.loc['2001-03', 'QQQ'].iloc[0]:.1%} and {by_start.loc['2001-03', 'SPY'].iloc[0]:.1%}.",
            f"The Nasdaq-100 fund came out behind the S&P 500 fund only when bought at the end of February or March 2000; for every other month from March 1999 to December 2003 it came out ahead.",
        ],
    }
    facts["by_start"] = by_start
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    for key, value in facts.items():
        print(key, value if not isinstance(value, pd.DataFrame) else value.round(4).to_string())
