"""The charts of /articles/pound-to-dollar-exchange-rate-history.

Writes assets/data/article-charts/pound-to-dollar-exchange-rate-history.json and nothing else.
The Bank of England's millennium dataset, the daily exchange rates of the BIS and the consumer
prices of the Global Macro Database come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/pound-to-dollar-exchange-rate-history.py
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

SLUG = "pound-to-dollar-exchange-rate-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

NOMINAL = "$/£ exchange rate"
REAL = "Real $/£ exchange rate"
PAR = 4.8665  # dollars per pound at the gold content of both currencies from 1837
YEARLY_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1), to 2016; Bank for International Settlements, US dollar exchange rates, 2017 to 2024"
REAL_SOURCE = YEARLY_SOURCE + "; Global Macro Database (consumer prices)"
DAILY_SOURCE = "Bank for International Settlements, US dollar exchange rates (daily)"
SPLICE = "From 2017 the yearly rate is the average of the daily quotes of the BIS. Over the years the two sources share, 1954 to 2016, they differ by 0.1% on average."
EVENTS = {"1967-11-17": "From 17 November 1967", "2016-06-23": "From 23 June 2016"}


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


def half_life(series: pd.Series) -> tuple:
    """The yearly persistence of the log of a series around its own average, and the half-life of a deviation in years."""
    log = np.log(series)
    deviation = (log - log.mean()).to_numpy()
    rho = float(np.polyfit(deviation[:-1], deviation[1:], 1)[0])
    return round(rho, 4), round(float(np.log(0.5) / np.log(rho)), 2)


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1791-01-01", end_date="2024-12-31")
    millennium = economics.get_millennium_of_macroeconomic_data(series=[NOMINAL, REAL]).astype(float)
    millennium.index = millennium.index.astype(str).astype(int)
    boe = millennium[NOMINAL].dropna()
    boe_real = millennium[REAL].dropna()

    # the daily quotes of the BIS are pounds per dollar: the inverse is dollars per pound
    daily = economics.get_exchange_rates(countries="United Kingdom", period="daily")["United Kingdom"].dropna().astype(float)
    daily = 1 / daily
    daily.index = daily.index.astype(str)
    per_year = daily.groupby(daily.index.str[:4].astype(int)).mean()
    overlap = (per_year.loc[1954:2016] / boe.loc[1954:2016] - 1).abs()

    nominal = pd.concat([boe.loc[:2016], per_year.loc[2017:2024]])
    yearly = pd.DataFrame({"nominal": nominal})
    yearly["par"] = yearly["nominal"] / PAR - 1

    # 1. dollars per pound since 1791
    out["gbp-long"] = chart(
        "line",
        "US dollars per pound",
        yearly,
        {"nominal": "Dollars per pound"},
        "ratio",
        4,
        log=True,
        subtitle="US dollars for one pound sterling, yearly average, 1791 to 2024, on a log scale",
        note=[
            SPLICE,
            "From 1862 to 1878 the United States was off gold and the rate is in paper dollars, the greenbacks of the Civil War. The rise of those years is a fall of the dollar.",
        ],
        source=YEARLY_SOURCE,
    )

    # 2. the distance to the gold parity of $4.8665
    out["gbp-gold"] = {
        "type": "tabs",
        "title": "Distance of the pound to its gold parity",
        "subtitle": "Yearly average rate in US dollars per pound against the parity of $4.8665, 1821 to 1931 and 1879 to 1913",
        "note": [
            "The parity is the number of dollars with the same gold content as one pound. It was $4.8665 from 1837, when the United States last changed the gold content of the dollar before 1934. Before 1837 the US parity was a little different, so the distance in those years is an approximation.",
            "A rate above the parity means a dearer pound. From 1862 to 1878 the dollar was not convertible into gold, and from 1914 to 1925 the pound was not.",
        ],
        "source": "Bank of England, A millennium of macroeconomic data (v3.1)",
        "tabs": [
            tab("1821 to 1931", chart("line", "Distance to $4.8665", yearly.loc[1821:1931], {"par": "Distance to the parity"}, "percent", 4, area=True)),
            tab("1879 to 1913", chart("bar", "Distance to $4.8665", yearly.loc[1879:1913], {"par": "Distance to the parity"}, "percent", 4)),
        ],
    }

    # 3. the three devaluations
    out["gbp-steps"] = chart(
        "line",
        "US dollars per pound from the gold standard to the float",
        yearly.loc[1913:1972],
        {"nominal": "Dollars per pound"},
        "ratio",
        4,
        subtitle="US dollars for one pound sterling, yearly average, 1913 to 1972",
        note=[
            "A yearly average spreads a change of the rate during a year over two years: the devaluation of 18 September 1949 shows as $3.62 in 1949 and $2.80 in 1950, and that of 18 November 1967 as $2.76 in 1967 and $2.39 in 1968.",
            "The official rates were $4.03 from September 1939, $2.80 from 18 September 1949 and $2.40 from 18 November 1967.",
        ],
        source="Bank of England, A millennium of macroeconomic data (v3.1)",
        min=0,
    )

    # 4. the floating pound, daily
    floating = daily.loc["1972-06-23":"2024-12-31"]
    change = nominal.pct_change().dropna()
    out["gbp-float"] = chart(
        "line",
        "US dollars per pound since the float",
        floating.to_frame("pound"),
        {"pound": "Dollars per pound"},
        "ratio",
        4,
        subtitle="US dollars for one pound sterling, one quote per trading day, 23 June 1972 to 31 December 2024",
        note=[
            "The BIS publishes the rate as pounds per dollar to four decimals. I took the inverse, so a quote in dollars per pound is exact to about a tenth of a cent.",
            "One quote per day hides the moves within a day: on 26 September 2022 the pound traded below $1.04 for a short time in Asian hours, against a quote of $1.08 for that day in this series.",
        ],
        source=DAILY_SOURCE,
    )

    # 5. the rate after consumer prices: the Bank of England's real rate, extended with consumer prices from 2017
    consumer_prices = economics.get_consumer_price_index(countries=["United Kingdom", "United States"], period="yearly").astype(float)
    consumer_prices.index = consumer_prices.index.astype(str).astype(int)
    relative_prices = consumer_prices["United Kingdom"] / consumer_prices["United States"]
    own_real = nominal * relative_prices
    real = own_real
    base = (1879, 1913)
    indexed = pd.DataFrame(
        {
            "nominal": nominal / nominal.loc[base[0] : base[1]].mean() * 100,
            "real": real / real.loc[base[0] : base[1]].mean() * 100,
        }
    )
    own_indexed = own_real / own_real.loc[base[0] : base[1]].mean() * 100
    out["gbp-real"] = chart(
        "line",
        "Pound against the dollar before and after consumer prices",
        indexed,
        {"real": "After consumer prices", "nominal": "Dollars per pound"},
        "number",
        1,
        subtitle="Yearly average rate in US dollars per pound and the same rate adjusted for consumer prices in both countries, 1791 to 2024, average of 1879 to 1913 = 100",
        note=[
            "The rate after consumer prices is dollars per pound times British consumer prices, divided by American consumer prices. A value above 100 means that a pound bought more in the United States than it did on average from 1879 to 1913.",
            "Consumer prices before the First World War are reconstructions, and some years repeat the index of the year before. The Bank of England publishes its own real dollar rate to 2016 with other price series: from 1871 it moves in step with this one, and before 1871 it lies lower, so the level of the line in the early years is less certain.",
        ],
        source=REAL_SOURCE,
    )

    # 6. then and now: the trading days after 17 November 1967 and 23 June 2016
    days = list(daily.index)
    DAYS_AFTER = days.index("2017-12-29") - days.index("2016-06-23")
    after = pd.DataFrame({day: daily.iloc[days.index(day) : days.index(day) + DAYS_AFTER + 1].to_numpy() for day in EVENTS})
    after_indexed = after / after.iloc[0] * 100
    last_days = {day: days[days.index(day) + DAYS_AFTER] for day in EVENTS}
    # where it stands: the daily rate from the referendum to the end of 2025, fetched separately so the other charts keep their 2024 end
    to_2025 = Economics(start_date="1953-01-01", end_date="2025-12-31").get_exchange_rates(countries="United Kingdom", period="daily")["United Kingdom"].dropna().astype(float)
    to_2025 = 1 / to_2025
    to_2025.index = to_2025.index.astype(str)
    since_vote = to_2025.loc["2016-06-23":"2025-12-31"]
    out["gbp-then-now"] = {
        "type": "tabs",
        "title": "Pound after the devaluation of 1967 and the referendum of 2016",
        "subtitle": f"US dollars per pound in the {DAYS_AFTER} trading days after 17 November 1967 and after 23 June 2016, last quote before the fall = 100, and the daily rate from 23 June 2016 to 31 December 2025",
        "note": [
            f"Day 0 is the last quote before the fall: Friday 17 November 1967, the day before the devaluation, and Thursday 23 June 2016, the day of the referendum. The line from 2016 ends on {last_days['2016-06-23']} and the line from 1967 on {last_days['1967-11-17']}.",
            f"In the second tab the lowest quote is ${since_vote.min():.4f} on {pd.Timestamp(since_vote.idxmin()).day} {pd.Timestamp(since_vote.idxmin()):%B %Y}, days after the mini-budget of 23 September 2022, and the last quote of 2025 is ${since_vote.iloc[-1]:.4f}. No quote after the referendum day was back at its ${since_vote.iloc[0]:.4f}.",
        ],
        "source": DAILY_SOURCE,
        "tabs": [
            tab("1967 and 2016", chart("line", "Pound after the devaluation of 1967 and the referendum of 2016", after_indexed, EVENTS, "number", 1, xname="Trading days after the last quote before the fall")),
            tab("2016 to 2025", chart("line", "US dollars per pound since the referendum", since_vote.to_frame("pound"), {"pound": "Dollars per pound"}, "ratio", 4, markers=[{"x": "2016-06-23", "label": "Referendum"}, {"x": since_vote.idxmin(), "label": "Mini-budget"}])),
        ],
    }

    # the numbers the text uses
    regimes = {"1791-1820": (1791, 1820), "1821-1861": (1821, 1861), "1862-1878": (1862, 1878), "1879-1913": (1879, 1913), "1914-1924": (1914, 1924), "1925-1930": (1925, 1930), "1932-1938": (1932, 1938), "1940-1948": (1940, 1948), "1950-1966": (1950, 1966), "1968-1971": (1968, 1971), "1973-2024": (1973, 2024), "1791-2024": (1791, 2024)}
    in_gold = yearly["par"].loc[1879:1913]
    early_gold = yearly["par"].loc[1821:1861]
    low_2016 = after["2016-06-23"]
    summary = {
        "overlap BoE vs BIS 1954-2016 (mean, max, year)": (round(overlap.mean(), 4), round(overlap.max(), 4), int(overlap.idxmax())),
        "nominal selected": nominal.loc[[1791, 1813, 1816, 1861, 1864, 1879, 1913, 1920, 1930, 1932, 1934, 1938, 1940, 1948, 1949, 1950, 1966, 1967, 1968, 1971, 1972, 1976, 1980, 1985, 2007, 2009, 2015, 2016, 2017, 2022, 2024]].round(4).to_dict(),
        "fall 1791-2024, 1913-2024, par-2024": (round(nominal.loc[2024] / nominal.loc[1791] - 1, 4), round(nominal.loc[2024] / nominal.loc[1913] - 1, 4), round(nominal.loc[2024] / PAR - 1, 4)),
        "highest, lowest years": (nominal.sort_values().tail(4).round(4).to_dict(), nominal.sort_values().head(5).round(4).to_dict()),
        "yearly low/high outside 1862-1878 before 1914": (nominal.loc[:1861].agg(["min", "idxmin", "max", "idxmax"]).to_dict()),
        "years above 4 (last), above 3, above 2 (last)": (int(nominal[nominal > 4].index.max()), int(nominal[nominal > 3].index.max()), int(nominal[nominal > 2].index.max())),
        "regimes (mean, min, max, mean abs yearly change)": {name: (round(nominal.loc[a:b].mean(), 4), round(nominal.loc[a:b].min(), 4), round(nominal.loc[a:b].max(), 4), round(change.loc[max(a, 1792) : b].abs().mean(), 4)) for name, (a, b) in regimes.items()},
        "gold 1879-1913: min, max distance, years within 0.5%, mean abs": (round(in_gold.min(), 4), int(in_gold.idxmin()), round(in_gold.max(), 4), int(in_gold.idxmax()), int((in_gold.abs() < 0.005).sum()), len(in_gold), round(in_gold.abs().mean(), 4)),
        "gold 1821-1861: min, max, within 2%, mean abs": (round(early_gold.min(), 4), int(early_gold.idxmin()), round(early_gold.max(), 4), int(early_gold.idxmax()), int((early_gold.abs() < 0.02).sum()), len(early_gold), round(early_gold.abs().mean(), 4)),
        "gold 1925-1930 distance": yearly["par"].loc[1925:1931].round(4).to_dict(),
        "par 1862-1878": yearly["par"].loc[1861:1879].round(3).to_dict(),
        "years within 1% of par 1821-1931": (int((yearly["par"].loc[1821:1931].abs() < 0.01).sum()), 111),
        "steps: 1930-1932, 4.03-2.80, 2.80-2.40, par-2.40, par-4.03": (round(nominal.loc[1932] / nominal.loc[1930] - 1, 4), round(2.80 / 4.03 - 1, 4), round(2.40 / 2.80 - 1, 4), round(2.40 / PAR - 1, 4), round(4.03 / PAR - 1, 4)),
        "1948 vs 1950, 1966 vs 1968, 1938 vs 1940": (round(nominal.loc[1950] / nominal.loc[1948] - 1, 4), round(nominal.loc[1968] / nominal.loc[1966] - 1, 4), round(nominal.loc[1940] / nominal.loc[1938] - 1, 4)),
        "daily around 1967": daily.loc["1967-11-16":"1967-11-21"].round(4).to_dict(),
        "daily first float days": daily.loc["1972-06-20":"1972-06-28"].round(4).to_dict(),
        "float: high, low, first, last": (floating.idxmax(), round(floating.max(), 4), floating.idxmin(), round(floating.min(), 4), round(floating.iloc[0], 4), round(floating.iloc[-1], 4), len(floating)),
        "float highs by period": {name: (daily.loc[a:b].idxmax(), round(daily.loc[a:b].max(), 4), daily.loc[a:b].idxmin(), round(daily.loc[a:b].min(), 4)) for name, (a, b) in {"1976": ("1976-01-01", "1977-12-31"), "1980-81": ("1978-01-01", "1982-12-31"), "1985": ("1984-01-01", "1986-12-31"), "1990-93": ("1990-01-01", "1993-12-31"), "2001": ("1999-01-01", "2003-12-31"), "2007-09": ("2007-01-01", "2009-12-31"), "2014-17": ("2014-01-01", "2017-12-31"), "2020-24": ("2020-01-01", "2024-12-31")}.items()},
        "falls high to low": {name: round(daily.loc[b] / daily.loc[a] - 1, 4) for name, (a, b) in {}.items()},
        "share of float days below 2, below 1.5, above 2": (round(float((floating < 2).mean()), 4), round(float((floating < 1.5).mean()), 4), round(float((floating > 2).mean()), 4)),
        "float mean, median": (round(floating.mean(), 4), round(floating.median(), 4)),
        "largest daily falls since float": (floating.pct_change().sort_values().head(5).round(4).to_dict()),
        "largest yearly falls": change.sort_values().head(8).round(4).to_dict(),
        "consumer prices 1913-2024 (UK, US times), relative": (round(consumer_prices["United Kingdom"].loc[2024] / consumer_prices["United Kingdom"].loc[1913], 1), round(consumer_prices["United States"].loc[2024] / consumer_prices["United States"].loc[1913], 1), round(relative_prices.loc[2024] / relative_prices.loc[1913], 3)),
        "consumer prices 1791-2024 (UK, US times)": (round(consumer_prices["United Kingdom"].loc[2024] / consumer_prices["United Kingdom"].loc[1791], 1), round(consumer_prices["United States"].loc[2024] / consumer_prices["United States"].loc[1791], 1)),
        "real change 1913-2024, 1791-2024, days after": (round(real.loc[2024] / real.loc[1913] - 1, 4), round(real.loc[2024] / real.loc[1791] - 1, 4), DAYS_AFTER),
        "boe real vs own, ratio by year": (boe_real / own_real).loc[[1791, 1830, 1860, 1871, 1900, 1950, 2000, 2016]].round(3).to_dict(),
        "real falls": {name: round(real.loc[b] / real.loc[a] - 1, 4) for name, (a, b) in {"1948-50": (1948, 1950), "1966-68": (1966, 1968), "1980-85": (1980, 1985), "2007-09": (2007, 2009), "2015-17": (2015, 2017), "1950-66": (1950, 1966), "1985-2007": (1985, 2007)}.items()},
        "nominal falls": {name: round(nominal.loc[b] / nominal.loc[a] - 1, 4) for name, (a, b) in {"1980-85": (1980, 1985), "2007-09": (2007, 2009), "1950-66": (1950, 1966), "1985-2007": (1985, 2007)}.items()},
        "real below 85": list(real.index[(indexed["real"] < 85)]),
        "indexed selected (nominal, real)": {year: (round(indexed.loc[year, "nominal"], 1), round(indexed.loc[year, "real"], 1)) for year in [1791, 1864, 1913, 1920, 1930, 1932, 1934, 1948, 1950, 1966, 1968, 1976, 1980, 1985, 2007, 2009, 2016, 2022, 2024]},
        "real: mean, min, year, max, year": (round(indexed["real"].mean(), 1), round(indexed["real"].min(), 1), int(indexed["real"].idxmin()), round(indexed["real"].max(), 1), int(indexed["real"].idxmax())),
        "real from 1879: mean, min, year, max, year, std": (round(indexed["real"].loc[1879:].mean(), 1), round(indexed["real"].loc[1879:].min(), 1), int(indexed["real"].loc[1879:].idxmin()), round(indexed["real"].loc[1879:].max(), 1), int(indexed["real"].loc[1879:].idxmax())),
        "share of years real within 20% of 100, from 1879": (int(((indexed["real"].loc[1879:] > 80) & (indexed["real"].loc[1879:] < 120)).sum()), len(indexed["real"].loc[1879:])),
        "real per period mean": {name: round(indexed["real"].loc[a:b].mean(), 1) for name, (a, b) in regimes.items()},
        "own real indexed selected": own_indexed.loc[[1791, 1850, 1913, 1950, 1980, 1985, 2007, 2016, 2024]].round(1).to_dict(),
        "half-life real (1791-2024, 1879-2024), own real": (half_life(real), half_life(real.loc[1879:]), half_life(own_real)),
        "trend real per year (log slope) 1791-2024, 1879-2024": (round(float(np.polyfit(np.arange(len(real)), np.log(real), 1)[0]), 5), round(float(np.polyfit(np.arange(len(real.loc[1879:])), np.log(real.loc[1879:]), 1)[0]), 5)),
        "trend nominal per year 1913-2024": round(float((nominal.loc[2024] / nominal.loc[1913]) ** (1 / 111) - 1), 5),
        "after: day 0, day 1, min, day of min, last, last day": {day: (round(after[day].iloc[0], 4), round(after[day].iloc[1], 4), round(after[day].min(), 4), int(after[day].idxmin()), days[days.index(day) + int(after[day].idxmin())], round(after[day].iloc[-1], 4), last_days[day]) for day in EVENTS},
        "after indexed: day 1, 2, min, last, max after day 1": {day: (round(after_indexed[day].iloc[1], 1), round(after_indexed[day].iloc[2], 1), round(after_indexed[day].min(), 1), round(after_indexed[day].iloc[-1], 1), round(after_indexed[day].iloc[1:].max(), 1), int(after_indexed[day].iloc[1:].idxmax())) for day in EVENTS},
        "2016: days below day-1 level": int((low_2016.iloc[2:] < low_2016.iloc[1]).sum()),
        "real 2015, 2016, 2017 indexed": indexed["real"].loc[2014:2018].round(1).to_dict(),
        "nominal 2015-2017 change": (round(nominal.loc[2017] / nominal.loc[2015] - 1, 4), round(indexed.loc[2017, "real"] / indexed.loc[2015, "real"] - 1, 4)),
        "since vote: first, min, day, last, 2025 mean, Dec 2025 mean, days above day 0": (round(since_vote.iloc[0], 4), round(since_vote.min(), 4), since_vote.idxmin(), round(since_vote.iloc[-1], 4), round(to_2025[to_2025.index.str[:4] == "2025"].mean(), 4), round(to_2025.loc["2025-12-01":"2025-12-31"].mean(), 4), int((since_vote.iloc[1:] >= since_vote.iloc[0]).sum())),
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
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
