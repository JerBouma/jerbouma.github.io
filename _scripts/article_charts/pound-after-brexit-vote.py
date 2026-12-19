"""The charts of /articles/pound-after-brexit-vote.

Writes assets/data/article-charts/pound-after-brexit-vote.json and nothing else.
The exchange rates, policy rate, gilt yield, consumer prices and trade figures come through the
Finance Toolkit without an API key. The FTSE 100 and FTSE 250 need a FinancialModelingPrep key
in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/pound-after-brexit-vote.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "pound-after-brexit-vote"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY") or os.environ["FINANCIAL_MODELING_PREP_API_KEY"]

BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
BOE_YIELD_SOURCE = "Bank of England, 10-year nominal par yield"
ONS_CPI_SOURCE = "Office for National Statistics, consumer price index"
GMD_SOURCE = "Global Macro Database, exports, imports and current account"
FTSE_SOURCE = "FTSE Russell index levels via FinancialModelingPrep"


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


def text_index(frame, country="United Kingdom"):
    series = frame[country].dropna()
    series.index = series.index.astype(str)
    return series


def move_significance(series, name):
    """The Finance Toolkit's move significance of one daily series, with dates as text."""
    data = series.to_frame(name)
    data.index = pd.to_datetime(data.index)
    result = Econometrics(data=data, rounding=6).get_move_significance()
    result.columns = result.columns.get_level_values(0)
    result.index = result.index.astype(str)
    return result


def after(series, last_quote, days):
    """A series over the trading days after last_quote, with that quote at 100."""
    start = series.index.get_loc(last_quote)
    window = series.iloc[start : start + days + 1]
    return (window / window.iloc[0] * 100).reset_index(drop=True)


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1953-01-01", end_date="2022-12-31")

    # 1. dollars and euros per pound
    rates = economics.get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    dollars = (1 / rates["United Kingdom"]).dropna()
    euros = (rates["Euro Area"] / rates["United Kingdom"]).dropna()
    # the same rate up to the end of 2025, for where the pound stands
    recent = Economics(start_date="1953-01-01", end_date="2025-12-31").get_exchange_rates(period="daily")
    recent.index = recent.index.astype(str)
    dollars_to_2025 = (1 / recent["United Kingdom"]).dropna()
    out["bx-pound"] = {
        "type": "tabs",
        "title": "US dollars and euros for one pound sterling",
        "subtitle": "Dollars per pound, daily, 2 January 2015 to 29 December 2017 and to 31 December 2025; the same from 1 June to 29 July 2016; and euros per pound, daily, 2 January 2015 to 29 December 2017",
        "note": [
            "The BIS publishes each currency against the US dollar, one figure per day. Dollars per pound is the inverse of its rate of pounds per dollar, and euros per pound is its rate of euros per dollar divided by its rate of pounds per dollar.",
            "The referendum was held on Thursday 23 June 2016 and the result became known in the night after, so the first quote that holds it is that of 24 June. Moves within a day are not in the series, such as the fall of a few minutes in Asian trading on 7 October 2016.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("2015 to 2017", chart("line", "US dollars per pound", dollars.loc["2015-01-02":"2017-12-29"].to_frame("rate"), {"rate": "Dollars per pound"}, "ratio", 4)),
            tab("2015 to 2025", chart("line", "US dollars per pound", dollars_to_2025.loc["2015-01-02":"2025-12-31"].to_frame("rate"), {"rate": "Dollars per pound"}, "ratio", 4)),
            tab("June and July 2016", chart("line", "US dollars per pound", dollars.loc["2016-06-01":"2016-07-29"].to_frame("rate"), {"rate": "Dollars per pound"}, "ratio", 4)),
            tab("Against the euro", chart("line", "Euros per pound", euros.loc["2015-01-02":"2017-12-29"].to_frame("rate"), {"rate": "Euros per pound"}, "ratio", 4)),
        ],
    }

    # 2. the move in units of volatility
    significance = move_significance(dollars, "Dollars per pound")
    change = significance["Return"]
    volatility = dollars.pct_change().rolling(252).std().shift(1)
    moves = pd.DataFrame({"change": change, "volatility": volatility})
    out["bx-move"] = {
        "type": "tabs",
        "title": "Daily change of the pound against the US dollar and its volatility",
        "subtitle": "Change of the dollar value of a pound on the previous day, 2 January 2008 to 29 December 2017; and the standard deviation of the 252 daily changes before each day",
        "note": [
            "A negative change is a pound that buys fewer dollars than the day before. The volatility of a day is the standard deviation of the 252 daily changes before it, so the day itself is not in it.",
            "On 24 June 2016 the pound fell 7.8% with a volatility of 0.60% a day, which makes the move 13.1 times the volatility. The three days in the six trading days before the vote on which the pound rose more than 1% are in that volatility.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("Daily change", chart("bar", "Daily change of the pound against the dollar", moves.loc["2008-01-02":"2017-12-29"], {"change": "Daily change"}, "percent", 5)),
            tab("Volatility", chart("line", "Volatility of the daily changes over the 252 days before", moves.loc["2008-01-02":"2017-12-29"], {"volatility": "Daily volatility"}, "percent", 6)),
        ],
    }

    # 3. the FTSE 100 in pounds and in dollars, and the FTSE 250
    toolkit = Toolkit(["^FTSE", "^FTMC"], api_key=API_KEY, start_date="2015-01-01", end_date="2017-12-31", benchmark_ticker=None, convert_currency=False)
    close = toolkit.get_historical_data()["Close"]
    close.index = close.index.astype(str)
    shares = pd.DataFrame({"ftse100": close["^FTSE"], "ftse250": close["^FTMC"], "dollars": dollars}).dropna()
    shares["ftse100_usd"] = shares["ftse100"] * shares["dollars"]
    shares["ftse250_usd"] = shares["ftse250"] * shares["dollars"]
    indexed = shares / shares.loc["2016-06-23"] * 100
    out["bx-ftse"] = {
        "type": "tabs",
        "title": "FTSE 100 and FTSE 250 in pounds and in US dollars",
        "subtitle": "Index levels at the close, daily, 4 January 2016 to 29 December 2017, 23 June 2016 = 100; in pounds and converted to dollars at the rate of the day",
        "note": [
            "The lines are price indices without dividends. The dollar line is the index level multiplied by the BIS rate of dollars per pound of the same day, which is what an unhedged dollar investor saw.",
            "The FTSE 100 holds the 100 largest companies listed in London, many of which earn most of their revenue outside the United Kingdom. The FTSE 250 holds the 250 companies after those, which sell more at home.",
        ],
        "source": f"{FTSE_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("FTSE 100", chart("line", "FTSE 100 in pounds and in dollars", indexed.loc["2016-01-04":"2017-12-29"], {"ftse100": "In pounds", "ftse100_usd": "In dollars"}, "number", 1)),
            tab("FTSE 250", chart("line", "FTSE 250 in pounds and in dollars", indexed.loc["2016-01-04":"2017-12-29"], {"ftse250": "In pounds", "ftse250_usd": "In dollars"}, "number", 1)),
        ],
    }

    # 4. consumer prices, Bank Rate and the 10-year gilt yield
    cpi = text_index(economics.get_consumer_price_index(countries="United Kingdom"))
    inflation = cpi.pct_change(12)
    policy = text_index(economics.get_central_bank_policy_rate(period="daily"))
    gilt = text_index(economics.get_long_term_interest_rate(countries="United Kingdom", period="daily"))
    rate_pair = pd.DataFrame({"policy": policy, "gilt": gilt}).loc["2015-01-02":"2018-12-31"].dropna()
    out["bx-prices"] = {
        "type": "tabs",
        "title": "Consumer price inflation, Bank Rate and the 10-year gilt yield in the United Kingdom",
        "subtitle": "Change in the consumer price index on the same month a year before, January 2015 to December 2019; and Bank Rate and the yield on 10-year gilts, daily, 2 January 2015 to 31 December 2018",
        "note": [
            "Inflation is the change in the consumer price index of the Office for National Statistics on the same month a year before. The index is published to one decimal, so a rate computed from it can differ by 0.1 percentage point from the published one. The Bank of England's target is 2%.",
            "Bank Rate was 0.5% from 5 March 2009, 0.25% from 4 August 2016 and 0.5% again from 2 November 2017. The 10-year yield is the Bank of England's nominal par yield.",
        ],
        "source": f"{ONS_CPI_SOURCE}; {BIS_RATE_SOURCE}; {BOE_YIELD_SOURCE}",
        "tabs": [
            tab("Consumer prices", chart("line", "Change in consumer prices on a year before", inflation.loc["2015-01":"2019-12"].to_frame("inflation"), {"inflation": "Inflation"}, "percent", 4)),
            tab("Bank Rate and gilt yield", chart("line", "Bank Rate and the 10-year gilt yield", rate_pair, {"gilt": "10-year gilt yield", "policy": "Bank Rate"}, "percent", 4)),
        ],
    }

    # 5. exports, imports and the current account
    exports = text_index(economics.get_exports_to_gdp_ratio(countries="United Kingdom"))
    imports = text_index(economics.get_imports_to_gdp_ratio(countries="United Kingdom"))
    current_account = text_index(economics.get_current_account_balance_to_gdp_ratio(countries="United Kingdom"))
    trade = pd.DataFrame({"exports": exports, "imports": imports, "current_account": current_account}).loc["2010":"2019"]
    trade["gap"] = trade["exports"] - trade["imports"]
    out["bx-trade"] = {
        "type": "tabs",
        "title": "Exports, imports and the current account of the United Kingdom",
        "subtitle": "Exports and imports of goods and services as a share of GDP, yearly, 2010 to 2019; and the current account balance as a share of GDP",
        "note": [
            "Exports, imports and GDP are all in pounds at the prices of the year, so a weaker pound raises both shares when prices in pounds go up, without any change in the volume traded.",
            "The current account is the balance of trade plus the income earned on investments abroad minus that paid to foreign investors, plus transfers. Income earned in foreign currency is worth more in pounds after a fall of the pound.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Exports and imports", chart("line", "Exports and imports as a share of GDP", trade, {"exports": "Exports", "imports": "Imports"}, "percent", 4)),
            tab("Current account", chart("bar", "Current account balance as a share of GDP", trade, {"current_account": "Current account"}, "percent", 4)),
        ],
    }

    # 6. then and now: the pound and the gilt yield after 23 September 2022
    days = 67
    pound_after = pd.DataFrame({"2016": after(dollars, "2016-06-23", days), "2022": after(dollars, "2022-09-22", days)})
    gilt_2016 = gilt.iloc[gilt.index.get_loc("2016-06-23") : gilt.index.get_loc("2016-06-23") + days + 1].reset_index(drop=True)
    gilt_2022 = gilt.iloc[gilt.index.get_loc("2022-09-22") : gilt.index.get_loc("2022-09-22") + days + 1].reset_index(drop=True)
    gilt_after = pd.DataFrame({"2016": gilt_2016 - gilt_2016.iloc[0], "2022": gilt_2022 - gilt_2022.iloc[0]})
    out["bx-then-now"] = {
        "type": "tabs",
        "title": "The pound and the 10-year gilt yield after 23 June 2016 and after 22 September 2022",
        "subtitle": f"Dollars per pound over the {days} trading days after each date, last quote before the fall = 100; and the change of the 10-year gilt yield over the same days",
        "note": [
            "Day 0 is 23 June 2016, the day of the referendum, and 22 September 2022, the day before the fiscal statement of 23 September 2022. Day 67 is 26 September 2016 and 27 December 2022 in the exchange rate series.",
            "The yield is shown as its change since day 0, so 0.01 is a rise of one percentage point. It was 1.48% on 23 June 2016 and 3.63% on 22 September 2022. The gilt series counts its own trading days, so its day 67 is 27 September 2016 and 28 December 2022.",
        ],
        "source": f"{BIS_FX_SOURCE}; {BOE_YIELD_SOURCE}",
        "tabs": [
            tab("Pound", chart("line", "Dollars per pound, last quote before the fall = 100", pound_after, {"2016": "After 23 June 2016", "2022": "After 22 September 2022"}, "number", 1, xname="Trading days after")),
            tab("10-year gilt yield", chart("line", "Change of the 10-year gilt yield", gilt_after, {"2016": "After 23 June 2016", "2022": "After 22 September 2022"}, "percent", 4, xname="Trading days after")),
        ],
    }

    # the numbers the text uses
    floating = change.loc["1972-06-23":"2022-12-30"]
    euro_change = euros.pct_change()
    multiple = significance["Volatility Multiple"]
    window = change.loc[:"2016-06-23"].tail(252)
    usd_idx = indexed
    facts = {
        "series start, n changes before 24 Jun 2016": (dollars.index[0], int(change.loc[:"2016-06-23"].notna().sum())),
        "dollars per pound": {d: round(dollars[d], 4) for d in ("2015-06-18", "2015-12-31", "2016-02-29", "2016-06-16", "2016-06-22", "2016-06-23", "2016-06-24", "2016-06-27", "2016-07-06", "2016-08-04", "2016-10-06", "2016-10-07", "2016-10-11", "2016-12-30", "2017-01-16", "2017-03-29", "2017-12-29")},
        "2016 high/low before vote": (dollars.loc["2016-01-01":"2016-06-23"].idxmax(), dollars.loc["2016-01-01":"2016-06-23"].idxmin(), dollars.loc["2016-01-01":"2016-06-23"].min()),
        "low 2015-2017": (dollars.loc["2015-01-01":"2017-12-29"].idxmin(), dollars.loc["2015-01-01":"2017-12-29"].min()),
        "fall 23 Jun to 27 Jun, 6 Jul, 16 Jan 2017, 29 Dec 2017": tuple(dollars[d] / dollars["2016-06-23"] - 1 for d in ("2016-06-27", "2016-07-06", "2017-01-16", "2017-12-29")),
        "trading days 23 Jun 2016 to 16 Jan 2017": dollars.index.get_loc("2017-01-16") - dollars.index.get_loc("2016-06-23"),
        "last day below 27 Jun level before it": dollars.loc[:"2016-06-23"][dollars.loc[:"2016-06-23"] <= dollars["2016-06-27"]].index[-1],
        "last day below 16 Jan 2017 level before it": (dollars.loc[:"2017-01-13"][dollars.loc[:"2017-01-13"] <= dollars["2017-01-16"]].index[-1],),
        "low 1985": (dollars.loc["1984-01-01":"1986-12-31"].idxmin(), dollars.loc["1984-01-01":"1986-12-31"].min()),
        "days above 23 Jun level to end 2022": int((dollars.loc["2016-06-24":"2022-12-30"] >= dollars["2016-06-23"]).sum()),
        "max after vote to end 2022": (dollars.loc["2016-06-24":"2022-12-30"].idxmax(), dollars.loc["2016-06-24":"2022-12-30"].max()),
        "euros per pound": {d: round(euros[d], 4) for d in ("2015-12-31", "2016-06-23", "2016-06-24", "2016-06-27", "2016-12-30", "2017-08-29", "2017-12-29")},
        "euro low 2016-2017": (euros.loc["2016-06-24":"2017-12-29"].idxmin(), euros.loc["2016-06-24":"2017-12-29"].min(), euros.loc["2016-06-24":"2017-12-29"].min() / euros["2016-06-23"] - 1),
        "euro change 24 Jun, 29 Dec 2017": (euro_change["2016-06-24"], euros["2017-12-29"] / euros["2016-06-23"] - 1),
        "significance 24 Jun": significance.loc["2016-06-24"].to_dict(),
        "significance 27 Jun": significance.loc["2016-06-27"].to_dict(),
        "volatility on days": {d: volatility[d] for d in ("2015-06-23", "2016-06-01", "2016-06-24", "2016-06-27", "2017-06-23", "2017-12-29", "2008-12-31", "2009-06-30")},
        "volatility max 2008-2017": (volatility.loc["2008-01-01":"2017-12-31"].idxmax(), volatility.loc["2008-01-01":"2017-12-31"].max()),
        "largest falls whole series": change.nsmallest(6).to_dict(),
        "largest falls floating": floating.nsmallest(5).to_dict(),
        "largest abs multiples whole series": multiple.abs().nlargest(8).to_dict(),
        "largest abs multiples from 1973": multiple.loc["1973-01-01":].abs().nlargest(5).to_dict(),
        "window before vote: largest fall, largest rise, days above 1%": (window.min(), window.idxmin(), window.max(), window.idxmax(), int((window.abs() > 0.01).sum())),
        "changes 15-23 June": change.loc["2016-06-15":"2016-06-23"].to_dict(),
        "move against volatility of 1 June 2016": change["2016-06-24"] / volatility["2016-06-01"],
        "two-day fall": dollars["2016-06-27"] / dollars["2016-06-23"] - 1,
        "ftse levels": close.loc[["2016-06-23", "2016-06-24", "2016-06-27", "2016-06-29", "2016-06-30", "2016-12-30", "2017-12-29"]].to_dict(),
        "ftse index": usd_idx.loc[["2016-06-24", "2016-06-27", "2016-06-28", "2016-06-29", "2016-06-30", "2016-07-06", "2016-08-04", "2016-10-11", "2016-12-30", "2017-01-16", "2017-06-23", "2017-12-29"]].round(1).to_dict(),
        "ftse100 first close above 100 in pounds": usd_idx.loc["2016-06-24":][usd_idx.loc["2016-06-24":, "ftse100"] >= 100].index[0],
        "ftse250 first close above 100 in pounds": usd_idx.loc["2016-06-24":][usd_idx.loc["2016-06-24":, "ftse250"] >= 100].index[0],
        "ftse100 usd first close above 100": usd_idx.loc["2016-06-24":][usd_idx.loc["2016-06-24":, "ftse100_usd"] >= 100].index[:1].tolist(),
        "ftse250 usd first close above 100": usd_idx.loc["2016-06-24":][usd_idx.loc["2016-06-24":, "ftse250_usd"] >= 100].index[:1].tolist(),
        "ftse usd min": (usd_idx.loc["2016-06-24":, "ftse100_usd"].idxmin(), usd_idx.loc["2016-06-24":, "ftse100_usd"].min(), usd_idx.loc["2016-06-24":, "ftse250_usd"].idxmin(), usd_idx.loc["2016-06-24":, "ftse250_usd"].min()),
        "ftse100 record before vote (2015-2016 max)": (close["^FTSE"].loc[:"2016-06-23"].idxmax(), close["^FTSE"].loc[:"2016-06-23"].max(), close["^FTSE"].loc["2016-06-24":][close["^FTSE"].loc["2016-06-24":] > close["^FTSE"].loc[:"2016-06-23"].max()].index[:1].tolist()),
        "correlation of daily changes pound vs ftse100, 24 Jun 2016 to 30 Dec 2016 and year before": (shares["ftse100"].pct_change().loc["2016-06-24":"2016-12-30"].corr(shares["dollars"].pct_change().loc["2016-06-24":"2016-12-30"]), shares["ftse100"].pct_change().loc["2015-06-24":"2016-06-23"].corr(shares["dollars"].pct_change().loc["2015-06-24":"2016-06-23"])),
        "inflation": inflation.loc[["2015-12", "2016-06", "2016-12", "2017-02", "2017-06", "2017-11", "2017-12", "2018-12", "2019-12"]].round(4).to_dict(),
        "inflation max": (inflation.loc["2015-01":"2019-12"].idxmax(), inflation.loc["2015-01":"2019-12"].max()),
        "inflation months at or above 2%": [m for m in inflation.loc["2016-06":"2019-12"].index if inflation[m] >= 0.02][:1] + [m for m in inflation.loc["2016-06":"2019-12"].index if inflation[m] >= 0.02][-1:] + [sum(inflation.loc["2016-06":"2019-12"] >= 0.02)],
        "inflation months above 2.5%": int((inflation.loc["2016-06":"2019-12"] > 0.025).sum()),
        "cpi rise June 2016 to June 2018": cpi["2018-06"] / cpi["2016-06"] - 1,
        "cpi rise June 2014 to June 2016": cpi["2016-06"] / cpi["2014-06"] - 1,
        "policy steps": policy[policy.diff() != 0].loc["2009-01-01":"2018-12-31"].to_dict(),
        "gilt": {d: gilt[d] for d in ("2015-12-31", "2016-06-23", "2016-06-24", "2016-06-30", "2016-08-03", "2016-08-04", "2016-12-30", "2017-12-29", "2022-09-22", "2022-09-23", "2022-09-27", "2022-10-10", "2022-10-14", "2022-12-28")},
        "gilt min 2016": (gilt.loc["2016-01-01":"2016-12-31"].idxmin(), gilt.loc["2016-01-01":"2016-12-31"].min()),
        "gilt min whole series to 2018": (gilt.loc[:"2018-12-31"].idxmin(), gilt.loc[:"2018-12-31"].min()),
        "gilt max sep-dec 2022": (gilt.loc["2022-09-22":"2022-12-30"].idxmax(), gilt.loc["2022-09-22":"2022-12-30"].max()),
        "trade": trade.round(4).to_dict(),
        "pound 2022": {d: round(dollars[d], 4) for d in ("2022-09-22", "2022-09-23", "2022-09-26", "2022-09-28", "2022-10-04", "2022-10-14", "2022-10-24", "2022-12-30")},
        "pound 2022 changes": (change["2022-09-23"], change["2022-09-26"], dollars["2022-09-28"] / dollars["2022-09-22"] - 1, dollars["2022-12-30"] / dollars["2022-09-22"] - 1),
        "significance 23, 26 Sep 2022": (significance.loc["2022-09-23"].to_dict(), significance.loc["2022-09-26"].to_dict()),
        "pound 2022 first day back above 22 Sep": dollars.loc["2022-09-23":][dollars.loc["2022-09-23":] >= dollars["2022-09-22"]].index[0],
        "trading days to it": dollars.index.get_loc(dollars.loc["2022-09-23":][dollars.loc["2022-09-23":] >= dollars["2022-09-22"]].index[0]) - dollars.index.get_loc("2022-09-22"),
        "low before 28 Sep 2022 in whole series": (dollars.idxmin(), dollars.min(), dollars.loc[:"2022-09-27"][dollars.loc[:"2022-09-27"] <= dollars["2022-09-28"]].index[-1:].tolist()),
        "pound after table": pound_after.iloc[[1, 2, 4, 9, 20, 30, 40, 67]].round(1).to_dict(),
        "pound after 2016 min within 67": (pound_after["2016"].idxmin(), pound_after["2016"].min()),
        "gilt after": gilt_after.iloc[[1, 2, 3, 10, 12, 20, 30, 67]].round(4).to_dict(),
        "gilt after extremes": (gilt_after["2016"].idxmin(), gilt_after["2016"].min(), gilt_after["2022"].idxmax(), gilt_after["2022"].max()),
        "day 67 dates": (dollars.index[dollars.index.get_loc("2016-06-23") + days], dollars.index[dollars.index.get_loc("2022-09-22") + days], gilt.index[gilt.index.get_loc("2016-06-23") + days], gilt.index[gilt.index.get_loc("2022-09-22") + days]),
        "brent": economics.get_commodity_prices().pipe(lambda c: c.set_axis(c.index.astype(str)))["Crude oil Brent"].loc[["2016-06", "2017-11"]].to_dict(),
        "pound to 2025: last, change on 23 Jun 2016, highest after the vote": (dollars_to_2025.index[-1], dollars_to_2025.iloc[-1], dollars_to_2025.iloc[-1] / dollars_to_2025["2016-06-23"] - 1, dollars_to_2025.loc["2016-06-24":].idxmax(), dollars_to_2025.loc["2016-06-24":].max()),
        "policy 2022": policy[policy.diff() != 0].loc["2022-06-01":"2022-12-31"].to_dict(),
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
