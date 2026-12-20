"""The charts of /articles/dash-for-cash-march-2020.

Writes assets/data/article-charts/dash-for-cash-march-2020.json and nothing else. The S&P 500
closes and the fund prices need a FinancialModelingPrep key in the environment; the other series
(the U.S. Treasury's daily par yields and par real yields, the Federal Reserve's balance sheet
and the exchange rates and policy rates of the Bank for International Settlements) come through
the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dash-for-cash-march-2020.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "dash-for-cash-march-2020"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

TREASURY_SOURCE = "U.S. Department of the Treasury, daily par yield curve rates"
INDEX_SOURCE = "S&P Dow Jones Indices via FinancialModelingPrep"
FUND_SOURCE = "Exchange closing prices via FinancialModelingPrep"
H41_SOURCE = "Federal Reserve Board, H.4.1 Factors Affecting Reserve Balances"
BIS_FX_SOURCE = "Bank for International Settlements, bilateral exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"

# the record low of the 10-year yield, and the high of the rise that followed
LOW, HIGH = "2020-03-09", "2020-03-18"
# trading days between the two
SPAN = 7
# the low of the 10-year yield in April 2025
LOW_2025 = "2025-04-04"

FUNDS = {
    "TLT": "Treasuries, 20 years and longer",
    "LQD": "Investment-grade corporate bonds",
    "MUB": "Municipal bonds",
    "GLD": "Gold",
    "HYG": "High-yield corporate bonds",
    "TIP": "Inflation-protected Treasuries",
    "IEF": "Treasuries, 7 to 10 years",
    "BIL": "Treasury bills, 1 to 3 months",
}

CURRENCIES = {
    "Norway": "Norwegian krone",
    "Mexico": "Mexican peso",
    "Australia": "Australian dollar",
    "United Kingdom": "Pound sterling",
    "Poland": "Polish zloty",
    "Indonesia": "Indonesian rupiah",
    "Sweden": "Swedish krona",
    "South Africa": "South African rand",
    "Brazil": "Brazilian real",
    "Japan": "Japanese yen",
    "South Korea": "South Korean won",
    "Euro Area": "Euro",
    "Canada": "Canadian dollar",
    "Switzerland": "Swiss franc",
    "India": "Indian rupee",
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


def hbar(title, series, name) -> dict:
    return {"type": "hbar", "title": title, "x": list(series.index), "series": [{"name": name, "data": values(series)}], "format": "percent"}


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def charts() -> dict:
    out = {}
    fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-06-30")
    economics = Economics(start_date="1990-01-01", end_date="2025-06-30")

    treasury = fixedincome.get_treasury_rates()
    treasury.index = treasury.index.astype(str)
    ten = treasury["10 Year"].dropna()
    thirty = treasury["30 Year"].dropna()

    toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1989-12-29", end_date="2025-06-30", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Close"].dropna().astype(float)
    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]
    close.index = close.index.astype(str)

    spring = slice("2020-02-03", "2020-04-30")

    # the 10-year yield from 2020 to the end of 2025, for where it stands
    longer = FixedIncome(start_date="2020-01-01", end_date="2025-12-31").get_treasury_rates()
    longer.index = longer.index.astype(str)
    later = longer["10 Year"].dropna().loc["2020-01-02":"2025-12-31"]

    # 1. the 10-year and 30-year yields in the spring of 2020, and the S&P 500 over the same days
    out["dfc-yields"] = {
        "type": "tabs",
        "title": "US Treasury yields and the S&P 500",
        "subtitle": "10-year and 30-year Treasury par yields, daily, 3 February to 30 April 2020; the daily close of the S&P 500 over the same days; and the 10-year par yield, daily, 2 January 2020 to 31 December 2025",
        "note": [
            "A par yield is the coupon at which a new Treasury security of that maturity would trade at its face value. The Treasury derives it each day from the closing prices of the most recently auctioned securities.",
            "The 10-year yield of 0.54% on 9 March 2020 was the lowest in the Treasury's daily series from 1990 up to that day. The series went lower once more that year, to 0.52% on 4 August 2020.",
        ],
        "source": f"{TREASURY_SOURCE}; {INDEX_SOURCE}",
        "tabs": [
            tab("Treasury yields", chart("line", "10-year and 30-year Treasury yields", treasury[["10 Year", "30 Year"]].loc[spring].dropna(), {"30 Year": "30-year", "10 Year": "10-year"}, "percent", 4)),
            tab("S&P 500", chart("line", "S&P 500", close.loc[spring].to_frame("close"), {"close": "S&P 500"}, "number", 2)),
            tab("2020 to 2025", chart("line", "10-year Treasury yield", later.to_frame("ten"), {"ten": "10-year"}, "percent", 4)),
        ],
    }

    # 2. what the 10-year yield did every time the S&P 500 lost 10% or more in seven trading days
    both = pd.DataFrame({"ten": ten, "thirty": thirty, "close": close}).dropna(subset=["ten", "close"])
    windows = pd.DataFrame({"shares": both["close"].pct_change(SPAN), "ten": both["ten"].diff(SPAN), "thirty": both["thirty"].diff(SPAN)}).dropna(subset=["shares", "ten"])
    falls = windows[windows["shares"] <= -0.10]
    out["dfc-windows"] = {
        "type": "bar",
        "title": "The 10-year Treasury yield when the S&P 500 lost 10% or more in seven trading days",
        "subtitle": f"Change of the 10-year par yield in percentage points over seven trading days, for each of the {len(falls)} trading days from 1990 to June 2025 on which the S&P 500 closed 10% or more below its close seven trading days earlier",
        "note": [
            "Each bar is one trading day. Its height is the 10-year yield on that day minus the yield seven trading days earlier, and a day is included only when the S&P 500 lost 10% or more over the same seven days. Days that follow each other overlap, so one sell-off gives a row of bars.",
            "Seven trading days is the distance between the low of the 10-year yield on 9 March 2020 and its high on 18 March 2020.",
            "The days fall in 1998, 2001, 2002, 2008, 2009, 2011, 2015, 2018, 2020, 2022 and 2025 and are plotted next to each other without the years between them.",
        ],
        "source": f"{TREASURY_SOURCE}; {INDEX_SOURCE}",
        "x": list(falls.index),
        "series": [{"name": "Change of the 10-year yield over seven trading days", "data": values(falls["ten"])}],
        "format": "percent",
    }

    # 3. the real yield and the inflation priced in, and bills against bonds
    real = economics.get_real_yield_curve(countries="United States")["United States"]["10Y"]
    real.index = real.index.astype(str)
    split = pd.DataFrame({"nominal": ten, "real": real}).dropna()
    split["inflation"] = split["nominal"] - split["real"]
    bills = treasury[["1 Month", "10 Year", "30 Year"]].loc[spring].dropna()
    out["dfc-real"] = {
        "type": "tabs",
        "title": "The 10-year real yield, the inflation priced in, and bills against bonds",
        "subtitle": "10-year yield of inflation-protected Treasuries (real yield) and the nominal yield minus the real yield, daily, 3 February to 30 April 2020; and the par yields of the 1-month bill, the 10-year note and the 30-year bond over the same days",
        "note": [
            "The real yield is the 10-year par yield of Treasury Inflation-Protected Securities, which pay a return on top of consumer price inflation. The nominal yield minus the real yield is the inflation at which both bonds pay the same.",
            "Inflation-protected Treasuries trade less than ordinary ones, so in a forced sale their price falls further. Part of the fall in the nominal minus the real yield in March 2020 is that difference in liquidity and says little about the inflation investors expected.",
        ],
        "source": "U.S. Department of the Treasury, daily par and par real yield curve rates",
        "tabs": [
            tab("Real yield and inflation", chart("line", "10-year real yield and the inflation priced in", split.loc[spring], {"real": "Real yield", "inflation": "Nominal minus real"}, "percent", 4)),
            tab("Bills and bonds", chart("line", "1-month, 10-year and 30-year Treasury yields", bills, {"30 Year": "30-year", "10 Year": "10-year", "1 Month": "1-month"}, "percent", 4)),
        ],
    }

    # 4. what was sold between 9 and 18 March 2020, and the dollar
    funds = Toolkit(list(FUNDS), api_key=API_KEY, start_date="2020-02-03", end_date="2020-04-30", benchmark_ticker=None, progress_bar=False)
    prices = funds.get_historical_data()["Close"].astype(float)
    prices.index = prices.index.astype(str)
    fund_change = prices.loc[HIGH] / prices.loc[LOW] - 1
    sold = pd.Series({FUNDS[ticker]: fund_change[ticker] for ticker in FUNDS})
    sold["S&P 500"] = close[HIGH] / close[LOW] - 1
    sold = sold.sort_values()
    rates = economics.get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    march = rates.loc["2020-03-02":"2020-03-31"].dropna(axis=1, how="all").ffill()
    # the BIS quotes national currency per dollar, so the value of a currency in dollars is its inverse
    in_dollars = march.loc[LOW] / march.loc[HIGH] - 1
    moved = in_dollars.drop("United States")
    moved = moved[moved.abs() > 1e-9]
    currency_change = pd.Series({CURRENCIES[c]: in_dollars[c] for c in CURRENCIES}).sort_values()
    out["dfc-assets"] = {
        "type": "tabs",
        "title": "What was sold for dollars",
        "subtitle": "Change in the closing price of the S&P 500 and of eight exchange-traded funds between 9 and 18 March 2020; and the change in the value of 16 currencies in US dollars over the same days",
        "note": [
            "The funds are iShares 20+ Year Treasury Bond (TLT), iShares 7-10 Year Treasury Bond (IEF), iShares TIPS Bond (TIP), iShares iBoxx $ Investment Grade Corporate Bond (LQD), iShares iBoxx $ High Yield Corporate Bond (HYG), iShares National Muni Bond (MUB), SPDR Gold Shares (GLD) and SPDR Bloomberg 1-3 Month T-Bill (BIL).",
            "The changes are in the closing price on the exchange, without interest or dividends. In these days several bond funds closed below the value of the bonds they held, so a fund's fall can be larger than that of its bonds.",
            "The Bank for International Settlements publishes one reference rate per day in national currency per US dollar. The second tab shows the change in the inverse, the value of each currency in dollars.",
        ],
        "source": f"{FUND_SOURCE}; {INDEX_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("Assets", hbar("Change in price, 9 to 18 March 2020", sold, "Change in price")),
            tab("Currencies", hbar("Change in value against the US dollar, 9 to 18 March 2020", currency_change, "Change against the US dollar")),
        ],
    }

    # 5. the Federal Reserve: total assets, their weekly change and the policy rate
    assets = economics.get_central_bank_balance_sheet(countries="United States", period="weekly")["United States"].dropna()
    # each week is labelled with its Wednesday, the day the balance sheet is drawn up
    assets.index = pd.Index([str((week.end_time - pd.Timedelta(days=2)).date()) for week in assets.index])
    assets = assets * 1_000_000
    weekly = assets.diff()
    two_years = (assets.index >= "2019-01-01") & (assets.index <= "2020-12-31")
    policy = economics.get_central_bank_policy_rate(period="daily")["United States"]
    policy.index = policy.index.astype(str)
    policy_two = policy.loc["2019-01-02":"2020-12-31"].ffill()
    out["dfc-fed"] = {
        "type": "tabs",
        "title": "The Federal Reserve's balance sheet and policy rate",
        "subtitle": "Total assets of the Federal Reserve in US dollars and their change from the week before, weekly, 2 January 2019 to 30 December 2020; and the policy rate, daily, over the same two years",
        "note": [
            "Total assets are those of all Federal Reserve Banks together on Wednesday of each week, from the H.4.1 release. They hold more than bonds: loans to banks and dealers, repurchase agreements and dollars lent to other central banks grew in these weeks as well, so a week's change is more than that week's bond purchases.",
            "The policy rate is the midpoint of the target range for the federal funds rate, on the day a change took effect. The cuts decided on 3 and 15 March 2020 show on 4 and 16 March.",
        ],
        "source": f"{H41_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("Total assets", chart("line", "Total assets of the Federal Reserve", assets[two_years].to_frame("assets"), {"assets": "Total assets"}, "usd", 0, area=True)),
            tab("Weekly change", chart("bar", "Weekly change in the total assets of the Federal Reserve", weekly[two_years].to_frame("change"), {"change": "Change from the week before"}, "usd", 0)),
            tab("Policy rate", chart("line", "Policy rate of the Federal Reserve", policy_two.to_frame("rate"), {"rate": "Policy rate"}, "percent", 4)),
        ],
    }

    # 6. then and now: April 2025, counted from the low of the 10-year yield
    days = 20

    def since(series: pd.Series, start: str, relative: bool = False) -> pd.Series:
        """A series over the 20 trading days after start, as a change or with start at 100."""
        position = series.index.get_loc(start)
        window = series.iloc[position : position + days + 1]
        window = window / window.iloc[0] * 100 if relative else window - window.iloc[0]
        return window.reset_index(drop=True)

    aligned = pd.DataFrame({"2020": since(ten, LOW), "2025": since(ten, LOW_2025)})
    # euros per dollar on the days the Treasury market was open
    euro = rates["Euro Area"].ffill().reindex(ten.index).ffill()
    dollar = pd.DataFrame({"2020": since(euro, LOW, relative=True), "2025": since(euro, LOW_2025, relative=True)})
    out["dfc-then-now"] = {
        "type": "tabs",
        "title": "The 10-year Treasury yield and the dollar after two lows of the yield",
        "subtitle": "Change of the 10-year par yield in percentage points over the 20 trading days after 9 March 2020 and after 4 April 2025; and the value of the US dollar in euros over the same days, day 0 = 100",
        "note": [
            "Day 0 is the day of the low of the 10-year yield: 0.54% on 9 March 2020 and 4.01% on 4 April 2025. Day 20 is 6 April 2020 and 5 May 2025.",
            "The dollar is the reference rate of the Bank for International Settlements in euros per US dollar. On a day without a rate, such as Good Friday, the last rate is used.",
        ],
        "source": f"{TREASURY_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("10-year yield", chart("line", "Change of the 10-year Treasury yield after its low", aligned, {"2020": "From 9 March 2020", "2025": "From 4 April 2025"}, "percent", 4, xname="Trading days after the low of the yield")),
            tab("Dollar", chart("line", "The US dollar in euros after the low of the yield", dollar, {"2020": "From 9 March 2020", "2025": "From 4 April 2025"}, "number", 1, xname="Trading days after the low of the yield")),
        ],
    }

    # the numbers the text uses
    pd.set_option("display.width", 250)
    pd.set_option("display.max_rows", 200)
    change10, change30 = ten.diff(), thirty.diff()
    before = ten.loc[:"2020-03-06"]
    episodes = falls.groupby(falls.index.str[:7]).agg(days=("ten", "size"), ten_min=("ten", "min"), ten_max=("ten", "max"), thirty_max=("thirty", "max"), shares_min=("shares", "min"))
    other = falls[~falls.index.str.startswith("2020-03")]
    span = ten.diff(SPAN)
    b20 = treasury.loc["2020-03-02":"2020-04-09", ["1 Month", "3 Month", "2 Year", "10 Year", "30 Year"]]
    a25 = treasury.loc["2025-04-01":"2025-05-06", ["1 Month", "3 Month", "2 Year", "10 Year", "30 Year"]]
    assets_all = assets.loc[:"2025-06-30"]
    facts = {
        "10y, 30y, S&P on key days": both.loc[["2020-02-19", "2020-03-06", LOW, "2020-03-10", "2020-03-16", "2020-03-17", HIGH, "2020-03-19", "2020-03-20", "2020-03-23", "2020-03-31", "2020-04-30"]].to_dict("index"),
        "rise low->high": (round(ten[HIGH] - ten[LOW], 4), round(thirty[HIGH] - thirty[LOW], 4), round(close[HIGH] / close[LOW] - 1, 4)),
        "trading days low->high": len(ten.loc["2020-03-10":HIGH]),
        "S&P 19 Feb -> 9 Mar, 10y change": (round(close[LOW] / close["2020-02-19"] - 1, 4), round(ten[LOW] - ten["2020-02-19"], 4), round(thirty[LOW] - thirty["2020-02-19"], 4)),
        "10y low before 2020": (before.loc[:"2019-12-31"].idxmin(), before.loc[:"2019-12-31"].min()),
        "10y first below 1%": ten[ten < 0.01].head(1).to_dict(),
        "30y low before 2020, first below 1%": (thirty.loc[:"2019-12-31"].idxmin(), thirty.loc[:"2019-12-31"].min(), thirty[thirty < 0.01].to_dict()),
        "10y lows of 2020": ten.loc["2020-01-02":"2020-12-31"].nsmallest(3).to_dict(),
        "30y high in the rise": (thirty.loc[LOW:"2020-03-31"].idxmax(), thirty.loc[LOW:"2020-03-31"].max()),
        "largest daily rises 10y": change10.nlargest(6).round(4).to_dict(),
        "largest daily rises 30y": change30.nlargest(6).round(4).to_dict(),
        "daily changes 9-23 March": pd.DataFrame({"ten": change10, "thirty": change30, "shares": close.pct_change()}).loc["2020-03-06":"2020-03-24"].round(4).to_dict("index"),
        "7-day rise of 10y: last as large before": span.loc[:"2020-03-17"][span.loc[:"2020-03-17"] >= span[HIGH] - 1e-9].tail(1).round(4).to_dict(),
        "windows: days with a fall of 10%": len(falls),
        "windows: days yield fell / rose": (int((falls["ten"] < 0).sum()), int((falls["ten"] > 0).sum()), int((falls["ten"] == 0).sum())),
        "windows: median, mean change of 10y": (round(falls["ten"].median(), 4), round(falls["ten"].mean(), 4)),
        "windows: by month": episodes.round(4).to_dict("index"),
        "windows: largest rises": falls["ten"].nlargest(8).round(4).to_dict(),
        "windows: largest rise outside March 2020": (other["ten"].idxmax(), round(other["ten"].max(), 4), other["thirty"].idxmax(), round(other["thirty"].max(), 4)),
        "windows: March 2020": falls[falls.index.str.startswith("2020-03")].round(4).to_dict("index"),
        "windows: years": sorted(set(falls.index.str[:4])),
        "split": split.loc[["2020-02-19", "2020-03-06", LOW, HIGH, "2020-03-19", "2020-03-23", "2020-03-31", "2020-04-30"]].round(4).to_dict("index"),
        "split change 9->18, 6->19": ((split.loc[HIGH] - split.loc[LOW]).round(4).to_dict(), (split.loc["2020-03-19"] - split.loc["2020-03-06"]).round(4).to_dict()),
        "real: low and high in March 2020": (split["real"].loc["2020-03-01":"2020-03-31"].idxmin(), split["real"].loc["2020-03-01":"2020-03-31"].min(), split["real"].loc["2020-03-01":"2020-03-31"].idxmax(), split["real"].loc["2020-03-01":"2020-03-31"].max()),
        "real: largest 9-day rises": split["real"].diff(9).nlargest(3).round(4).to_dict(),
        "real: largest rises over 7 days since 2003": (split["real"].index[0], split["real"].diff(7).nlargest(3).round(4).to_dict()),
        "inflation gap low": (split["inflation"].loc["2020-03-01":"2020-03-31"].idxmin(), round(split["inflation"].loc["2020-03-01":"2020-03-31"].min(), 4)),
        "inflation gap: last this low before": split["inflation"].loc[:"2020-03-01"][split["inflation"].loc[:"2020-03-01"] <= split["inflation"]["2020-03-19"]].tail(1).round(4).to_dict(),
        "bills 2020": b20.loc[[LOW, HIGH, "2020-03-25", "2020-03-26", "2020-03-31"]].to_dict("index"),
        "1-month minimum March 2020": (treasury["1 Month"].loc["2020-03-01":"2020-03-31"].idxmin(), treasury["1 Month"].loc["2020-03-01":"2020-03-31"].min()),
        "30y minus 1m": {d: round(treasury["30 Year"][d] - treasury["1 Month"][d], 4) for d in [LOW, HIGH]},
        "sold": sold.round(4).to_dict(),
        "sold 19 Feb -> 9 Mar": (prices.loc[LOW] / prices.loc["2020-02-19"] - 1).round(4).to_dict(),
        "fund prices": prices.loc[[LOW, HIGH, "2020-03-31"]].round(2).to_dict("index"),
        "currencies": currency_change.round(4).to_dict(),
        "currencies that moved, fell": (len(moved), int((moved < 0).sum()), moved[moved >= 0].to_dict(), round(moved.median(), 4)),
        "fx levels": march.loc[[LOW, HIGH], ["Euro Area", "Mexico", "Norway", "United Kingdom", "Japan"]].round(4).to_dict("index"),
        "assets": {d: assets[d] for d in ["2020-03-04", "2020-03-11", "2020-03-18", "2020-03-25", "2020-04-01", "2020-06-10", "2020-12-30"]},
        "assets rise 4 Mar -> 10 Jun": assets["2020-06-10"] - assets["2020-03-04"],
        "assets high of 2020": (assets[two_years].idxmax(), assets[two_years].max()),
        "largest weekly rises to June 2025": (assets_all.index[0], assets_all.diff().nlargest(6).to_dict()),
        "policy steps": policy_two[policy_two.diff() != 0].to_dict(),
        "2025: 10y, 30y, S&P": both.loc["2025-04-01":"2025-04-30"].to_dict("index"),
        "2025: rise 4->11 April": (round(ten["2025-04-11"] - ten[LOW_2025], 4), round(thirty["2025-04-11"] - thirty[LOW_2025], 4), len(ten.loc["2025-04-07":"2025-04-11"])),
        "2025: S&P 2->8 April, 4->11 April": (round(close["2025-04-08"] / close["2025-04-02"] - 1, 4), round(close["2025-04-11"] / close[LOW_2025] - 1, 4)),
        "2025: 5-day rise of 10y, last as large before": ten.diff(5).loc[:"2025-04-10"][ten.diff(5).loc[:"2025-04-10"] >= ten.diff(5)["2025-04-11"] - 1e-9].tail(2).round(4).to_dict(),
        "2025: bills": a25.loc[[LOW_2025, "2025-04-11", "2025-04-30"]].to_dict("index"),
        "2025: split": split.loc[[LOW_2025, "2025-04-11"]].round(4).to_dict("index"),
        "aligned": aligned.iloc[[0, 5, 7, 10, 15, 20]].round(4).to_dict("index"),
        "aligned max": (aligned.max().round(4).to_dict(), aligned.idxmax().to_dict()),
        "day 20": (ten.index[ten.index.get_loc(LOW) + days], ten.index[ten.index.get_loc(LOW_2025) + days]),
        "dollar": dollar.iloc[[0, 5, 7, 9, 10, 15, 20]].round(2).to_dict("index"),
        "dollar max/min": (dollar.max().round(2).to_dict(), dollar.idxmax().to_dict(), dollar.min().round(2).to_dict(), dollar.idxmin().to_dict()),
        "euro per dollar": {d: round(euro[d], 4) for d in [LOW, HIGH, "2020-03-20", LOW_2025, "2025-04-11", "2025-04-30"]},
        "2025 assets": {d: assets[d] for d in ["2025-04-02", "2025-04-09", "2025-04-16", "2025-04-30"]},
        "2025 policy": policy.loc["2025-03-31":"2025-06-30"].agg(["min", "max"]).to_dict(),
        "10y 30 April, 30 June 2025": (ten["2025-04-30"], ten["2025-06-30"]),
        "10y to 2025: last, December 2025 mean, high and low": (later.index[-1], later.iloc[-1], round(later[later.index.str.startswith("2025-12")].mean(), 4), later.idxmax(), later.max(), later.idxmin(), later.min()),
        "10y yearly averages": later.groupby(later.index.str[:4]).mean().round(2).to_dict(),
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
