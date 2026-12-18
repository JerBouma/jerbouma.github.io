"""The charts of /articles/china-devaluation-2015.

Writes assets/data/article-charts/china-devaluation-2015.json and nothing else.
The index closes (Shanghai Composite, S&P 500, VIX) need a FinancialModelingPrep key in the
environment; the other series (BIS, Global Macro Database, World Bank) come through the Finance
Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/china-devaluation-2015.py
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

SLUG = "china-devaluation-2015"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

BIS_SOURCE = "Bank for International Settlements, US dollar exchange rates"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
WB_SOURCE = "World Bank, total reserves including gold (IMF International Financial Statistics)"
SSE_SOURCE = "Shanghai Stock Exchange, daily closes of the Shanghai Composite via FinancialModelingPrep"
SP_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via FinancialModelingPrep"
VIX_SOURCE = "Cboe, daily closes of the VIX via FinancialModelingPrep"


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


def charts() -> dict:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}
    economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

    # 1. yuan per dollar, since 2005 and in the summer of 2015
    rates = economics.get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    yuan = rates["China"].dropna()
    out["cny-yuan"] = {
        "type": "tabs",
        "title": "Chinese yuan per US dollar",
        "subtitle": "Daily, 3 January 2005 to 30 December 2016; and 1 July to 30 September 2015",
        "note": [
            "The rate is the number of yuan one dollar buys in the onshore market, so a higher line is a weaker yuan.",
            "A dollar cost 6.2097 yuan on 10 August 2015 and 6.3250 on 11 August, 1.9% more. The only larger one-day move in the series is the 2.0% of 21 July 2005, in the other direction.",
        ],
        "source": BIS_SOURCE,
        "tabs": [
            tab("Since 2005", chart("line", "Yuan per US dollar", yuan.loc["2005-01-03":"2016-12-30"].to_frame("yuan"), {"yuan": "Yuan per dollar"}, "ratio", 4)),
            tab("Summer of 2015", chart("line", "Yuan per US dollar", yuan.loc["2015-07-01":"2015-09-30"].to_frame("yuan"), {"yuan": "Yuan per dollar"}, "ratio", 4)),
        ],
    }

    # 2. why: the yuan held against a rising dollar, so it rose against everything else
    trio = rates[["China", "Euro Area", "Japan"]].loc["2014-06-30":"2015-08-10"].dropna()
    trio = trio / trio.iloc[0] * 100
    reer = economics.get_real_effective_exchange_rate(countries="China")["China"]
    reer.index = reer.index.astype(str)
    out["cny-dollar"] = {
        "type": "tabs",
        "title": "The yuan against the dollar and against China's trading partners",
        "subtitle": "Price of a US dollar in yuan, euros and yen, daily, 30 June 2014 to 10 August 2015, 30 June 2014 = 100; and China's real effective exchange rate, yearly, 2005 to 2016, 2015 = 100",
        "note": [
            "In the first tab a rising line is a currency that loses value against the dollar. The yuan line ends at 100.1, the euro at 124.6 and the yen at 123.0.",
            "The real effective exchange rate is the value of the yuan against the currencies of China's trading partners, weighted by trade and adjusted for the difference in inflation. A higher value means Chinese goods have become dearer abroad. It is a yearly average, so 2015 holds months from before and after the devaluation.",
        ],
        "source": f"{BIS_SOURCE}; real effective exchange rate from the {GMDB_SOURCE}",
        "tabs": [
            tab("Against the dollar", chart("line", "Price of a US dollar in yuan, euros and yen", trio, {"Euro Area": "Euro", "Japan": "Yen", "China": "Yuan"}, "number", 2)),
            tab("Against trading partners", chart("line", "Real effective exchange rate of China", reer.loc["2005":"2016"].to_frame("reer"), {"reer": "Real effective exchange rate"}, "number", 1)),
        ],
    }

    # 3. the Shanghai Composite and how far it stood below its high of 12 June 2015
    # Shanghai on its own: fetched together with US tickers, each market's holidays get filled rows
    china = Toolkit(["000001.SS"], api_key=API_KEY, start_date="2005-01-03", end_date="2019-12-31", benchmark_ticker=None, progress_bar=False)
    shanghai = china.get_historical_data()["Close"].dropna().astype(float)
    shanghai.index = shanghai.index.astype(str)
    toolkit = Toolkit(["^GSPC", "^VIX"], api_key=API_KEY, start_date="2005-01-03", end_date="2019-12-31", benchmark_ticker=None, progress_bar=False)
    closes = toolkit.get_historical_data()["Close"].astype(float)
    closes.index = closes.index.astype(str)
    sp500 = closes["^GSPC"].dropna()
    vix = closes["^VIX"].dropna()

    window = shanghai.loc["2014-01-02":"2016-12-30"]
    below_high = (window / window.cummax() - 1)
    out["cny-shanghai"] = {
        "type": "tabs",
        "title": "Shanghai Composite index",
        "subtitle": "Daily close, and each close as a percentage below the highest close since 2 January 2014, 2 January 2014 to 30 December 2016",
        "note": [
            "The Shanghai Composite holds all shares listed on the Shanghai Stock Exchange and is a price index, without dividends.",
            "The highest close of these three years is the 5,166.35 of 12 June 2015. The index closed at 3,928.42 on 10 August 2015, the day before the devaluation, 24.0% lower.",
        ],
        "source": SSE_SOURCE,
        "tabs": [
            tab("Index", chart("line", "Shanghai Composite, daily close", window.to_frame("index"), {"index": "Shanghai Composite"}, "number", 2)),
            tab("Below its high", chart("line", "Shanghai Composite below its highest close", below_high.to_frame("gap"), {"gap": "Shanghai Composite"}, "percent", 4)),
        ],
    }

    # 4. the S&P 500, the VIX and three currencies in the weeks after
    others = rates[["Malaysia", "Turkey", "China"]].loc["2015-07-01":"2015-09-30"].dropna()
    others = others / others.loc["2015-08-10"] * 100
    out["cny-sp500"] = {
        "type": "tabs",
        "title": "S&P 500, VIX and emerging market currencies around China's devaluation",
        "subtitle": "Daily close of the S&P 500 and the VIX, 1 July to 31 December 2015; and the price of a US dollar in Malaysian ringgit, Turkish lira and yuan, 1 July to 30 September 2015, 10 August 2015 = 100",
        "note": [
            "The S&P 500 is a price index, without dividends. The VIX is the volatility that the prices of S&P 500 options imply for the next 30 days, as a yearly percentage.",
            "The S&P 500 closed at 2,102.44 on 17 August 2015 and at 1,867.61 on 25 August, 11.2% lower. In the third tab a rising line is a currency that loses value against the dollar.",
        ],
        "source": f"{SP_SOURCE}; {VIX_SOURCE}; {BIS_SOURCE}",
        "tabs": [
            tab("S&P 500", chart("line", "S&P 500, daily close", sp500.loc["2015-07-01":"2015-12-31"].to_frame("sp500"), {"sp500": "S&P 500"}, "number", 2)),
            tab("VIX", chart("line", "VIX, daily close", vix.loc["2015-07-01":"2015-12-31"].to_frame("vix"), {"vix": "VIX"}, "number", 2)),
            tab("Currencies", chart("line", "Price of a US dollar in ringgit, lira and yuan", others, {"Malaysia": "Malaysian ringgit", "Turkey": "Turkish lira", "China": "Yuan"}, "number", 2)),
        ],
    }

    # 5. what holding the rate cost: China's reserves at the end of each year
    reserves = economics.get_foreign_exchange_reserves(countries="China")["China"] * 1_000_000
    reserves.index = reserves.index.astype(str)
    out["cny-reserves"] = {
        "type": "bar",
        "title": "Foreign exchange reserves of China",
        "subtitle": "Total reserves including gold, US dollars, end of year, 2005 to 2017",
        "note": [
            "Reserves are the foreign assets the central bank can use at once: foreign currency deposits and securities, gold, special drawing rights and the reserve position at the IMF.",
            "The figures are in US dollars, so part of each year's change comes from the value of the euros, yen and gold in the reserves and not from buying or selling.",
        ],
        "source": WB_SOURCE,
        "x": list(reserves.loc["2005":"2017"].index),
        "series": [{"name": "Reserves", "data": values(reserves.loc["2005":"2017"], 0)}],
        "format": "usd",
    }

    # 6. then and now: the yuan passes 7 per dollar on 5 August 2019
    days = list(sp500.index)

    def around(last_close_before, before=20, after=60):
        position = days.index(last_close_before)
        path = sp500.iloc[position - before : position + after + 1]
        return pd.Series((path / sp500.loc[last_close_before] * 100).to_numpy(), index=range(-before, after + 1))

    paths = pd.DataFrame({"2015": around("2015-08-10"), "2019": around("2019-08-02")})

    # where it stands: the same exchange rate up to the end of 2025
    recent = Economics(start_date="2019-01-01", end_date="2025-12-31").get_exchange_rates(period="daily")
    recent.index = recent.index.astype(str)
    yuan_since_2019 = recent["China"].dropna().loc["2019-01-02":"2025-12-31"]
    out["cny-then-now"] = {
        "type": "tabs",
        "title": "The yuan in 2019 and the S&P 500 after two falls of the yuan",
        "subtitle": "Yuan per US dollar, daily, 2 January to 31 December 2019 and 2 January 2019 to 31 December 2025; and the S&P 500 from 20 trading days before to 60 trading days after 11 August 2015 and 5 August 2019, last close before that day = 100",
        "note": [
            "Day 0 is the last close before the yuan fell: 10 August 2015 and 2 August 2019. Day 1 is the day of the fall.",
            "A dollar cost 6.9384 yuan on 2 August 2019 and 7.0385 on 5 August, 1.4% more, the largest one-day fall of the yuan since 11 August 2015.",
        ],
        "source": f"{BIS_SOURCE}; {SP_SOURCE}",
        "tabs": [
            tab("Yuan in 2019", chart("line", "Yuan per US dollar", yuan.loc["2019-01-02":"2019-12-31"].to_frame("yuan"), {"yuan": "Yuan per dollar"}, "ratio", 4)),
            tab("2019 to 2025", chart("line", "Yuan per US dollar", yuan_since_2019.to_frame("yuan"), {"yuan": "Yuan per dollar"}, "ratio", 4)),
            tab("S&P 500", chart("line", "S&P 500 around 11 August 2015 and 5 August 2019", paths, {"2015": "Around 11 August 2015", "2019": "Around 5 August 2019"}, "number", 1, xname="Trading days from the last close before the yuan fell")),
        ],
    }

    # the numbers the text uses
    change = yuan.pct_change()
    facts = {
        "yuan 10, 11, 13 Aug 2015": (yuan["2015-08-10"], yuan["2015-08-11"], yuan["2015-08-13"]),
        "one day, three days": (change["2015-08-11"], yuan["2015-08-13"] / yuan["2015-08-10"] - 1),
        "21 Jul 2005": (yuan["2005-07-20"], yuan["2005-07-21"], change["2005-07-21"]),
        "strongest": (yuan.loc[:"2016-12-30"].idxmin(), yuan.loc[:"2016-12-30"].min()),
        "2005 to strongest": yuan.loc[:"2016-12-30"].min() / yuan["2005-07-20"] - 1,
        "peg 2008-2010 range": (yuan.loc["2008-08-01":"2010-06-18"].min(), yuan.loc["2008-08-01":"2010-06-18"].max()),
        "end 2015, end 2016": (yuan["2015-12-31"], yuan["2016-12-30"], yuan["2016-12-30"] / yuan["2015-08-10"] - 1),
        "trio end": trio.iloc[-1].round(1).to_dict(),
        "reer 2013 2014 2015 2016": (reer["2013"], reer["2014"], reer["2015"], reer["2016"], reer["2015"] / reer["2013"] - 1, reer["2016"] / reer["2015"] - 1),
        "shanghai": {d: round(shanghai[d], 2) for d in ("2014-06-30", "2015-06-12", "2015-07-08", "2015-08-10", "2015-08-17", "2015-08-26", "2015-12-31", "2016-01-28", "2016-12-30")},
        "sp500": {d: round(sp500[d], 2) for d in ("2015-08-10", "2015-08-11", "2015-08-17", "2015-08-24", "2015-08-25", "2015-11-02", "2015-11-03")},
        "sp500 11 Aug, 24 Aug": (sp500.pct_change()["2015-08-11"], sp500.pct_change()["2015-08-24"]),
        "vix 17, 24 Aug": (vix["2015-08-17"], vix["2015-08-24"]),
        "others 24 Aug, 30 Sep": (others.loc["2015-08-24"].round(1).to_dict(), others.loc["2015-09-30"].round(1).to_dict()),
        "reserves 2014 2015 2016": (reserves["2014"], reserves["2015"], reserves["2016"], reserves["2016"] - reserves["2014"], reserves["2016"] / reserves["2014"] - 1),
        "2019 yuan": (yuan["2019-08-02"], yuan["2019-08-05"], change["2019-08-05"], yuan.loc["2019-01-02":"2019-12-31"].idxmax(), yuan.loc["2019-01-02":"2019-12-31"].max(), yuan["2019-12-31"]),
        "since 2019": (yuan_since_2019.idxmin(), yuan_since_2019.min(), yuan_since_2019.idxmax(), yuan_since_2019.max(), yuan_since_2019.iloc[-1], yuan_since_2019.index[-1], yuan_since_2019.iloc[-1] / yuan["2015-08-10"] - 1, (yuan_since_2019.loc["2023-01-01":] > 7).mean()),
        "2019 sp500": (sp500["2019-08-02"], sp500["2019-08-05"], sp500.pct_change()["2019-08-05"], vix["2019-08-05"]),
        "paths day 1, 11, 20, 60": paths.loc[[1, 3, 4, 8, 11, 20, 60]].round(1).to_dict(),
        "paths min": (paths.idxmin().to_dict(), paths.min().round(1).to_dict()),
        "counts": (len(shanghai.loc["2015-08-18":"2015-08-26"]), days.index("2015-08-25") - days.index("2015-08-17"), days.index("2015-11-02") - days.index("2015-08-25"), len(shanghai), len(sp500)),
    }
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
