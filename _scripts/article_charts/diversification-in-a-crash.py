"""The charts of /articles/diversification-in-a-crash.

Writes assets/data/article-charts/diversification-in-a-crash.json and nothing else.
Everything comes through the Finance Toolkit without a key. The index closes are taken from Yahoo
Finance, because FinancialModelingPrep starts between 1996 and 2000 for five of the six indices.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/diversification-in-a-crash.py
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/diversification-in-a-crash.py --classes   # only the asset-class chart
"""

import json
import logging
import sys
import warnings
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "diversification-in-a-crash"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

INDEX_SOURCE = "Index providers, daily closes via Yahoo Finance, data to 31 December 2025"
SHILLER_SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2025"
JST_SOURCE = "Jordà-Schularick-Taylor Macrohistory Database (R6), yearly real total returns on equity, 1870 to 2020"
MARKETS = {
    "^GSPC": "United States",
    "^FTSE": "United Kingdom",
    "^GDAXI": "Germany",
    "^FCHI": "France",
    "^N225": "Japan",
    "^HSI": "Hong Kong",
}
INDICES = "S&P 500, FTSE 100, DAX, CAC 40, Nikkei 225 and Hang Seng"
LOCAL = "Returns are in each market's own currency and leave out dividends, except for the DAX, which reinvests them."
DRAWS = 4000
FIFTHS = ["Worst fifth", "Second", "Middle", "Fourth", "Best fifth"]
ERAS = [("1870", "1913"), ("1914", "1949"), ("1950", "1989"), ("1990", "2020")]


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


def month_ends(ticker: str) -> pd.Series:
    """The last close of each month of one index, loaded on its own so that it keeps its own calendar."""
    toolkit = Toolkit([ticker], start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Close"].astype(float)
    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]
    close = close.dropna()
    close.index = close.index.astype(str).str[:7]
    return close.groupby(level=0).last()


def average_pair(frame: pd.DataFrame) -> float:
    """The average correlation over every pair of columns."""
    matrix = frame.corr()
    return float(np.mean([matrix.loc[a, b] for a, b in combinations(frame.columns, 2)]))


def asset_classes(economics) -> tuple:
    """The chart of shares against bonds, bills and housing in sixteen countries, and the numbers the text uses."""
    returns = {}
    for asset in ("equity", "bonds", "bills", "housing"):
        frame = economics.get_long_run_asset_returns(asset_class=asset, real=True, accept_licence=True).astype(float)
        frame.index = frame.index.astype(str)
        returns[asset] = frame
    equity = returns["equity"]
    fell = equity < -0.10
    periods = ERAS + [("1870", "2020")]
    labels = [f"{start} to {end}" for start, end in periods]

    gain, count = {name: [] for name in ("Another stock market", "Bonds", "Bills", "Housing")}, {}
    for start, end in periods:
        block = fell.loc[start:end]
        # another stock market: the share of the other markets without a loss, in the years a country's shares fell
        shares = []
        for country in equity.columns:
            for year in equity.loc[start:end].index[block[country]]:
                others = equity.loc[year].drop(country).dropna()
                if len(others):
                    shares.append((others >= 0).mean())
        gain["Another stock market"].append(float(np.mean(shares)))
        for name, asset in (("Bonds", "bonds"), ("Bills", "bills"), ("Housing", "housing")):
            other = returns[asset].loc[start:end]
            seen = block & other.notna()
            gain[name].append(float(((other > 0) & seen).sum().sum() / seen.sum().sum()))
            count[(name, start, end)] = int(seen.sum().sum())
    gain = pd.DataFrame(gain, index=labels)

    correlation = {name: [] for name in ("Another stock market", "Bonds", "Bills", "Housing")}
    for start, end in periods:
        pairs = equity.loc[start:end].corr(min_periods=15).values[np.triu_indices(equity.shape[1], 1)]
        correlation["Another stock market"].append(float(np.nanmean(pairs)))
        for name, asset in (("Bonds", "bonds"), ("Bills", "bills"), ("Housing", "housing")):
            per_country = [equity.loc[start:end, c].corr(returns[asset].loc[start:end, c]) for c in equity.columns]
            correlation[name].append(float(np.nanmean(per_country)))
    correlation = pd.DataFrame(correlation, index=labels)

    spec = {
        "type": "tabs",
        "title": "Shares against other asset classes in sixteen countries",
        "subtitle": "Share of the years in which a country's shares lost more than 10% after inflation in which another stock market, its government bonds, its bills and its housing had a gain, and the average correlation of each with the country's shares, per period, 1870 to 2020",
        "note": [
            "Another stock market is the share of the fifteen other markets with a return of zero or more in the same year, averaged over the country-years of a fall. Bonds, bills and housing are those of the country whose shares fell.",
            "The number of country-years of a fall differs per class and period: for bonds " + ", ".join(f"{count[('Bonds', start, end)]} between {start} and {end}" for start, end in ERAS) + ". The first period is small.",
            "The housing return is built from house price indices and rents, which move more slowly than prices on an exchange, so its falls are probably smaller than those of a traded asset.",
            "The correlation is between the yearly returns after inflation of a country's shares and of its other asset, averaged over the sixteen countries; for another stock market it is the average of all 120 pairs of markets.",
        ],
        "source": "Jordà-Schularick-Taylor Macrohistory Database (R6), yearly real total returns, 1870 to 2020",
        "tabs": [
            tab("After a fall in shares", chart("bar", "Share of the years of a fall in shares with a gain", gain, {c: c for c in gain.columns}, "percent", 4)),
            tab("Correlation with shares", chart("bar", "Average correlation with the country's shares", correlation, {c: c for c in correlation.columns}, "ratio", 3)),
        ],
    }

    # the numbers the text uses
    pooled = {}
    for name, asset in (("Bonds", "bonds"), ("Bills", "bills"), ("Housing", "housing")):
        seen = fell & returns[asset].notna()
        pooled[name] = (int(seen.sum().sum()), int(((returns[asset] > 0) & seen).sum().sum()), int(((returns[asset] < -0.10) & seen).sum().sum()))
    us_fell = equity["United States"][equity["United States"] < -0.10].index
    us_bond_gain = [y for y in us_fell if returns["bonds"].loc[y, "United States"] > 0]
    summary = {
        "country-years of a fall": int(fell.sum().sum()),
        "pooled (n, gain, both lost a tenth)": pooled,
        "gain share": gain.round(3).to_dict("index"),
        "correlation": correlation.round(3).to_dict("index"),
        "counts": count,
        "us fall years, bond gains": (len(us_fell), len(us_bond_gain), us_bond_gain),
    }
    return spec, summary


def charts() -> dict:
    out = {}

    # --- six stock markets, monthly returns from January 1991 to December 2025 ---
    closes = pd.DataFrame({name: month_ends(ticker) for ticker, name in MARKETS.items()}).loc["1990-12":"2025-12"]
    returns = closes.pct_change().dropna()
    together = returns.mean(axis=1)
    us, others = returns["United States"], returns.drop(columns="United States")
    others_average = others.mean(axis=1)

    # 1. the risk of each market and of the six together
    volatility = returns.std() * np.sqrt(12)
    levels = (1 + returns).cumprod()
    together_level = (1 + together).cumprod()
    deepest = (levels / levels.cummax() - 1).min()
    together_fall = together_level / together_level.cummax() - 1
    risk = pd.DataFrame({"volatility": volatility, "fall": deepest})
    risk.loc["All six together"] = [together.std() * np.sqrt(12), together_fall.min()]
    out["dv-risk"] = {
        "type": "tabs",
        "title": "Risk of six stock markets and of the six together",
        "subtitle": f"Volatility per year of the monthly returns of the {INDICES} and of a portfolio with one sixth in each, and the deepest fall from an earlier high at a month-end, January 1991 to December 2025",
        "note": [
            "The portfolio holds one sixth in each market and is brought back to equal weights every month. Volatility is the standard deviation of the monthly returns times the square root of twelve.",
            LOCAL,
        ],
        "source": INDEX_SOURCE,
        "tabs": [
            tab("Volatility", chart("bar", "Volatility per year", risk, {"volatility": "Volatility"}, "percent", 4)),
            tab("Deepest fall", chart("bar", "Deepest fall from an earlier high", risk, {"fall": "Deepest fall"}, "percent", 4)),
        ],
    }

    # 2. the correlation over the 60 months to each month
    rolling = pd.DataFrame(index=returns.index[59:], columns=["all", "europe", "japan", "hongkong"], dtype=float)
    for position in range(59, len(returns)):
        window = returns.iloc[position - 59 : position + 1]
        matrix = window.corr()
        rolling.iloc[position - 59] = [
            average_pair(window),
            matrix.loc["United States", ["United Kingdom", "Germany", "France"]].mean(),
            matrix.loc["United States", "Japan"],
            matrix.loc["United States", "Hong Kong"],
        ]
    out["dv-correlation"] = {
        "type": "tabs",
        "title": "Correlation between six stock markets",
        "subtitle": f"Average correlation of the monthly returns over the fifteen pairs of the {INDICES}, and of the S&P 500 with the other markets, over the 60 months to each month, December 1995 to December 2025",
        "note": [
            "Each point uses the 60 monthly returns to that month, so the first one covers January 1991 to December 1995. Europe is the average of the correlations of the S&P 500 with the FTSE 100, the DAX and the CAC 40.",
            f"The window to December 2025 starts in January 2021, so the fall of March 2020 is no longer in it. Over the six years from January 2020 to December 2025 the average over the fifteen pairs is {average_pair(returns.loc['2020-01':]):.2f}.",
            f"Over all {len(returns)} months the average over the fifteen pairs is {average_pair(returns):.2f}. " + LOCAL,
        ],
        "source": INDEX_SOURCE,
        "tabs": [
            tab("All six", chart("line", "Average correlation over the fifteen pairs", rolling, {"all": "Average of all pairs"}, "ratio", 3)),
            tab("With the United States", chart("line", "Correlation of the S&P 500 with the other markets", rolling, {"europe": "Europe", "japan": "Japan", "hongkong": "Hong Kong"}, "ratio", 3)),
        ],
    }

    # 3. the other five markets by the month of the S&P 500
    fifth = pd.qcut(us, 5, labels=False)
    by_fifth = pd.DataFrame(
        {
            "us": us.groupby(fifth).mean(),
            "others": others_average.groupby(fifth).mean(),
            "lower": (others < 0).mean(axis=1).groupby(fifth).mean(),
            "all lower": (others < 0).all(axis=1).groupby(fifth).mean(),
            "months": us.groupby(fifth).size(),
        }
    )
    by_fifth.index = FIFTHS
    falling, rising = us < 0, us >= 0
    slope = {name: float(np.polyfit(us[mask], others_average[mask], 1)[0]) for name, mask in (("falling", falling), ("rising", rising))}
    # the same two slopes in months drawn again at random
    generator, steeper = np.random.default_rng(1), 0
    for _ in range(DRAWS):
        drawn = generator.integers(0, len(returns), len(returns))
        x, y = us.to_numpy()[drawn], others_average.to_numpy()[drawn]
        steeper += np.polyfit(x[x < 0], y[x < 0], 1)[0] > np.polyfit(x[x >= 0], y[x >= 0], 1)[0]
    steeper /= DRAWS
    out["dv-months"] = {
        "type": "tabs",
        "title": "Five stock markets by the month of the S&P 500",
        "subtitle": f"The {len(returns)} months from January 1991 to December 2025 in five groups of equal size by the return of the S&P 500: the average monthly return of the S&P 500 and of the FTSE 100, DAX, CAC 40, Nikkei 225 and Hang Seng, and the share of those five that ended the month lower",
        "note": [
            f"Each group holds {len(returns) // 5} months. In the {int(falling.sum())} months in which the S&P 500 fell, the other five moved {slope['falling']:.2f}% on average for every 1% of the S&P 500, and in the {int(rising.sum())} months in which it rose {slope['rising']:.2f}% (the slope of a straight line fitted to the monthly returns of each group).",
            f"To test whether that gap is chance I drew the {len(returns)} months again at random, with replacement, {DRAWS:,} times. The falling months had the steeper slope in {steeper:.1%} of the draws.",
            LOCAL,
        ],
        "source": INDEX_SOURCE,
        "tabs": [
            tab("Average return", chart("bar", "Average return in the month", by_fifth, {"us": "S&P 500", "others": "Other five markets"}, "percent", 4)),
            tab("Share that fell", chart("bar", "Share of the other five markets that ended the month lower", by_fifth, {"lower": "Share that fell"}, "percent", 4)),
        ],
    }

    # --- US shares and government bonds after consumer prices, calendar years 1872 to 2025 ---
    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)
    shiller = shiller.loc["1871-01":"2025-12"]
    rate, rate_before = shiller["Long Interest Rate"], shiller["Long Interest Rate"].shift(1)
    # a ten-year bond bought at par a month earlier: one month of coupon and the new price at the new rate
    bond_month = rate_before / rate + rate_before / 12 + (1 - rate_before / rate) * (1 + rate / 12) ** -119
    bond_level = bond_month.fillna(1).cumprod()
    december = shiller.index.str.endswith("-12")
    years = pd.DataFrame(
        {
            "shares": shiller["Real Total Return Price"][december].pct_change(),
            "bonds": (bond_level / shiller["Consumer Price Index"])[december].pct_change(),
            "shares nominal": (shiller["Real Total Return Price"] * shiller["Consumer Price Index"])[december].pct_change(),
            "bonds nominal": bond_level[december].pct_change(),
        }
    ).dropna()
    years.index = years.index.str[:4]
    years["mix"] = 0.6 * years["shares"] + 0.4 * years["bonds"]
    crash = years[years["shares"] < -0.10]
    crash_nominal = years[years["shares nominal"] < -0.10]
    out["dv-bonds"] = {
        "type": "bar",
        "title": "US shares and government bonds in the worst years for shares",
        "subtitle": "Return after consumer prices of the S&P Composite index with dividends reinvested and of a ten-year US government bond, in the 24 calendar years between 1872 and 2025 in which shares lost more than 10%",
        "note": [
            "A year runs from December to December, on the monthly averages in Robert Shiller's data. The bond return is calculated from his long-term interest rate: every month a ten-year bond is bought at par, earns one month of coupon and is sold at the next month's rate.",
            f"Before consumer prices shares lost more than 10% in {len(crash_nominal)} calendar years, and bonds had a gain in {int((crash_nominal['bonds nominal'] > 0).sum())} of them.",
            "The long-term rate before 1953 is a yearly series spread over the months, so only calendar years are used.",
        ],
        "source": SHILLER_SOURCE,
        "x": list(crash.index),
        "series": [{"name": "Shares", "data": values(crash["shares"], 4)}, {"name": "Government bonds", "data": values(crash["bonds"], 4)}],
        "format": "percent",
    }

    # --- sixteen countries, yearly real equity returns 1870 to 2020 ---
    equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
    equity.index = equity.index.astype(str)
    jst_us, jst_others = equity["United States"], equity.drop(columns="United States")
    us_fell = jst_us < -0.10
    eras = {}
    for start, end in ERAS:
        fell, rest = us_fell.loc[start:end], (~us_fell & jst_us.notna()).loc[start:end]
        block = jst_others.loc[start:end]
        eras[f"{start}-{end}"] = {
            "after": (block[fell] < 0).sum().sum() / block[fell].notna().sum().sum(),
            "other": (block[rest] < 0).sum().sum() / block[rest].notna().sum().sum(),
            "years": int(fell.sum()),
        }
    eras = pd.DataFrame(eras).T
    world = equity.mean(axis=1)
    five = {country: np.exp(np.log1p(equity[country]).rolling(5, min_periods=5).sum()) - 1 for country in equity.columns}
    five_world = np.exp(np.log1p(world).rolling(5).sum()) - 1
    worst = pd.Series({country: series.min() for country, series in five.items()}).sort_values()
    worst_end = {country: series.idxmin() for country, series in five.items()}
    worst_frame = worst.to_frame("worst")
    worst_frame.loc["All sixteen together"] = five_world.min()
    out["dv-long"] = {
        "type": "tabs",
        "title": "Sixteen stock markets since 1870",
        "subtitle": "Share of fifteen other stock markets with a loss after inflation in the years in which US shares lost more than 10% and in all other years, per period, and the worst five calendar years in a row of each market and of the sixteen together, total return after inflation, 1870 to 2020",
        "note": [
            f"US shares lost more than 10% after inflation in {int(us_fell.sum())} calendar years between 1870 and 2020: {', '.join(str(int(eras.loc[name, 'years'])) for name in eras.index[:-1])} and {int(eras['years'].iloc[-1])} in the four periods. The last period has three such years (2001, 2002 and 2008), so its bar rests on few observations.",
            "The sixteen together is the average of the yearly returns of the countries with data in that year, which assumes that exchange rates followed the difference in inflation. Six countries have no equity returns for part of the years before 1900.",
            "The countries are Australia, Belgium, Denmark, Finland, France, Germany, Italy, Japan, the Netherlands, Norway, Portugal, Spain, Sweden, Switzerland, the United Kingdom and the United States.",
        ],
        "source": JST_SOURCE,
        "tabs": [
            tab("After a US fall", chart("bar", "Share of the other markets with a loss in the year", eras, {"after": "Years of a US fall", "other": "Other years"}, "percent", 4)),
            tab("Worst five years", chart("bar", "Worst five calendar years in a row, total return after inflation", worst_frame, {"worst": "Worst five years"}, "percent", 4)),
        ],
    }

    out["dv-classes"], classes_summary = asset_classes(economics)

    # the numbers the text uses
    worst_tenth, best_tenth = us <= us.quantile(0.1), us >= us.quantile(0.9)
    recent_worst = us.loc["2021-01":].nsmallest(12)
    summary = {
        "months": (len(returns), returns.index[0], returns.index[-1]),
        "volatility": volatility.round(4).to_dict(),
        "volatility average, together, reduction": (round(volatility.mean(), 4), round(together.std() * np.sqrt(12), 4), round(1 - together.std() * np.sqrt(12) / volatility.mean(), 4)),
        "deepest": deepest.round(4).to_dict(),
        "deepest average, together": (round(deepest.mean(), 4), round(together_fall.min(), 4), together_fall.idxmin()),
        "average pair": round(average_pair(returns), 3),
        "correlations with the US": returns.corr()["United States"].round(3).to_dict(),
        "rolling": (rolling["all"].iloc[0].round(3), rolling["all"].idxmin(), rolling["all"].min().round(3), rolling["all"].idxmax(), rolling["all"].max().round(3), rolling["all"].iloc[-1].round(3)),
        "rolling at": rolling.loc[["1995-12", "2000-12", "2007-12", "2009-05", "2017-12", "2024-12", "2025-12"]].round(3).to_dict("index"),
        "twelve worst months 2021 to 2025": (recent_worst.min().round(4), recent_worst.mean().round(4), others_average[recent_worst.index].mean().round(4)),
        "from 2020 and from 2021": (round(average_pair(returns.loc["2020-01":]), 3), round(average_pair(returns.loc["2021-01":]), 3)),
        "last month with a lower rolling correlation": rolling["all"].index[rolling["all"] < rolling["all"].iloc[-1]][-1],
        "march 2020": returns.loc["2020-03"].round(4).to_dict(),
        "steeper slope in falling months, share of draws": steeper,
        "october 2008": returns.loc["2008-10"].round(4).to_dict(),
        "all six fell / rose": (int((returns < 0).all(axis=1).sum()), int((returns > 0).all(axis=1).sum())),
        "falling, rising months and slopes": (int(falling.sum()), int(rising.sum()), {k: round(v, 3) for k, v in slope.items()}),
        "pair correlation falling, rising": (round(average_pair(returns[falling]), 3), round(average_pair(returns[rising]), 3)),
        "worst tenth": (int(worst_tenth.sum()), round(us[worst_tenth].mean(), 4), round(others_average[worst_tenth].mean(), 4), round(together[worst_tenth].mean(), 4), round(average_pair(returns[worst_tenth]), 3)),
        "best tenth": (int(best_tenth.sum()), round(us[best_tenth].mean(), 4), round(others_average[best_tenth].mean(), 4), round(average_pair(returns[best_tenth]), 3)),
        "years": (len(years), years.index[0], years.index[-1]),
        "crash years": (len(crash), int((crash["bonds"] > 0).sum()), crash[["shares", "bonds", "mix"]].mean().round(4).to_dict()),
        "both lost more than 10%": crash[crash["bonds"] < -0.10][["shares", "bonds"]].round(4).to_dict("index"),
        "2008 and 2022": years.loc[["2008", "2022"]].round(4).to_dict("index"),
        "nominal crash years": (len(crash_nominal), int((crash_nominal["bonds nominal"] > 0).sum()), list(crash_nominal[crash_nominal["bonds nominal"] <= 0].index)),
        "correlation shares and bonds": {f"{a}-{b}": round(years.loc[a:b, "shares"].corr(years.loc[a:b, "bonds"]), 3) for a, b in (("1872", "2025"), ("1872", "1949"), ("1950", "1999"), ("2000", "2025"))},
        "volatility shares, bonds, mix": years[["shares", "bonds", "mix"]].std().round(4).to_dict(),
        "jst us fell": list(jst_us[us_fell].index),
        "jst worst five years": {country: (round(worst[country], 4), worst_end[country]) for country in worst.index},
        "jst worst five average, together": (round(worst.mean(), 4), round(five_world.min(), 4), five_world.idxmin()),
        "jst 2008": (round(jst_us.loc["2008"], 4), round(jst_others.loc["2008"].mean(), 4), int((jst_others.loc["2008"] < 0).sum())),
        "jst pair correlation": {f"{a}-{b}": round(float(np.nanmean(equity.loc[a:b].corr(min_periods=15).values[np.triu_indices(16, 1)])), 3) for a, b in ERAS},
    }
    summary["asset classes"] = classes_summary
    for name, value in summary.items():
        print(name, ":", value)
    print(by_fifth.round(4))
    print(eras.round(4))
    print(crash[["shares", "bonds"]].round(3).T)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    if "--classes" in sys.argv:
        # only the asset-class chart, added to the charts already written (no index data needed)
        spec, summary = asset_classes(Economics(start_date="1870-01-01", end_date="2020-12-31"))
        data = json.loads(OUTPUT.read_text(encoding="utf-8"))
        data["charts"]["dv-classes"] = spec
        OUTPUT.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")
        for name, value in summary.items():
            print(name, ":", value)
        return
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
