"""The charts of /articles/equity-risk-premium-history.

Writes assets/data/article-charts/equity-risk-premium-history.json and nothing else. Shiller's data
and the Jordà-Schularick-Taylor returns come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/equity-risk-premium-history.py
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

SLUG = "equity-risk-premium-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SHILLER_SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2025"
JST_SOURCE = "Jordà-Schularick-Taylor Macrohistory Database (R6), yearly real total returns, 1871 to 2020"
BOND = (
    "The bond is a government bond of ten years that is bought at par at the yield of the month, pays that yield for "
    "one month and is sold at the yield of the next month, with 119 months left. The yield is the long interest rate "
    "in Shiller's data."
)
MEASURE = (
    "The premium is the growth per year of a dollar in shares measured in a dollar in bonds, both with all income "
    "reinvested. Inflation drops out of it, because it lowers both by the same factor."
)
PERIODS = [("1871-01", "2025-12"), ("1871-01", "1949-12"), ("1949-12", "2025-12"), ("1984-12", "2025-12")]
LABELS = ["1871-2025", "1871-1949", "1950-2025", "1985-2025"]


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt="percent", digits=4, area=None, **extra) -> dict:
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


def ranking(title, series, name, highlight) -> dict:
    """Horizontal bars from the highest to the lowest value, with one bar set apart."""
    series = series.sort_values(ascending=False)
    return {
        "type": "hbar",
        "title": title,
        "x": list(series.index),
        "series": [{"name": name, "data": values(series, 4)}],
        "format": "percent",
        "highlight": list(series.index).index(highlight),
    }


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def span(start: str, end: str) -> float:
    """The years between two months."""
    return (int(end[:4]) - int(start[:4])) + (int(end[5:]) - int(start[5:])) / 12


def per_year(series: pd.Series, start: str, end: str) -> float:
    """The growth per year of a level between two months."""
    return (series[end] / series[start]) ** (1 / span(start, end)) - 1


def compound(returns: pd.Series) -> float:
    """The compound return per year of yearly returns."""
    return (1 + returns).prod() ** (1 / len(returns)) - 1


def charts() -> dict:
    out = {}

    # --- Shiller's monthly data: shares with dividends reinvested, and a ten-year government bond ---
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)
    prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].iloc[0]

    yield_before, yield_now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
    discount = (1 + yield_now / 12) ** -119
    bond_return = (yield_before / yield_now) * (1 - discount) + discount + yield_before / 12 - 1

    shares = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].iloc[0]
    bonds = (1 + bond_return.fillna(0)).cumprod() / prices
    in_bonds = shares / bonds
    first, last = shiller.index[0], shiller.index[-1]
    years = span(first, last)
    premium = per_year(in_bonds, first, last)

    # 1. one dollar in each, and the difference per calendar year
    december = pd.DataFrame({"shares": shares, "bonds": bonds})
    december = december[december.index.str[5:] == "12"]
    calendar = december.pct_change().dropna()
    calendar.index = calendar.index.str[:4]
    calendar["difference"] = calendar["shares"] - calendar["bonds"]
    year_end = pd.concat([pd.DataFrame({"shares": [1.0], "bonds": [1.0]}, index=["1871-01"]), december])
    year_end.index = ["Jan 1871"] + list(december.index.str[:4])
    difference = calendar["difference"]
    out["erp-growth"] = {
        "type": "tabs",
        "title": "US shares and government bonds after inflation",
        "subtitle": "Value of one dollar of January 1871 in the S&P Composite index and in ten-year US government bonds, with all income reinvested and after consumer prices (log scale, December values to 2025), and the return on shares minus the return on bonds per calendar year, 1872 to 2025",
        "note": [
            f"One dollar in shares grew to ${shares.iloc[-1]:,.0f} and one dollar in bonds to ${bonds.iloc[-1]:,.2f}, both in dollars of January 1871. Shiller's prices are monthly averages of daily closes.",
            BOND,
            f"A calendar year runs from December to December. Bonds returned more than shares in {int((difference < 0).sum())} of the {len(difference)} years.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Growth of one dollar", chart("line", "Value of one dollar after inflation", year_end, {"shares": "Shares", "bonds": "Government bonds"}, "price", 2, log=True)),
            tab("Per calendar year", chart("bar", "Return on shares minus return on bonds", calendar, {"difference": "Shares minus bonds"})),
        ],
    }

    # 2. the premium over the 10, 20 and 30 years to each month
    rolling = {k: ((in_bonds / in_bonds.shift(12 * k)) ** (1 / k) - 1).dropna() for k in (10, 20, 30)}
    out["erp-rolling"] = {
        "type": "tabs",
        "title": "Equity risk premium over 10, 20 and 30 years",
        "subtitle": "Return per year of US shares above ten-year government bonds over the 20, 10 and 30 years to each month, with all income reinvested, to December 2025",
        "note": [
            MEASURE,
            f"There are {len(rolling[20]):,} periods of 20 years, one ending in every month from January 1891. Bonds were ahead in {int((rolling[20] < 0).sum())} of them, in {int((rolling[10] < 0).sum())} of the {len(rolling[10]):,} periods of 10 years and in {int((rolling[30] < 0).sum())} of the {len(rolling[30]):,} periods of 30 years.",
            BOND,
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab(f"{k} years", chart("line", f"Premium per year over {k} years", rolling[k].to_frame("premium"), {"premium": "Shares above bonds"}, area=True))
            for k in (20, 10, 30)
        ],
    }

    # 3. how far shares were behind bonds, measured from the highest earlier level
    behind = in_bonds / in_bonds.cummax() - 1
    waits, high = [], None
    for position, (month, distance) in enumerate(behind.items()):
        if distance < 0 and high is None:
            high = behind.index[position - 1]
        if distance == 0 and high is not None:
            stretch = behind.loc[high:month]
            waits.append((high, month, len(stretch) - 1, stretch.min(), stretch.idxmin()))
            high = None
    waits = sorted(waits, key=lambda wait: -wait[2])
    out["erp-behind"] = chart(
        "line",
        "Shares measured in bonds against their highest earlier level",
        behind.to_frame("behind"),
        {"behind": "Distance to the highest earlier level"},
        area="down",
        subtitle="Value of US shares divided by the value of ten-year government bonds, both with all income reinvested, as a distance to the highest earlier level of that ratio, January 1871 to December 2025",
        note=[
            "At zero shares were further ahead of bonds than ever before. Below zero an investor who moved from bonds to shares at the earlier high had less than one who stayed in bonds.",
            f"The longest stretch below zero ran from {waits[0][0]} to {waits[0][1]} ({waits[0][2]} months) and the second from {waits[1][0]} to {waits[1][1]} ({waits[1][2]} months).",
            BOND,
        ],
        source=SHILLER_SOURCE,
    )

    # 4. where the return on shares came from, and the premium without the change in valuation
    parts = {}
    for (start, end), label in zip(PERIODS, LABELS):
        total = per_year(shiller["Real Total Return Price"], start, end)
        price = per_year(shiller["Real Price"], start, end)
        valuation = per_year(shiller["P/E"], start, end)
        bond = per_year(bonds, start, end)
        parts[label] = {
            "total": total,
            "dividends": (1 + total) / (1 + price) - 1,
            "earnings": per_year(shiller["Real Earnings"], start, end),
            "valuation": valuation,
            "bonds": bond,
            "premium": per_year(in_bonds, start, end),
            "without": (1 + total) / (1 + valuation) / (1 + bond) - 1,
            "pe_start": shiller["P/E"][start],
            "pe_end": shiller["P/E"][end],
            "yield_start": shiller["Long Interest Rate"][start],
            "yield_end": shiller["Long Interest Rate"][end],
        }
    parts = pd.DataFrame(parts).T
    out["erp-parts"] = {
        "type": "tabs",
        "title": "Parts of the return on US shares and the premium without the change in valuation",
        "subtitle": "Return per year after consumer prices of the S&P Composite index split into dividends, growth of earnings per share and the change in the price-to-earnings ratio, and the return above ten-year government bonds with and without that change, in four periods between January 1871 and December 2025",
        "note": [
            "The three parts compound into the total return, so their sum is slightly below it. The price-to-earnings ratio uses the earnings of the past twelve months.",
            f"The ratio was {parts['pe_start'].iloc[0]:.1f} in January 1871, {parts['pe_end'].iloc[1]:.1f} in December 1949, {parts['pe_start'].iloc[3]:.1f} in December 1984 and {parts['pe_end'].iloc[0]:.1f} in December 2025. The periods from 1950 and from 1985 start in the December before.",
            "The premium without the change in valuation divides the return on shares by the change per year in the price-to-earnings ratio before it is set against bonds.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Parts of the return", chart("bar", "Return per year on shares after inflation", parts, {"dividends": "Dividends", "earnings": "Earnings growth", "valuation": "Change in P/E"}, stack=True)),
            tab("Premium", chart("bar", "Return per year above bonds", parts, {"premium": "Premium", "without": "Without the change in P/E"})),
        ],
    }

    # 5. the checks: before and after 1985, the average year, and sixteen countries
    check = pd.DataFrame(
        {
            "1871 to 1984": {"compound": per_year(in_bonds, "1871-01", "1984-12"), "average": difference.loc["1872":"1984"].mean()},
            "1985 to 2025": {"compound": per_year(in_bonds, "1984-12", "2025-12"), "average": difference.loc["1985":"2025"].mean()},
            "1871 to 2025": {"compound": premium, "average": difference.mean()},
        }
    ).T

    error = difference.std() / np.sqrt(len(difference))
    before, after = difference.loc["1872":"1984"], difference.loc["1985":"2025"]
    t_split = (after.mean() - before.mean()) / np.sqrt(before.var() / len(before) + after.var() / len(after))

    history = Economics(start_date="1870-01-01", end_date="2020-12-31")
    real = {asset: history.get_long_run_asset_returns(asset_class=asset, real=True, accept_licence=True) for asset in ("equity", "bonds", "bills")}
    countries = {}
    for country in real["equity"].columns:
        frame = pd.DataFrame({asset: real[asset][country] for asset in real}).dropna()
        frame.index = frame.index.astype(str).astype(int)
        countries[country] = {
            "years": len(frame),
            "first": frame.index[0],
            "equity": compound(frame["equity"]),
            "bonds": compound(frame["bonds"]),
            "bills": compound(frame["bills"]),
            "above_bonds": (1 + compound(frame["equity"])) / (1 + compound(frame["bonds"])) - 1,
            "above_bills": (1 + compound(frame["equity"])) / (1 + compound(frame["bills"])) - 1,
            "since_1950": (1 + compound(frame["equity"].loc[1950:])) / (1 + compound(frame["bonds"].loc[1950:])) - 1,
            "years_since_1950": len(frame.loc[1950:]),
        }
    countries = pd.DataFrame(countries).T.astype(float)
    us = pd.DataFrame({asset: real[asset]["United States"] for asset in real}).dropna()
    us.index = us.index.astype(str).astype(int)
    window = us.loc[1889:1978]

    out["erp-check"] = {
        "type": "tabs",
        "title": "The equity risk premium by period and by country",
        "subtitle": "Return per year of US shares above ten-year government bonds before and after 1985, compounded and as the average calendar year, and the compound return per year of shares above government bonds and above bills in 16 countries, 1871 to 2020",
        "note": [
            "The compound premium is the growth per year of shares measured in bonds, from January 1871 to December 1984 and from December 1984 to December 2025. The average year is the mean of the return on shares minus the return on bonds per calendar year.",
            f"Over all {len(difference)} calendar years the average has a standard error of {100 * error:.1f} percentage points, which puts its 95% interval at {100 * (difference.mean() - 1.96 * error):.1f} to {100 * (difference.mean() + 1.96 * error):.1f} points. The difference between the averages before and after 1985 has a t-value of {t_split:.1f}.",
            f"The countries use every year for which the database has a return on shares, bonds and bills, which is between {int(countries['years'].min())} and {int(countries['years'].max())} years. Years in which a market was closed or a series is missing are left out, among them the German hyperinflation of 1922 and 1923. "
            "Returns are in each country's own currency and after its own consumer prices.",
        ],
        "source": SHILLER_SOURCE.replace(", data to December 2025", "") + " to December 2025, and " + JST_SOURCE,
        "tabs": [
            tab("Before and after 1985", chart("bar", "Return per year of US shares above bonds", check, {"compound": "Compounded", "average": "Average year"})),
            tab("Above bonds", ranking("Return per year of shares above government bonds", countries["above_bonds"], "Shares above bonds", "United States")),
            tab("Above bills", ranking("Return per year of shares above bills", countries["above_bills"], "Shares above bills", "United States")),
        ],
    }

    # the numbers the text uses
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 30)
    print("years:", round(years, 2), "shares x", round(shares.iloc[-1]), "bonds x", round(bonds.iloc[-1], 2), "ratio", round(in_bonds.iloc[-1], 1))
    print("per year: shares", round(per_year(shares, first, last), 4), "bonds", round(per_year(bonds, first, last), 4), "premium", round(premium, 4))
    print("calendar years:", len(difference), "bonds ahead in", int((difference < 0).sum()), "average", round(difference.mean(), 4), "st dev", round(difference.std(), 4))
    print("standard error", round(difference.std() / np.sqrt(len(difference)), 4), "volatility shares", round(calendar["shares"].std(), 4), "bonds", round(calendar["bonds"].std(), 4))
    print("worst:", difference.nsmallest(3).round(4).to_dict(), "best:", difference.nlargest(3).round(4).to_dict())
    print("2008:", calendar.loc["2008"].round(4).to_dict(), "1933:", calendar.loc["1933"].round(4).to_dict())
    for k, series in rolling.items():
        print(k, "years:", len(series), "lowest", series.idxmin(), round(series.min(), 4), "highest", series.idxmax(), round(series.max(), 4), "median", round(series.median(), 4), "bonds ahead", int((series < 0).sum()))
    print("20 years to 2009-03:", round(rolling[20]["2009-03"], 4), "30 years lowest after 1950:", rolling[30]["1950-01":].idxmin(), round(rolling[30]["1950-01":].min(), 4))
    print("20-year periods with bonds ahead end in:", sorted({month[:4] for month in rolling[20][rolling[20] < 0].index}))
    print("waits:", [(a, b, n, round(d, 4), low) for a, b, n, d, low in waits[:5]], "share of months behind:", round((behind < 0).mean(), 4))
    print(parts.round(4).to_string())
    print(check.round(4).to_string())
    print(countries.round(4).sort_values("above_bonds").to_string())
    print("median above bonds", round(countries["above_bonds"].median(), 4), "above bills", round(countries["above_bills"].median(), 4), "since 1950 median", round(countries["since_1950"].median(), 4))
    print("US 1889-1978 (JST): averages", window.mean().round(4).to_dict(), "premium over bills", round(window["equity"].mean() - window["bills"].mean(), 4), "over bonds", round(window["equity"].mean() - window["bonds"].mean(), 4))
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
