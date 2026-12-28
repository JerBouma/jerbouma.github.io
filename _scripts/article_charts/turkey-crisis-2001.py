"""The charts of /articles/turkey-crisis-2001.

Writes assets/data/article-charts/turkey-crisis-2001.json and nothing else.
Exchange rates, consumer prices and policy rates come from the BIS, the real exchange rate,
current account, government debt, inflation and real GDP from the Global Macro Database through
the Finance Toolkit's Economics module; the Istanbul share index comes through the Toolkit's
historical data and needs the FMP key in the environment.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/turkey-crisis-2001.py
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

SLUG = "turkey-crisis-2001"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, US dollar exchange rates (daily)"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
BIS_CPI = "Bank for International Settlements, consumer prices"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
PRICES = "Daily index closes via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if extra.pop("area", False):
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def daily(frame):
    frame = frame.copy()
    frame.index = pd.to_datetime(frame.index.astype(str))
    return frame.astype(float)


def yearly(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

    # 1. Lira per US dollar, daily 1999 to 2003 and monthly 1999 to 2025
    fx = daily(economics.get_exchange_rates(countries=["Turkey"], period="daily"))[["Turkey"]].dropna()
    short = fx.loc["1999-01-01":"2003-12-31"].copy()
    short.index = short.index.strftime("%Y-%m-%d")
    longer = fx.loc["1999-01-01":"2025-12-31"].resample("ME").mean()
    longer.index = longer.index.strftime("%Y-%m")
    names = {"Turkey": "Lira per dollar"}
    out["tlc-lira"] = {
        "type": "tabs",
        "title": "Turkish lira per US dollar",
        "subtitle": "In new lira (2005), daily, 1999 to 2003, and monthly averages on a log scale, 1999 to 2025",
        "note": [
            "The price of one US dollar in lira: a higher line is a weaker lira. The series is in the new lira of 1 January 2005, which dropped six zeros, so 0.68 on the chart was 680,000 lira in 2001.",
            "On 21 February 2001 a dollar cost 0.68 new lira. The first quote after the float, on 22 February, was 1.16. In early March the rate was near 0.95, and in April it averaged 1.22. The weakest day of 2001 was 18 October, at 1.65, and the weakest of 2002 and 2003 was 24 March 2003, at 1.76.",
            "The longer tab uses monthly averages of the daily rates and a log scale, on which the same percentage fall looks the same size in every decade.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab("1999 to 2003", line("Lira per US dollar", short, names, "number", 4, markers=markers(("2001-02-22", "Float")))),
            tab("1999 to 2025", line("Lira per US dollar, monthly average", longer, names, "number", 4, log=True, markers=markers(("2001-02", "Float"), ("2005-01", "New lira"), ("2018-08", "2018 crisis")))),
        ],
    }

    # 2. Why the peg was fragile: real exchange rate and current account
    reer = yearly(economics.get_real_effective_exchange_rate(countries=["Turkey"])).loc["1995":"2004"]
    current = yearly(economics.get_current_account_balance_to_gdp_ratio(countries=["Turkey"])).loc["1995":"2004"]
    out["tlc-peg"] = {
        "type": "tabs",
        "title": "Turkey's real exchange rate and current account",
        "subtitle": "Real effective exchange rate (index) and current account as a share of GDP, 1995 to 2004",
        "note": [
            "The real effective exchange rate is the lira against the currencies of Turkey's trading partners, corrected for the difference in inflation: a higher value means Turkish goods became dearer abroad. It rose in every year from 1995 to 2000, by about a tenth in 2000, the year of the crawling peg, and fell by almost a fifth in 2001.",
            "The current account went from a deficit of 0.6% of GDP in 1999 to 3.6% in 2000, and to a surplus of 2.0% in 2001, when imports collapsed.",
        ],
        "source": GMD,
        "tabs": [
            tab("Real exchange rate", line("Real effective exchange rate", reer, {"Turkey": "Real exchange rate"}, "number", 1, markers=markers(("2000", "Peg")))),
            tab("Current account", line("Current account balance, % of GDP", current, {"Turkey": "Current account"}, "percent", 4, kind="bar")),
        ],
    }

    # 3. Istanbul shares, daily 2000 to 2001
    toolkit = Toolkit(["XU100.IS"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="2000-01-01", end_date="2001-12-31")
    closes = daily(toolkit.get_historical_data()["Close"][["XU100.IS"]]).dropna()
    closes.index = closes.index.strftime("%Y-%m-%d")
    out["tlc-shares"] = {
        **line("Istanbul Stock Exchange National 100 Index", closes, {"XU100.IS": "ISE National 100"}, "number", 1, area=True, markers=markers(("2000-11-22", "Bank run"), ("2001-02-19", "Sezer and Ecevit"))),
        "subtitle": "Daily closes in lira, 2000 and 2001",
        "note": [
            "The index fell from 19,577 on 18 January 2000 to 7,330 on 4 December 2000 and recovered to 10,170 on 16 February 2001. It fell by 15% on 19 February and by 18% on 21 February 2001, its largest one-day fall in the two years, and reached its low of 7,160 on 29 March 2001.",
            "Prices are in lira without dividends, so the fall in dollars was larger.",
        ],
        "source": PRICES,
    }

    # 4. Real GDP growth and government debt
    growth = yearly(economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Turkey"], growth=True)).loc["1990":"2010"]
    debt = yearly(economics.get_government_debt_to_gdp_ratio(countries=["Turkey"])).loc["1995":"2010"]
    out["tlc-gdp"] = {
        "type": "tabs",
        "title": "Turkey's economy and government debt",
        "subtitle": "Real GDP growth, 1990 to 2010, and government debt as a share of GDP, 1995 to 2010",
        "note": [
            "Real GDP shrank by 5.5% in 2001, as much as in the currency crisis of 1994, and grew by 6.4% in 2002 and by an average of about 7% a year from 2002 to 2007.",
            "Government debt rose from 51% of GDP in 2000 to 76% in 2001, partly because the state took over the losses of the failed and the public banks and partly because of the weaker lira and the smaller economy, and fell back to 57% in 2004.",
        ],
        "source": GMD,
        "tabs": [
            tab("Real GDP growth", line("Real GDP growth", growth, {"Turkey": "Real GDP growth"}, "percent", 4, kind="bar")),
            tab("Government debt", line("Government debt, % of GDP", debt, {"Turkey": "Government debt"}, "percent", 4, area=True, markers=markers(("2001", "Crisis")))),
        ],
    }

    # 5. Inflation and the policy rate
    inflation = economics.get_inflation_rate(countries=["Turkey"], period="monthly")[["Turkey"]].astype(float)
    inflation.index = inflation.index.astype(str)
    policy = daily(economics.get_central_bank_policy_rate(countries=["Turkey"]))[["Turkey"]].resample("ME").last()
    policy.index = policy.index.strftime("%Y-%m")
    monthly = pd.DataFrame({"Inflation": inflation["Turkey"], "Policy rate": policy["Turkey"]}).loc["1999-01":"2025-12"]
    early = monthly.loc["1999-01":"2006-12"]
    yearly_inflation = yearly(economics.get_inflation_rate(countries=["Turkey"], period="yearly")).loc["1980":"2025"]
    out["tlc-inflation"] = {
        "type": "tabs",
        "title": "Inflation and the policy rate in Turkey",
        "subtitle": "Monthly, 1999 to 2025, and yearly inflation, 1980 to 2025",
        "note": [
            "Inflation is the change in consumer prices against the same month a year earlier. It fell to 32% in February 2001, rose to 80% in January 2002 after the lira's fall (the official consumer price index of the time gave about 73%) and came down to 9% by the summer of 2004.",
            "The BIS policy rate for Turkey starts in February 2002, at 57%. In December 2025 inflation was 30.9% and the policy rate 38%.",
            "The yearly tab is the average rise in prices in each year. It was above 30% in every year from 1980 to 2002 except 1982, and fell below 10% in 2004 for the first time in the series.",
        ],
        "source": f"{BIS_CPI}; {BIS_RATES}; {GMD}",
        "tabs": [
            tab("1999 to 2006", line("Inflation and policy rate", early, {"Inflation": "Inflation", "Policy rate": "Policy rate"}, "percent", 4, markers=markers(("2001-02", "Float")))),
            tab("1999 to 2025", line("Inflation and policy rate", monthly, {"Inflation": "Inflation", "Policy rate": "Policy rate"}, "percent", 4, markers=markers(("2001-02", "Float"), ("2018-08", "2018 crisis")))),
            tab("Yearly, 1980 to 2025", line("Inflation, yearly average", yearly_inflation, {"Turkey": "Inflation"}, "percent", 4, area=True)),
        ],
    }

    # 6. Then and Now: the lira in 2001 and 2018, months from the December before
    monthly_fx = fx["Turkey"].resample("ME").mean()
    first = monthly_fx.loc["2000-12":"2002-12"]
    second = monthly_fx.loc["2017-12":"2019-12"]
    dollar = pd.DataFrame(
        {"2001": (first / first.iloc[0] * 100).values, "2018": (second / second.iloc[0] * 100).values},
        index=range(25),
    )
    gdp = yearly(economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Turkey"], growth=True))["Turkey"]
    output = pd.DataFrame(
        {"2001": gdp.loc["2000":"2003"].values, "2018": gdp.loc["2017":"2020"].values},
        index=["Year before", "Crisis year", "Year after", "Two years after"],
    )
    out["tlc-2018"] = {
        "type": "tabs",
        "title": "The lira crises of 2001 and 2018",
        "subtitle": "Price of a dollar by months from the December before (= 100), and real GDP growth",
        "note": [
            "Month 0 is December 2000 for the 2001 crisis and December 2017 for the 2018 crisis, with the monthly average price of a dollar set to 100. At its highest in the 24 months a dollar cost 2.5 times as much in the 2001 crisis (July 2002) and 1.6 times as much in the 2018 crisis (September 2018).",
            "Real GDP growth is yearly: 2000 to 2003 and 2017 to 2020. The 2020 figure includes the pandemic. The banking crisis indicator of the Global Macro Database marks 2001 as a year of banking crisis in Turkey and 2018 not.",
        ],
        "source": f"{BIS_FX}; {GMD}",
        "tabs": [
            tab("Price of a dollar", line("Price of a US dollar, month 0 = 100", dollar, {"2001": "2001", "2018": "2018"}, "number", 1, xname="Months from the December before")),
            tab("Real GDP growth", line("Real GDP growth", output, {"2001": "2001 crisis", "2018": "2018 crisis"}, "percent", 4, kind="bar")),
        ],
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT.relative_to(OUTPUT.parent.parent.parent.parent)}")


if __name__ == "__main__":
    main()
