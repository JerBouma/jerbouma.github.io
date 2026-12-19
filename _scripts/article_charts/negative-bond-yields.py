"""The charts of /articles/negative-bond-yields.

Writes assets/data/article-charts/negative-bond-yields.json and nothing else.
Every series (BIS, ECB, Deutsche Bundesbank, OECD) comes through the Finance Toolkit
without an API key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/negative-bond-yields.py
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

SLUG = "negative-bond-yields"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
ECB_RATE_SOURCE = "European Central Bank, key interest rates"
OECD_RATE_SOURCE = "OECD, long-term interest rates"
OECD_SHORT_SOURCE = "OECD, short-term interest rates"
OECD_CPI_SOURCE = "OECD, consumer price indices"
BUNDESBANK_SOURCE = "Deutsche Bundesbank, term structure of interest rates on listed federal securities"

AGGREGATES = ["Euro Area", "EA20"]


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
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def changes(series) -> dict:
    """The days on which a rate changed."""
    series = series.dropna()
    return series[series.diff() != 0].to_dict()


def charts() -> dict:
    out = {}
    economics = Economics(start_date="2008-01-01", end_date="2025-12-31")
    fixed_income = FixedIncome(start_date="2008-01-01", end_date="2025-12-31")

    # 1. policy rates below zero
    policy = text_index(economics.get_central_bank_policy_rate(period="daily"))
    deposit = text_index(fixed_income.get_european_central_bank_rates())["Deposit"].dropna()
    rates = pd.DataFrame(
        {
            "euro": deposit,
            "switzerland": policy["Switzerland"],
            "japan": policy["Japan"],
            "denmark": policy["Denmark"],
            "sweden": policy["Sweden"],
        }
    )
    rates = rates.loc[rates.index.isin(policy.index)].ffill().loc["2011-01-03":"2024-12-31"]
    out["nby-policy"] = {
        "type": "tabs",
        "title": "Central bank policy rates",
        "subtitle": "Daily, 3 January 2011 to 31 December 2024",
        "note": [
            "The euro area line is the rate on the European Central Bank's deposit facility, what banks receive on money they leave with the central bank overnight. The other four are the policy rates in the BIS dataset: for Denmark the rate on certificates of deposit, for Sweden the repo rate, for Switzerland the middle of the target range for three-month Libor until June 2019 and the policy rate after that.",
            "The Bank of Japan charged -0.1% on part of the banks' balances from 16 February 2016. The BIS series shows that rate from 21 September 2016 and the earlier target of about 0 to 0.1% before it.",
        ],
        "source": f"{ECB_RATE_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("Euro area, Switzerland and Japan", chart("line", "Policy rates of the euro area, Switzerland and Japan", rates, {"euro": "Euro area (deposit facility)", "switzerland": "Switzerland", "japan": "Japan"}, "percent", 4)),
            tab("Denmark and Sweden", chart("line", "Policy rates of Denmark and Sweden", rates, {"denmark": "Denmark", "sweden": "Sweden"}, "percent", 4)),
        ],
    }

    # 2. 10-year yields, the number of countries below zero and the months each spent there
    long_rates = economics.get_long_term_interest_rate()
    three = long_rates[["Germany", "Switzerland", "Japan"]].loc["2010-01":"2022-12"]
    runs = Econometrics(data=three, rounding=4).get_streaks(level=0, runs=True)
    germany_to_2025 = long_rates[["Germany"]].loc["2010-01":"2025-12"]
    long_rates = text_index(long_rates)
    countries = long_rates.drop(columns=AGGREGATES).loc["2014-01":"2022-12"]
    below = countries < 0
    count = below.sum(axis=1)
    months = below.sum().sort_values(ascending=False)
    months = months[months > 0]
    out["nby-yields"] = {
        "type": "tabs",
        "title": "10-year government bond yields below zero",
        "subtitle": "Yields of Germany, Switzerland and Japan, monthly average, January 2010 to December 2022; the number of countries with a 10-year yield below zero in each month, January 2014 to December 2022; the number of months each country spent below zero in those years; and the German yield, January 2010 to December 2025",
        "note": [
            "The yields are monthly averages of the yield on government bonds with about ten years to maturity, so a month counts as below zero when its average is. On single days a yield was negative earlier and later than the monthly figures show.",
            f"The OECD publishes the series for {countries.shape[1]} countries, the euro area aggregates left out. In {int((three['Germany'].round(4) == 0).sum())} month the German average was exactly 0.00% and in {int((three['Japan'].round(4) == 0).sum())} months the Japanese; those are not counted as below zero.",
        ],
        "source": OECD_RATE_SOURCE,
        "tabs": [
            tab("Yields", chart("line", "10-year government bond yields", text_index(three), {"Germany": "Germany", "Switzerland": "Switzerland", "Japan": "Japan"}, "percent", 4)),
            tab("Countries below zero", chart("bar", "Countries with a 10-year yield below zero", count.to_frame("count"), {"count": "Countries"}, "number", 0)),
            tab("Months below zero", chart("bar", "Months with a 10-year yield below zero, 2014 to 2022", months.to_frame("months"), {"months": "Months"}, "number", 0)),
            tab("Germany, 2010 to 2025", chart("line", "German 10-year government bond yield, 2010 to 2025", text_index(germany_to_2025), {"Germany": "Germany"}, "percent", 4)),
        ],
    }

    # 3. the whole German curve
    curve = fixed_income.get_government_bond_yield_curve(countries="Germany")
    curve.columns = curve.columns.get_level_values(-1)
    curve = text_index(curve).dropna(how="all")
    maturities = [int(column[:-1]) for column in curve.columns]
    snapshots = pd.DataFrame(
        {"start": curve.loc["2014-01-02"], "all": curve.loc["2019-08-07"], "low": curve.loc["2020-03-09"]}
    )
    snapshots.index = [f"{m} years" if m > 1 else "1 year" for m in maturities]
    negative_maturities = (curve < 0).sum(axis=1).loc["2011-01-03":"2022-12-30"]
    out["nby-curve"] = {
        "type": "tabs",
        "title": "German government bond yields by maturity",
        "subtitle": "Zero-coupon yields for 1 to 30 years on 2 January 2014, 7 August 2019 and 9 March 2020; and the number of those 30 maturities with a yield below zero, daily, 3 January 2011 to 30 December 2022",
        "note": [
            "The Bundesbank estimates the curve each day from the prices of listed federal bonds, with a Svensson model. The yields are zero-coupon rates, continuously compounded: what a bond with one payment at the end would yield for each maturity.",
            "A fitted curve differs a little from the yield of a single bond, so the first day below zero for a maturity can differ by a few days from the day a benchmark bond closed below zero.",
        ],
        "source": BUNDESBANK_SOURCE,
        "tabs": [
            tab("The curve on three days", chart("line", "German yield curve", snapshots, {"start": "2 January 2014", "all": "7 August 2019", "low": "9 March 2020"}, "percent", 4)),
            tab("Maturities below zero", chart("line", "Maturities of 1 to 30 years with a yield below zero", negative_maturities.to_frame("count"), {"count": "Maturities below zero"}, "number", 0, area=True)),
        ],
    }

    # 4. why hold it: the yield against the deposit rate, and the return of a year
    ten = curve["10Y"]
    nine = curve["9Y"]
    deposit_daily = deposit.reindex(deposit.index.union(ten.index)).ffill().reindex(ten.index)
    against = pd.DataFrame({"yield": ten, "deposit": deposit_daily}).loc["2014-01-02":"2022-12-30"]
    spread = (against["yield"] - against["deposit"])

    dates = pd.to_datetime(ten.index)
    sale_position = dates.searchsorted(dates + pd.DateOffset(years=1))
    valid = sale_position < len(dates)
    buy_price = np.exp(-ten.to_numpy()[valid] * 10)
    sale_price = np.exp(-nine.to_numpy()[sale_position[valid]] * 9)
    one_year = pd.Series(sale_price / buy_price - 1, index=ten.index[valid])
    sale_date = pd.Series(ten.index[sale_position[valid]], index=ten.index[valid])
    one_year_chart = one_year.loc["2014-01-02":"2021-12-30"]
    out["nby-why"] = {
        "type": "tabs",
        "title": "German 10-year yield, the deposit rate and the return of holding the bond for a year",
        "subtitle": "German 10-year zero-coupon yield and the European Central Bank's deposit facility rate, daily, 2 January 2014 to 30 December 2022; and the return over the next year of a 10-year zero-coupon bond bought on each day from 2 January 2014 to 30 December 2021",
        "note": [
            "The one-year return is the price of a 9-year zero-coupon bond a year later divided by the price of a 10-year one on the day of purchase, both from the Bundesbank curve, minus one. A zero-coupon bond pays no interest, so the whole return is the change in its price.",
            "A bond bought at a yield below zero and held to its last day loses that yield each year with certainty. Sold earlier, it gains when yields have fallen and loses more when they have risen.",
        ],
        "source": f"{BUNDESBANK_SOURCE}; {ECB_RATE_SOURCE}",
        "tabs": [
            tab("Yield and deposit rate", chart("line", "German 10-year yield and the deposit facility rate", against, {"yield": "German 10-year yield", "deposit": "Deposit facility rate"}, "percent", 4)),
            tab("Return over the next year", chart("line", "Return over the next year of a 10-year bond, by day of purchase", one_year_chart.to_frame("return"), {"return": "One-year return"}, "percent", 4)),
        ],
    }

    # 5. the end: inflation, and the price of the bond bought at the lowest yield
    cpi = text_index(economics.get_consumer_price_index(countries=["Euro Area", "Switzerland"]))
    inflation = cpi.pct_change(12).loc["2014-01":"2023-12"]

    purchase = "2020-03-09"
    holding = curve.loc[purchase:"2022-12-30"]
    elapsed = (pd.to_datetime(holding.index) - pd.Timestamp(purchase)).days / 365.25
    remaining = 10 - elapsed
    yields_at_remaining = [np.interp(m, maturities, holding.iloc[i].to_numpy()) for i, m in enumerate(remaining)]
    value = pd.Series(np.exp(-np.array(yields_at_remaining) * remaining), index=holding.index)
    value = value / value.iloc[0] * 100
    out["nby-end"] = {
        "type": "tabs",
        "title": "Inflation in the euro area and Switzerland, and the value of a German 10-year bond bought at its lowest yield",
        "subtitle": "Change in consumer prices on the same month a year before, January 2014 to December 2023; and the value of a 10-year zero-coupon bond bought on 9 March 2020, daily to 30 December 2022, 9 March 2020 = 100",
        "note": [
            "Inflation is the change in the consumer price index on the same month a year before, for the euro area the harmonised index.",
            "The bond is a zero-coupon bond with ten years to run on 9 March 2020, the day of the lowest 10-year yield on the Bundesbank curve (-0.85%). Each day it is valued at the curve's yield for its remaining life, interpolated between whole years.",
        ],
        "source": f"{OECD_CPI_SOURCE}; {BUNDESBANK_SOURCE}",
        "tabs": [
            tab("Inflation", chart("line", "Change in consumer prices on a year before", inflation, {"Euro Area": "Euro area", "Switzerland": "Switzerland"}, "percent", 4)),
            tab("Value of the bond", chart("line", "Value of a 10-year bond bought on 9 March 2020", value.to_frame("value"), {"value": "Value"}, "number", 2)),
        ],
    }

    # 6. then and now: Switzerland back at zero in 2025
    swiss_policy = policy["Switzerland"].dropna().loc["2022-01-03":"2025-12-31"]
    swiss_long = long_rates["Switzerland"].loc["2022-01":"2025-12"]
    swiss_short = text_index(economics.get_short_term_interest_rate(countries="Switzerland"))["Switzerland"].loc["2022-01":"2025-12"]
    swiss_cpi = text_index(economics.get_consumer_price_index(countries="Switzerland"))["Switzerland"]
    swiss_inflation = swiss_cpi.pct_change(12).loc["2022-01":"2025-12"]
    swiss_market = pd.DataFrame({"long": swiss_long, "short": swiss_short})
    out["nby-then-now"] = {
        "type": "tabs",
        "title": "Policy rate, market rates and inflation of Switzerland",
        "subtitle": "Policy rate of the Swiss National Bank, daily, 3 January 2022 to 31 December 2025; 10-year government bond yield and three-month money market rate, monthly average, January 2022 to December 2025; and the change in consumer prices on the same month a year before",
        "note": [
            "The three-month rate is the OECD's short-term interest rate for Switzerland, a money market rate for lending in francs over three months. The 10-year yield is the monthly average for Swiss Confederation bonds.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_RATE_SOURCE}; {OECD_SHORT_SOURCE}; {OECD_CPI_SOURCE}",
        "tabs": [
            tab("Policy rate", chart("line", "Policy rate of the Swiss National Bank", swiss_policy.to_frame("rate"), {"rate": "Policy rate"}, "percent", 4)),
            tab("Market rates", chart("line", "Swiss 10-year yield and three-month rate", swiss_market, {"long": "10-year yield", "short": "Three-month rate"}, "percent", 4)),
            tab("Inflation", chart("line", "Change in Swiss consumer prices on a year before", swiss_inflation.to_frame("inflation"), {"inflation": "Inflation"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    def span(series, level=0):
        negative = series.dropna()[series.dropna() < level]
        return (negative.index[0], negative.index[-1], len(negative)) if len(negative) else None

    def calendar_days(first, last_plus_one):
        return (pd.Timestamp(last_plus_one) - pd.Timestamp(first)).days

    all_negative = (curve < 0).all(axis=1)
    negative_window = spread.loc["2016-06-13":"2022-03-07"]
    ten_negative = ten[ten < 0]
    facts = {
        "deposit steps": changes(deposit.loc["2011":"2024"]),
        "denmark steps": changes(policy["Denmark"].loc["2011":"2024"]),
        "sweden steps": changes(policy["Sweden"].loc["2013":"2024"]),
        "switzerland steps": changes(policy["Switzerland"].loc["2011":"2025"]),
        "japan steps": changes(policy["Japan"].loc["2008":"2025"]),
        "negative spans (first, last, observations)": {name: span(rates[name]) for name in rates},
        "calendar days below zero": {
            "euro": calendar_days("2014-06-11", "2022-07-27"),
            "denmark second spell": calendar_days("2014-09-05", "2022-09-09"),
            "denmark first spell": calendar_days("2012-07-06", "2014-04-25"),
            "switzerland": calendar_days("2014-12-18", "2022-09-23"),
            "sweden": calendar_days("2015-02-18", "2020-01-08"),
            "japan (BIS)": calendar_days("2016-09-21", "2024-03-21"),
            "japan (16 Feb 2016 to 21 Mar 2024)": calendar_days("2016-02-16", "2024-03-21"),
        },
        "rates on 2019-10-01": rates.loc["2019-10-01"].to_dict(),
        "days all five below zero": (rates.lt(0).all(axis=1).pipe(lambda s: (s[s].index[0], s[s].index[-1], int(s.sum())))),
        "inflation euro area 2014": inflation["Euro Area"].loc["2014-01":"2015-03"].round(4).to_dict(),
        "runs": runs.to_string(),
        "three: months below zero 2010-2022": (three < 0).sum().to_dict(),
        "three: first, last, min": {c: (three[c][three[c] < 0].index[0], three[c][three[c] < 0].index[-1], three[c].idxmin(), three[c].min()) for c in three},
        "three at 2014-01, 2019-08, 2022-12": text_index(three).loc[["2010-01", "2014-01", "2014-06", "2016-06", "2016-07", "2019-08", "2020-12", "2021-12", "2022-01", "2022-02", "2022-12"]].to_dict(),
        "countries in OECD set": (countries.shape[1], int(countries.loc["2019-08"].notna().sum())),
        "count per month max": (count.idxmax(), int(count.max()), count[count == count.max()].index.tolist()),
        "count selected": count.loc[["2015-01", "2016-06", "2016-08", "2018-12", "2019-06", "2019-07", "2019-08", "2019-09", "2020-10", "2021-12", "2022-01", "2022-02"]].to_dict(),
        "count first and last month above zero": (count[count > 0].index[0], count[count > 0].index[-1]),
        "countries below zero in 2019-08": below.loc["2019-08"][below.loc["2019-08"]].index.tolist(),
        "countries ever below zero": (len(months), months.to_dict()),
        "country-months below zero": int(below.sum().sum()),
        "lowest monthly yields": countries.min().nsmallest(6).round(4).to_dict(),
        "curve: first/last negative day and count per maturity": {m: span(curve[m]) for m in ("1Y", "2Y", "5Y", "10Y", "15Y", "20Y", "30Y")},
        "curve: min per maturity": {m: (curve[m].idxmin(), curve[m].min()) for m in ("1Y", "2Y", "5Y", "10Y", "30Y")},
        "curve: all 30 negative": (all_negative[all_negative].index[0], all_negative[all_negative].index[-1], int(all_negative.sum())),
        "curve: all negative days per year": all_negative[all_negative].groupby(lambda d: d[:4]).size().to_dict(),
        "curve: trading days 2019-08-07 to 2021-12-21": len(curve.loc["2019-08-07":"2021-12-21"]),
        "curve snapshots": snapshots.loc[["1 year", "2 years", "5 years", "10 years", "20 years", "30 years"]].round(4).to_dict(),
        "curve 2022-12-30": curve.loc["2022-12-30", ["1Y", "2Y", "5Y", "10Y", "30Y"]].to_dict(),
        "negative maturities selected": negative_maturities.loc[["2011-12-28", "2014-01-02", "2015-01-06", "2016-06-13", "2016-07-06", "2018-01-02", "2019-08-06", "2019-08-07", "2020-03-09", "2021-12-21", "2022-03-08", "2022-05-31", "2022-06-01", "2022-12-30"]].to_dict(),
        "negative maturities last day above zero": negative_maturities[negative_maturities > 0].index[-1],
        "10y negative days": (ten_negative.index[0], ten_negative.index[-1], len(ten_negative), len(ten.loc["2016-06-13":"2022-03-07"])),
        "10y on days": ten.loc[["2014-01-02", "2016-06-13", "2019-08-07", "2020-03-09", "2021-12-30", "2022-03-07", "2022-03-08", "2022-12-30"]].to_dict(),
        "spread 10y minus deposit: days above while 10y negative": (int((spread[ten_negative.index] > 0).sum()), len(ten_negative)),
        "spread in window 2016-06-13 to 2022-03-07: share positive, min, mean": (float((negative_window > 0).mean()), negative_window.idxmin(), negative_window.min(), negative_window.mean(), int((negative_window < 0).sum())),
        "spread days below zero by year": negative_window[negative_window < 0].groupby(lambda d: d[:4]).size().to_dict(),
        "spread on days": spread.loc[["2016-06-13", "2019-08-07", "2019-09-03", "2020-03-09"]].to_dict(),
        "one-year return on purchase days": {d: (sale_date[d], round(one_year[d], 4)) for d in ("2014-01-02", "2016-06-13", "2016-07-06", "2018-08-07", "2019-01-02", "2019-08-07", "2020-03-09", "2021-01-04", "2021-12-30")},
        "one-year return of negative-yield purchases to end 2021": (lambda r: (len(r), int((r > 0).sum()), r.mean(), r.max(), r.idxmax(), r.min(), r.idxmin()))(one_year[[d for d in ten_negative.index if d <= "2021-12-30"]]),
        "one-year return of negative-yield purchases to end 2020": (lambda r: (len(r), int((r > 0).sum()), r.mean()))(one_year[[d for d in ten_negative.index if d <= "2020-12-30"]]),
        "one-year return of negative-yield purchases in 2021": (lambda r: (len(r), int((r > 0).sum()), r.mean(), r.min()))(one_year[[d for d in ten_negative.index if "2021-01-01" <= d <= "2021-12-30"]]),
        "inflation selected": inflation.loc[["2014-05", "2014-12", "2015-01", "2016-04", "2019-08", "2020-12", "2021-07", "2021-12", "2022-03", "2022-07", "2022-10", "2022-12", "2023-12"]].round(4).to_dict(),
        "inflation max": (inflation.idxmax().to_dict(), inflation.max().round(4).to_dict()),
        "inflation euro area months below 1% 2014-2016": int((inflation["Euro Area"].loc["2014-01":"2016-12"] < 0.01).sum()),
        "inflation euro area average 2014-2019": inflation["Euro Area"].loc["2014-01":"2019-12"].mean(),
        "value of bond": {d: round(value[d], 2) for d in ("2020-03-09", "2020-12-30", "2021-12-30", "2022-03-08", "2022-07-27", "2022-12-30")},
        "value min": (value.idxmin(), value.min()),
        "value price at purchase and at end": (float(np.exp(0.0085 * 10) * 100), float(np.exp(-ten["2020-03-09"] * 10) * 100), yields_at_remaining[-1], remaining[-1]),
        "swiss policy steps": changes(swiss_policy),
        "swiss market": swiss_market.round(4).loc["2023-06":"2025-12"].to_dict(),
        "swiss long min 2022-2025": (swiss_long.idxmin(), swiss_long.min(), swiss_long.idxmax(), swiss_long.max()),
        "swiss short months below zero": span(swiss_short),
        "swiss inflation": swiss_inflation.round(4).loc["2022-06":"2025-12"].to_dict(),
        "swiss inflation min/max": (swiss_inflation.idxmin(), swiss_inflation.min(), swiss_inflation.idxmax(), swiss_inflation.max()),
    }
    for name, fact in facts.items():
        print(name, fact)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
