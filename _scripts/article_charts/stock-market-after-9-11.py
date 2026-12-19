"""The charts of /articles/stock-market-after-9-11.

Writes assets/data/article-charts/stock-market-after-9-11.json and nothing else.
The policy rates and exchange rates (BIS), the financial stress index (OFR) and the
unemployment and growth figures (OECD) come through the Finance Toolkit without a key.
The daily index and share prices need FINANCIAL_MODELING_PREP_KEY.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stock-market-after-9-11.py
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

SLUG = "stock-market-after-9-11"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FMP_SOURCE = "Daily closing prices via FinancialModelingPrep"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
BIS_FX = "Bank for International Settlements, bilateral exchange rates"
OFR_SOURCE = "Office of Financial Research, Financial Stress Index"
OECD_SOURCE = "OECD, unemployment rate and quarterly national accounts"

# the trading days on which the American exchanges were closed
CLOSED = ["2001-09-11", "2001-09-12", "2001-09-13", "2001-09-14"]
BEFORE = "2001-09-10"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def text_index(frame):
    frame.index = frame.index.astype(str)
    return frame


def closes(tickers, start, end) -> pd.DataFrame:
    """Daily closes, one column per ticker."""
    toolkit = Toolkit(tickers, api_key=os.environ.get("FINANCIAL_MODELING_PREP_KEY", ""), start_date=start, end_date=end, benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Close"]
    if isinstance(close, pd.Series):
        close = close.to_frame(tickers[0])
    return text_index(close).astype(float)


def american(frame) -> pd.DataFrame:
    """American closes with the four closed days as empty rows."""
    frame = frame.drop(index=[day for day in CLOSED if day in frame.index])
    gap = pd.DataFrame(np.nan, index=CLOSED, columns=frame.columns)
    return pd.concat([frame, gap]).sort_index()


def sessions_until_back(series, day) -> tuple:
    """First close at or above that of day, and the number of sessions it took."""
    series = series.dropna()
    start = series.index.get_loc(day)
    after = series.iloc[start + 1 :]
    back = after[after >= series.iloc[start]].index[0]
    low = after.loc[:back]
    return back, series.index.get_loc(back) - start, low.idxmin(), low.min() / series.iloc[start] - 1


def charts() -> dict:
    out = {}
    facts = {}

    # 1. the S&P 500 and the Dow around the closure
    us = closes(["^GSPC", "^DJI", "^VIX"], "2001-08-01", "2001-12-31")
    us = american(us)
    indexed = us[["^GSPC", "^DJI"]] / us.loc[BEFORE, ["^GSPC", "^DJI"]] * 100
    out["s11-reopening"] = {
        "type": "tabs",
        "title": "S&P 500, Dow Jones Industrial Average and the VIX",
        "subtitle": "Daily closing levels, 1 August to 31 December 2001, 10 September 2001 = 100, without the four trading days on which the exchanges were closed; and the VIX index of expected volatility",
        "note": [
            "The New York Stock Exchange and Nasdaq did not open from Tuesday 11 to Friday 14 September 2001. Those four days are left empty.",
            "The S&P 500 closed at 1,092.54 on 10 September and the Dow at 9,605.51. Dividends are not included.",
            "The VIX is the volatility of the S&P 500 over the next 30 days that option prices imply, in percent a year.",
        ],
        "source": FMP_SOURCE,
        "tabs": [
            tab("Indices", chart("line", "S&P 500 and Dow Jones Industrial Average", indexed, {"^GSPC": "S&P 500", "^DJI": "Dow Jones Industrial Average"}, "number", 2)),
            tab("Volatility", chart("line", "VIX", us, {"^VIX": "VIX"}, "number", 2)),
        ],
    }

    # 2. the markets that stayed open
    europe = closes(["^FTSE", "^GDAXI"], "2001-09-03", "2001-10-31")
    sp_short = us.loc["2001-09-03":"2001-10-31", ["^GSPC"]]
    open_markets = europe.join(sp_short, how="outer").sort_index()
    open_indexed = open_markets / open_markets.loc[BEFORE] * 100

    economics = Economics(start_date="2000-01-01", end_date="2002-12-31")
    fx = text_index(economics.get_exchange_rates(countries=["Euro Area", "Japan", "Switzerland"], period="daily")).astype(float)
    fx = fx.loc["2001-09-03":"2001-10-31"].dropna(how="all")
    fx_indexed = fx / fx.loc[BEFORE] * 100
    out["s11-europe"] = {
        "type": "tabs",
        "title": "Share indices in London, Frankfurt and New York, and the dollar",
        "subtitle": "Daily closing levels of the FTSE 100, the DAX and the S&P 500, 3 September to 31 October 2001, 10 September 2001 = 100; and euros, yen and Swiss francs per dollar on the same base",
        "note": [
            "London and Frankfurt traded on every day of that week. The S&P 500 has no value from 11 to 14 September.",
            "The attacks began at 8.46 in the morning in New York, which is 13.46 in London and 14.46 in Frankfurt, so both exchanges were open and their close of 11 September includes the first reaction.",
            "The exchange rates are the daily rates published by the BIS, in units of each currency per dollar. A lower line is a weaker dollar.",
        ],
        "source": f"{FMP_SOURCE}; {BIS_FX}",
        "tabs": [
            tab("Share indices", chart("line", "FTSE 100, DAX and S&P 500", open_indexed, {"^FTSE": "FTSE 100", "^GDAXI": "DAX", "^GSPC": "S&P 500"}, "number", 2)),
            tab("Dollar", chart("line", "Euros, yen and Swiss francs per dollar", fx_indexed, {"Euro Area": "Euros per dollar", "Japan": "Yen per dollar", "Switzerland": "Swiss francs per dollar"}, "number", 2)),
        ],
    }

    # 3. airlines, aircraft makers and defence contractors
    shares = closes(["LUV", "ALK", "BA", "LMT", "NOC", "GD"], "2001-08-01", "2001-12-31")
    shares = american(shares)
    shares_indexed = shares / shares.loc[BEFORE] * 100
    out["s11-sectors"] = {
        "type": "tabs",
        "title": "Share prices of airlines, an aircraft maker and defence contractors",
        "subtitle": "Daily closing prices, 1 August to 31 December 2001, 10 September 2001 = 100, without the four trading days on which the exchanges were closed",
        "note": [
            "These are six companies whose shares have a price record over the whole period. The larger airlines of 2001 (American, United, Delta, US Airways) later went through bankruptcy and their old shares are not in the data, so the airlines shown are the two that came through best.",
            "Prices are adjusted for share splits and do not include dividends.",
        ],
        "source": FMP_SOURCE,
        "tabs": [
            tab("Airlines and aircraft", chart("line", "Southwest Airlines, Alaska Air and Boeing", shares_indexed, {"LUV": "Southwest Airlines", "ALK": "Alaska Air", "BA": "Boeing"}, "number", 2)),
            tab("Defence", chart("line", "Lockheed Martin, Northrop Grumman and General Dynamics", shares_indexed, {"LMT": "Lockheed Martin", "NOC": "Northrop Grumman", "GD": "General Dynamics"}, "number", 2)),
        ],
    }

    # 4. policy rates and financial stress
    rates = text_index(economics.get_central_bank_policy_rate(period="daily")).astype(float)
    rates = rates.loc["2001-01-02":"2001-12-31", ["United States", "Euro Area", "United Kingdom"]].ffill()
    stress = text_index(economics.get_ofr_financial_stress_index()).astype(float)
    stress_2001 = stress.loc["2001-01-02":"2001-12-31", ["Financial Stress Index"]]
    out["s11-rates"] = {
        "type": "tabs",
        "title": "Central bank policy rates and financial stress",
        "subtitle": "Policy rates of the Federal Reserve, the European Central Bank and the Bank of England, daily, 2 January to 31 December 2001; and the Financial Stress Index of the Office of Financial Research",
        "note": [
            "The rates are the federal funds target, the minimum bid rate of the ECB's main refinancing operations and the Bank of England's repo rate, on the day each change took effect in the BIS data. The ECB announced its cut on 17 September and it shows on the 18th.",
            "The Financial Stress Index combines 33 market measures such as yield spreads and volatility. Zero is average stress and a positive value is more than average. The index has no value for 11 to 14 September 2001.",
        ],
        "source": f"{BIS_RATES}; {OFR_SOURCE}",
        "tabs": [
            tab("Policy rates", chart("line", "Policy rates", rates, {"United States": "Federal Reserve", "Euro Area": "European Central Bank", "United Kingdom": "Bank of England"}, "percent", 4)),
            tab("Financial stress", chart("line", "Financial Stress Index", stress_2001, {"Financial Stress Index": "Financial Stress Index"}, "number", 3)),
        ],
    }

    # 5. the bear market and the recession around it
    since_2000 = closes(["^GSPC"], "2000-01-01", "2025-12-31")["^GSPC"].dropna()
    long = since_2000.loc[:"2002-12-31"]
    unemployment = text_index(economics.get_unemployment_rate(countries=["United States"], period="monthly")).astype(float)
    unemployment = unemployment.loc["2000-01":"2002-12"]
    growth = text_index(economics.get_gross_domestic_product_growth(countries=["United States"])).astype(float)
    growth = growth.loc["2000Q1":"2002Q4"]
    out["s11-bear"] = {
        "type": "tabs",
        "title": "S&P 500, unemployment and economic growth in the United States",
        "subtitle": "Daily closing level of the S&P 500, 3 January 2000 to 31 December 2002 and to 31 December 2025; the unemployment rate, monthly; and real GDP growth on the quarter before",
        "note": [
            "The S&P 500 closed at a record of 1,527.46 on 24 March 2000, at 1,092.54 on 10 September 2001 and at 776.76 on 9 October 2002, 49.1% below the record and 28.9% below the close of 10 September. Dividends are not included.",
            "The index first closed above its record of 2000 on 30 May 2007, and for the last time below it on 4 March 2013. It closed below its level of 10 September 2001 for the last time on 7 September 2010, and at 6,845.49 on 31 December 2025.",
            "GDP growth is the change on the previous quarter, not at an annual rate. The figures are those of the revised national accounts, which differ from what was published in 2001.",
        ],
        "source": f"{FMP_SOURCE}; {OECD_SOURCE}",
        "tabs": [
            tab("S&P 500, 2000 to 2002", chart("line", "S&P 500", long.to_frame("close"), {"close": "S&P 500"}, "number", 2)),
            tab("S&P 500, 2000 to 2025", chart("line", "S&P 500", since_2000.to_frame("close"), {"close": "S&P 500"}, "number", 2)),
            tab("Unemployment", chart("line", "Unemployment rate", unemployment, {"United States": "Unemployment rate"}, "percent", 4, area=True)),
            tab("GDP growth", chart("bar", "Real GDP growth on the quarter before", growth, {"United States": "GDP growth"}, "percent", 4)),
        ],
    }

    # 6. then and now: Madrid in 2004 and London in 2005, by trading day
    later = closes(["^IBEX"], "2004-02-01", "2004-06-30")["^IBEX"].dropna()
    london = closes(["^FTSE"], "2005-06-01", "2005-10-31")["^FTSE"].dropna()
    new_york = us["^GSPC"].dropna()

    def path(series, day, sessions=40):
        start = series.index.get_loc(day)
        window = series.iloc[start : start + sessions + 1]
        return pd.Series((window / window.iloc[0] * 100).to_numpy(), index=range(len(window)))

    by_session = pd.DataFrame({
        "New York": path(new_york, BEFORE),
        "Madrid": path(later, "2004-03-10"),
        "London": path(london, "2005-07-06"),
    })
    out["s11-later"] = {
        "type": "line",
        "title": "Share indices after the attacks in New York, Madrid and London",
        "subtitle": "S&P 500 from 10 September 2001, IBEX 35 from 10 March 2004 and FTSE 100 from 6 July 2005, daily closing levels over the next 40 trading days, last close before the attack = 100",
        "xname": "Trading days after the last close before the attack",
        "note": [
            "Day 0 is the last close before each attack. Madrid and London traded on the day itself, so their day 1 is 11 March 2004 and 7 July 2005. For New York day 1 is the reopening on 17 September 2001.",
            "The 40th trading day is 9 November 2001 for New York, 7 May 2004 for Madrid and 1 September 2005 for London. Dividends are not included.",
        ],
        "source": FMP_SOURCE,
        **{k: v for k, v in chart("line", "", by_session, {"New York": "S&P 500 (2001)", "Madrid": "IBEX 35 (2004)", "London": "FTSE 100 (2005)"}, "number", 2).items() if k in ("x", "series", "format")},
    }

    # the numbers the text uses
    sp = us["^GSPC"].dropna()
    dow = us["^DJI"].dropna()
    vix = us["^VIX"].dropna()
    history = closes(["^GSPC"], "1927-12-01", "2005-12-31")["^GSPC"].dropna()
    dow_history = closes(["^DJI"], "1985-01-01", "2001-12-31")["^DJI"].dropna()
    five = history / history.shift(5) - 1
    record = long.loc[:"2000-12-31"]
    after_low = long.loc["2001-09-21":]
    fsi = stress["Financial Stress Index"].dropna()
    fsi_after = fsi.loc["2001-09-17":]
    us_rate = rates["United States"]
    facts.update({
        "S&P closes": {d: sp[d] for d in ("2001-08-31", BEFORE, "2001-09-17", "2001-09-21", "2001-10-11", "2001-12-31")},
        "Dow closes": {d: dow[d] for d in (BEFORE, "2001-09-17", "2001-09-21", "2001-11-09", "2001-12-31")},
        "Dow points first day": dow["2001-09-17"] - dow[BEFORE],
        "Dow largest point falls 1985-2001": dow_history.diff().sort_values().head(3).to_dict(),
        "first day": (sp["2001-09-17"] / sp[BEFORE] - 1, dow["2001-09-17"] / dow[BEFORE] - 1),
        "five sessions": (sp["2001-09-21"] / sp[BEFORE] - 1, dow["2001-09-21"] / dow[BEFORE] - 1),
        "S&P five-session falls as large, 1988 to 2001": five.loc["1988-01-01":"2001-09-21"][five.loc["1988-01-01":"2001-09-21"] <= five["2001-09-21"]].to_dict(),
        "S&P five-session falls larger, 1941 to 2001": sorted({d[:7] for d in five.loc["1941-01-01":"2001-09-20"][five.loc["1941-01-01":"2001-09-20"] <= five["2001-09-21"]].index}),
        "S&P back": sessions_until_back(sp, BEFORE),
        "Dow back": sessions_until_back(dow, BEFORE),
        "S&P gain 21 Sep to 11 Oct": sp["2001-10-11"] / sp["2001-09-21"] - 1,
        "S&P end of 2001 on 10 Sep": sp["2001-12-31"] / sp[BEFORE] - 1,
        # FinancialModelingPrep may serve the S&P 500 only from 1969; these two then show as missing
        "Kennedy (21 Nov 1963)": (history["1963-11-22"] / history["1963-11-21"] - 1, sessions_until_back(history, "1963-11-21")) if "1963-11-22" in history.index else "no data",
        "Pearl Harbor (5 Dec 1941)": (history.loc["1941-12-05":"1941-12-09"].to_dict(), history["1941-12-08"] / history["1941-12-05"] - 1, sessions_until_back(history, "1941-12-05")) if "1941-12-08" in history.index else "no data",
        "VIX": {d: vix[d] for d in (BEFORE, "2001-09-17", "2001-09-20", "2001-09-21", "2001-10-11", "2001-12-31")},
        "VIX first close below 10 Sep": vix.loc["2001-09-17":][vix.loc["2001-09-17":] < vix[BEFORE]].index[0],
        "VIX high of 2001": (vix.idxmax(), vix.max()),
        "Europe 11 Sep": (europe.loc["2001-09-11"] / europe.loc[BEFORE] - 1).to_dict(),
        "Europe 14 Sep": (europe.loc["2001-09-14"] / europe.loc[BEFORE] - 1).to_dict(),
        "Europe 17 Sep on 14 Sep": (europe.loc["2001-09-17"] / europe.loc["2001-09-14"] - 1).to_dict(),
        "Europe 21 Sep": (europe.loc["2001-09-21"] / europe.loc[BEFORE] - 1).to_dict(),
        "Europe lows": {c: (europe[c].idxmin(), europe[c].min()) for c in europe.columns},
        "Europe back": {c: sessions_until_back(europe[c], BEFORE) for c in europe.columns},
        "fx": fx.loc[[BEFORE, "2001-09-11", "2001-09-14", "2001-09-17", "2001-09-21", "2001-10-11", "2001-10-31"]].to_dict(),
        "fx 21 Sep on 10 Sep": (fx.loc["2001-09-21"] / fx.loc[BEFORE] - 1).to_dict(),
        "fx 20 Sep on 10 Sep": (fx.loc["2001-09-20"] / fx.loc[BEFORE] - 1).to_dict(),
        "fx lows": {c: (fx[c].idxmin(), fx[c].min() / fx.loc[BEFORE, c] - 1) for c in fx.columns},
        "fx back": {c: fx.loc["2001-09-11":, c][fx.loc["2001-09-11":, c] >= fx.loc[BEFORE, c]].index[:1].tolist() for c in fx.columns},
        "shares 17 Sep": (shares.loc["2001-09-17"] / shares.loc[BEFORE] - 1).round(4).to_dict(),
        "shares 21 Sep": (shares.loc["2001-09-21"] / shares.loc[BEFORE] - 1).round(4).to_dict(),
        "shares 11 Oct": (shares.loc["2001-10-11"] / shares.loc[BEFORE] - 1).round(4).to_dict(),
        "shares 31 Dec": (shares.loc["2001-12-31"] / shares.loc[BEFORE] - 1).round(4).to_dict(),
        "shares lows": {c: (shares[c].loc[BEFORE:].idxmin(), round(shares[c].loc[BEFORE:].min() / shares.loc[BEFORE, c] - 1, 4)) for c in shares.columns},
        "shares highs": {c: (shares[c].loc[BEFORE:].idxmax(), round(shares[c].loc[BEFORE:].max() / shares.loc[BEFORE, c] - 1, 4)) for c in shares.columns},
        "airline average 17 Sep, 21 Sep, 31 Dec": [((shares.loc[d, ["LUV", "ALK"]] / shares.loc[BEFORE, ["LUV", "ALK"]]).mean() - 1) for d in ("2001-09-17", "2001-09-21", "2001-12-31")],
        "defence average 17 Sep, 21 Sep, 31 Dec": [((shares.loc[d, ["LMT", "NOC", "GD"]] / shares.loc[BEFORE, ["LMT", "NOC", "GD"]]).mean() - 1) for d in ("2001-09-17", "2001-09-21", "2001-12-31")],
        "policy rate changes": {c: rates[c][rates[c].diff() != 0].to_dict() for c in rates.columns},
        "Fed cuts in 2001": (int((us_rate.diff() < 0).sum()), int((us_rate.loc[:BEFORE].diff() < 0).sum()), int((us_rate.loc["2001-09-11":].diff() < 0).sum())),
        "stress": {d: fsi[d] for d in ("2001-01-02", "2001-08-31", BEFORE, "2001-09-17", "2001-09-21", "2001-10-11", "2001-12-31")},
        "stress high of 2001": (stress_2001["Financial Stress Index"].idxmax(), stress_2001["Financial Stress Index"].max()),
        "stress first below 10 Sep": fsi_after[fsi_after <= fsi[BEFORE]].index[0],
        "stress high 2000-2002": (fsi.loc["2000-01-01":"2002-12-31"].idxmax(), fsi.loc["2000-01-01":"2002-12-31"].max()),
        "record 2000": (record.idxmax(), record.max()),
        "10 Sep below record": long[BEFORE] / record.max() - 1,
        "21 Sep below record": long["2001-09-21"] / record.max() - 1,
        "2001 to 10 Sep": long[BEFORE] / long["2000-12-29"] - 1,
        "high after": (after_low.idxmax(), after_low.max(), after_low.max() / long["2001-09-21"] - 1, after_low.max() / long[BEFORE] - 1),
        "first close below 21 Sep low": after_low.loc["2001-09-24":][after_low.loc["2001-09-24":] < long["2001-09-21"]].index[0],
        "2000 to 2025": (since_2000.index[-1], since_2000.iloc[-1], since_2000.iloc[-1] / since_2000[BEFORE], since_2000[since_2000 > record.max()].index[0], since_2000.loc["2007-06-01":][since_2000.loc["2007-06-01":] < record.max()].index[-1], since_2000.loc["2001-09-17":][since_2000.loc["2001-09-17":] < since_2000[BEFORE]].index[-1]),
        "low 2002": (long.idxmin(), long.min(), long.min() / record.max() - 1, long.min() / long[BEFORE] - 1),
        "last close below 10 Sep level, to 2005": history.loc["2001-09-17":][history.loc["2001-09-17":] < history[BEFORE]].index[-1],
        "unemployment": unemployment["United States"].loc[["2000-12", "2001-03", "2001-08", "2001-09", "2001-12", "2002-12"]].to_dict(),
        "growth": growth["United States"].to_dict(),
        "Madrid": (later.loc["2004-03-10":"2004-03-16"].to_dict(), later["2004-03-11"] / later["2004-03-10"] - 1, sessions_until_back(later, "2004-03-10")),
        "London": (london.loc["2005-07-06":"2005-07-08"].to_dict(), london["2005-07-07"] / london["2005-07-06"] - 1, sessions_until_back(london, "2005-07-06")),
        "by session": by_session.iloc[[0, 1, 2, 3, 5, 19, 20, 40]].round(2).to_dict(),
        "session 40 dates": (new_york.index[new_york.index.get_loc(BEFORE) + 40], later.index[later.index.get_loc("2004-03-10") + 40], london.index[london.index.get_loc("2005-07-06") + 40]),
        "counts": (len(indexed), len(open_indexed), len(fx_indexed), len(shares_indexed), len(rates), len(stress_2001), len(long), len(unemployment), len(growth), len(by_session)),
    })
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
