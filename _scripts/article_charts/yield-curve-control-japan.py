"""The charts of /articles/yield-curve-control-japan.

Writes assets/data/article-charts/yield-curve-control-japan.json and nothing else.
The daily yields of Japanese government bonds (Ministry of Finance), the US 10-year yield
(Treasury), the daily policy rates and exchange rates of the BIS, the balance sheets of the
Bank of Japan and the Reserve Bank of Australia and the Australian government bond yields
(Reserve Bank of Australia) all come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/yield-curve-control-japan.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "yield-curve-control-japan"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

MOF = "Ministry of Finance Japan, interest rates of Japanese government bonds"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
BIS_FX = "Bank for International Settlements, US dollar exchange rates"
TREASURY = "U.S. Department of the Treasury, daily par yield curve rates"
BOJ = "Bank of Japan, Bank of Japan Accounts"
RBA = "Reserve Bank of Australia, statistical table F2 (government bond yields)"

# the upper limit the Bank of Japan allowed for the 10-year yield, from its own statements
LIMITS = [("2018-07-31", 0.002), ("2021-03-19", 0.0025), ("2022-12-20", 0.005), ("2023-07-28", 0.01)]
END_OF_CAP = "2024-03-19"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def text_index(data):
    data = data.copy()
    data.index = data.index.astype(str)
    return data


def stats(series, start, end) -> dict:
    part = series.loc[start:end].dropna()
    return {
        "n": len(part),
        "min": (round(float(part.min()), 4), part.idxmin()),
        "max": (round(float(part.max()), 4), part.idxmax()),
        "mean": round(float(part.mean()), 5),
        "first": (part.index[0], round(float(part.iloc[0]), 4)),
        "last": (part.index[-1], round(float(part.iloc[-1]), 4)),
    }


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1998-01-01", end_date="2024-12-31")
    fixedincome = FixedIncome(start_date="2012-01-01", end_date="2024-12-31")

    ten_year = text_index(economics.get_long_term_interest_rate(countries=["Japan", "United States"], period="daily")).astype(float)
    japan = ten_year["Japan"].dropna()
    us = ten_year["United States"].dropna()
    policy = text_index(economics.get_central_bank_policy_rate(countries="Japan", period="daily"))["Japan"].dropna().astype(float)
    yen = text_index(economics.get_exchange_rates(countries="Japan", period="daily"))["Japan"].dropna().astype(float)
    assets = text_index(economics.get_central_bank_balance_sheet(countries="Japan"))["Japan"].dropna().astype(float) / 1e6
    gdp = text_index(economics.get_gross_domestic_product(countries="Japan"))["Japan"].dropna().astype(float) / 1e6
    inflation = text_index(economics.get_inflation_rate(countries="Japan"))["Japan"].dropna().astype(float)
    curve = text_index(fixedincome.get_government_bond_yield_curve(countries="Japan")["Japan"]).astype(float)

    # 1. the 10-year yield and the policy rate, 2012 to 2024
    long_run = pd.DataFrame({"yield": japan, "policy": policy}).loc["2012-01-04":"2024-12-30"].dropna(subset=["yield"])
    out["ycc-yield"] = chart(
        "line",
        "Japan's 10-year government bond yield and policy rate",
        long_run,
        {"yield": "10-year yield", "policy": "Policy rate"},
        "percent",
        4,
        subtitle="Japan, daily, 4 January 2012 to 30 December 2024",
        note=[
            "The Bank of Japan aimed for a 10-year yield of around 0% from 21 September 2016. It allowed about 0.1 percentage points on either side at first, about 0.2 from 31 July 2018, 0.25 from 19 March 2021 and 0.5 from 20 December 2022. From 28 July 2023 it bought at 1.0%, and the target ended on 19 March 2024.",
            "The yield is the Ministry of Finance's 10-year rate at the close of each trading day, read from a curve through the prices of all government bonds. It can therefore stand a few basis points away from the yield of the one bond the Bank named in its purchase offers.",
            "The policy rate is the rate in the series of the Bank for International Settlements. The line is absent from 4 April 2013 to 20 September 2016, when the Bank steered the amount of money it created and named no rate. It shows -0.1% from 21 September 2016, although the Bank had charged that rate on part of banks' balances since 16 February 2016, and the middle of the range of 0% to 0.1% from 21 March 2024.",
        ],
        source=f"{MOF}; {BIS_RATES}",
    )

    # 2. the curve before and after the cap: 2-, 10- and 30-year yields
    flat = curve.loc["2015-01-05":"2017-12-29", ["2Y", "10Y", "30Y"]].dropna()
    out["ycc-curve"] = chart(
        "line",
        "Japanese government bond yields by maturity",
        flat,
        {"2Y": "2-year", "10Y": "10-year", "30Y": "30-year"},
        "percent",
        4,
        subtitle="Japan, daily, 5 January 2015 to 29 December 2017: yields of government bonds with 2, 10 and 30 years to maturity",
        note=[
            "The Bank of Japan announced its negative interest rate on 29 January 2016 and the target for the 10-year yield on 21 September 2016.",
            "The yields are the Ministry of Finance's rates at the close of each trading day for a bond with exactly that maturity, read from a curve through the prices of all government bonds.",
        ],
        source=MOF,
    )

    # 3. the Bank of Japan's balance sheet
    balance = pd.DataFrame({"assets": assets, "change": assets.diff(12)}).loc["2012-01":"2024-12"]
    out["ycc-balance"] = {
        "type": "tabs",
        "title": "Total assets of the Bank of Japan",
        "subtitle": "Japan, end of month, January 2012 to December 2024, trillions of yen",
        "note": [
            "Total assets hold everything the Bank owns: government bonds, which are by far the largest part, and also loans to banks, shares in exchange-traded funds and foreign currency.",
            "The loans to banks grew by tens of trillions of yen during the pandemic in 2020 and were repaid in 2022, so the change over twelve months in those years says little about bond purchases.",
        ],
        "source": BOJ,
        "tabs": [
            tab("Change over 12 months", chart("bar", "Change in total assets over twelve months", balance, {"change": "Change over 12 months"}, "number", 1)),
            tab("Level", chart("line", "Total assets", balance, {"assets": "Total assets"}, "number", 1, area=True)),
        ],
    }

    # 4. the gap with the US yield and the yen
    daily = pd.DataFrame({"japan": japan, "us": us, "yen": yen}).dropna()
    daily["gap"] = daily["us"] - daily["japan"]
    recent = daily.loc["2021-01-04":"2024-12-30"]
    out["ycc-yen"] = {
        "type": "tabs",
        "title": "US and Japanese 10-year yields and the yen",
        "subtitle": "Daily, 4 January 2021 to 30 December 2024: 10-year government bond yields of the United States and Japan, and yen per US dollar",
        "note": [
            "A higher number of yen per dollar is a weaker yen. Days on which one of the three markets was closed are left out.",
            "The US yield is the Treasury's 10-year par yield and the Japanese yield the Ministry of Finance's 10-year rate. Both are quoted with coupons twice a year, so they can be subtracted.",
        ],
        "source": f"{TREASURY}; {MOF}; {BIS_FX}",
        "tabs": [
            tab("10-year yields", chart("line", "10-year government bond yields", recent, {"us": "United States", "japan": "Japan"}, "percent", 4)),
            tab("Yen per dollar", chart("line", "Yen per US dollar", recent, {"yen": "Yen per US dollar"}, "number", 2)),
        ],
    }

    # 5. the exit: the yield against the upper limit, and the curve on the last day of the 0.25% limit
    limit = pd.Series(np.nan, index=japan.index)
    for start, level in LIMITS:
        limit.loc[start:] = level
    limit.loc[END_OF_CAP:] = np.nan
    exit_frame = pd.DataFrame({"yield": japan, "limit": limit}).loc["2022-01-04":"2024-12-30"]
    # where it stands: the same series to the last trading day of 2025, in a fetch of its own
    japan_2025 = text_index(Economics(start_date="2022-01-01", end_date="2025-12-31").get_long_term_interest_rate(countries="Japan", period="daily"))["Japan"].dropna().astype(float)
    limit_2025 = pd.Series(np.nan, index=japan_2025.index)
    for start, level in LIMITS:
        limit_2025.loc[start:] = level
    limit_2025.loc[END_OF_CAP:] = np.nan
    exit_2025 = pd.DataFrame({"yield": japan_2025, "limit": limit_2025}).loc["2022-01-04":"2025-12-30"]
    maturities = ["1Y", "2Y", "3Y", "4Y", "5Y", "6Y", "7Y", "8Y", "9Y", "10Y", "15Y", "20Y"]
    dent = pd.DataFrame({"2022-12-19": curve.loc["2022-12-19", maturities], "2024-12-30": curve.loc["2024-12-30", maturities]})
    dent.index = [f"{m[:-1]} years" if m != "1Y" else "1 year" for m in maturities]
    out["ycc-exit"] = {
        "type": "tabs",
        "title": "Japan's 10-year yield and the Bank of Japan's upper limit",
        "subtitle": "Japan, daily, 4 January 2022 to 30 December 2024 and to 30 December 2025, and the yield per maturity on 19 December 2022 and 30 December 2024",
        "note": [
            "The upper limit is the highest 10-year yield the Bank of Japan said it would allow: 0.25% until 19 December 2022, 0.5% from 20 December 2022 and 1.0% from 28 July 2023, the yield at which it offered to buy every day. It ends on 19 March 2024, when the Bank dropped the target.",
            "The second tab runs the same 10-year yield to 30 December 2025, when it closed at 2.07%, its highest level since February 1999. The policy rate stood at 0.25% from August 2024, 0.5% from January 2025 and 0.75% from the last days of December 2025.",
            "The third tab shows the yield of each maturity on the last day of the 0.25% limit and at the end of 2024. The maturities are not evenly spaced: the steps after 10 years are 5 years each.",
        ],
        "source": f"{MOF}; upper limit from the Bank of Japan's statements on monetary policy",
        "tabs": [
            tab("2022 to 2024", chart("line", "10-year yield and upper limit", exit_frame, {"yield": "10-year yield", "limit": "Upper limit"}, "percent", 4)),
            tab("2022 to 2025", chart("line", "10-year yield and upper limit", exit_2025, {"yield": "10-year yield", "limit": "Upper limit"}, "percent", 4)),
            tab("Yield per maturity", chart("line", "Yield per maturity", dent, {"2022-12-19": "19 December 2022", "2024-12-30": "30 December 2024"}, "percent", 4, xname="Years to maturity")),
        ],
    }

    # 6. then and now: the Reserve Bank of Australia's target for the 3-year yield
    australia = Economics(start_date="2019-01-01", end_date="2022-12-31")
    au_fixedincome = FixedIncome(start_date="2019-01-01", end_date="2022-12-31")
    au_curve = text_index(au_fixedincome.get_government_bond_yield_curve(countries="Australia")["Australia"]).astype(float)
    cash = text_index(australia.get_central_bank_policy_rate(countries="Australia", period="daily"))["Australia"].dropna().astype(float)
    au_assets = text_index(australia.get_central_bank_balance_sheet(countries="Australia"))["Australia"].dropna().astype(float) / 1e3
    au = pd.DataFrame({"2Y": au_curve["2Y"], "3Y": au_curve["3Y"], "cash": cash}).dropna(subset=["2Y", "3Y"])
    au["cash"] = au["cash"].ffill()
    out["ycc-then-now"] = chart(
        "line",
        "Australian government bond yields and the cash rate target",
        au.loc["2020-01-02":"2021-12-31"],
        {"3Y": "3-year yield", "2Y": "2-year yield", "cash": "Cash rate target"},
        "percent",
        4,
        subtitle="Australia, daily, 2 January 2020 to 31 December 2021: yields of government bonds with 2 and 3 years to maturity, and the Reserve Bank of Australia's cash rate target",
        note=[
            "The Reserve Bank of Australia set a target of around 0.25% for the 3-year government bond yield on 19 March 2020, lowered it to around 0.1% on 3 November 2020 and dropped it on 2 November 2021.",
            "The target applied to one bond, which from late 2020 was the bond maturing in April 2024. The yields here are for a maturity of exactly 2 and 3 years, read between the bonds on either side. By October 2021 the April 2024 bond had two and a half years left, so its yield lay between the two lines. The 3-year line rose above 0.1% in 2021 because it had moved on to bonds that mature after April 2024.",
        ],
        source=f"{RBA}; {BIS_RATES}",
    )

    # the numbers the text uses
    cap = japan.loc["2016-09-21":"2022-12-19"]
    whole = japan.loc["2016-09-21":"2024-03-18"]
    moves = japan.diff()
    long_japan = text_index(Economics(start_date="1986-01-01", end_date="2024-12-31").get_long_term_interest_rate(countries="Japan", period="daily"))["Japan"].dropna().astype(float)
    long_yen = text_index(Economics(start_date="1980-01-01", end_date="2024-12-31").get_exchange_rates(countries="Japan", period="daily"))["Japan"].dropna().astype(float)
    long_moves = long_japan.diff()
    long_japan_2025 = text_index(Economics(start_date="1986-01-01", end_date="2025-12-31").get_long_term_interest_rate(countries="Japan", period="daily"))["Japan"].dropna().astype(float)
    first_2022 = daily.loc["2022-01-01":].index[0]
    spread = (curve["30Y"] - curve["2Y"]).dropna()
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "policy rate changes": policy[policy.diff().fillna(1) != 0].to_dict(),
        "yield 2012 first / 2013-04-03,04 / 2016-01-28,29 / first negative": (japan.iloc[0], japan.loc["2013-04-03"], japan.loc["2013-04-04"], japan.loc["2016-01-28"], japan.loc["2016-01-29"], japan[japan < 0].index[0]),
        "yield 2016 low": stats(japan, "2016-01-01", "2016-09-20"),
        "yield 2016-09-20, 21": (japan.loc["2016-09-20"], japan.loc["2016-09-21"]),
        "narrow cap 2016-09-21..2022-12-19": stats(japan, "2016-09-21", "2022-12-19"),
        "narrow cap: days beyond 0.25 above/below, largest abs": (int((cap > 0.0025).sum()), int((cap < -0.0025).sum()), float(cap.abs().max())),
        "first range 2016-09-21..2018-07-30": (stats(japan, "2016-09-21", "2018-07-30"), "days beyond 0.1", int((japan.loc["2016-09-21":"2018-07-30"].abs() > 0.001).sum())),
        "second range 2018-07-31..2021-03-18": stats(japan, "2018-07-31", "2021-03-18"),
        "third range 2021-03-19..2022-12-19": stats(japan, "2021-03-19", "2022-12-19"),
        "whole cap 2016-09-21..2024-03-18": stats(whole, None, None),
        "us same days as narrow cap": stats(us, "2016-09-21", "2022-12-19"),
        "us on japanese cap days only": stats(daily["us"], "2016-09-21", "2022-12-19"),
        "curve start of 2016, 28 Jan, lows": {m: (curve[m].loc["2016-01-04"], curve[m].loc["2016-01-28"], stats(curve[m], "2016-01-01", "2016-12-31")["min"]) for m in ["2Y", "10Y", "20Y", "30Y", "40Y"]},
        "curve 2016-09-20, 21, 2016-12-30, 2017-12-29": curve.loc[["2016-09-20", "2016-09-21", "2016-12-30", "2017-12-29"], ["2Y", "10Y", "30Y"]].to_dict("index"),
        "30Y minus 2Y: 2016-01-28, low, 2016-09-20, 2016-12-30, 2017-12-29": (round(spread.loc["2016-01-28"], 4), stats(spread, "2016-01-01", "2016-12-31")["min"], round(spread.loc["2016-09-20"], 4), round(spread.loc["2016-12-30"], 4), round(spread.loc["2017-12-29"], 4)),
        "30Y 2015 range": stats(curve["30Y"], "2015-01-01", "2015-12-31"),
        "assets trillion yen": assets.loc[["2013-03", "2016-08", "2016-09", "2019-12", "2021-12", "2022-12", "2023-01", "2023-12", "2024-02", "2024-03", "2024-12"]].round(1).to_dict(),
        "assets change over 12 months": assets.diff(12).loc[["2013-12", "2014-12", "2015-12", "2016-08", "2016-09", "2016-12", "2017-12", "2018-12", "2019-12", "2020-12", "2021-12", "2022-12", "2023-12", "2024-12"]].round(1).to_dict(),
        "assets mean yearly change 2017-2019, 2014-2016": (round(assets.diff(12).loc[["2017-12", "2018-12", "2019-12"]].mean(), 1), round(assets.diff(12).loc[["2014-12", "2015-12", "2016-12"]].mean(), 1)),
        "assets change 2016-09..2019-12 per year": round((assets.loc["2019-12"] - assets.loc["2016-09"]) / (39 / 12), 1),
        "assets largest monthly rises since": (assets.index[0], assets.diff().sort_values().tail(4).round(1).to_dict()),
        "assets max": (round(assets.max(), 1), assets.idxmax()),
        "gdp trillion yen": gdp.loc["2012":].round(1).to_dict(),
        "assets to gdp 2016-09/2016, 2023-12/2023, 2013-03/2012": (round(assets.loc["2016-09"] / gdp.loc["2016"], 3), round(assets.loc["2023-12"] / gdp.loc["2023"], 3), round(assets.loc["2013-03"] / gdp.loc["2012"], 3)),
        "first common day of 2022": (first_2022, daily.loc[first_2022].round(4).to_dict()),
        "2021-12-30/31": (daily.loc["2021-12-28":"2021-12-31"].round(4).to_dict("index")),
        "2022-10-21": daily.loc["2022-10-21"].round(4).to_dict(),
        "yen weakest 2022, 2024": (stats(yen, "2022-01-01", "2022-12-31")["max"], stats(yen, "2024-01-01", "2024-12-31")["max"]),
        "yen fall first day 2022 to 2022-10-21 (value of yen in dollars)": round(daily.loc[first_2022, "yen"] / daily.loc["2022-10-21", "yen"] - 1, 4),
        "yen on days": {d: round(yen.loc[d], 2) for d in ["2016-09-21", "2021-12-31", "2022-09-22", "2022-10-21", "2022-12-19", "2022-12-20", "2024-03-18", "2024-03-19", "2024-07-03", "2024-12-31"]},
        "yen last time weaker than 2022 peak / 2024 peak": (long_yen.loc[:"2021-12-31"][long_yen.loc[:"2021-12-31"] >= yen.loc["2022-10-21"]].index[-1], long_yen.loc[:"2021-12-31"][long_yen.loc[:"2021-12-31"] >= yen.loc["2024-07-03"]].index[-1]),
        "gap": {d: round(daily.loc[d, "gap"], 4) for d in [first_2022, "2022-10-21", "2022-12-19", "2023-10-19", "2024-03-19", "2024-12-30"]},
        "gap max": stats(daily["gap"], "2021-01-01", "2024-12-30"),
        "gap widening first day 2022 to 2022-10-21: total, us part, japan part": (round(daily.loc["2022-10-21", "gap"] - daily.loc[first_2022, "gap"], 4), round(daily.loc["2022-10-21", "us"] - daily.loc[first_2022, "us"], 4), round(daily.loc["2022-10-21", "japan"] - daily.loc[first_2022, "japan"], 4)),
        "correlation yen and gap, levels": {f"{a}..{b}": round(daily.loc[a:b, ["gap", "yen"]].corr().iloc[0, 1], 3) for a, b in [("2016-09-21", "2021-12-31"), ("2022-01-01", "2022-12-19"), ("2022-01-01", "2024-12-30"), ("2021-01-04", "2024-12-30")]},
        "yen 2022-12-19 to 20 change in dollars per yen": round(yen.loc["2022-12-19"] / yen.loc["2022-12-20"] - 1, 4),
        "yield around steps": {d: japan.loc[d] for d in ["2022-12-19", "2022-12-20", "2022-12-21", "2023-01-13", "2023-01-17", "2023-01-18", "2023-07-27", "2023-07-28", "2023-07-31", "2023-10-30", "2023-10-31", "2023-11-01", "2024-03-18", "2024-03-19", "2024-03-21", "2024-12-30"]},
        "days at or above 0.50 between 2022-12-20 and 2023-07-27": (int((japan.loc["2022-12-20":"2023-07-27"] >= 0.005).sum()), japan.loc["2022-12-20":"2023-07-27"][japan.loc["2022-12-20":"2023-07-27"] >= 0.005].index.tolist()),
        "0.5 range 2022-12-20..2023-07-27": stats(japan, "2022-12-20", "2023-07-27"),
        "1.0 range 2023-07-28..2024-03-18": stats(japan, "2023-07-28", "2024-03-18"),
        "after 2024-03-19": stats(japan, "2024-03-19", "2024-12-30"),
        "largest daily rises 2012-2024": moves.sort_values().tail(5).round(4).to_dict(),
        "largest daily moves 2024-03-11..2024-03-29": moves.loc["2024-03-11":"2024-03-29"].round(4).to_dict(),
        "last daily rise of 15bp or more before 2022-12-20": long_moves.loc[:"2022-12-19"][long_moves.loc[:"2022-12-19"] >= 0.0015 - 1e-9].index[-3:].tolist(),
        "yield last time at or above: 0.43, 0.96, 1.11": {level: long_japan.loc[:before][long_japan.loc[:before] >= level].index[-1] for level, before in [(0.0043, "2022-12-19"), (0.0096, "2023-10-31"), (0.0112, "2024-12-26")]},
        "yield max 2024": stats(japan, "2024-01-01", "2024-12-30")["max"],
        "2025: last close, range, last time as high before 2025": (japan_2025.index[-1], japan_2025.iloc[-1], stats(japan_2025, "2025-01-01", "2025-12-31"), long_japan_2025.loc[:"2024-12-31"][long_japan_2025.loc[:"2024-12-31"] >= japan_2025.iloc[-1]].index[-1]),
        "dent 2022-12-19": curve.loc["2022-12-19", ["7Y", "8Y", "9Y", "10Y", "15Y"]].to_dict(),
        "dent: days in 2022 with 9Y above 10Y, first": (int((curve["9Y"] > curve["10Y"]).loc["2022-01-01":"2022-12-19"].sum()), curve.index[(curve["9Y"] > curve["10Y"]) & (curve.index >= "2022-01-01")][0], int((curve["9Y"] > curve["10Y"]).loc["2012-01-01":"2021-12-31"].sum())),
        "dent after: 2022-12-20, 2023-07-28, 2024-12-30 (9Y, 10Y)": curve.loc[["2022-12-20", "2023-01-13", "2023-07-28", "2024-12-30"], ["8Y", "9Y", "10Y", "15Y"]].to_dict("index"),
        "inflation: mean 2016-09..2022-03, months above 2% from 2022-04, max": (round(inflation.loc["2016-09":"2022-03"].mean(), 4), int((inflation.loc["2022-04":"2024-12"] > 0.02).sum()), len(inflation.loc["2022-04":"2024-12"]), round(inflation.max(), 4), inflation.idxmax()),
        "inflation 2022-03, 2022-04, 2022-12, 2024-03, 2024-12; last month at 2022-04 level before": (inflation.loc[["2022-03", "2022-04", "2022-12", "2024-03", "2024-12"]].round(4).to_dict()),
        "inflation mean 2013-04..2016-08": round(inflation.loc["2013-04":"2016-08"].mean(), 4),
        "au cash changes": cash[cash.diff().fillna(1) != 0].to_dict(),
        "au 2020-03-18..20": au.loc["2020-03-17":"2020-03-23"].to_dict("index"),
        "au target 0.25 period 2020-03-20..2020-11-02": {m: stats(au[m], "2020-03-20", "2020-11-02") for m in ["2Y", "3Y"]},
        "au target 0.10 period 2020-11-03..2021-10-26": {m: stats(au[m], "2020-11-03", "2021-10-26") for m in ["2Y", "3Y"]},
        "au 2021-10-22..2021-11-05": au.loc["2021-10-22":"2021-11-05"].to_dict("index"),
        "au 2Y rise 26 to 29 Oct 2021, 3Y": (round(au.loc["2021-10-29", "2Y"] - au.loc["2021-10-26", "2Y"], 4), round(au.loc["2021-10-29", "3Y"] - au.loc["2021-10-26", "3Y"], 4)),
        "au trading days of the target 2020-03-20..2021-11-01": len(au.loc["2020-03-20":"2021-11-01"]),
        "au 2021-12-31, 2022-05-03, 2022-12-30": au.loc[["2021-12-31", "2022-05-03", "2022-12-30"]].to_dict("index"),
        "au assets A$bn": (au_assets.index[:1].tolist(), au_assets.loc["2020-02":"2020-03"].round(0).to_dict(), au_assets.loc["2021-10":"2021-11"].round(0).to_dict()),
    }
    for name, value in summary.items():
        print(name, ":", value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
