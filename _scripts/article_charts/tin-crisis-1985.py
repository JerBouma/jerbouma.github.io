"""The charts of /articles/tin-crisis-1985.

Writes assets/data/article-charts/tin-crisis-1985.json and nothing else.
The monthly commodity prices and the daily exchange rates come from the Finance Toolkit's
Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/tin-crisis-1985.py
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

SLUG = "tin-crisis-1985"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK_SHEET = "World Bank, Commodity Price Data (The Pink Sheet)"
BIS = "Bank for International Settlements, bilateral exchange rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", area=False, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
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


def months(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def around(series: pd.Series, month: str, before: int = 12, after: int = 48) -> pd.Series:
    """The series from some months before a month to some months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position - before : position + after + 1]
    return (window / series.loc[month] * 100).set_axis(range(-before, after + 1))


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    out = {}

    metals = ["Tin", "Copper", "Aluminum"]
    prices = months(economics.get_commodity_prices(commodity=metals))
    real = months(economics.get_commodity_prices(commodity=metals, deflate_with="United States"))
    tin = prices["Tin"]

    out["tin-price"] = {
        "type": "tabs",
        "title": "Tin price",
        "subtitle": "Average price of each month in US dollars per tonne: January 1975 to December 1990, and January 1960 to December 2025 in dollars of December 2025",
        "note": [
            "Each point is the average price of a month. Tin did not trade on the London Metal Exchange between 24 October 1985 and June 1989, so the prices of those months come from other markets.",
            "The second tab is the same series corrected for the rise in US consumer prices, in dollars of December 2025. In those dollars October 1985 comes to $36,940 a tonne, June 1986 to $15,916 and December 2025 to $41,220. The US consumer price index has no figure for October 2025, so that month is missing.",
            "Tin fell to $5,378 in June 1986, rose to $10,196 in April 1989 and averaged $5,615 in December 1990. Without correcting for prices, the monthly average first passed that of October 1985 in February 2007.",
        ],
        "source": PINK_SHEET,
        "tabs": [
            tab("1975 to 1990", line("Tin price", prices.loc["1975-01":"1990-12"], {"Tin": "Tin"}, "number", 0, area=True)),
            tab("1960 to 2025, real", line("Tin price in dollars of December 2025", real.loc["1960-01":"2025-12"], {"Tin": "Tin"}, "number", 0, area=True)),
        ],
    }

    base = real.loc["1960-01":"1969-12"].mean()
    index = real / base * 100
    yearly = index.groupby(index.index.str[:4]).mean()
    out["tin-metals"] = line(
        "Real prices of tin, copper and aluminium",
        index.loc["1970-01":"1990-12"],
        {"Tin": "Tin", "Copper": "Copper", "Aluminum": "Aluminium"},
        "number",
        1,
        subtitle="Average price of each month corrected for US consumer prices, January 1970 to December 1990, average of 1960 to 1969 = 100",
        note=[
            "Each price is divided by the US consumer price index and set to 100 at its own average of 1960 to 1969, so a value of 200 means the metal bought twice as much as it did in the 1960s.",
            "Copper and aluminium had no buffer stock or export quotas in these years, which makes them the comparison for what a metal price did without support.",
        ],
        source=PINK_SHEET,
    )

    # tin in pounds and in ringgit: the dollar price times the average exchange rate of the month
    rates = economics.get_exchange_rates(period="daily")[["United Kingdom", "Malaysia"]].astype(float)
    monthly_rates = rates.groupby(rates.index.astype(str).str[:7]).mean()
    currencies = pd.DataFrame(
        {
            "Dollars": tin,
            "Pounds": tin * monthly_rates["United Kingdom"],
            "Ringgit": tin * monthly_rates["Malaysia"],
        }
    ).loc["1980-01":"1987-12"]
    currency_index = (currencies / currencies.loc["1984-01":"1984-12"].mean() * 100).loc["1984-01":"1986-12"]
    out["tin-currencies"] = {
        "type": "tabs",
        "title": "Tin price in dollars, pounds and ringgit",
        "subtitle": "Average price of each month: January 1984 to December 1986 with the average of 1984 = 100, and in pounds per tonne, January 1980 to December 1987",
        "note": [
            "The price in pounds and in Malaysian ringgit is the dollar price of the month times the average of the daily exchange rates of that month. It is close to the price quoted in London and Kuala Lumpur and not the same number.",
            "From March to October 1985 a dollar went from 0.895 to 0.703 pounds, which is why the same tonne of tin rose 10.5% in dollars and fell 13.1% in pounds.",
        ],
        "source": f"{PINK_SHEET}; {BIS}",
        "tabs": [
            tab("Three currencies", line("Tin price in three currencies", currency_index, {"Dollars": "In dollars", "Pounds": "In pounds", "Ringgit": "In ringgit"}, "number", 1)),
            tab("In pounds", line("Tin price in pounds per tonne", currencies, {"Pounds": "Tin in pounds"}, "number", 0, area=True)),
        ],
    }

    coffee = months(economics.get_commodity_prices(commodity=["Coffee Arabica", "Coffee Robusta"]))
    arabica = coffee["Coffee Arabica"]
    compare = pd.DataFrame({"Tin": around(tin, "1985-10"), "Coffee": around(arabica, "1989-06")})
    out["tin-coffee"] = {
        "type": "tabs",
        "title": "Tin after 1985 and coffee after 1989",
        "subtitle": "Average price of each month: by months from October 1985 for tin and from June 1989 for arabica coffee, that month = 100; and coffee in US dollars per kilogram, January 1985 to December 1993",
        "note": [
            "Month 0 is the last month in which the agreement supported the price: October 1985 for tin and June 1989 for coffee, whose export quotas were suspended on 4 July 1989. Month 48 is October 1989 and June 1993.",
            "Arabica and robusta are the two kinds of coffee the World Bank quotes. The comparison uses arabica, the larger of the two in world trade.",
        ],
        "source": PINK_SHEET,
        "tabs": [
            tab("Months from the end of support", line("Price by months from the end of support", compare, {"Tin": "Tin, 1985", "Coffee": "Arabica coffee, 1989"}, "number", 1, xname="Months from the last month of support")),
            tab("Coffee, 1985 to 1993", line("Coffee price", coffee.loc["1985-01":"1993-12"], {"Coffee Arabica": "Arabica", "Coffee Robusta": "Robusta"}, "ratio", 2)),
        ],
    }

    # the numbers used in the text
    r = real["Tin"]
    y = tin.groupby(tin.index.str[:4]).mean()
    c = currencies
    facts = {
        "tin 1985-01..1986-12": tin.loc["1985-01":"1986-12"].round(0).to_dict(),
        "tin oct 1985, jun 1986, fall": (tin.loc["1985-10"], tin.loc["1986-06"], tin.loc["1986-06"] / tin.loc["1985-10"] - 1),
        "tin nov 1985 / oct 1985": tin.loc["1985-11"] / tin.loc["1985-10"] - 1,
        "tin apr 1986 / mar 1986": tin.loc["1986-04"] / tin.loc["1986-03"] - 1,
        "tin record to 1990": (tin.loc[:"1990-12"].idxmax(), tin.loc[:"1990-12"].max()),
        "tin yearly 1970-1990": y.loc["1970":"1990"].round(0).to_dict(),
        "tin 1980 avg / 1972 avg": y.loc["1980"] / y.loc["1972"],
        "tin average nov 1982..oct 1985, min, max": (tin.loc["1982-11":"1985-10"].mean(), tin.loc["1982-11":"1985-10"].min(), tin.loc["1982-11":"1985-10"].max()),
        "tin high 1986-1990": (tin.loc["1986-01":"1990-12"].idxmax(), tin.loc["1986-01":"1990-12"].max()),
        "tin dec 1990, vs oct 1985": (tin.loc["1990-12"], tin.loc["1990-12"] / tin.loc["1985-10"] - 1),
        "first month tin above oct 1985": [m for m in tin.loc["1985-11":].index if tin.loc[m] > tin.loc["1985-10"]][:1],
        "tin low after oct 1985": (tin.loc["1985-10":].idxmin(), tin.loc["1985-10":].min()),
        "real oct 1985, jun 1986": (r.loc["1985-10"], r.loc["1986-06"]),
        "real record": (r.idxmax(), r.max()),
        "real high after oct 1985": (r.loc["1985-11":].idxmax(), r.loc["1985-11":].max()),
        "real months above oct 1985 after it": [m for m in r.loc["1985-11":].index if r.loc[m] > r.loc["1985-10"]],
        "real low": (r.idxmin(), r.min()),
        "dec 2025 nominal, real, vs oct 1985 real": (tin.loc["2025-12"], r.loc["2025-12"], r.loc["2025-12"] / r.loc["1985-10"] - 1),
        "nominal record to 2025": (tin.idxmax(), tin.max()),
        "real average 1960s, 1986-2003, 1975-1984": (r.loc["1960-01":"1969-12"].mean(), r.loc["1986-01":"2003-12"].mean(), r.loc["1975-01":"1984-12"].mean()),
        "index yearly 1970-1990": yearly.loc["1970":"1990"].round(1).to_dict(),
        "index oct 1985, jun 1986, dec 1990": index.loc[["1985-10", "1986-06", "1990-12"]].round(1).to_dict(),
        "index highs": {k: (index[k].loc["1970-01":"1990-12"].idxmax(), round(index[k].loc["1970-01":"1990-12"].max(), 1)) for k in metals},
        "index average 1982-01..1985-10": index.loc["1982-01":"1985-10"].mean().round(1).to_dict(),
        "index average 1986-01..1990-12": index.loc["1986-01":"1990-12"].mean().round(1).to_dict(),
        "rates mar, oct 1985": monthly_rates.loc[["1985-02", "1985-03", "1985-10"]].round(4).to_dict(),
        "currencies mar..oct 1985": c.loc["1984-12":"1986-06"].round(0).to_dict(),
        "oct 1985 / mar 1985": (c.loc["1985-10"] / c.loc["1985-03"] - 1).round(4).to_dict(),
        "oct 1985 / feb 1985": (c.loc["1985-10"] / c.loc["1985-02"] - 1).round(4).to_dict(),
        "pound price high": (c["Pounds"].idxmax(), c["Pounds"].max()),
        "currency index mar, oct 1985, jun 1986": currency_index.loc[["1985-03", "1985-10", "1986-06"]].round(1).to_dict(),
        "jun 1986 / oct 1985 by currency": (c.loc["1986-06"] / c.loc["1985-10"] - 1).round(4).to_dict(),
        "pound per dollar change mar-oct 1985": monthly_rates["United Kingdom"].loc["1985-10"] / monthly_rates["United Kingdom"].loc["1985-03"] - 1,
        "45,000 tonnes at oct 1985 and jun 1986 pound price (million)": (45000 * c["Pounds"].loc["1985-10"] / 1e6, 45000 * c["Pounds"].loc["1986-06"] / 1e6),
        "100,000 tonnes at oct 1985 pound price (million)": 100000 * c["Pounds"].loc["1985-10"] / 1e6,
        "19,666 tonnes at 7,084 (million)": 19666 * 7084 / 1e6,
        "arabica 1988-06..1993-12": arabica.loc["1988-06":"1993-12"].round(2).to_dict(),
        "robusta jun 1989, low": (coffee["Coffee Robusta"].loc["1989-06"], coffee["Coffee Robusta"].loc["1989-06":"1993-12"].idxmin(), coffee["Coffee Robusta"].loc["1989-06":"1993-12"].min()),
        "arabica jul 1989 / jun 1989, oct 1989 / jun 1989": (arabica.loc["1989-07"] / arabica.loc["1989-06"] - 1, arabica.loc["1989-10"] / arabica.loc["1989-06"] - 1),
        "arabica low to 1993": (arabica.loc["1989-06":"1993-12"].idxmin(), arabica.loc["1989-06":"1993-12"].min(), arabica.loc["1989-06":"1993-12"].min() / arabica.loc["1989-06"] - 1),
        "arabica dec 1993 vs jun 1989": arabica.loc["1993-12"] / arabica.loc["1989-06"] - 1,
        "compare": compare.round(1).to_dict(),
    }
    for name, value in facts.items():
        print(f"{name:44s} {value if not isinstance(value, float) else round(value, 4)}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
