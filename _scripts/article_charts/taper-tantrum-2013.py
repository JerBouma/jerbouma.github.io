"""The charts of /articles/taper-tantrum-2013.

Writes assets/data/article-charts/taper-tantrum-2013.json and nothing else. Every series (the
U.S. Treasury's daily par yields and par real yields, the New York Fed's term
premium, Freddie Mac's mortgage rate, the Federal Reserve's balance sheet and the exchange rates
and policy rates of the Bank for International Settlements) comes through the Finance Toolkit
without an API key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/taper-tantrum-2013.py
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

SLUG = "taper-tantrum-2013"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

TREASURY_SOURCE = "U.S. Department of the Treasury, daily par yield curve rates"
PREMIUM_SOURCE = "Federal Reserve Bank of New York, Treasury term premia (Adrian, Crump and Moench)"
MORTGAGE_SOURCE = "Freddie Mac, Primary Mortgage Market Survey"
H41_SOURCE = "Federal Reserve Board, H.4.1 Factors Affecting Reserve Balances"
BIS_FX_SOURCE = "Bank for International Settlements, bilateral exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"

# the low before the rise, the day before Bernanke's testimony and the high of the rise
LOW, BEFORE, HIGH = "2013-05-02", "2013-05-21", "2013-09-05"
# trading days between the low and the high
SPAN = 87

CURRENCIES = {
    "India": "Indian rupee",
    "Brazil": "Brazilian real",
    "Indonesia": "Indonesian rupiah",
    "Turkey": "Turkish lira",
    "South Africa": "South African rand",
    "Australia": "Australian dollar",
    "Malaysia": "Malaysian ringgit",
    "Mexico": "Mexican peso",
    "Philippines": "Philippine peso",
    "Thailand": "Thai baht",
    "Chile": "Chilean peso",
    "Russia": "Russian rouble",
    "South Korea": "South Korean won",
    "Poland": "Polish zloty",
    "Euro Area": "Euro",
    "China": "Chinese yuan",
}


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
    fixedincome = FixedIncome(start_date="1990-01-01", end_date="2022-12-30")
    economics = Economics(start_date="1990-01-01", end_date="2022-12-30")

    treasury = fixedincome.get_treasury_rates()
    treasury.index = treasury.index.astype(str)
    ten = treasury["10 Year"].dropna()
    change = ten.diff()

    # 1. Treasury yields in 2013, and the mortgage rate that follows them
    yields = treasury[["10 Year", "5 Year", "2 Year"]].loc["2013-01-02":"2013-12-31"].dropna()
    mortgage = economics.get_mortgage_rate_30_year()["United States"].dropna()
    mortgage.index = mortgage.index.astype(str)
    mortgage_2013 = mortgage.loc["2013-01-01":"2013-12-31"]
    out["tt-yields"] = {
        "type": "tabs",
        "title": "US Treasury yields and the 30-year mortgage rate",
        "subtitle": "10-year, 5-year and 2-year Treasury par yields, daily, 2 January to 31 December 2013; and the average rate on a 30-year fixed mortgage, weekly, over the same year",
        "note": [
            "A par yield is the coupon at which a new Treasury security of that maturity would trade at its face value. The Treasury derives it each day from the closing prices of the most recently auctioned securities.",
            "The mortgage rate is the weekly average that Freddie Mac collects from lenders for a 30-year fixed-rate loan, published on Thursdays.",
        ],
        "source": f"{TREASURY_SOURCE}; {MORTGAGE_SOURCE}",
        "tabs": [
            tab("Treasury yields", chart("line", "10-year, 5-year and 2-year Treasury yields", yields, {"10 Year": "10-year", "5 Year": "5-year", "2 Year": "2-year"}, "percent", 4)),
            tab("Mortgage rate", chart("line", "30-year fixed mortgage rate", mortgage_2013.to_frame("rate"), {"rate": "30-year fixed mortgage rate"}, "percent", 4)),
        ],
    }

    # 2. the 10-year yield split twice: real yield and inflation, term premium and expected short rates
    real = economics.get_real_yield_curve(countries="United States")["United States"]["10Y"]
    real.index = real.index.astype(str)
    split = pd.DataFrame({"nominal": ten, "real": real}).dropna()
    split["inflation"] = split["nominal"] - split["real"]
    split_2013 = split.loc["2013-01-02":"2013-12-31"]
    premium = fixedincome.get_term_premium()
    premium.index = premium.index.astype(str)
    model = pd.DataFrame({"premium": premium["Term Premium"]["10Y"], "expected": premium["Expected Short Rate"]["10Y"], "fitted": premium["Fitted Yield"]["10Y"]}).dropna()
    model_2013 = model.loc["2013-01-02":"2013-12-31"]
    out["tt-split"] = {
        "type": "tabs",
        "title": "The 10-year Treasury yield in its parts",
        "subtitle": "10-year yield of inflation-protected Treasuries (real yield) and the nominal yield minus the real yield, daily, 2 January to 31 December 2013; and the term premium and expected average short rate over 10 years in the model of Adrian, Crump and Moench, over the same year",
        "note": [
            "The real yield is the 10-year yield of Treasury Inflation-Protected Securities, which pay a return on top of consumer price inflation. The nominal yield minus the real yield is the inflation at which both bonds pay the same.",
            "The term premium is an estimate. The model of Adrian, Crump and Moench splits a fitted zero-coupon yield into the average short rate it expects over the next 10 years and the extra return for holding the long bond. Other models give other levels, and the direction in 2013 is the same across them.",
            "The model's fitted 10-year yield is a zero-coupon yield and stood at 3.14% on 5 September 2013, against a par yield of 2.98%, so the two parts add up to more than the par yield in the first tab.",
        ],
        "source": f"U.S. Department of the Treasury, daily par and par real yield curve rates; {PREMIUM_SOURCE}",
        "tabs": [
            tab("Real yield and inflation", chart("line", "10-year real yield and the inflation priced in", split_2013, {"real": "Real yield", "inflation": "Nominal minus real"}, "percent", 4)),
            tab("Term premium", chart("line", "10-year term premium and expected short rate", model_2013, {"premium": "Term premium", "expected": "Expected short rate"}, "percent", 4)),
        ],
    }

    # 3. each day's move against the volatility of the year before, and every four-month change since 1990
    econometrics = Econometrics(data=ten.loc["2012-01-03":"2013-12-31"].to_frame("10-year Treasury yield"), changes="difference")
    significance = econometrics.get_move_significance()
    significance.index = significance.index.astype(str)
    multiple = significance["Volatility Multiple"]["10-year Treasury yield"].astype(float)
    summer = multiple.loc["2013-05-01":"2013-09-30"].to_frame("multiple")
    span_change = ten.diff(SPAN).dropna()
    out["tt-moves"] = {
        "type": "tabs",
        "title": "Moves of the 10-year Treasury yield",
        "subtitle": "Daily change of the 10-year par yield divided by the standard deviation of the 252 daily changes before it, 1 May to 30 September 2013; and the change of the yield over 87 trading days in percentage points, daily, 1990 to 2022",
        "note": [
            "A bar of 3 means the yield rose three times as much that day as on an ordinary day of the year before, where ordinary is one standard deviation of the 252 earlier daily changes. In the summer of 2013 that standard deviation was about 0.04 percentage points.",
            "A multiple is a way to compare days. It can't be read as a probability, because yield changes have many more large days than a normal distribution allows for.",
            "The second tab uses 87 trading days because that is the distance between the low of 2 May 2013 and the high of 5 September 2013. Each point is the yield on that day minus the yield 87 trading days earlier.",
        ],
        "source": TREASURY_SOURCE,
        "tabs": [
            tab("In units of volatility", chart("bar", "Daily change of the 10-year Treasury yield, in units of its volatility", summer, {"multiple": "Change in units of volatility"}, "number", 1)),
            tab("Four-month changes", chart("line", "Change of the 10-year Treasury yield over 87 trading days", span_change.to_frame("change"), {"change": "Change over 87 trading days, percentage points"}, "percent", 4, area=True)),
        ],
    }

    # 4. currencies against the dollar, and the policy rates that answered
    rates = economics.get_exchange_rates(period="daily")[list(CURRENCIES)]
    rates.index = rates.index.astype(str)
    rates = rates.loc["2013-01-02":"2013-12-31"].ffill()
    # the BIS quotes national currency per dollar, so the value of a currency in dollars is its inverse
    in_dollars = rates.loc[BEFORE] / rates * 100
    three = in_dollars[["India", "Brazil", "Indonesia"]]
    lows = (in_dollars.loc[BEFORE:HIGH].min() / 100 - 1).sort_values()
    policy = economics.get_central_bank_policy_rate(period="daily")[["Brazil", "Indonesia", "India", "Turkey", "South Africa", "United States"]]
    policy.index = policy.index.astype(str)
    policy_2013 = policy.loc["2013-01-02":"2013-12-31"].ffill()
    out["tt-currencies"] = {
        "type": "tabs",
        "title": "Currencies against the US dollar, and policy rates",
        "subtitle": "Value of the rupee, the real and the rupiah in US dollars, daily, 2 January to 31 December 2013, 21 May 2013 = 100; the largest fall of 16 currencies against the dollar between 21 May and 5 September 2013; and the policy rates of Brazil, Indonesia and India in 2013",
        "note": [
            "The Bank for International Settlements publishes one reference rate per day in national currency per US dollar. The chart shows the inverse, the value of each currency in dollars, with the day before Ben Bernanke's testimony of 22 May 2013 at 100.",
            "The second tab takes each currency's lowest daily value between 21 May and 5 September 2013 against its value on 21 May. The lows fall on different days: 22 August for the real, 28 August for the rupee and 5 September for the rupiah.",
            "India's policy rate in the third tab is the repo rate. The Reserve Bank of India's measures of July 2013, which raised the rate on its marginal standing facility, are not part of it.",
        ],
        "source": f"{BIS_FX_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("Three currencies", chart("line", "The rupee, the real and the rupiah in US dollars", three, {"India": "Rupee", "Brazil": "Real", "Indonesia": "Rupiah"}, "number", 1)),
            tab("Fall by currency", {"type": "hbar", "title": "Largest fall against the US dollar", "x": [CURRENCIES[name] for name in lows.index], "series": [{"name": "Largest fall from 21 May 2013", "data": values(lows)}], "format": "percent"}),
            tab("Policy rates", chart("line", "Policy rates of Brazil, Indonesia and India", policy_2013, {"Brazil": "Brazil", "Indonesia": "Indonesia", "India": "India"}, "percent", 4)),
        ],
    }

    # 5. the taper itself: the yield and the Federal Reserve's balance sheet through 2013 and 2014
    two_years = ten.loc["2013-01-02":"2014-12-31"]
    assets = economics.get_central_bank_balance_sheet(countries="United States", period="weekly")["United States"].dropna()
    # each week is labelled with its Wednesday, the day the balance sheet is drawn up
    assets.index = [str((week.end_time - pd.Timedelta(days=2)).date()) for week in assets.index]
    assets.index = pd.Index(assets.index)
    assets_two = assets[(assets.index >= "2013-01-01") & (assets.index <= "2014-12-31")] * 1_000_000
    # where it stands: the same yield from 2013 to the end of 2025, a fetch of its own so that the
    # 1990 to 2022 series of the other charts stays as it was
    later = FixedIncome(start_date="2013-01-01", end_date="2025-12-31").get_treasury_rates()
    later.index = later.index.astype(str)
    to_2025 = later["10 Year"].dropna().loc["2013-01-02":"2025-12-31"]
    out["tt-taper"] = {
        "type": "tabs",
        "title": "The 10-year Treasury yield and the Federal Reserve's balance sheet",
        "subtitle": "10-year Treasury par yield, daily, 2 January 2013 to 31 December 2014; the total assets of the Federal Reserve in US dollars, weekly, over the same two years; and the 10-year yield, daily, 2 January 2013 to 31 December 2025",
        "note": [
            "Total assets are those of all Federal Reserve Banks together on Wednesday of each week, from the H.4.1 release. They grow with every bond the Federal Reserve buys and hold other items too, so a week's change is not exactly that week's purchases.",
            "The purchases were $85 billion a month until December 2013, were reduced in steps from January 2014 and ended in October 2014.",
        ],
        "source": f"{TREASURY_SOURCE}; {H41_SOURCE}",
        "tabs": [
            tab("2013 to 2014", chart("line", "10-year Treasury yield", two_years.to_frame("yield"), {"yield": "10-year Treasury yield"}, "percent", 4)),
            tab("Balance sheet", chart("line", "Total assets of the Federal Reserve", assets_two.to_frame("assets"), {"assets": "Total assets"}, "usd", 0, area=True)),
            tab("2013 to 2025", chart("line", "10-year Treasury yield, 2013 to 2025", to_2025.to_frame("yield"), {"yield": "10-year Treasury yield"}, "percent", 4)),
        ],
    }

    # 6. then and now: the taper of 2021, counted from the day before its first signal
    def since(start: str) -> pd.Series:
        """The change of the 10-year yield over the 87 trading days after start."""
        position = ten.index.get_loc(start)
        window = ten.iloc[position : position + SPAN + 1]
        return (window - window.iloc[0]).reset_index(drop=True)

    aligned = pd.DataFrame({"2013": since(BEFORE), "2021": since("2021-08-26")})
    parts = pd.DataFrame({"ten": ten, "two": treasury["2 Year"], "premium": model["premium"]}).loc["2021-07-01":"2021-12-31"].dropna()
    out["tt-then-now"] = {
        "type": "tabs",
        "title": "The 10-year Treasury yield after two taper signals",
        "subtitle": "Change of the 10-year par yield in percentage points over the 87 trading days after 21 May 2013 and after 26 August 2021; and the 10-year yield, the 2-year yield and the 10-year term premium, daily, 1 July to 31 December 2021",
        "note": [
            "Day 0 is the last trading day before the signal: 21 May 2013, the day before Ben Bernanke's testimony, and 26 August 2021, the day before Jerome Powell's speech at Jackson Hole. Day 87 is 24 September 2013 and 3 January 2022.",
            "The term premium in the second tab is the estimate of Adrian, Crump and Moench for a 10-year zero-coupon yield.",
        ],
        "source": f"{TREASURY_SOURCE}; {PREMIUM_SOURCE}",
        "tabs": [
            tab("After the signal", chart("line", "Change of the 10-year Treasury yield after the signal", aligned, {"2013": "From 21 May 2013", "2021": "From 26 August 2021"}, "percent", 4, xname="Trading days after the last day before the signal")),
            tab("Yields in 2021", chart("line", "10-year yield, 2-year yield and 10-year term premium", parts, {"ten": "10-year yield", "two": "2-year yield", "premium": "Term premium"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    pd.set_option("display.width", 250)
    full = Econometrics(data=ten.to_frame("x"), changes="difference").get_move_significance()
    full.index = full.index.astype(str)
    full_multiple = full["Volatility Multiple"]["x"].astype(float)
    rise = multiple.loc["2013-05-03":HIGH]
    episodes = []
    for day, value in span_change.sort_values(ascending=False).items():
        if all(abs((pd.Timestamp(day) - pd.Timestamp(other)).days) > 200 for other, _ in episodes):
            episodes.append((day, round(value, 4)))
        if len(episodes) >= 8:
            break
    before_span = span_change.loc[:"2013-05-01"]
    after_span = span_change.loc["2013-09-06":]
    y2013 = slice("2013-01-02", "2013-12-31")
    facts = {
        "10y on key days": ten.loc[[LOW, BEFORE, "2013-05-22", "2013-06-18", "2013-06-19", "2013-06-21", "2013-06-25", "2013-07-03", "2013-07-05", HIGH, "2013-09-17", "2013-09-18", "2013-12-17", "2013-12-18", "2013-12-31", "2014-10-29", "2014-12-31"]].to_dict(),
        "10y low of 2013": (ten.loc[y2013].idxmin(), ten.loc[y2013].min(), ten.loc[y2013].idxmax(), ten.loc[y2013].max()),
        "rise low to high": round(ten[HIGH] - ten[LOW], 4),
        "trading days low to high": len(ten.loc["2013-05-03":HIGH]),
        "rise 21 May to high": round(ten[HIGH] - ten[BEFORE], 4),
        "10y last this high before": ten.loc[:"2013-09-04"][ten.loc[:"2013-09-04"] >= ten[HIGH]].tail(1).to_dict(),
        "by maturity low->high": {m: (treasury[m][LOW], treasury[m][HIGH], round(treasury[m][HIGH] - treasury[m][LOW], 4)) for m in ["2 Year", "5 Year", "10 Year", "30 Year"]},
        "mortgage": (mortgage.loc["2013-05-02"], mortgage_2013.idxmax(), mortgage_2013.max(), round(mortgage_2013.max() - mortgage.loc["2013-05-02"], 4)),
        "mortgage last this high before": mortgage.loc[:"2013-05-02"][mortgage.loc[:"2013-05-02"] >= mortgage_2013.max()].tail(1).to_dict(),
        "mortgage weeks": mortgage.loc["2013-06-13":"2013-07-11"].to_dict(),
        "split": split.loc[[LOW, BEFORE, "2013-06-25", HIGH, "2013-12-31"]].round(4).to_dict("index"),
        "split change low->high": (split.loc[HIGH] - split.loc[LOW]).round(4).to_dict(),
        "real first positive": split["real"].loc[LOW:][split["real"].loc[LOW:] > 0].head(1).to_dict(),
        "real last positive before": split["real"].loc[:LOW][split["real"].loc[:LOW] > 0].tail(1).to_dict(),
        "real last this high before": split["real"].loc[:LOW][split["real"].loc[:LOW] >= split["real"][HIGH]].tail(1).to_dict(),
        "inflation gap low": (split_2013["inflation"].idxmin(), split_2013["inflation"].min()),
        "model": model.loc[[LOW, BEFORE, "2013-06-25", HIGH, "2013-12-31", "2014-12-31"]].round(4).to_dict("index"),
        "model change low->high": (model.loc[HIGH] - model.loc[LOW]).round(4).to_dict(),
        "premium low 2012-2013": (model["premium"].loc["2012-01-03":"2013-12-31"].idxmin(), model["premium"].loc["2012-01-03":"2013-12-31"].min()),
        "multiples equal to full history": bool((multiple.loc["2013-05-01":"2013-09-30"] - full_multiple.loc["2013-05-01":"2013-09-30"]).abs().max() < 1e-9),
        "multiples >= 2 during the rise": rise[rise >= 2].round(1).to_dict(),
        "multiples <= -2 during the rise": rise[rise <= -2].round(1).to_dict(),
        "days at 3 or more": int((rise >= 2.95).sum()),
        "days at 2 or more": int((rise >= 1.95).sum()),
        "multiple and change on key days": {d: (round(multiple[d], 1), round(change[d], 4)) for d in ["2013-05-03", "2013-05-22", "2013-05-28", "2013-06-19", "2013-06-20", "2013-06-21", "2013-07-05", "2013-08-01", "2013-09-18"]},
        "ordinary day (pp)": (change["2013-07-05"] / multiple["2013-07-05"], change["2013-05-22"] / multiple["2013-05-22"]),
        "largest multiples 1990-2022": (full_multiple.nlargest(6).round(1).to_dict(), full_multiple.nsmallest(4).round(1).to_dict()),
        "larger multiple before 5 Jul 2013": full_multiple.loc[:"2013-07-04"][full_multiple.loc[:"2013-07-04"] >= multiple["2013-07-05"]].tail(2).round(1).to_dict(),
        "larger daily rise before 5 Jul 2013": change.loc[:"2013-07-04"][change.loc[:"2013-07-04"] >= change["2013-07-05"] - 1e-9].tail(2).round(4).to_dict(),
        "sum of rises on days >= 2": round(change[rise[rise >= 1.95].index].sum(), 4),
        "largest 87-day rises by episode": episodes,
        "87-day rise at the high": round(span_change[HIGH], 4),
        "87-day: last as large before": before_span[before_span >= span_change[HIGH] - 1e-9].tail(1).round(4).to_dict(),
        "87-day: first as large after": after_span[after_span >= span_change[HIGH] - 1e-9].head(1).round(4).to_dict(),
        "currency lows": {CURRENCIES[k]: (in_dollars[k].loc[BEFORE:HIGH].idxmin(), round(v, 4)) for k, v in lows.items()},
        "currency at year end": in_dollars.loc["2013-12-31"].round(1).to_dict(),
        "rupee": (rates["India"][BEFORE], rates["India"]["2013-08-28"], rates["India"]["2013-12-31"]),
        "real, rupiah": (rates["Brazil"][BEFORE], rates["Brazil"]["2013-08-22"], rates["Indonesia"][BEFORE], rates["Indonesia"][HIGH]),
        "currencies down 5% or more": int((lows <= -0.05).sum()),
        "policy steps": {c: policy_2013[c][policy_2013[c].diff() != 0].to_dict() for c in policy_2013.columns},
        "assets": {d: assets_two[d] for d in [assets_two.index[0], assets_two.index[-1]]},
        "assets near dates": assets_two[(assets_two.index >= "2013-05-01") & (assets_two.index <= "2013-05-31")].to_dict(),
        "assets sep, dec 2013, oct 2014": (assets_two[assets_two.index <= "2013-09-05"].tail(1).to_dict(), assets_two[assets_two.index <= "2013-12-18"].tail(1).to_dict(), assets_two[assets_two.index <= "2014-10-29"].tail(1).to_dict()),
        "10y 2014": (ten["2013-12-31"], ten["2014-12-31"], round(ten["2014-12-31"] - ten["2013-12-31"], 4), ten.loc["2014-01-02":"2014-12-31"].idxmin(), ten.loc["2014-01-02":"2014-12-31"].min()),
        "aligned": aligned.iloc[[0, 20, 40, 60, 87]].round(4).to_dict("index"),
        "aligned max": (aligned.max().round(4).to_dict(), aligned.idxmax().to_dict()),
        "day 87": (ten.index[ten.index.get_loc(BEFORE) + SPAN], ten.index[ten.index.get_loc("2021-08-26") + SPAN]),
        "2021": parts.loc[["2021-08-26", "2021-11-02", "2021-11-03", "2021-12-31"]].round(4).to_dict("index"),
        "2021 change 26 Aug -> 31 Dec": (parts.loc["2021-12-31"] - parts.loc["2021-08-26"]).round(4).to_dict(),
        "2013 change 21 May -> day 87": {"ten": round(ten["2013-09-24"] - ten[BEFORE], 4), "two": round(treasury["2 Year"]["2013-09-24"] - treasury["2 Year"][BEFORE], 4), "premium": round(model["premium"]["2013-09-24"] - model["premium"][BEFORE], 4)},
        "2021 largest moves": (change.loc["2021-08-27":"2021-12-31"].nlargest(2).round(4).to_dict(), full_multiple.loc["2021-08-27":"2021-12-31"].nlargest(2).round(1).to_dict(), full_multiple.loc["2021-08-27":"2021-12-31"].nsmallest(2).round(1).to_dict()),
        "2021 key days": {d: (round(change[d], 4), round(full_multiple[d], 1)) for d in ["2021-08-27", "2021-09-22", "2021-09-23", "2021-11-03", "2021-11-26", "2021-12-15"]},
        "to 2025": (to_2025.index[-1], to_2025.iloc[-1], to_2025.idxmin(), to_2025.min(), to_2025.loc["2015-01-01":].idxmax(), to_2025.loc["2015-01-01":].max(), to_2025.loc["2016-01-01":"2019-12-31"].idxmax(), to_2025.loc["2016-01-01":"2019-12-31"].max(), to_2025.loc["2025-01-01":].min(), to_2025.loc["2025-01-01":].max()),
        "2021 days at 3 or more": int((full_multiple.loc["2021-08-27":"2022-01-03"] >= 2.95).sum()),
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
