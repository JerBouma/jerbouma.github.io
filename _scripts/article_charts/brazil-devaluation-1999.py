"""The charts of /articles/brazil-devaluation-1999.

Writes assets/data/article-charts/brazil-devaluation-1999.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (BIS, Global Macro
Database, World Bank and OECD), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/brazil-devaluation-1999.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "brazil-devaluation-1999"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS = "Bank for International Settlements"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def as_str(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def month_end(daily: pd.Series) -> pd.Series:
    """The last quote of each month, left empty when the market was shut for the last week of it."""
    daily = daily.dropna()
    months = daily.index.str[:7]
    last = daily.groupby(months).last()
    last_day = pd.Series(daily.index, index=daily.index).groupby(months).last()
    days_to_month_end = (pd.to_datetime(last_day) + pd.offsets.MonthEnd(0) - pd.to_datetime(last_day)).dt.days
    return last.where(days_to_month_end <= 7)


def charts() -> dict:
    economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
    out = {}

    fx = as_str(economics.get_exchange_rates(period="daily"))
    real = fx["Brazil"].dropna()
    peso = fx["Argentina"].dropna()

    policy = as_str(economics.get_central_bank_policy_rate(period="daily"))["Brazil"].dropna()
    policy_month = policy.groupby(policy.index.str[:7]).last()

    cpi = as_str(economics.get_consumer_price_index(period="monthly"))
    twelve_months = cpi["Brazil"].pct_change(12)

    current_account = as_str(economics.get_current_account_balance_to_gdp_ratio(countries=["Brazil"]))["Brazil"]
    reserves = as_str(economics.get_foreign_exchange_reserves(countries=["Brazil"]))["Brazil"] / 1000

    growth = as_str(economics.get_gross_domestic_product_growth(countries=["Brazil"]))["Brazil"]

    # 1. The defence: the current account deficit and the reserves, yearly
    defence = pd.DataFrame({"Current account": current_account, "Reserves": reserves}).loc["1993":"2002"]
    events = markers(("1997", "Asian crisis"), ("1998", "Russia defaults"))
    out["bz99-defence"] = {
        "type": "tabs",
        "title": "Brazil's current account balance and its reserves",
        "subtitle": "Current account balance as a share of GDP and total reserves in billions of US dollars, yearly, 1993 to 2002",
        "note": [
            "The current account is what Brazil earned abroad minus what it spent there, on goods, services, interest and dividends. A deficit has to be paid for with money borrowed or invested from abroad.",
            "Reserves are the central bank's foreign currency and gold at the end of each year, so they don't show how far they fell within 1998, in the months after Russia's default.",
        ],
        "source": f"{GMD}; World Bank, World Development Indicators",
        "tabs": [
            tab("Current account", line("Current account balance of Brazil as a share of GDP", defence, {"Current account": "Current account"}, "percent", kind="bar", markers=events, min=-0.05, max=0.01)),
            tab("Reserves", line("Total reserves of Brazil", defence, {"Reserves": "Reserves"}, "number", 1, kind="bar", markers=events, yname="Billions of US dollars")),
        ],
    }

    # 2. The break: reais per dollar, daily
    out["bz99-real"] = {
        "type": "tabs",
        "title": "Price of a US dollar in Brazilian reais",
        "subtitle": "Reais per US dollar, daily, July 1998 to December 1999 and January 1997 to December 2025",
        "note": [
            "The rate is the one the Bank for International Settlements reports for each trading day. On 13 January 1999 the central bank moved the band the real could trade in, and on 15 January it let the real float.",
            "At its weakest, on 3 March 1999, a dollar cost 2.20 reais, against 1.21 on 12 January. That is a rise of 82% in the price of a dollar, or a loss of 45% in the dollar value of the real.",
        ],
        "source": f"{BIS}, US dollar exchange rates",
        "tabs": [
            tab(
                "1998 to 1999",
                line(
                    "Price of a US dollar in Brazilian reais",
                    pd.DataFrame({"Reais per dollar": real.loc["1998-07-01":"1999-12-31"]}),
                    {"Reais per dollar": "Reais per dollar"},
                    "ratio",
                    markers=markers(("1998-08-17", "Russia defaults"), ("1998-11-13", "IMF package"), ("1999-01-15", "Real floats"), ("1999-03-04", "Rate to 45%")),
                ),
            ),
            tab(
                "1997 to 2025",
                line(
                    "Price of a US dollar in Brazilian reais",
                    pd.DataFrame({"Reais per dollar": real.loc["1997-01-01":"2025-12-31"]}),
                    {"Reais per dollar": "Reais per dollar"},
                    "ratio",
                    markers=markers(("1999-01-15", "Real floats"), ("2002-10-28", "Lula elected"), ("2015-09-24", "Recession"), ("2020-05-13", "Pandemic")),
                ),
            ),
        ],
    }

    # 3. Prices: inflation over 12 months and the policy rate, monthly (the rate from March 1999)
    prices = pd.DataFrame({"Inflation": twelve_months, "Policy rate": policy_month})
    prices.loc[prices.index < "1999-03", "Policy rate"] = np.nan
    out["bz99-prices"] = {
        "type": "tabs",
        "title": "Inflation and the policy rate in Brazil",
        "subtitle": "Consumer prices on a year earlier and the central bank's policy rate at the end of each month, January 1998 to December 2000 and to December 2025",
        "note": [
            "Inflation is the rise in the consumer price index on the same month a year before. The policy rate is the Selic target set by the central bank's monetary policy committee, at the end of each month.",
            "The rate starts in March 1999. Before that the central bank steered with two rates, a lower and an upper one, and the database shows only the lower one, which understates how high it held rates in the autumn of 1998.",
            "The inflation target for 1999 was 8%, with 2 percentage points either way, and inflation over 1999 came to 8.9%.",
        ],
        "source": f"{BIS}, consumer prices and central bank policy rates",
        "tabs": [
            tab(
                "1998 to 2000",
                line(
                    "Inflation and the policy rate in Brazil",
                    prices.loc["1998-01":"2000-12"],
                    {"Inflation": "Inflation over 12 months", "Policy rate": "Policy rate"},
                    "percent",
                    markers=markers(("1999-01", "Real floats"), ("1999-06", "Inflation target")),
                ),
            ),
            tab(
                "1998 to 2025",
                line(
                    "Inflation and the policy rate in Brazil",
                    prices.loc["1998-01":"2025-12"],
                    {"Inflation": "Inflation over 12 months", "Policy rate": "Policy rate"},
                    "percent",
                    markers=markers(("1999-01", "Real floats"), ("2002-10", "Lula elected"), ("2015-09", "Recession")),
                ),
            ),
        ],
    }

    # 4. Output: real GDP chained from quarterly growth, fourth quarter of 1998 = 100
    level = (1 + growth.loc["1997Q1":"2001Q4"]).cumprod()
    level = level / level.loc["1998Q4"] * 100
    out["bz99-output"] = {
        **line(
            "Real GDP of Brazil",
            pd.DataFrame({"Real GDP": level}),
            {"Real GDP": "Real GDP"},
            "number",
            1,
            markers=markers(("1998Q3", "Russia defaults"), ("1999Q1", "Real floats")),
            min=94,
        ),
        "subtitle": "Real GDP, quarterly, first quarter of 1997 to fourth quarter of 2001, fourth quarter of 1998 = 100",
        "note": [
            "The level is built by chaining the quarterly growth rates, adjusted for inflation and seasonal patterns, with the last quarter before the float set to 100.",
            "In March 1999 the programme agreed with the IMF expected output to fall by 3.5% to 4% over the year. Over 1999 as a whole it was about the same as in 1998.",
        ],
        "source": "OECD, quarterly national accounts",
    }

    # 5. Then and Now: Brazil from December 1998 and Argentina from December 2001, by months
    def by_months(series, start, months=24):
        s = series.loc[start:].iloc[: months + 1]
        return (s / s.iloc[0] * 100).reset_index(drop=True)

    dollar = pd.DataFrame(
        {
            "Brazil": by_months(month_end(real), "1998-12"),
            "Argentina": by_months(month_end(peso), "2001-12"),
        }
    )
    consumer = pd.DataFrame(
        {
            "Brazil": by_months(cpi["Brazil"], "1998-12"),
            "Argentina": by_months(cpi["Argentina"], "2001-12"),
        }
    )
    dollar.index = dollar.index.astype(str)
    consumer.index = consumer.index.astype(str)
    out["bz99-then-now"] = {
        "type": "tabs",
        "title": "The price of a dollar and consumer prices after Brazil's float of 1999 and Argentina's of 2002",
        "subtitle": "Monthly, 24 months from December 1998 (Brazil) and December 2001 (Argentina), that month = 100",
        "note": [
            "Month 0 is the last month before each currency was let go: December 1998 for the real and December 2001 for the peso. The price of a dollar is the last quote of each month.",
            "Argentina's currency market was closed from 10 January to 11 February 2002, so month 1 has no price of a dollar for Argentina.",
        ],
        "source": f"{BIS}, US dollar exchange rates and consumer prices",
        "tabs": [
            tab("Price of a dollar", line("Price of a US dollar in reais and in pesos", dollar, {"Brazil": "Brazil, from Dec 1998", "Argentina": "Argentina, from Dec 2001"}, "number", 1, xname="Months after the last month of the peg")),
            tab("Consumer prices", line("Consumer prices in Brazil and Argentina", consumer, {"Brazil": "Brazil, from Dec 1998", "Argentina": "Argentina, from Dec 2001"}, "number", 1, xname="Months after the last month of the peg")),
        ],
    }

    # Numbers used in the text
    print("real 12 Jan 1999", real.loc["1999-01-12"], "peak", real.loc["1999-01-01":"1999-12-31"].idxmax(), real.loc["1999-01-01":"1999-12-31"].max())
    print("real end 1999", real.loc["1999-12-31"], "rise from 12 Jan", real.loc["1999-12-31"] / real.loc["1999-01-12"] - 1)
    print("real Dec 2025", real.loc["2025-12-31"], "dec 2025 12m inflation", twelve_months.loc["2025-12"], "policy", policy_month.loc["2025-12"])
    print("inflation dec 1998", twelve_months.loc["1998-12"], "dec 1999", twelve_months.loc["1999-12"], "max 1999-2000", twelve_months.loc["1999-01":"2000-12"].max())
    print("growth 1999 avg vs 1998", level.loc["1999Q1":"1999Q4"].mean() / level.loc["1998Q1":"1998Q4"].mean() - 1, "trough", level.idxmin(), level.min())
    print("dollar after 12 months", dollar.loc["12"].to_dict(), "cpi after 12", consumer.loc["12"].to_dict())
    print("peak dollar", dollar.max().to_dict(), "cpi 24", consumer.loc["24"].to_dict())
    print("CA", current_account.loc["1994":"2002"].round(3).to_dict())
    print("Reserves", reserves.loc["1994":"2002"].round(1).to_dict())
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
