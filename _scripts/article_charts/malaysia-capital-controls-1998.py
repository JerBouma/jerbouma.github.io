"""The charts of /articles/malaysia-capital-controls-1998.

Writes assets/data/article-charts/malaysia-capital-controls-1998.json and nothing else.
Exchange rates, policy rates and consumer prices come from the BIS and real GDP from the
Global Macro Database through the Finance Toolkit's Economics module; the stock indices
come through the Toolkit's historical data and need the FMP key in the environment.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/malaysia-capital-controls-1998.py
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

SLUG = "malaysia-capital-controls-1998"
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


def charts() -> dict:
    out = {}

    # 1. Ringgit per US dollar, daily
    economics = Economics(start_date="1996-01-01", end_date="2025-12-31")
    fx = daily(economics.get_exchange_rates(countries=["Malaysia", "Argentina"], period="daily"))
    ringgit = fx[["Malaysia"]].dropna()
    short = ringgit.loc["1996-01-01":"2000-12-31"]
    short.index = short.index.strftime("%Y-%m-%d")
    events = markers(("1997-07-02", "Baht floats"), ("1998-09-02", "Controls and peg"))
    longer = ringgit.loc["1996-01-01":"2025-12-31"].resample("ME").mean()
    longer.index = longer.index.strftime("%Y-%m")
    long_events = markers(("1998-09", "Peg at 3.80"), ("2005-07", "Peg ends"))
    names = {"Malaysia": "Ringgit per dollar"}
    out["mcc-ringgit"] = {
        "type": "tabs",
        "title": "Malaysian ringgit per US dollar",
        "subtitle": "Daily, 1996 to 2000, and monthly averages, 1996 to 2025",
        "note": [
            "The price of one US dollar in ringgit: a higher line is a weaker ringgit. From about 2.52 in June 1997 to 4.73 on 8 January 1998, the ringgit lost about 47% of its value in dollars.",
            "From 2 September 1998 to 21 July 2005 the rate was fixed at 3.80 ringgit per dollar. The longer tab shows monthly averages of the daily rates.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab("1996 to 2000", line("Ringgit per US dollar", short, names, "number", 4, markers=events)),
            tab("1996 to 2025", line("Ringgit per US dollar, monthly average", longer, names, "number", 4, markers=long_events)),
        ],
    }

    # 2. Shares: Kuala Lumpur Composite, weekly, and the region after August 1998
    toolkit = Toolkit(["^KLSE", "^KS11", "^SET.BK"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1996-01-01", end_date="2000-12-31")
    closes = daily(toolkit.get_historical_data()["Close"][["^KLSE", "^KS11", "^SET.BK"]])
    weekly = closes[["^KLSE"]].resample("W-FRI").last()
    weekly.index = weekly.index.strftime("%Y-%m-%d")
    monthly = closes.resample("ME").last().loc["1998-08":"1999-12"]
    rebased = monthly / monthly.loc["1998-08-31"] * 100
    rebased.index = rebased.index.strftime("%Y-%m")
    out["mcc-shares"] = {
        "type": "tabs",
        "title": "Share prices in Malaysia and its neighbours",
        "subtitle": "Kuala Lumpur Composite Index, weekly closes, 1996 to 2000; three indices at month ends, August 1998 = 100",
        "note": [
            "The Kuala Lumpur Composite Index fell from 1,272 on 25 February 1997 to 262.7 on 1 September 1998, a loss of about 79%. The first tab shows the close of each week, so a single day's swing is smoothed out.",
            "The second tab sets the Kuala Lumpur Composite, South Korea's KOSPI and the Stock Exchange of Thailand index to 100 at the end of August 1998. Prices are in local currency and leave out dividends.",
        ],
        "source": PRICES,
        "tabs": [
            tab("Kuala Lumpur, 1996 to 2000", line("Kuala Lumpur Composite Index", weekly, {"^KLSE": "Kuala Lumpur Composite"}, "number", 1, area=True, markers=markers(("1997-07-04", "Baht floats"), ("1998-09-04", "Controls")))),
            tab("Three markets from August 1998", line("Share indices, August 1998 = 100", rebased, {"^KLSE": "Malaysia", "^KS11": "South Korea", "^SET.BK": "Thailand"}, "number", 1, markers=markers(("1999-02", "Exit levy")))),
        ],
    }

    # 3. Policy rate of Bank Negara Malaysia
    rates = daily(economics.get_central_bank_policy_rate(countries=["Malaysia"])).resample("ME").last()
    rates.index = rates.index.strftime("%Y-%m")
    out["mcc-rates"] = {
        **line("Policy rate of Bank Negara Malaysia", rates.loc["1997-01":"2000-12"], {"Malaysia": "Policy rate"}, "percent", 4, area=True, markers=markers(("1997-07", "Baht floats"), ("1998-09", "Controls"))),
        "subtitle": "End of month, 1997 to 2000",
        "note": [
            "The BIS series follows Bank Negara Malaysia's three-month intervention rate, which moved with the money market in 1997 and became a set rate in 1998. It peaked at 11% from February to July 1998 and was cut to 9.5% in August, before the controls, and to 5.5% by August 1999.",
        ],
        "source": BIS_RATES,
    }

    # 4. Real GDP of Malaysia, Thailand and South Korea, 1996 = 100
    gdp = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Malaysia", "Thailand", "South Korea"])
    gdp.index = gdp.index.astype(str)
    gdp = gdp.astype(float)
    output = gdp.loc["1996":"2004"] / gdp.loc["1996"] * 100
    growth = gdp.pct_change().loc["1997":"2000"]
    out["mcc-gdp"] = {
        "type": "tabs",
        "title": "Real GDP of Malaysia, Thailand and South Korea",
        "subtitle": "Total output at constant prices, 1996 to 2004, 1996 = 100, and yearly growth, 1997 to 2000",
        "note": [
            "Real GDP is total output at constant prices, not output per person. Malaysia shrank by 7.4% in 1998 and Thailand by 7.6%; South Korea, which had an IMF programme, by 4.9%.",
            "Thailand's economy was already shrinking in 1997, which is why its line starts lower in the first tab.",
        ],
        "source": GMD,
        "tabs": [
            tab("Level, 1996 = 100", line("Real GDP, 1996 = 100", output, {"Malaysia": "Malaysia", "Thailand": "Thailand", "South Korea": "South Korea"}, "number", 1, markers=markers(("1998", "Controls")))),
            tab("Yearly growth", line("Real GDP growth", growth, {"Malaysia": "Malaysia", "Thailand": "Thailand", "South Korea": "South Korea"}, "percent", 4, kind="bar")),
        ],
    }

    # 5. Then and Now: Argentina from September 2019 next to Malaysia from September 1998
    month_ends = fx.resample("ME").mean()
    months = range(25)
    side = pd.DataFrame(index=[str(m) for m in months])
    side["Malaysia"] = (month_ends.loc["1998-08":"2000-08", "Malaysia"] / month_ends.loc["1998-08", "Malaysia"].iloc[0] * 100).values
    side["Argentina"] = (month_ends.loc["2019-08":"2021-08", "Argentina"] / month_ends.loc["2019-08", "Argentina"].iloc[0] * 100).values
    prices = Economics(start_date="1997-01-01", end_date="2021-12-31")
    inflation = prices.get_inflation_rate(countries=["Malaysia", "Argentina"], period="monthly")
    inflation.index = inflation.index.astype(str)
    side_prices = pd.DataFrame(index=[str(m) for m in months])
    side_prices["Malaysia"] = inflation.loc["1998-08":"2000-08", "Malaysia"].astype(float).values
    side_prices["Argentina"] = inflation.loc["2019-08":"2021-08", "Argentina"].astype(float).values
    names = {"Malaysia": "Malaysia from August 1998", "Argentina": "Argentina from August 2019"}
    out["mcc-argentina"] = {
        "type": "tabs",
        "title": "Malaysia and Argentina after their capital controls",
        "subtitle": "Price of a dollar by months from the controls, month 0 = 100, and inflation, 24 months",
        "note": [
            "Both countries brought in capital controls on 1 September, Malaysia in 1998 and Argentina in 2019. Month 0 is the August before, with the price of a dollar at its monthly average set to 100. The Argentine rate is the official one: a dollar on the parallel market cost more.",
            "Inflation is the change in consumer prices against the same month a year earlier.",
        ],
        "source": f"{BIS_FX}; {BIS_CPI}",
        "tabs": [
            tab("Price of a dollar", {**line("Price of a US dollar, month 0 = 100", side, names, "number", 1), "xname": "Months from the August before the controls"}),
            tab("Inflation", {**line("Inflation", side_prices, names, "percent", 4), "xname": "Months from the August before the controls"}),
        ],
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
