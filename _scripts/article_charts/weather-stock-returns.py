"""The charts of /articles/weather-stock-returns.

Writes assets/data/article-charts/weather-stock-returns.json and nothing else. Daily index prices come through the
Finance Toolkit from Yahoo Finance, each index on its own so no market's holidays are filled with another's trading
days. Cloud cover is ECMWF's ERA5 reanalysis (hourly total cloud cover, 0.25 degree grid) at the location of each
stock exchange, from Open-Meteo's historical weather API (CC BY 4.0), until the Finance Toolkit has it as
get_weather. The free API allows 10,000 calls a day and counts every two weeks of hourly data as one call, so the
hourly files are kept in ~/.cache/open-meteo-era5 and a first run takes about two hours:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/weather-stock-returns.py
"""

import json
import logging
import time
import urllib.parse
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "weather-stock-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path.home() / ".cache" / "open-meteo-era5"
WEATHER = "ECMWF ERA5 reanalysis via Open-Meteo (CC BY 4.0)"
END = "data to 31 December 2025"

# each market: the exchange's location and time zone, the index, and the first year of the test
MARKETS = {
    "New York": (40.706, -74.009, "America/New_York", "^GSPC", "S&P 500", 1940),
    "London": (51.515, -0.099, "Europe/London", "^FTSE", "FTSE 100", 1998),
    "Paris": (48.869, 2.341, "Europe/Paris", "^FCHI", "CAC 40", 1998),
    "Frankfurt": (50.115, 8.679, "Europe/Berlin", "^GDAXI", "DAX", 1998),
    "Zurich": (47.372, 8.535, "Europe/Zurich", "^SSMI", "SMI", 1998),
    "Madrid": (40.418, -3.699, "Europe/Madrid", "^IBEX", "IBEX 35", 1998),
    "Tokyo": (35.682, 139.777, "Asia/Tokyo", "^N225", "Nikkei 225", 1998),
    "Hong Kong": (22.283, 114.158, "Asia/Hong_Kong", "^HSI", "Hang Seng", 1998),
    "Sydney": (-33.865, 151.209, "Australia/Sydney", "^AXJO", "S&P/ASX 200", 1998),
}
SOURCE_NY = f"S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance; cloud cover in Lower Manhattan from {WEATHER}; {END}"
SOURCE_ALL = f"Index publishers (S&P Dow Jones Indices, FTSE Russell, Euronext, Deutsche Börse, SIX, BME, Nikkei, Hang Seng Indexes, S&P/ASX) via Yahoo Finance, daily closing prices; cloud cover at each exchange from {WEATHER}; {END}"
# the paper's pooled slope: -0.010% a day per okta of sky cover, so -0.08% from a clear to an overcast sky
PAPER_SLOPE = -0.0008


def values(series, digits: int = 6) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def hourly_cloud(city: str) -> pd.Series:
    """Hourly total cloud cover (share of the sky) at the exchange, in the exchange's local time, fetched in five-year parts."""
    lat, lon, zone, _, _, first = MARKETS[city]
    CACHE.mkdir(parents=True, exist_ok=True)
    parts = []
    for start in range(first, 2026, 5):
        path = CACHE / f"{city.replace(' ', '_')}_{start}.json"
        if not path.exists():
            query = urllib.parse.urlencode({"latitude": lat, "longitude": lon, "start_date": f"{start}-01-01",
                                            "end_date": f"{min(start + 4, 2025)}-12-31", "hourly": "cloud_cover",
                                            "models": "era5", "timezone": zone})
            request = urllib.request.Request("https://archive-api.open-meteo.com/v1/archive?" + query, headers={"User-Agent": "research-script"})
            path.write_bytes(urllib.request.urlopen(request, timeout=300).read())
            time.sleep(110)  # about 130 calls per part, under the hourly limit of 5,000
        data = json.loads(path.read_text())
        # the file keeps one fixed UTC offset all year, so go through UTC to get the local clock with summer time
        stamps = pd.to_datetime(data["hourly"]["time"]) - pd.Timedelta(seconds=data["utc_offset_seconds"])
        local = stamps.tz_localize("UTC").tz_convert(zone).tz_localize(None)
        parts.append(pd.Series(data["hourly"]["cloud_cover"], index=local, dtype=float) / 100)
    cloud = pd.concat(parts)
    return cloud[~cloud.index.duplicated()]


def daily_cloud(city: str, first_hour: int = 6, last_hour: int = 16) -> pd.Series:
    """Average cloud cover from first_hour to last_hour local time, each day (Hirshleifer and Shumway: 6 a.m. to 4 p.m.)."""
    hours = hourly_cloud(city)
    hours = hours[(hours.index.hour >= first_hour) & (hours.index.hour <= last_hour)]
    return hours.groupby(hours.index.normalize()).mean()


def deseasonalise(cloud: pd.Series, first: str, last: str) -> pd.Series:
    """Cloud cover minus its average for the same week of the year in that period, as in the paper."""
    cloud = cloud.loc[first:last]
    week = cloud.index.isocalendar().week.clip(upper=52)
    return cloud - cloud.groupby(week).transform("mean")


def daily_returns(ticker: str, start: str) -> pd.Series:
    toolkit = Toolkit([ticker], start_date=start, end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    return close.pct_change().dropna()


def panel(returns: pd.Series, cloud: pd.Series, first: str, last: str) -> pd.DataFrame:
    return pd.concat([returns.loc[first:last].rename("r"), deseasonalise(cloud, first, last).rename("c")], axis=1, join="inner").dropna()


def by_fifth(df: pd.DataFrame) -> pd.DataFrame:
    fifth = pd.qcut(df["c"].rank(method="first"), 5, labels=False)
    return df.groupby(fifth).agg(mean=("r", "mean"), up=("r", lambda r: (r > 0).mean()), cloud=("c", "mean"))


def gap(df: pd.DataFrame) -> float:
    fifths = by_fifth(df)["mean"]
    return fifths.iloc[0] - fifths.iloc[-1]


def slope(df: pd.DataFrame) -> tuple:
    fit = sm.OLS(df["r"], sm.add_constant(df["c"])).fit(cov_type="HC1")
    return fit.params["c"], fit.tvalues["c"], fit.bse["c"]


def other_year_draws(df: pd.DataFrame, cloud: pd.Series, first: str, last: str, draws: int = 2000, seed: int = 1940) -> np.ndarray:
    """The sunny-minus-cloudy gap when each trading day gets the weather of the same date in a random other year."""
    rng = np.random.default_rng(seed)
    season = deseasonalise(cloud, first, last)
    table = pd.DataFrame({"day": season.index.strftime("%m-%d"), "year": season.index.year, "c": season.values}).pivot_table(index="day", columns="year", values="c")
    years = table.columns.values
    column = {year: i for i, year in enumerate(years)}
    grid = table.reindex(df.index.strftime("%m-%d")).values
    own = df.index.year.values
    out = []
    for _ in range(draws):
        pick = rng.choice(years, len(df))
        while (same := pick == own).any():
            pick[same] = rng.choice(years, same.sum())
        c = grid[np.arange(len(df)), [column[p] for p in pick]]
        keep = ~np.isnan(c)
        out.append(gap(pd.DataFrame({"r": df["r"].values[keep], "c": c[keep]})))
    return np.array(out)


def charts() -> tuple:
    out, stats = {}, {}
    ny_cloud = daily_cloud("New York")
    ny_morning = daily_cloud("New York", 5, 8)
    sp = daily_returns("^GSPC", "1939-12-01")

    # 1. the study's years in New York, by fifth of the days from sunniest to cloudiest
    study = panel(sp, ny_cloud, "1982", "1997")
    fifths = by_fifth(study)
    labels = ["Sunniest fifth", "Second", "Middle", "Fourth", "Cloudiest fifth"]
    stats["study fifths"] = fifths.round(5).to_dict()
    stats["study slope"] = slope(study)
    for first, last in [("1982", "1989"), ("1990", "1997")]:
        part = panel(sp, ny_cloud, first, last)
        stats[f"slope {first}-{last}"] = slope(part) + (gap(part),)
    out["sun-fifths"] = {
        "type": "tabs",
        "title": "The S&P 500 on sunny and cloudy days in New York",
        "subtitle": "Trading days of 1982 to 1997 in five equal groups, by cloud cover in Lower Manhattan for the time of year",
        "tabs": [
            {"label": "Average daily change", "type": "bar", "x": labels, "series": [{"name": "Average daily price change", "data": values(fifths["mean"])}], "format": "percent", "cards": False},
            {"label": "Share of days up", "type": "bar", "x": labels, "series": [{"name": "Days the index rose", "data": values(fifths["up"], 4)}], "format": "percent", "cards": False},
        ],
        "source": SOURCE_NY,
        "note": [
            "Cloud cover is the average share of the sky covered from 6 a.m. to 4 p.m. New York time, minus its average for the same week of the year in 1982 to 1997, as Hirshleifer and Shumway (2003) measured it. The sunniest fifth of the days had about half the sky clearer than usual, the cloudiest about two fifths more covered.",
            f"A regression of the daily change on cloud cover gives a t-value of {stats['study slope'][1]:.1f} (robust standard errors); with LaGuardia Airport's own observations of the sky (NOAA Integrated Surface Database) it is -1.3, against -1.28 in the paper's working-paper table for New York. 1982 to 1989 alone gives {stats['slope 1982-1989'][1]:.1f}, 1990 to 1997 {stats['slope 1990-1997'][1]:.1f}.",
        ],
    }

    # 2. a dollar held only on sunnier or only on cloudier days than usual, 1940 to 2025
    # each period against its own seasonal average, as in the other tests
    full = pd.concat([panel(sp, ny_cloud, "1940", "1997"), panel(sp, ny_cloud, "1998", "2025")])
    sunny = full["c"] < 0
    grow_sunny = (1 + full["r"].where(sunny, 0)).cumprod()
    grow_cloudy = (1 + full["r"].where(~sunny, 0)).cumprod()
    yearly = pd.DataFrame({"s": grow_sunny, "c": grow_cloudy}).groupby(full.index.year).last()
    for year in (1981, 1997, 2025):
        stats[f"growth {year}"] = (yearly.loc[year, "s"], yearly.loc[year, "c"])
    for first, last in [("1940", "1997"), ("1998", "2025")]:
        part = full.loc[first:last]
        years = len(part) / (part.index[-1] - part.index[0]).days * 365.25
        s = part["c"] < 0
        diff = part.loc[s, "r"].mean() - part.loc[~s, "r"].mean()
        error = np.sqrt(part.loc[s, "r"].var() / s.sum() + part.loc[~s, "r"].var() / (~s).sum())
        stats[f"yearly {first}-{last}"] = ((1 + part["r"].where(s, 0)).prod() ** (years / len(part)) - 1,
                                           (1 + part["r"].where(~s, 0)).prod() ** (years / len(part)) - 1, diff / error)
    stats["share sunny"] = sunny.mean()
    out["sun-growth"] = {
        "type": "tabs",
        "title": "The S&P 500 on sunnier and cloudier days than usual in New York",
        "subtitle": "Growth of $1 held only on days sunnier than usual or only on days cloudier than usual, price only, log scale, 1940 to 2025",
        "tabs": [
            {"label": "1940 to 2025", "type": "line", "log": True, "x": [str(y) for y in yearly.index],
             "series": [{"name": "Sunnier days", "data": values(yearly["s"], 4)}, {"name": "Cloudier days", "data": values(yearly["c"], 4)}],
             "format": "usd", "markers": [{"x": "1997", "label": "Study's data ends"}]},
            {"label": "Sunnier against cloudier", "type": "line", "x": [str(y) for y in yearly.index],
             "series": [{"name": "Sunnier days over cloudier days", "data": values(yearly["s"] / yearly["c"], 4), "area": True}],
             "format": "multiple", "markers": [{"x": "1997", "label": "Study's data ends"}]},
        ],
        "source": SOURCE_NY,
        "note": [
            "A day counts as sunnier than usual when its cloud cover from 6 a.m. to 4 p.m. was below the average for that week of the year, over 1940 to 1997 for the days up to 1997 and over 1998 to 2025 for the later ones; about half the trading days were. The index's change on the other days counts as zero, so each line holds the index about half the time. Price changes only, without dividends, costs or interest on the days out of the index.",
            f"The gap between the average sunnier and cloudier day had a t-value of {stats['yearly 1940-1997'][2]:.1f} in 1940 to 1997 and {stats['yearly 1998-2025'][2]:.1f} in 1998 to 2025 (Welch). This sorts days by weather that was only known during the day, so it describes the past and is not a strategy anyone could have followed.",
        ],
    }

    # placebo: the weather of the same date in another year
    for first, last in [("1940", "1997"), ("1998", "2025")]:
        part = panel(sp, ny_cloud, first, last)
        draws = other_year_draws(part, ny_cloud, first, last)
        stats[f"placebo {first}-{last}"] = (gap(part), draws.mean(), draws.std(), (draws >= gap(part)).mean())
        stats[f"draws {first}-{last}"] = draws
    tabs = []
    edges = np.arange(-0.0015, 0.00151, 0.0002)
    for first, last in [("1940", "1997"), ("1998", "2025")]:
        draws = np.clip(stats.pop(f"draws {first}-{last}"), edges[0], edges[-1] - 1e-9)
        counts, _ = np.histogram(draws, bins=edges)
        actual = stats[f"placebo {first}-{last}"][0]
        centres = (edges[:-1] + edges[1:]) / 2
        labels = [f"{c * 100:.2f}%" for c in centres]
        tabs.append({"label": f"{first} to {last}", "type": "bar", "x": labels,
                     "series": [{"name": "Draws with another year's weather", "data": [int(v) for v in counts]}],
                     "format": "number", "markers": [{"x": labels[int(np.clip(np.digitize(actual, edges) - 1, 0, len(centres) - 1))], "label": "Real weather"}]})
    out["sun-placebo"] = {
        "type": "tabs",
        "title": "The real weather against another year's weather",
        "subtitle": "Number of draws by the S&P 500's sunny-minus-cloudy gap in average daily change, each day with another year's weather",
        "tabs": tabs,
        "source": SOURCE_NY,
        "note": [
            "The dashed line marks the gap with the real weather, the bars the gaps with another year's weather. Each of the 2,000 draws gives every trading day the deseasonalised cloud cover of the same calendar date in a randomly chosen other year of the period, with a fixed seed, and measures the gap between the sunniest and the cloudiest fifth of the days. Gaps beyond -0.15% and 0.15% are counted in the outer bands.",
            f"In 1940 to 1997 the real gap was {stats['placebo 1940-1997'][0] * 100:.3f}% a day and {'none' if stats['placebo 1940-1997'][3] == 0 else format(stats['placebo 1940-1997'][3], '.0%')} of the draws were as large (their spread, one standard deviation, was {stats['placebo 1940-1997'][2] * 100:.3f}%); in 1998 to 2025 the real gap was {stats['placebo 1998-2025'][0] * 100:.3f}% and {stats['placebo 1998-2025'][3]:.0%} of the draws were as large.",
        ],
    }

    # without the 1% of days with the largest moves
    for first, last in [("1940", "1997"), ("1998", "2025")]:
        part = panel(sp, ny_cloud, first, last)
        low, high = part["r"].quantile([0.005, 0.995])
        trimmed = part[(part["r"] > low) & (part["r"] < high)]
        stats[f"trimmed {first}-{last}"] = (gap(part), gap(trimmed), slope(trimmed)[1])

    # the change after 1997 in New York, and what the later years could detect
    early, late = panel(sp, ny_cloud, "1940", "1997"), panel(sp, ny_cloud, "1998", "2025")
    both = pd.concat([early.assign(late=0), late.assign(late=1)])
    x = sm.add_constant(pd.DataFrame({"c": both["c"], "late": both["late"], "c_late": both["c"] * both["late"]}))
    fit = sm.OLS(both["r"], x).fit(cov_type="HC1")
    stats["ny change"] = (fit.params["c"], fit.tvalues["c"], fit.params["c_late"], fit.tvalues["c_late"])
    stats["ny late slope"] = slope(late)

    # 3. nine markets after the study
    rows, pooled = {}, []
    for city, (_, _, _, ticker, name, first) in MARKETS.items():
        returns = sp if ticker == "^GSPC" else daily_returns(ticker, "1997-11-01")
        part = panel(returns, daily_cloud(city), "1998", "2025")
        rows[name] = (gap(part), *slope(part), len(part))
        pooled.append(part.assign(city=city))
    pooled = pd.concat(pooled)
    order = sorted(rows, key=lambda k: rows[k][0])
    stats["markets"] = rows
    # pooled slope with a constant per market, standard errors clustered by date (markets move together)
    dummies = pd.get_dummies(pooled["city"], drop_first=True, dtype=float)
    fit = sm.OLS(pooled["r"], sm.add_constant(pd.concat([pooled[["c"]], dummies], axis=1))).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(pooled.index)[0]})
    stats["pooled"] = (fit.params["c"], fit.tvalues["c"], fit.bse["c"], len(pooled))
    # with a constant per date too: only each market's weather against the other markets' on the same day
    demeaned = pooled.assign(r=pooled["r"] - pooled.groupby(level=0)["r"].transform("mean"), c=pooled["c"] - pooled.groupby(level=0)["c"].transform("mean"))
    demeaned = demeaned[pooled.groupby(level=0)["r"].transform("size") > 1]
    fit2 = sm.OLS(demeaned["r"], demeaned[["c"]]).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(demeaned.index)[0]})
    stats["pooled date effects"] = (fit2.params["c"], fit2.tvalues["c"], fit2.bse["c"])
    # the same-day comparison, with the weather during the day and with the sky from 5 to 8 a.m.
    frame = pd.DataFrame({city: (sp if m[3] == "^GSPC" else daily_returns(m[3], "1997-11-01")).loc["1998":"2025"] for city, m in MARKETS.items()})
    spreads = {}
    for label, (h0, h1) in {"Cloud cover 6 a.m. to 4 p.m.": (6, 16), "Morning sky, 5 to 8 a.m.": (5, 8)}.items():
        sky = pd.DataFrame({city: deseasonalise(daily_cloud(city, h0, h1), "1998", "2025") for city in MARKETS}).reindex(frame.index)
        sunny_m, cloudy_m = (sky < 0) & frame.notna(), (sky > 0) & frame.notna()
        both_sides = (sunny_m.sum(axis=1) > 0) & (cloudy_m.sum(axis=1) > 0)
        weights = (sunny_m.div(sunny_m.sum(axis=1), axis=0) - cloudy_m.div(cloudy_m.sum(axis=1), axis=0)).where(both_sides, 0).fillna(0)
        spread = (weights * frame.fillna(0)).sum(axis=1)[both_sides]
        fit = sm.OLS(spread.values, np.ones(len(spread))).fit(cov_type="HAC", cov_kwds={"maxlags": 10})
        traded = weights.diff().abs().sum(axis=1)[both_sides].mean()
        halves = [sm.OLS(spread.loc[a:b].values, np.ones(len(spread.loc[a:b]))).fit(cov_type="HAC", cov_kwds={"maxlags": 10}).tvalues[0] for a, b in [("1998", "2011"), ("2012", "2025")]]
        stats[f"same day {label}"] = (spread.mean(), fit.tvalues[0], traded, spread.mean() / traded, spread.loc["1998":"2011"].mean(), spread.loc["2012":"2025"].mean(), *halves)
        spreads[label] = (1 + spread).cumprod().groupby(spread.index.year).last()
    day, morning = stats["same day Cloud cover 6 a.m. to 4 p.m."], stats["same day Morning sky, 5 to 8 a.m."]
    out["sun-markets"] = {
        "type": "tabs",
        "title": "Sunny days against cloudy days in nine stock markets",
        "tabs": [
            {"label": "Each market", "type": "bar",
             "subtitle": "Average daily price change on the sunniest fifth of days minus the cloudiest fifth, by cloud cover at the exchange for the time of year, 1998 to 2025",
             "x": [city for name in order for city, m in MARKETS.items() if m[4] == name],
             "series": [{"name": "Sunniest fifth minus cloudiest fifth", "data": values([rows[k][0] for k in order])}],
             "format": "percent"},
            {"label": "Sunnier markets against cloudier ones", "type": "line",
             "subtitle": "Growth of $1 held each day in the markets sunnier than usual against those cloudier than usual, before costs, 1998 to 2025",
             "x": [str(y) for y in spreads["Cloud cover 6 a.m. to 4 p.m."].index],
             "series": [{"name": "By the weather during the day", "data": values(spreads["Cloud cover 6 a.m. to 4 p.m."], 4)},
                        {"name": "By the morning sky", "data": values(spreads["Morning sky, 5 to 8 a.m."], 4)}],
             "format": "usd"},
        ],
        "source": SOURCE_ALL,
        "note": [
            "The nine indices are the S&P 500 (New York), FTSE 100 (London), CAC 40 (Paris), DAX (Frankfurt), SMI (Zurich), IBEX 35 (Madrid), Nikkei 225 (Tokyo), Hang Seng (Hong Kong) and S&P/ASX 200 (Sydney), each in its own currency, price changes only, on its own trading days. Cloud cover from 6 a.m. to 4 p.m. local time at each exchange, minus its average for the same week of the year in 1998 to 2025.",
            f"{['None', 'One', 'Two', 'Three'][sum(abs(rows[k][2]) >= 2 for k in rows)]} of the nine regressions of the daily change on cloud cover had a t-value beyond 2 (robust standard errors). All nine together, with a constant per market and standard errors clustered by date, the slope is {stats['pooled'][0] * 100:.3f}% a day from a clear to an overcast sky (t {stats['pooled'][1]:.1f}; 95% range {(stats['pooled'][0] - 1.96 * stats['pooled'][2]) * 100:.3f}% to {(stats['pooled'][0] + 1.96 * stats['pooled'][2]) * 100:.3f}%), against -0.08% in Hirshleifer and Shumway's pooled test of 1982 to 1997 (working paper). With a constant per date as well, which compares the markets on the same day, it is {stats['pooled date effects'][0] * 100:.3f}% (t {stats['pooled date effects'][1]:.1f}).",
            f"The second tab grows $1 in a daily position long the markets whose sky was sunnier than usual and short those where it was cloudier, equal weights, before costs: {day[0] * 100:.3f}% a day by the weather during the day, which is only known once the day is under way, (t {day[1]:.1f}, Newey-West with 10 lags; {day[6]:.1f} in 1998 to 2011 and {day[7]:.1f} in 2012 to 2025) and {morning[0] * 100:.3f}% by the sky from 5 to 8 a.m. (t {morning[1]:.1f}). The morning version trades about {morning[2]:.1f} times its size a day, so a cost of {morning[3] * 100:.4f}% per unit traded uses up its gain.",
        ],
    }

    # a rule that trades on the sky between 5 and 8 a.m., before the open, in the years it worked
    for first, last in [("1940", "1997"), ("1998", "2025")]:
        part = panel(sp, ny_morning, first, last)
        sunny_morning = part["c"] < 0
        gain = part["r"].where(sunny_morning, -part["r"])  # long the index on sunny mornings, short on cloudy ones
        switches = (sunny_morning != sunny_morning.shift()).iloc[1:].mean()
        years = len(part) / ((part.index[-1] - part.index[0]).days / 365.25)
        stats[f"rule {first}-{last}"] = (gain.mean(), gain.mean() / gain.std() * np.sqrt(len(gain)), switches * years,
                                         gain.mean() / (2 * switches))  # cost per trade that uses up the gain: each switch turns the whole position
    return out, stats


if __name__ == "__main__":
    charts_out, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": charts_out}, indent=1) + "\n")
    for key, value in numbers.items():
        print(key, value)
