"""The charts of /articles/history-of-oil-prices.

Writes assets/data/article-charts/history-of-oil-prices.json and nothing else.
The Bank of England's millennium dataset, the World Bank's commodity prices and the consumer
prices of the Global Macro Database come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/history-of-oil-prices.py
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

SLUG = "history-of-oil-prices"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

YEARLY_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1), to 2016; World Bank, Commodity Price Data (Brent), 2017 to 2024; Global Macro Database (US consumer prices)"
MONTHLY_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet); US Bureau of Labor Statistics via the BIS (consumer prices)"
THREE_CRUDES = "The yearly series follows three crudes: the average US price from 1861 to 1944, Arabian Light posted at Ras Tanura from 1945 to 1983 and dated Brent from 1984. From 2017 it is the average of the twelve monthly Brent prices of the World Bank."
HIGHS = {"1979-11": "From November 1979", "2008-07": "From July 2008", "2022-06": "From June 2022"}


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


def waits(series: pd.Series) -> list:
    """Every stretch below an earlier high: its high, the month it was passed (or None), the months between and the deepest point."""
    below = series / series.cummax() - 1
    out, high = [], None
    for position, (month, value) in enumerate(below.items()):
        if value < 0 and high is None:
            high = series.index[position - 1]
        if value == 0 and high is not None:
            stretch = below.loc[high:month]
            out.append((high, month, len(stretch) - 1, round(float(stretch.min()), 4), stretch.idxmin()))
            high = None
    if high is not None:
        stretch = below.loc[high:]
        out.append((high, None, len(stretch) - 1, round(float(stretch.min()), 4), stretch.idxmin()))
    return sorted(out, key=lambda wait: -wait[2])


def charts() -> dict:
    out = {}

    # the yearly price in dollars of the time: Bank of England to 2016, World Bank Brent from 2017
    economics = Economics(start_date="1861-01-01", end_date="2024-12-31")
    boe = economics.get_millennium_of_macroeconomic_data(series="$ Oil prices")["$ Oil prices"].dropna().astype(float)
    boe.index = boe.index.astype(str).astype(int)

    brent = economics.get_commodity_prices(commodity="Crude oil Brent")["Crude oil Brent"].astype(float)
    brent_per_year = brent.groupby(brent.index.year).mean()
    overlap = (boe.loc[1984:2016] / brent_per_year.loc[1984:2016] - 1).abs()

    nominal = pd.concat([boe.loc[:2016], brent_per_year.loc[2017:2024]])
    consumer_prices = economics.get_consumer_price_index(countries="United States", period="yearly")["United States"].astype(float)
    consumer_prices.index = consumer_prices.index.astype(str).astype(int)
    consumer_prices = consumer_prices.loc[nominal.index]
    real = nominal / consumer_prices * consumer_prices.loc[2024]
    yearly = pd.DataFrame({"nominal": nominal, "real": real})

    # 1. the price since 1861, in dollars of 2024 and of the time
    out["oh-long"] = {
        "type": "tabs",
        "title": "Price of a barrel of crude oil",
        "subtitle": "US dollars per barrel, yearly average, 1861 to 2024, in dollars of 2024 (deflated with US consumer prices) and in dollars of the time, both on a log scale",
        "note": [
            THREE_CRUDES,
            f"US consumer prices rose {consumer_prices.loc[2024] / consumer_prices.loc[1861]:.1f} times between 1861 and 2024. The consumer price index before 1913 is a reconstruction by historians, so the early prices in dollars of 2024 are less exact than the later ones.",
        ],
        "source": YEARLY_SOURCE,
        "tabs": [
            tab("Dollars of 2024", chart("line", "Crude oil per barrel in dollars of 2024", yearly, {"real": "Dollars of 2024"}, "price", 2, log=True)),
            tab("Dollars of the time", chart("line", "Crude oil per barrel in dollars of the time", yearly, {"nominal": "Dollars of the time"}, "price", 2, log=True)),
        ],
    }

    # 2. the average price per decade
    decade = pd.Series(yearly.index // 10 * 10, index=yearly.index)
    per_decade = yearly.groupby(decade).mean()
    per_decade.index = [f"{start}s" for start in per_decade.index]
    out["oh-decades"] = {
        "type": "bar",
        "title": "Average price of crude oil per decade",
        "subtitle": "US dollars per barrel in dollars of 2024 (deflated with US consumer prices), average of the yearly prices in each decade, 1861 to 2024",
        "note": [
            "The 1860s cover the nine years from 1861 and the 2020s the five years to 2024.",
            THREE_CRUDES,
        ],
        "source": YEARLY_SOURCE,
        "x": list(per_decade.index),
        "series": [{"name": "Average price in dollars of 2024", "data": values(per_decade["real"], 2)}],
        "format": "price",
    }

    # 3. the change per year, and its average size per decade
    change = nominal.pct_change().dropna()
    size_per_decade = change.abs().groupby(change.index // 10 * 10).mean()
    size_per_decade.index = [f"{start}s" for start in size_per_decade.index]
    out["oh-moves"] = {
        "type": "tabs",
        "title": "Yearly change of the crude oil price",
        "subtitle": "Change of the yearly average price in dollars of the time against the year before, 1862 to 2024, and the average size of that change per decade, rises and falls counted alike",
        "note": [
            "The size of a change leaves out its direction: a rise of 30% and a fall of 30% both count as 30%. The 1860s cover the eight changes from 1862 and the 2020s the five to 2024.",
            "From 1945 to 1983 the series is a posted price, which the oil companies and later the producing countries set and changed only now and then. A posted price moves less than a traded one.",
        ],
        "source": YEARLY_SOURCE,
        "tabs": [
            tab("Per decade", {"type": "bar", "title": "Average size of the yearly price change per decade", "x": list(size_per_decade.index), "series": [{"name": "Average size of the yearly change", "data": values(size_per_decade, 4)}], "format": "percent"}),
            tab("Per year", chart("bar", "Change of the price against the year before", change.to_frame("change"), {"change": "Change in the year"}, "percent", 4)),
        ],
    }

    # 4. Brent per month since 1960 in dollars of December 2024, and its distance to the highest earlier level
    monthly_real = economics.get_commodity_prices(commodity="Crude oil Brent", deflate_with="United States")["Crude oil Brent"].astype(float)
    monthly_nominal = brent.copy()
    monthly_real.index = monthly_real.index.astype(str)
    monthly_nominal.index = monthly_nominal.index.astype(str)
    monthly = pd.DataFrame({"real": monthly_real, "nominal": monthly_nominal}).loc["1962-01":]  # consumer prices have empty months before 1962
    monthly["below"] = monthly["real"] / monthly["real"].cummax() - 1
    out["oh-monthly"] = {
        "type": "tabs",
        "title": "Brent crude oil per month",
        "subtitle": "US dollars per barrel in dollars of December 2024 (deflated with US consumer prices) on a log scale, and the distance of that price to its highest earlier level, monthly average, January 1962 to December 2024",
        "note": [
            "Zero in the second tab means a new high after consumer prices. Monthly averages hide the daily extremes: Brent traded above $140 on single days in July 2008, against a monthly average of $133.90.",
            "The monthly prices are in dollars of December 2024 and the yearly ones in dollars of the average of 2024, so the two differ by about 1%.",
        ],
        "source": MONTHLY_SOURCE,
        "tabs": [
            tab("Price", chart("line", "Brent per barrel in dollars of December 2024", monthly, {"real": "Dollars of December 2024"}, "price", 2, log=True)),
            tab("Below the high", chart("line", "Distance to the highest earlier level", monthly, {"below": "Distance to the highest earlier level"}, "percent", 4, area=True)),
        ],
    }

    # 5. then and now: the 30 months after three highs
    months = list(monthly.index)
    after = pd.DataFrame({high: monthly["real"].iloc[months.index(high) : months.index(high) + 31].to_numpy() for high in HIGHS})
    first_tab = chart("line", "Brent crude oil after three highs", after, HIGHS, "price", 2, xname="Months after the high")

    # where it stands: Brent per month from the high of June 2022 to December 2025, in dollars of December 2025
    economics_2025 = Economics(start_date="1960-01-01", end_date="2025-12-31")
    real_2025 = economics_2025.get_commodity_prices(commodity="Crude oil Brent", deflate_with="United States")["Crude oil Brent"].astype(float)
    real_2025.index = real_2025.index.astype(str)
    since_2022 = real_2025.loc["2022-06":"2025-12"].to_frame("real")
    second_tab = chart("line", "Brent per barrel in dollars of December 2025", since_2022, {"real": "Dollars of December 2025"}, "price", 2)

    out["oh-then-now"] = {
        "type": "tabs",
        "title": "Brent crude oil after three highs",
        "subtitle": "US dollars per barrel (deflated with US consumer prices), monthly average in the 30 months after the highs of November 1979, July 2008 and June 2022 in dollars of December 2024, and from June 2022 to December 2025 in dollars of December 2025",
        "note": [
            "Month 0 is the month of the high. The last month of the line from June 2022 in the first tab is December 2024.",
            "November 1979 and July 2008 are the two highest monthly prices after consumer prices since 1962. June 2022 is the highest month after the fall of 2014 to 2016.",
            "The US consumer price index has no figure for October 2025, so that month is empty in the second tab.",
        ],
        "source": MONTHLY_SOURCE,
        "tabs": [tab("30 months after", first_tab), tab("2022 to 2025", second_tab)],
    }

    # the numbers the text uses
    eras = {"1861-1879": (1861, 1879), "1880-1972": (1880, 1972), "1948-1972": (1948, 1972), "1974-2024": (1974, 2024), "1986-2003": (1986, 2003), "2004-2014": (2004, 2014), "2015-2024": (2015, 2024), "1861-2024": (1861, 2024)}
    summary = {
        "overlap BoE vs World Bank Brent 1984-2016 (max, mean)": (round(overlap.max(), 4), round(overlap.mean(), 4)),
        "nominal 1861, 1864, 2024": (nominal.loc[1861], nominal.loc[1864], round(nominal.loc[2024], 2)),
        "times nominal, consumer prices, real": (round(nominal.loc[2024] / nominal.loc[1861], 1), round(consumer_prices.loc[2024] / consumer_prices.loc[1861], 1), round(real.loc[2024] / real.loc[1861], 2)),
        "real top 8": real.sort_values().tail(8).round(2).to_dict(),
        "real lowest 5": real.sort_values().head(5).round(2).to_dict(),
        "real mean, median": (round(real.mean(), 2), round(real.median(), 2)),
        "years above 100": list(real[real > 100].index),
        "rank 2022": int((real > real.loc[2022]).sum()) + 1,
        "real selected": real.loc[[1861, 1864, 1931, 1970, 1973, 1974, 1980, 1998, 2008, 2011, 2022, 2024]].round(2).to_dict(),
        "eras (mean, min, year, max, year)": {name: (round(real.loc[a:b].mean(), 1), round(real.loc[a:b].min(), 1), int(real.loc[a:b].idxmin()), round(real.loc[a:b].max(), 1), int(real.loc[a:b].idxmax())) for name, (a, b) in eras.items()},
        "trend per year 1880-1972": round(float(np.polyfit(np.arange(93), np.log(real.loc[1880:1972]), 1)[0]), 4),
        "per decade": per_decade["real"].round(1).to_dict(),
        "size per decade": size_per_decade.round(3).to_dict(),
        "largest rises": change.sort_values().tail(5).round(3).to_dict(),
        "largest falls": change.sort_values().head(5).round(3).to_dict(),
        "changes above 25% (count, years)": {name: (int((change.loc[a:b].abs() > 0.25).sum()), int(change.loc[a:b].count())) for name, (a, b) in {"1862-1879": (1862, 1879), "1880-1972": (1880, 1972), "1973-2024": (1973, 2024)}.items()},
        "years without a change 1948-1970": (int((change.loc[1948:1970] == 0).sum()), int(change.loc[1948:1970].count())),
        "average size 1880-1947, 1948-1972, 1973-2024, 1986-2024": [round(change.loc[a:b].abs().mean(), 3) for a, b in [(1880, 1947), (1948, 1972), (1973, 2024), (1986, 2024)]],
        "monthly highs": {month: (monthly.loc[month, "nominal"], round(monthly.loc[month, "real"], 2)) for month in ["1970-12", "1979-11", "1986-07", "1998-12", "2008-07", "2020-04", "2022-06", "2024-12"]},
        "waits": waits(monthly["real"])[:4],
        "below in 2022-06, 2024-12": (round(monthly.loc["2022-06", "below"], 4), round(monthly.loc["2024-12", "below"], 4)),
        "share of months more than half below": round(float((monthly["below"] < -0.5).mean()), 4),
        "share of months more than half below from 1979-11": round(float((monthly["below"].loc["1979-11":] < -0.5).mean()), 4),
        "after": {high: (round(after[high].iloc[0], 2), round(after[high].min(), 2), int(after[high].idxmin()), round(after[high].iloc[6], 2), round(after[high].iloc[12], 2), round(after[high].iloc[-1], 2), round(after[high].iloc[-1] / after[high].iloc[0] - 1, 4), round(after[high].min() / after[high].iloc[0] - 1, 4)) for high in HIGHS},
        "average of the 31 months": after.mean().round(2).to_dict(),
        "where it stands (2022-06, 2008-07, 2025-12 in dollars of Dec 2025)": (round(real_2025.loc["2022-06"], 2), round(real_2025.loc["2008-07"], 2), round(real_2025.loc["2025-12"], 2)),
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
