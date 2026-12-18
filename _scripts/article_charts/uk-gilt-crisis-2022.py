"""The charts of /articles/uk-gilt-crisis-2022.

Writes assets/data/article-charts/uk-gilt-crisis-2022.json and nothing else. Every series
(Bank of England yield curves, daily 10-year yields of the issuers, BIS exchange rates and policy
rates) comes through the Finance Toolkit without an API key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/uk-gilt-crisis-2022.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics, FixedIncome

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "uk-gilt-crisis-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE_CURVE_SOURCE = "Bank of England, yield curve estimates"
ISSUER_SOURCE = "Bank of England, U.S. Department of the Treasury and European Central Bank, daily 10-year yields"
BIS_FX_SOURCE = "Bank for International Settlements, bilateral exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"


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
    out = {}
    fixedincome = FixedIncome(start_date="1985-01-01", end_date="2025-12-31")
    economics = Economics(start_date="1971-01-01", end_date="2025-12-31")

    # the Bank of England's spot curves: gilts, index-linked gilts and overnight index swaps
    nominal = fixedincome.get_bank_of_england_yield_curve()
    nominal.index = nominal.index.astype(str)
    swaps = fixedincome.get_bank_of_england_yield_curve(curve="ois")
    swaps.index = swaps.index.astype(str)
    real = economics.get_real_yield_curve(countries="United Kingdom")["United Kingdom"]
    real.index = real.index.astype(str)
    # the 20-year yield and its daily changes; a change across a hole in the history is left out
    twenty = nominal["20Y"].dropna()
    days_apart = pd.Series(pd.to_datetime(twenty.index), index=twenty.index).diff().dt.days
    change = twenty.diff()[days_apart <= 7]

    # 1. gilt yields in the autumn of 2022, and the 10-year yield against two other markets
    gilts = nominal[["30Y", "20Y", "10Y"]].loc["2022-08-01":"2022-11-30"].dropna()
    ten_year = economics.get_long_term_interest_rate(period="daily")[["United Kingdom", "United States", "Euro Area"]]
    ten_year.index = ten_year.index.astype(str)
    markets = ten_year.loc["2022-08-01":"2022-11-30"]
    out["gilt-yields"] = {
        "type": "tabs",
        "title": "Gilt yields, and 10-year government bond yields in three markets",
        "subtitle": "30-year, 20-year and 10-year spot yields of UK government bonds, daily, 1 August to 30 November 2022; and 10-year yields of the United Kingdom, the United States and the euro area over the same days",
        "note": [
            "The first tab shows the Bank of England's fitted curve of gilt yields: the zero-coupon rate for a payment in 10, 20 and 30 years, continuously compounded. Yields quoted for a single gilt in the market are a few hundredths of a point higher.",
            "The second tab uses the 10-year yields the issuers publish themselves: par yields for the United Kingdom and the United States, and the 10-year rate of the European Central Bank's curve of all euro area government bonds. A day without a value is a public holiday in that market.",
        ],
        "source": f"{BOE_CURVE_SOURCE}; {ISSUER_SOURCE}",
        "tabs": [
            tab("Gilts", chart("line", "30-year, 20-year and 10-year gilt yields", gilts, {"30Y": "30-year", "20Y": "20-year", "10Y": "10-year"}, "percent", 4)),
            tab("Three markets", chart("line", "10-year government bond yields", markets, {"United Kingdom": "United Kingdom", "United States": "United States", "Euro Area": "Euro area"}, "percent", 4)),
        ],
    }

    # 2. each day's move of the 20-year yield against the volatility of the year before
    econometrics = Econometrics(data=twenty.loc["2020-01-02":"2022-12-30"].to_frame("20-year gilt yield"), changes="difference")
    significance = econometrics.get_move_significance()
    significance.index = significance.index.astype(str)
    multiple = significance["Volatility Multiple"]["20-year gilt yield"].astype(float)
    autumn = pd.DataFrame({"multiple": multiple, "change": change}).loc["2022-09-01":"2022-10-31"]
    by_year = change.abs().groupby(change.index.str[:4]).max().loc["1985":"2024"]
    out["gilt-moves"] = {
        "type": "tabs",
        "title": "Daily moves of the 20-year gilt yield",
        "subtitle": "Daily change of the 20-year spot yield divided by the standard deviation of the 252 daily changes before it, 1 September to 31 October 2022; and the largest daily change of each year in percentage points, rise or fall, 1985 to 2024",
        "note": [
            "A bar of 3 means the yield rose three times as much that day as on an ordinary day of the year before, where ordinary is one standard deviation of the 252 earlier daily changes. The day itself is not part of its own yardstick.",
            "A multiple is a way to compare days. It can't be read as a probability, because yield changes have many more large days than a normal distribution allows for.",
            "The Bank of England's 20-year history has two holes, in 1985 to 1986 and 1991 to 1992, when no gilt was long enough to fit the curve that far. The change across a hole is left out of the second tab.",
        ],
        "source": BOE_CURVE_SOURCE,
        "tabs": [
            tab("In units of volatility", chart("bar", "Daily change of the 20-year gilt yield, in units of its volatility", autumn, {"multiple": "Change in units of volatility"}, "number", 1)),
            tab("Largest of each year", chart("bar", "Largest daily change of the 20-year gilt yield in each year", by_year.to_frame("largest"), {"largest": "Largest daily change, percentage points"}, "percent", 4)),
        ],
    }

    # 3. the 20-year yield split into its real part and the inflation it implies
    split = pd.DataFrame({"nominal": nominal["20Y"], "real": real["20Y"]}).dropna()
    split["inflation"] = split["nominal"] - split["real"]
    split_autumn = split.loc["2022-08-01":"2022-11-30"]
    out["gilt-real"] = {
        "type": "tabs",
        "title": "20-year yields of conventional and index-linked gilts",
        "subtitle": "20-year spot yields of conventional gilts (nominal) and index-linked gilts (real), daily, 1 August to 30 November 2022; and the nominal yield minus the real yield, in percentage points",
        "note": [
            "An index-linked gilt pays a return on top of the Retail Prices Index, so its yield is a yield after inflation. The gap with a conventional gilt of the same maturity is the inflation at which both pay the same, and it also holds whatever investors pay for the inflation protection itself.",
            "Between 21 and 27 September 2022 the real yield rose 1.70 percentage points and the nominal yield 1.17 points, so the gap fell 0.53 points in four trading days.",
        ],
        "source": BOE_CURVE_SOURCE,
        "tabs": [
            tab("Yields", chart("line", "20-year nominal and real gilt yields", split_autumn, {"nominal": "Conventional (nominal)", "real": "Index-linked (real)"}, "percent", 4)),
            tab("Gap", chart("line", "20-year nominal yield minus real yield", split_autumn, {"inflation": "Nominal minus real"}, "percent", 4)),
        ],
    }

    # 4. the pound against the dollar and the euro
    rates = economics.get_exchange_rates(period="daily")[["United Kingdom", "Euro Area"]]
    rates.index = rates.index.astype(str)
    dollars = (1 / rates["United Kingdom"]).dropna()
    euros = (rates["Euro Area"] / rates["United Kingdom"]).dropna()
    pound_2022 = dollars.loc["2022-01-03":"2022-12-30"]
    both = pd.DataFrame({"dollar": dollars, "euro": euros}).loc["2022-09-01":"2022-10-31"].dropna()
    both = both / both.loc["2022-09-21"] * 100
    out["gilt-pound"] = {
        "type": "tabs",
        "title": "The pound against the dollar and the euro",
        "subtitle": "US dollars per pound, daily, 3 January to 30 December 2022; and the pound in dollars and in euros, daily, 1 September to 31 October 2022, 21 September 2022 = 100",
        "note": [
            "The Bank for International Settlements publishes one reference rate per day, so the chart doesn't show the lowest price traded within a day. In early Asian trading on Monday 26 September 2022 the pound briefly changed hands below $1.04.",
            "The euro series is the dollar rate of the pound divided by the dollar rate of the euro on the same day.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("Dollars per pound", chart("line", "US dollars per pound", pound_2022.to_frame("dollar"), {"dollar": "US dollars per pound"}, "ratio", 4)),
            tab("Dollar and euro", chart("line", "The pound in dollars and in euros", both, {"dollar": "In US dollars", "euro": "In euros"}, "number", 1)),
        ],
    }

    # 5. Bank Rate and what the swap market expected of it
    policy = economics.get_central_bank_policy_rate(period="daily")["United Kingdom"].dropna()
    policy.index = policy.index.astype(str)
    expected = pd.DataFrame({"swap": swaps["2Y"], "bank rate": policy}).loc["2022-08-01":"2022-12-30"].dropna()
    out["gilt-bank-rate"] = {
        "type": "line",
        "title": "Bank Rate and the two-year swap rate",
        "subtitle": "Bank Rate and the two-year overnight index swap rate on SONIA, daily, 1 August to 30 December 2022",
        "note": [
            "An overnight index swap exchanges a fixed rate for the overnight rate SONIA, which stays close to Bank Rate. The two-year swap rate is therefore roughly the average Bank Rate the market expects over the next two years.",
            "The swap rate is the Bank of England's fitted two-year spot rate, continuously compounded.",
        ],
        "source": f"{BOE_CURVE_SOURCE}; {BIS_RATE_SOURCE}",
        "x": list(expected.index),
        "series": [{"name": "Two-year swap rate", "data": values(expected["swap"])}, {"name": "Bank Rate", "data": values(expected["bank rate"])}],
        "format": "percent",
    }

    # 6. then and now: the 20-year yield to December 2025
    later = pd.DataFrame({"level": twenty, "change": change}).loc["2022-01-04":"2025-12-31"]
    out["gilt-then-now"] = {
        "type": "tabs",
        "title": "The 20-year gilt yield and its daily changes",
        "subtitle": "20-year spot yield of UK government bonds, daily, 4 January 2022 to 31 December 2025; and its change from one trading day to the next, in percentage points",
        "note": [
            "Both tabs use the Bank of England's fitted 20-year zero-coupon rate, continuously compounded.",
        ],
        "source": BOE_CURVE_SOURCE,
        "tabs": [
            tab("Yield", chart("line", "20-year gilt yield", later, {"level": "20-year gilt yield"}, "percent", 4)),
            tab("Daily changes", chart("bar", "Daily change of the 20-year gilt yield", later, {"change": "Daily change, percentage points"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    pd.set_option("display.width", 250)
    full = Econometrics(data=twenty.to_frame("x"), changes="difference").get_move_significance()
    full.index = full.index.astype(str)
    full_multiple = full["Volatility Multiple"]["x"].astype(float)[days_apart <= 7]
    before = change.loc[:"2022-09-22"]
    four_day = twenty.diff(4)[pd.Series(pd.to_datetime(twenty.index), index=twenty.index).diff(4).dt.days <= 10]
    thirty = nominal["30Y"].dropna()
    h1_2025 = change.loc["2025-01-02":"2025-06-30"]
    uk10 = ten_year["United Kingdom"].dropna()
    peak_2022 = twenty.loc["2022-01-04":"2022-12-30"].max()
    facts = {
        "20y first date": (twenty.index[0], len(twenty)),
        "20y 20 Sep..30 Sep": twenty.loc["2022-09-20":"2022-09-30"].to_dict(),
        "30y 20 Sep..30 Sep": thirty.loc["2022-09-20":"2022-09-30"].to_dict(),
        "30y changes": thirty.diff().loc["2022-09-22":"2022-09-28"].round(4).to_dict(),
        "10y spot": nominal["10Y"].loc["2022-09-20":"2022-09-30"].to_dict(),
        "20y rise 21->27 Sep": twenty["2022-09-27"] - twenty["2022-09-21"],
        "20y changes sep-oct": change.loc["2022-09-20":"2022-10-28"].round(4).to_dict(),
        "largest rise before 23 Sep 2022": (before.idxmax(), before.max()),
        "largest fall before 23 Sep 2022": (before.idxmin(), before.min()),
        "largest rises": change.nlargest(6).round(4).to_dict(),
        "largest falls": change.nsmallest(6).round(4).to_dict(),
        "multiples (chart)": multiple.loc["2022-09-20":"2022-10-20"].round(1).to_dict(),
        "multiples equal to full history": bool((multiple.loc["2022-09-01":"2022-10-31"] - full_multiple.loc["2022-09-01":"2022-10-31"]).abs().max() < 1e-9),
        "largest multiples full": (full_multiple.nlargest(5).round(1).to_dict(), full_multiple.nsmallest(5).round(1).to_dict()),
        "largest 4-day rises": four_day.nlargest(3).round(4).to_dict(),
        "largest 4-day rise before": (four_day.loc[:"2022-09-22"].idxmax(), four_day.loc[:"2022-09-22"].max()),
        "vol on 28 Sep (pp)": change["2022-09-28"] / multiple["2022-09-28"],
        "days above 3 vol sep-oct": autumn[autumn["multiple"].abs() >= 3].round(4).to_dict("index"),
        "by year top": by_year.nlargest(6).to_dict(),
        "by year median": by_year.median(),
        "by year below 0.25": int((by_year < 0.0025).sum()), "years": len(by_year),
        "20y highest before 27 Sep 2022": twenty.loc[:"2022-09-26"][twenty.loc[:"2022-09-26"] >= twenty["2022-09-27"]].tail(1).to_dict(),
        "20y back at or below 21 Sep": twenty.loc["2022-10-13":][twenty.loc["2022-10-13":] <= twenty["2022-09-21"]].head(1).to_dict(),
        "20y back at or below 22 Sep": twenty.loc["2022-10-13":][twenty.loc["2022-10-13":] <= twenty["2022-09-22"]].head(1).to_dict(),
        "20y Oct": twenty.loc["2022-10-07":"2022-11-30"].to_dict(),
        "20y peak 2022": (twenty.loc["2022-01-04":"2022-12-30"].idxmax(), peak_2022),
        "20y 4 Jan, 1 Aug, 30 Nov, 30 Dec 2022": (twenty["2022-01-04"], twenty["2022-08-01"], twenty["2022-11-30"], twenty["2022-12-30"]),
        "markets": markets.loc[["2022-09-21", "2022-09-22", "2022-09-27", "2022-09-28"]].to_dict("index"),
        "markets change 21->27": (markets.loc["2022-09-27"] - markets.loc["2022-09-21"]).round(4).to_dict(),
        "uk10 highest since": uk10.loc[:"2022-09-26"][uk10.loc[:"2022-09-26"] >= uk10["2022-09-27"]].tail(1).to_dict(),
        "split": split.loc["2022-09-20":"2022-10-17"].round(4).to_dict("index"),
        "split change 21->27": (split.loc["2022-09-27"] - split.loc["2022-09-21"]).round(4).to_dict(),
        "real 20y 4 Jan, 1 Aug": (real["20Y"]["2022-01-04"], real["20Y"]["2022-08-01"]),
        "real 20y largest rises": real["20Y"].diff().nlargest(4).round(4).to_dict(),
        "real 20y largest rise before": (real["20Y"].diff().loc[:"2022-09-22"].idxmax(), real["20Y"].diff().loc[:"2022-09-22"].max()),
        "real 20y max autumn": (split_autumn["real"].idxmax(), split_autumn["real"].max()),
        "real 20y last positive before": real["20Y"].loc[:"2022-08-31"][real["20Y"].loc[:"2022-08-31"] > 0].tail(1).to_dict(),
        "real 20y last >= 1.56 before": real["20Y"].loc[:"2022-08-31"][real["20Y"].loc[:"2022-08-31"] >= 0.0156].tail(1).to_dict(),
        "inflation gap": (split_autumn["inflation"].loc["2022-09-01":"2022-09-21"].mean(), split_autumn["inflation"].idxmin(), split_autumn["inflation"].min()),
        "pound": pound_2022.loc["2022-09-15":"2022-10-31"].round(4).to_dict(),
        "pound first, last 2022": (pound_2022.index[0], pound_2022.iloc[0], pound_2022.index[-1], pound_2022.iloc[-1]),
        "pound min 2022": (pound_2022.idxmin(), pound_2022.min()),
        "pound lower before": dollars.loc[:"2022-09-27"][dollars.loc[:"2022-09-27"] <= pound_2022.min()].tail(2).to_dict(),
        "pound record low": (dollars.idxmin(), dollars.min(), dollars.index[0]),
        "pound 21->28 Sep": dollars["2022-09-28"] / dollars["2022-09-21"] - 1,
        "pound 3 Jan->21 Sep": dollars["2022-09-21"] / pound_2022.iloc[0] - 1,
        "both": both.loc["2022-09-21":"2022-10-31"].round(1).to_dict("index"),
        "both back at 100": both.loc["2022-09-29":][(both.loc["2022-09-29":] >= 100).all(axis=1)].head(1).round(1).to_dict("index"),
        "expected": expected.loc[["2022-08-01", "2022-09-21", "2022-09-22", "2022-09-23", "2022-09-26", "2022-09-27", "2022-09-28", "2022-10-14", "2022-10-17", "2022-10-31", "2022-11-03", "2022-12-30"]].to_dict("index"),
        "swap max": (expected["swap"].idxmax(), expected["swap"].max()),
        "bank rate steps": policy[policy.diff() != 0].loc["2021-12-01":"2023-12-31"].to_dict(),
        "bank rate max to mid 2025": (policy.loc[:"2025-06-30"].loc["2022-01-01":].max()),
        "20y pass 2022 peak": twenty.loc["2022-10-13":][twenty.loc["2022-10-13":] > peak_2022].head(1).to_dict(),
        "20y Jan 2025 max": (twenty.loc["2025-01-02":"2025-01-31"].idxmax(), twenty.loc["2025-01-02":"2025-01-31"].max()),
        "20y H1 2025 max": (twenty.loc["2025-01-02":"2025-06-30"].idxmax(), twenty.loc["2025-01-02":"2025-06-30"].max()),
        "20y 30 Jun 2025": twenty["2025-06-30"],
        "20y higher before H1 2025 max": twenty.loc[:"2024-12-31"][twenty.loc[:"2024-12-31"] >= twenty.loc["2025-01-02":"2025-06-30"].max()].tail(1).to_dict(),
        "H1 2025 largest moves": (h1_2025.idxmax(), h1_2025.max(), full_multiple[h1_2025.idxmax()], h1_2025.idxmin(), h1_2025.min(), full_multiple[h1_2025.idxmin()]),
        "largest moves 2023-01..2025-06": (change.loc["2023-01-03":"2025-06-30"].nlargest(3).to_dict(), change.loc["2023-01-03":"2025-06-30"].nsmallest(3).to_dict()),
        "days abs change >= 0.25pp, 2023-01..2025-06": int((change.loc["2023-01-03":"2025-06-30"].abs() >= 0.00245).sum()),
        "days abs change >= 0.25pp, 23 Sep-31 Oct 2022": int((change.loc["2022-09-23":"2022-10-31"].abs() >= 0.00245).sum()),
        "trading days": (len(change.loc["2022-09-23":"2022-10-31"]), len(change.loc["2023-01-03":"2025-06-30"])),
        "20y rise 2 Dec 2024 -> Jan 2025 max": (twenty["2024-12-02"], twenty.loc["2025-01-02":"2025-01-31"].max()),
        "trading days 2 Dec 2024 to 14 Jan 2025": len(twenty.loc["2024-12-03":"2025-01-14"]),
        "uk10 2025 max": (uk10.loc["2025-01-02":"2025-06-30"].idxmax(), uk10.loc["2025-01-02":"2025-06-30"].max()),
        "20y Dec 2025": twenty.loc["2025-12-01":"2025-12-31"].round(4).to_dict(),
        "20y 2025 max": (twenty.loc["2025-01-02":"2025-12-31"].idxmax(), twenty.loc["2025-01-02":"2025-12-31"].max()),
        "largest moves 2023-01..2025-12": (change.loc["2023-01-03":"2025-12-31"].nlargest(3).round(4).to_dict(), change.loc["2023-01-03":"2025-12-31"].nsmallest(3).round(4).to_dict()),
        "days abs change >= 0.25pp, 2023-01..2025-12": int((change.loc["2023-01-03":"2025-12-31"].abs() >= 0.00245).sum()),
        "trading days 2023-01..2025-12": len(change.loc["2023-01-03":"2025-12-31"]),
        "bank rate Dec 2025": policy.loc["2025-12-01":"2025-12-31"].iloc[-1],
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
