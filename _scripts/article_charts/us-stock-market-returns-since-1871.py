"""The charts of /articles/us-stock-market-returns-since-1871.

Writes assets/data/article-charts/us-stock-market-returns-since-1871.json and nothing else.
Robert Shiller's monthly US stock market data comes through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/us-stock-market-returns-since-1871.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "us-stock-market-returns-since-1871"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (S&P Composite index, monthly)"
AVERAGES = "Prices are the average of the daily closes in each month, so a fall measured on single days is deeper than the one shown here."
START, END = "1871-01", "2024-12"
LATEST = "2025-12"
PEAKS = {"1929-09": "From September 1929", "1973-01": "From January 1973", "2000-08": "From August 2000"}


def values(series, digits: int = 5) -> list:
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


def yearly_rate(series: pd.Series, years: int) -> pd.Series:
    """The return per year over the years that end in each month."""
    return ((series / series.shift(12 * years)) ** (1 / years) - 1).dropna()


def waits(series: pd.Series) -> list:
    """Every stretch below an earlier high: its high, the month it was passed, the months between and the deepest point."""
    below = series / series.cummax() - 1
    out, high = [], None
    for position, (month, value) in enumerate(below.items()):
        if value < 0 and high is None:
            high = series.index[position - 1]
        if value == 0 and high is not None:
            stretch = below.loc[high:month]
            out.append((high, month, len(stretch) - 1, round(float(stretch.min()), 4), stretch.idxmin()))
            high = None
    return sorted(out, key=lambda wait: -wait[2])


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1871-01-01", end_date="2024-12-31")
    shiller_periods = economics.get_shiller_stock_market_data().astype(float)
    shiller = shiller_periods.copy()
    shiller.index = shiller.index.astype(str)
    shiller = shiller.loc[START:END]

    with_dividends = shiller["Real Total Return Price"]
    price_only = shiller["Real Price"]
    years = (len(shiller) - 1) / 12

    # 1. a dollar of January 1871, and the return of every calendar year
    dollar = pd.DataFrame({"with": with_dividends / with_dividends.iloc[0], "without": price_only / price_only.iloc[0]})
    econometrics = Econometrics(data=shiller_periods["Real Total Return Price"].rename("Real total return"), start_date="1871-01-01", end_date="2024-12-31")
    per_year = econometrics.get_window_change_by_year(from_month=12, to_month=12, column="Level")["Real total return"]
    per_year.index = per_year.index.astype(str)
    per_year = per_year.loc["1872":"2024"]
    change = per_year["Change"].astype(float).to_frame("change")

    # the same dollar up to the latest complete year
    latest = Economics(start_date="1871-01-01", end_date="2025-12-31").get_shiller_stock_market_data().astype(float)
    latest.index = latest.index.astype(str)
    latest = latest.loc[START:LATEST]
    dollar_latest = pd.DataFrame({"with": latest["Real Total Return Price"] / latest["Real Total Return Price"].iloc[0], "without": latest["Real Price"] / latest["Real Price"].iloc[0]})
    out["ret-dollar"] = {
        "type": "tabs",
        "title": "One dollar in US shares since January 1871",
        "subtitle": "Value after consumer prices of one dollar invested in the S&P Composite index in January 1871, with dividends reinvested and without, monthly to December 2024 and to December 2025 on a log scale, and the return after consumer prices with dividends reinvested of each calendar year, 1872 to 2024",
        "note": [
            f"With dividends reinvested the dollar grew to ${dollar['with'].iloc[-1]:,.0f} of the same buying power by December 2024, or {dollar['with'].iloc[-1] ** (1 / years) - 1:.1%} a year, and without them to ${dollar['without'].iloc[-1]:,.0f}, or {dollar['without'].iloc[-1] ** (1 / years) - 1:.1%} a year. Consumer prices rose {shiller['Consumer Price Index'].iloc[-1] / shiller['Consumer Price Index'].iloc[0]:.1f} times over the same period. No costs or taxes are taken off, and no fund that followed the index could be bought before the 1970s.",
            f"The return of a calendar year is the change from December of the year before to December of that year. {int((change['change'] < 0).sum())} of the {len(change)} years from 1872 to 2024 ended with a loss after consumer prices; the worst was {change['change'].idxmin()} ({change['change'].min():.1%}), the best {change['change'].idxmax()} ({change['change'].max():.1%}). " + AVERAGES,
            "The index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index the Cowles Commission built from the shares listed in New York.",
            f"To December 2025 the dollar grew to ${dollar_latest['with'].iloc[-1]:,.0f} with dividends reinvested and ${dollar_latest['without'].iloc[-1]:,.0f} without. The dividends of the last months of 2025 are Shiller's estimates, which are revised when the final figures come in.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("1871 to 2024", chart("line", "One dollar of January 1871 in US shares, after consumer prices", dollar, {"with": "Dividends reinvested", "without": "Price only"}, "number", 3, log=True)),
            tab("1871 to 2025", chart("line", "One dollar of January 1871 in US shares, after consumer prices, to December 2025", dollar_latest, {"with": "Dividends reinvested", "without": "Price only"}, "number", 3, log=True)),
            tab("Per year", chart("bar", "Return after consumer prices per calendar year, dividends reinvested", change, {"change": "Return in the year"}, "percent", 4)),
        ],
    }

    # 2. where the return came from: dividends, earnings and the price paid for them
    dividend_yield = (shiller["Dividend"] / shiller["Price"]).to_frame("yield")
    income = pd.DataFrame({"earnings": shiller["Real Earnings"] / shiller["Real Earnings"].iloc[0], "dividends": shiller["Real Dividend"] / shiller["Real Dividend"].iloc[0]})
    multiple = shiller["P/E"].to_frame("pe")
    out["ret-parts"] = {
        "type": "tabs",
        "title": "Dividends, earnings and the price paid for them",
        "subtitle": "Dividend yield of the S&P Composite index, earnings and dividends per share after consumer prices with January 1871 at 1 on a log scale, and the price as a multiple of the earnings of the past twelve months, monthly, January 1871 to December 2024",
        "note": [
            f"Of the {dollar['with'].iloc[-1] ** (1 / years) - 1:.1%} a year after consumer prices from 1871 to 2024, {(dollar['with'].iloc[-1] / dollar['without'].iloc[-1]) ** (1 / years) - 1:.1%} came from dividends and {dollar['without'].iloc[-1] ** (1 / years) - 1:.1%} from the price; the two compound. Earnings per share grew {income['earnings'].iloc[-1] ** (1 / years) - 1:.1%} a year after consumer prices, and the price-to-earnings ratio went from {shiller['P/E'].iloc[0]:.1f} to {shiller['P/E'].iloc[-1]:.1f}, which added {(shiller['P/E'].iloc[-1] / shiller['P/E'].iloc[0]) ** (1 / years) - 1:.1%} a year.",
            f"The dividend yield is the dividend of the past twelve months divided by the price. It averaged {dividend_yield['yield'].loc['1871-01':'1949-12'].mean():.1%} from 1871 to 1949 and {dividend_yield['yield'].loc['1990-01':'2024-12'].mean():.1%} from 1990 to 2024, and it was highest in June 1932, at 13.8%, and lowest in August 2000, at 1.1%.",
            "The price-to-earnings ratio is above 100 in 2009 because the earnings of the twelve months to March 2009 were close to zero. " + AVERAGES,
        ],
        "source": SOURCE,
        "tabs": [
            tab("Dividend yield", chart("line", "Dividend yield of the S&P Composite index", dividend_yield, {"yield": "Dividend yield"}, "percent", 5, area=True)),
            tab("Earnings and dividends", chart("line", "Earnings and dividends per share after consumer prices, January 1871 = 1", income, {"earnings": "Earnings", "dividends": "Dividends"}, "number", 3, log=True)),
            tab("Price to earnings", chart("line", "Price as a multiple of twelve months of earnings", multiple, {"pe": "Price to earnings"}, "number", 2)),
        ],
    }

    # 3. the distance to the highest earlier level
    below = pd.DataFrame({"with": with_dividends / with_dividends.cummax() - 1, "without": price_only / price_only.cummax() - 1})
    out["ret-below"] = {
        "type": "tabs",
        "title": "US shares against their highest earlier level",
        "subtitle": "Distance of the S&P Composite index after consumer prices to its highest earlier level, with dividends reinvested and without, monthly, January 1871 to December 2024",
        "note": [
            "Zero means a new high after consumer prices. With dividends reinvested the longest wait lasted 153 months, from August 2000 to May 2013, with a deepest point of -51.8% in March 2009. The deepest fall was -76.8%, in June 1932, against the high of September 1929; on price alone that high was not passed again until November 1958. Shares were below an earlier high in 75.9% of all months, and more than 20% below it in 26.4%. The five longest waits with dividends reinvested ran from August 2000 to May 2013, January 1973 to January 1985, February 1937 to April 1945, November 1916 to August 1924 and September 1929 to November 1936.",
            AVERAGES,
        ],
        "source": SOURCE,
        "tabs": [
            tab("Dividends reinvested", chart("line", "Distance to the highest earlier level, dividends reinvested", below, {"with": "Dividends reinvested"}, "percent", 4, area=True)),
            tab("Price only", chart("line", "Distance to the highest earlier level, price only", below, {"without": "Price only"}, "percent", 4, area=True)),
        ],
    }

    # 4. the return per year over every period of 10, 20 and 30 years
    rolling = {span: yearly_rate(with_dividends, span) for span in (10, 20, 30)}
    out["ret-rolling"] = {
        "type": "tabs",
        "title": "Return per year over 10, 20 and 30 years",
        "subtitle": "Return per year after consumer prices of the S&P Composite index with dividends reinvested, over the 10, 20 and 30 years that end in each month, to December 2024",
        "note": [
            "Over 20 years the return per year ran from -0.2%, in the 20 years to June 1921, to 13.6%, in the 20 years to April 2000, with a median of 6.8%; one of the 1,608 periods ended with a loss. Over 10 years 193 of the 1,728 periods ended with a loss, the worst -5.9% a year to March 2009. Over 30 years none did; the lowest was 1.9% a year, to June 1932.",
            "Each point is the return per year over the period that ends in that month, so the first 20-year period runs from January 1871 to January 1891. Periods that end a month apart share all but two of their months and are not independent observations.",
            AVERAGES,
        ],
        "source": SOURCE,
        "tabs": [
            tab("20 years", chart("line", "Return per year over the 20 years to each month", rolling[20].to_frame("rate"), {"rate": "Return per year"}, "percent", 5, area=True)),
            tab("10 years", chart("line", "Return per year over the 10 years to each month", rolling[10].to_frame("rate"), {"rate": "Return per year"}, "percent", 5, area=True)),
            tab("30 years", chart("line", "Return per year over the 30 years to each month", rolling[30].to_frame("rate"), {"rate": "Return per year"}, "percent", 5, area=True)),
        ],
    }

    # 5. the valuation at the start and the return over the 20 years after it
    cape = shiller["CAPE"].dropna()
    ahead = ((with_dividends.shift(-240) / with_dividends) ** (1 / 20) - 1).dropna()
    pairs = pd.DataFrame({"cape": cape, "ahead": ahead}).dropna()
    correlation = pairs["cape"].corr(pairs["ahead"])
    out["ret-cape"] = {
        "type": "tabs",
        "title": "Valuation at the start and the return that followed",
        "subtitle": "Cyclically adjusted price-to-earnings ratio (CAPE) of the S&P Composite index, monthly, January 1881 to December 2024, and the return per year after consumer prices with dividends reinvested over the 20 years that start in each month, January 1881 to December 2004",
        "note": [
            "CAPE is the price divided by the average earnings of the past ten years, both after consumer prices. It needs ten years of earnings, so it starts in January 1881.",
            "CAPE averaged 17.5 from January 1881 to December 2024. It was lowest in December 1920, at 4.8, and highest in December 1999, at 44.2. In the fifth of starting months with the lowest CAPE, below 10.8, the next 20 years returned 9.5% a year on average, the worst of them 4.9%; in the fifth with the highest, above 20.2, they returned 4.0%, from -0.2% to 7.9%.",
            f"Over the {len(pairs):,} starting months from January 1881 to December 2004 the correlation between CAPE and the return per year over the next 20 years is {correlation:.2f}. The periods overlap, so this counts far fewer independent observations than months.",
            AVERAGES,
        ],
        "source": SOURCE,
        "tabs": [
            tab("CAPE", chart("line", "Cyclically adjusted price-to-earnings ratio", cape.to_frame("cape"), {"cape": "CAPE"}, "number", 2)),
            tab("Next 20 years", chart("line", "Return per year over the 20 years from each month", ahead.to_frame("ahead"), {"ahead": "Return per year"}, "percent", 5, area=True)),
        ],
    }

    # 6. the 20 years after three highs
    months = list(shiller.index)
    after = pd.DataFrame({high: (with_dividends.iloc[months.index(high) : months.index(high) + 241] / with_dividends.loc[high] * 100).to_numpy() for high in PEAKS})
    out["ret-then-now"] = {
        "type": "line",
        "title": "US shares in the 20 years after three highs",
        "subtitle": "S&P Composite index after consumer prices with dividends reinvested in the 240 months after the highs of September 1929, January 1973 and August 2000, high = 100",
        "note": [
            "Month 0 is the last high after consumer prices with dividends reinvested before each of the three falls. Month 240 is September 1949, January 1993 and August 2020. After ten years the three stood at 86.7, 84.2 and 69.7, after 20 years at 108.6, 248.9 and 222.6. From the record CAPE of December 1999 to December 2019 the return was 3.8% a year. In December 2024 CAPE was 37.7, a level that only 28 earlier months exceeded, between July 1998 and November 2000 and in the second half of 2021.",
            AVERAGES,
        ],
        "source": SOURCE,
        "x": [str(month) for month in after.index],
        "xname": "Months since the high",
        "series": [{"name": name, "data": values(after[high], 1)} for high, name in PEAKS.items()],
        "format": "number",
    }

    # the numbers the text uses
    latest_years = (len(latest) - 1) / 12
    summary = {
        "to December 2025": (dollar_latest.iloc[-1].round(2).to_dict(), {name: round(float(dollar_latest[name].iloc[-1] ** (1 / latest_years) - 1), 5) for name in dollar_latest}, round(float(latest["Real Total Return Price"].loc[LATEST] / latest["Real Total Return Price"].loc["2024-12"] - 1), 4), latest["CAPE"].loc[LATEST]),
        "dollar": dollar.iloc[-1].round(2).to_dict(),
        "per year, with and without": {name: round(float(dollar[name].iloc[-1] ** (1 / years) - 1), 5) for name in dollar},
        "years": years,
        "price": (shiller["Price"].iloc[0], shiller["Price"].iloc[-1], round(shiller["Price"].iloc[-1] / shiller["Price"].iloc[0], 1)),
        "consumer prices": round(shiller["Consumer Price Index"].iloc[-1] / shiller["Consumer Price Index"].iloc[0], 2),
        "calendar years": (len(change), int((change["change"] < 0).sum()), change["change"].idxmin(), change["change"].min(), change["change"].idxmax(), change["change"].max(), round(change["change"].median(), 4)),
        "rank 2008, 1933": (per_year.loc["2008", "Rank"], per_year.loc["1933", "Rank"]),
        "dividend part": round(float((1 + dollar["with"].iloc[-1] ** (1 / years) - 1) / (1 + dollar["without"].iloc[-1] ** (1 / years) - 1) - 1), 5),
        "real earnings per year": round(float(income["earnings"].iloc[-1] ** (1 / years) - 1), 5),
        "real dividends per year": round(float(income["dividends"].iloc[-1] ** (1 / years) - 1), 5),
        "real earnings and dividends multiple": income.iloc[-1].round(2).to_dict(),
        "P/E": (shiller["P/E"].iloc[0], shiller["P/E"].iloc[-1], round(float((shiller["P/E"].iloc[-1] / shiller["P/E"].iloc[0]) ** (1 / years) - 1), 5)),
        "yield": {span: round(float(dividend_yield["yield"].loc[span[0] : span[1]].mean()), 4) for span in (("1871-01", "1949-12"), ("1950-01", "1989-12"), ("1990-01", "2024-12"), ("1871-01", "2024-12"))},
        "yield extremes": (dividend_yield["yield"].idxmax(), dividend_yield["yield"].max(), dividend_yield["yield"].idxmin(), dividend_yield["yield"].min(), dividend_yield["yield"].iloc[-1]),
        "waits with": waits(with_dividends)[:6],
        "waits without": waits(price_only)[:4],
        "months below a high": (round(float((below["with"] < 0).mean()), 4), round(float((below["with"] < -0.2).mean()), 4)),
        "rolling": {span: (len(r), r.idxmin(), round(r.min(), 5), r.idxmax(), round(r.max(), 5), round(r.median(), 5), int((r < 0).sum()), round(r.iloc[-1], 5)) for span, r in rolling.items()},
        "20 years to 1982-03": round(rolling[20].loc["1982-03"], 5),
        "dollar after 20 years": (round((1 + rolling[20].min()) ** 20, 3), round((1 + rolling[20].max()) ** 20, 2), round((1 + rolling[20].median()) ** 20, 2)),
        "cape": (round(cape.mean(), 2), round(cape.median(), 2), cape.idxmax(), cape.max(), cape.idxmin(), cape.min(), cape.loc["1929-09"], cape.loc["2024-12"], int((cape.loc[:"2024-11"] > cape.loc["2024-12"]).sum()), list(cape[cape > cape.loc["2024-12"]].index[[0, -1]])),
        "ahead": {month: round(ahead.loc[month], 5) for month in ("1920-12", "1929-09", "1982-08", "1999-12", "2000-08")},
        "after": {high: (round(after[high].min(), 1), int(after[high].idxmin()), round(after[high].iloc[120], 1), round(after[high].iloc[-1], 1)) for high in PEAKS},
    }
    fifths = pairs.assign(fifth=pd.qcut(pairs["cape"], 5, labels=False)).groupby("fifth").agg(low=("cape", "min"), high=("cape", "max"), mean=("ahead", "mean"), worst=("ahead", "min"), best=("ahead", "max"), months=("ahead", "size"))
    for name, value in summary.items():
        print(name, ":", value)
    print(fifths.round(4))
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
