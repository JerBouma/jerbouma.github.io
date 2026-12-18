"""The charts of /articles/whatever-it-takes-draghi.

Writes assets/data/article-charts/whatever-it-takes-draghi.json and nothing else.
The share indices need the FMP key in FINANCIAL_MODELING_PREP_API_KEY; the other
series come from the Finance Toolkit's Economics module without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/whatever-it-takes-draghi.py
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

SLUG = "whatever-it-takes-draghi"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

OECD = "OECD, long-term interest rates"
BIS_FX = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE = "Bank for International Settlements, central bank policy rates"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
FMP = "Daily index closes via FinancialModelingPrep"

SPEECH_MARKERS = [{"x": "2012-07-26", "label": "Speech"}, {"x": "2012-09-06", "label": "OMT announced"}]

INDICES = {"^IBEX": "IBEX 35 (Spain)", "FTSEMIB.MI": "FTSE MIB (Italy)", "^GDAXI": "DAX (Germany)"}


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=6, area=False, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def text_index(frame):
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    economics = Economics(start_date="2007-01-01", end_date="2025-12-31")
    out = {}

    # ten-year yields and the gap with Germany
    yields = text_index(economics.get_long_term_interest_rate(countries=["Germany", "Italy", "Spain"], period="monthly", rounding=6))
    gap = yields[["Italy", "Spain"]].sub(yields["Germany"], axis=0)

    crisis = yields.loc["2008-01":"2015-12"]
    out["wit-yields"] = {
        "type": "tabs",
        "title": "Ten-year government bond yields of Italy, Spain and Germany",
        "subtitle": "Monthly averages, and the gap of Italy and Spain with Germany in percentage points, January 2008 to December 2015",
        "note": [
            "The yields are monthly averages of daily yields on government bonds with about ten years to run, so the highest days are above the highest months.",
            "The gap is a country's yield minus the German yield in the same month.",
        ],
        "source": OECD,
        "tabs": [
            tab("Yields", line("Ten-year government bond yields", crisis, {"Spain": "Spain", "Italy": "Italy", "Germany": "Germany"}, "percent")),
            tab("Gap with Germany", line("Ten-year yield gap with Germany", gap.loc["2008-01":"2015-12"], {"Spain": "Spain", "Italy": "Italy"}, "percent", markers=[{"x": "2012-07", "label": "Whatever it takes"}])),
        ],
    }

    # the days around the speech
    toolkit = Toolkit(list(INDICES), api_key=os.environ.get("FINANCIAL_MODELING_PREP_API_KEY"), start_date="2012-01-02", end_date="2012-12-31", benchmark_ticker=None)
    closes = text_index(toolkit.get_historical_data()["Close"].astype(float).sort_index())
    window = closes.loc["2012-06-01":"2012-09-28"].dropna()
    rebased = window / window.loc["2012-07-25"] * 100

    euro = economics.get_exchange_rates(period="daily")["Euro Area"].dropna()
    euro.index = euro.index.astype(str)
    dollars = (1 / euro).loc["2012-06-01":"2012-09-28"].to_frame("Euro")

    out["wit-speech"] = {
        "type": "tabs",
        "title": "Share indices and the euro around the speech",
        "subtitle": "Daily closes of the IBEX 35, FTSE MIB and DAX with 25 July 2012 = 100, and US dollars per euro, 1 June to 28 September 2012",
        "note": [
            "The indices are price indices in euros, without dividends. Each is set to 100 on 25 July 2012, the last close before the speech of 26 July.",
            "On 26 July 2012 the IBEX 35 rose 6.1% and the FTSE MIB 5.6%, the largest daily gain of the year for the Spanish index. It had closed at its lowest level of 2012 two days earlier, on the same day as the FTSE MIB and the euro.",
            "The exchange rate is the daily rate the BIS publishes, turned around to dollars per euro.",
        ],
        "source": f"{FMP}; {BIS_FX}",
        "tabs": [
            tab("Share indices", line("Share indices of Spain, Italy and Germany", rebased, INDICES, "number", 2, markers=SPEECH_MARKERS)),
            tab("Euro", line("US dollars per euro", dollars, {"Euro": "US dollars per euro"}, "", 4, markers=SPEECH_MARKERS)),
        ],
    }

    # the yield split into the German yield and the gap
    split = pd.DataFrame({"Germany": yields["Germany"], "Italy gap": gap["Italy"], "Spain gap": gap["Spain"]}).loc["2010-01":"2014-12"]
    out["wit-split"] = {
        "type": "tabs",
        "title": "Ten-year yields of Spain and Italy, split into the German yield and the gap",
        "subtitle": "Monthly averages, the German ten-year yield and the gap above it added up, January 2010 to December 2014",
        "note": [
            "The two areas add up to the country's own ten-year yield. The lower one is what Germany paid in the same month, the upper one what Spain or Italy paid on top of it.",
            "The European Central Bank made no purchase under Outright Monetary Transactions in this period. Its earlier Securities Markets Programme was ended on 6 September 2012.",
        ],
        "source": OECD,
        "tabs": [
            tab("Spain", line("Ten-year yield of Spain", split, {"Germany": "German yield", "Spain gap": "Gap with Germany"}, "percent", area=True, stack=True)),
            tab("Italy", line("Ten-year yield of Italy", split, {"Germany": "German yield", "Italy gap": "Gap with Germany"}, "percent", area=True, stack=True)),
        ],
    }

    # debt, and the interest rate on it against growth
    debt = text_index(economics.get_government_debt_to_gdp_ratio(countries=["Germany", "Italy", "Spain"])).loc["2007":"2015"]
    dynamics = text_index(economics.get_government_debt_dynamics(countries=["Italy", "Spain"])).loc["2007":"2015"]
    differential = pd.DataFrame({country: dynamics[country]["Interest-Growth Differential"] for country in ["Italy", "Spain"]})
    effective = pd.DataFrame({country: dynamics[country]["Effective Interest Rate"] for country in ["Italy", "Spain"]})
    out["wit-debt"] = {
        "type": "tabs",
        "title": "Government debt of Italy, Spain and Germany",
        "subtitle": "General government debt as a share of GDP, the average interest rate paid on the debt, and that rate minus the growth of nominal GDP, yearly, 2007 to 2015",
        "note": [
            "The average interest rate is the interest a government paid in a year divided by its debt at the end of the year before. It moves slowly, because only the part of the debt that is renewed in a year gets the new yield.",
            "The rate minus growth is that average rate minus the growth of GDP in euros. Above zero, the debt ratio rises unless the budget before interest is in surplus.",
        ],
        "source": GMD,
        "tabs": [
            tab("Debt to GDP", line("Government debt as a share of GDP", debt, {"Italy": "Italy", "Spain": "Spain", "Germany": "Germany"}, "percent")),
            tab("Interest rate on the debt", line("Average interest rate paid on government debt", effective, {"Italy": "Italy", "Spain": "Spain"}, "percent")),
            tab("Rate minus growth", line("Interest rate on the debt minus nominal GDP growth", differential, {"Italy": "Italy", "Spain": "Spain"}, "percent")),
        ],
    }

    # then and now: 2022 and 2023
    policy = economics.get_central_bank_policy_rate(period="daily")["Euro Area"].dropna()
    policy.index = policy.index.astype(str)
    policy_month = policy.groupby(policy.index.str[:7]).last().loc["2021-01":"2023-12"].to_frame("Policy rate")
    out["wit-then-now"] = {
        "type": "tabs",
        "title": "Yield gaps with Germany and the policy rate of the European Central Bank",
        "subtitle": "Ten-year yield gap of Italy and Spain with Germany in percentage points, monthly averages, and the main refinancing rate at the end of each month, January 2021 to December 2023, with the gap from January 2008 to December 2025 in the third tab",
        "note": [
            "The gap is a country's ten-year yield minus the German yield in the same month, as in the first chart.",
            "The policy rate is the rate on the main refinancing operations. The deposit rate, which was below zero until July 2022, rose by the same 4.5 percentage points over these months.",
            "Italy's gap was largest in October 2022, at 2.35 percentage points, against 5.18 points in November 2011. Its government debt was 138.4% of GDP in 2022, against 125.9% in 2012.",
            "In December 2025 the gap was 0.74 points for Italy and 0.46 points for Spain, for both the smallest since the autumn of 2008.",
        ],
        "source": f"{OECD}; {BIS_RATE}",
        "tabs": [
            tab("Gap with Germany", line("Ten-year yield gap with Germany", gap.loc["2021-01":"2023-12"], {"Italy": "Italy", "Spain": "Spain"}, "percent")),
            tab("Policy rate", line("Main refinancing rate of the European Central Bank", policy_month, {"Policy rate": "Policy rate"}, "percent", area=True)),
            tab("Gap, 2008 to 2025", line("Ten-year yield gap with Germany, 2008 to 2025", gap.loc["2008-01":"2025-12"], {"Italy": "Italy", "Spain": "Spain"}, "percent", markers=[{"x": "2012-07", "label": "Whatever it takes"}, {"x": "2022-07", "label": "TPI approved"}])),
        ],
    }

    if os.environ.get("WIT_NUMBERS"):
        pd.set_option("display.width", 220)
        pd.set_option("display.max_rows", 400)
        returns = closes.pct_change()
        print(returns.loc["2012-07-19":"2012-08-07"].round(4))
        print("rank of 26 July gain in 2012:", {c: int((returns[c].loc["2012-01-01":"2012-12-31"] > returns[c].loc["2012-07-26"]).sum()) + 1 for c in closes})
        print("lowest close 2012:", closes.idxmin().to_dict(), closes.min().to_dict())
        for end in ["2012-07-30", "2012-08-07", "2012-09-28", "2012-12-28"]:
            print("since 25 July to", end, (closes.loc[end] / closes.loc["2012-07-25"] - 1).round(4).to_dict())
        full = 1 / euro
        year = full.loc["2012-01-01":"2012-12-31"]
        print("euro low", year.idxmin(), round(year.min(), 4), {d: round(full.loc[d], 4) for d in ["2012-07-25", "2012-07-26", "2012-07-27", "2012-09-14", "2012-09-28", "2012-12-31"]})
        print((yields.loc["2011-06":"2015-12"] * 100).round(2).join((gap.loc["2011-06":"2015-12"] * 100).round(2), rsuffix=" gap"))
        print("max yield", yields.loc["2008":"2015"].idxmax().to_dict(), "max gap", gap.loc["2008":"2015"].idxmax().to_dict(), gap.loc["2008":"2015"].max().round(4).to_dict())
        print("gap pre-crisis avg 2008H1", gap.loc["2008-01":"2008-06"].mean().round(4).to_dict())
        print(debt.round(4)); print(effective.round(4)); print(differential.round(4))
        print((gap.loc["2021-01":"2023-12"] * 100).round(2)); print(policy_month.T)
        print("max gap 2021-23", gap.loc["2021-01":"2023-12"].idxmax().to_dict(), gap.loc["2021-01":"2023-12"].max().round(4).to_dict())
        d22 = text_index(economics.get_government_debt_to_gdp_ratio(countries=["Italy", "Spain"])).loc["2019":"2023"]
        print(d22.round(4))
        print((yields.loc["2021-01":"2023-12"] * 100).round(2))
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
