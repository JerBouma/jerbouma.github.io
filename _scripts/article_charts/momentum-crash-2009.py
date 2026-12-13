"""The charts of /articles/momentum-crash-2009.

Writes assets/data/article-charts/momentum-crash-2009.json and nothing else. Kenneth French's
portfolios and factors come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/momentum-crash-2009.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "momentum-crash-2009"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Kenneth French Data Library, 6 portfolios formed on size and prior (2-12) return (daily), data to 31 December 2025"
SOURCE_MARKET = "Kenneth French Data Library, 6 portfolios formed on size and prior (2-12) return and Fama/French factors (daily), data to 31 December 2025"
SOURCE_REGIONS = "Kenneth French Data Library, 6 portfolios formed on size and prior (2-12) return and momentum factors of Developed ex US, Europe and Japan (regions: monthly files), data to 31 December 2025"
PERIODS = [("1927-01", "1964-12"), ("1965-01", "1989-12"), ("1990-01", "2008-12"), ("2009-01", "2025-12")]
PERIOD_LABELS = ["Jan 1927 to Dec 1964", "Jan 1965 to Dec 1989", "Jan 1990 to Dec 2008", "Jan 2009 to Dec 2025"]
BUILD = (
    "Momentum is the average return of the small and the large portfolio of past winners minus the average return of "
    "the small and the large portfolio of past losers. This is how Kenneth French builds his momentum factor. It is a "
    "paper portfolio that buys one group and sells the other, without costs."
)
SORT = (
    "French sorts all shares on the NYSE, AMEX and NASDAQ every month on their return over the eleven months that end "
    "one month before. Winners are the 30% with the highest return and losers the 30% with the lowest, with the "
    "breakpoints taken from NYSE shares, and small and large are split at the median market value of the NYSE. "
    "The portfolios are value-weighted."
)
STATE = (
    "A two-year fall means that the total return of the US market over the 24 months before the month was below zero, "
    "the definition of Daniel and Moskowitz (2016). That holds for 191 of the 1,164 months from January 1929 to December 2025."
)


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt="percent", **extra) -> dict:
    spec = {"type": kind, "title": title, "x": [str(label) for label in x], "series": series, "format": fmt}
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def monthly(daily: pd.DataFrame | pd.Series):
    """Daily returns compounded into calendar months."""
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def per_year(returns: pd.Series) -> float:
    """The average monthly return times twelve."""
    return returns.mean() * 12


def t_value(returns: pd.Series) -> float:
    return returns.mean() / (returns.std() / np.sqrt(len(returns)))


def compound(returns: pd.Series) -> float:
    """The compound return per year."""
    return (1 + returns).prod() ** (12 / len(returns)) - 1


def total(returns: pd.Series) -> float:
    return (1 + returns).prod() - 1


def beta(returns: pd.Series, market: pd.Series) -> float:
    return returns.cov(market) / market.var()


def with_start(level: pd.Series) -> pd.Series:
    """A value of one dollar with the month before the first return in front, at 1."""
    start = pd.Series([1.0], index=[level.index[0] - 1])
    return pd.concat([start, level])


def falls(level: pd.Series) -> pd.DataFrame:
    """Every fall from an earlier month-end high: the high, the low, the month the high was reached again, the depth."""
    high = level.cummax()
    rows, start, previous = [], None, level.index[0]
    for month in level.index:
        if level[month] < high[month]:
            start = start or previous
        elif start is not None:
            part = level.loc[start:month]
            rows.append({"high": start, "low": part.idxmin(), "back": month, "depth": part.min() / level[start] - 1})
            start = None
        previous = month
    if start is not None:
        part = level.loc[start:]
        rows.append({"high": start, "low": part.idxmin(), "back": None, "depth": part.min() / level[start] - 1})
    return pd.DataFrame(rows).sort_values("depth").reset_index(drop=True)


def charts() -> dict:
    out = {}

    # --- the data: daily returns from January 1927 to 31 December 2025, compounded into months ---
    six_daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_ME_Prior_12_2_Daily_CSV.zip")
    # the file holds the value-weighted returns first and the equal-weighted ones after them
    six_daily = six_daily[~six_daily.index.duplicated(keep="first")].loc[:"2025-12-31"]
    six = monthly(six_daily.loc["1927-01-01":])
    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc["1927-01-01":"2025-12-31"]
    market = monthly(factors["Mkt-RF"] + factors["RF"])
    bill = monthly(factors["RF"])
    market_excess = market - bill

    winners = (six["SMALL HiPRIOR"] + six["BIG HiPRIOR"]) / 2
    losers = (six["SMALL LoPRIOR"] + six["BIG LoPRIOR"]) / 2
    momentum = winners - losers
    small = six["SMALL HiPRIOR"] - six["SMALL LoPRIOR"]
    large = six["BIG HiPRIOR"] - six["BIG LoPRIOR"]

    # --- the value of one dollar in momentum, and the average per decade ---
    level = with_start((1 + momentum).cumprod())
    decade = momentum.groupby(momentum.index.year // 10 * 10).mean() * 12
    decade.index = ["1927 to 1929"] + [f"{year}s" for year in decade.index[1:-1]] + ["2020 to 2025"]
    out["mom-growth"] = {
        "type": "tabs",
        "title": "Momentum in US shares",
        "subtitle": "Value of one dollar in a portfolio that buys the US shares with the highest return over the past year and sells those with the lowest (log scale, month-end values, December 1926 to December 2025), and the average return per year of that portfolio per decade",
        "note": [
            BUILD,
            SORT,
            f"The average return is the average monthly return times twelve, {per_year(momentum):.1%} a year over the {len(momentum):,} months, with a t-value of {t_value(momentum):.1f}. Compounded it is {compound(momentum):.1%} a year.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Growth of one dollar", chart("line", "Value of one dollar", level.index, [{"name": "Momentum", "data": values(level, 3)}], "price", log=True)),
            tab("Per decade", chart("bar", "Average return per year", decade.index, [{"name": "Momentum", "data": values(decade, 4)}])),
        ],
    }

    # --- the falls from an earlier high, and the ten worst months ---
    fall = level / level.cummax() - 1
    episodes = falls(level)
    worst = momentum.sort_values().head(10)
    worst_labels = [month.strftime("%b %Y") for month in worst.index]
    out["mom-falls"] = {
        "type": "tabs",
        "title": "Falls of momentum",
        "subtitle": "Fall of the value of one dollar in US momentum below its earlier month-end high, December 1926 to December 2025, and the return of momentum and of the US market in the ten worst months of momentum",
        "note": [
            f"The high of February 2009 stands at ${level['2009-02']:.2f} for one dollar of December 1926, the end of May 2009 at ${level['2009-05']:.2f}, the low of January 2010 at ${level['2010-01']:.2f} and the end of December 2025 at ${level['2025-12']:.2f}.",
            f"The high of May 1932 stands at ${level['1932-05']:.2f}, the low of October 1942 at ${level['1942-10']:.2f}. The portfolio was back at its high in December 1969.",
            BUILD,
        ],
        "source": SOURCE_MARKET,
        "tabs": [
            tab("Fall from the high", chart("line", "Fall below the earlier high", fall.index, [{"name": "Momentum", "data": values(fall, 4), "area": "down"}])),
            tab("Ten worst months", chart("bar", "Return in the month", worst_labels, [
                {"name": "Momentum", "data": values(worst, 4)},
                {"name": "Market", "data": values(market[worst.index], 4)},
            ])),
        ],
    }

    # --- the two sides: what winners, losers and the market returned while the market fell and when it turned ---
    windows = {
        "2008 to 2009": {"Nov 2007 to Feb 2009": ("2007-11", "2009-02"), "Mar 2009 to May 2009": ("2009-03", "2009-05")},
        "1929 to 1932": {"Sep 1929 to Jun 1932": ("1929-09", "1932-06"), "Jul 1932 to Aug 1932": ("1932-07", "1932-08")},
    }
    sides = {
        label: pd.DataFrame({
            window: {"Winners": total(winners.loc[start:end]), "Losers": total(losers.loc[start:end]), "Market": total(market.loc[start:end]), "Momentum": total(momentum.loc[start:end])}
            for window, (start, end) in spans.items()
        })
        for label, spans in windows.items()
    }
    out["mom-sides"] = {
        "type": "tabs",
        "title": "Return of winners and losers around two market lows",
        "subtitle": "Total return of past winners, past losers and the US market while the market fell and in the months after its low, November 2007 to May 2009 and September 1929 to August 1932",
        "note": [
            "Winners are the average of the small and the large portfolio with the highest return over the past year, losers the average of the two with the lowest. " + SORT,
            f"Momentum, winners minus losers each month, returned {sides['2008 to 2009'].loc['Momentum'].iloc[0]:.1%} between November 2007 and February 2009 and lost {-sides['2008 to 2009'].loc['Momentum'].iloc[1]:.1%} between March and May 2009. It returned {sides['1929 to 1932'].loc['Momentum'].iloc[0]:.1%} between September 1929 and June 1932 and lost {-sides['1929 to 1932'].loc['Momentum'].iloc[1]:.1%} in July and August 1932.",
            "Returns include dividends and are before costs and taxes. The market is the value-weighted return of all shares.",
        ],
        "source": SOURCE_MARKET,
        "tabs": [
            tab(label, chart("bar", "Total return over the period", table.columns, [
                {"name": name, "data": values(table.loc[name], 4)} for name in ["Winners", "Losers", "Market"]
            ]))
            for label, table in sides.items()
        ],
    }

    # --- the state of the market: momentum after a two-year fall in the market, and the beta of both sides ---
    two_years = (1 + market).rolling(24).apply(np.prod, raw=True) - 1
    after_fall = (two_years.shift(1) < 0).loc["1929-01":]
    state = pd.DataFrame({
        "momentum": momentum, "market": market_excess, "winners": winners - bill, "losers": losers - bill,
    }).loc["1929-01":]
    state["after fall"] = after_fall
    state["up"] = state["market"] > 0
    groups = {
        "After a two-year fall, market up": state[state["after fall"] & state["up"]],
        "After a two-year fall, market down": state[state["after fall"] & ~state["up"]],
        "All other months": state[~state["after fall"]],
    }
    halves = {"After a two-year fall": state[state["after fall"]], "All other months": state[~state["after fall"]]}
    betas = pd.DataFrame({
        label: {name: beta(part[column], part["market"]) for name, column in [("Winners", "winners"), ("Losers", "losers"), ("Momentum", "momentum")]}
        for label, part in halves.items()
    })
    out["mom-states"] = {
        "type": "tabs",
        "title": "Momentum and the state of the market",
        "subtitle": "Average return per year of US momentum in months after a two-year fall in the market, split by whether the market rose or fell in the month itself, and in all other months, and the market beta of past winners and past losers in both states, January 1929 to December 2025",
        "note": [
            STATE + f" The market rose in {len(groups['After a two-year fall, market up'])} of those months and fell in {len(groups['After a two-year fall, market down'])}.",
            f"Over all months after a two-year fall momentum averaged {per_year(halves['After a two-year fall']['momentum']):.1%} a year, against {per_year(halves['All other months']['momentum']):.1%} in all other months. The beta of momentum itself was {betas.loc['Momentum', 'After a two-year fall']:.2f} after a fall and {betas.loc['Momentum', 'All other months']:.2f} otherwise.",
            "Beta is the slope of the monthly return above the one-month Treasury bill on that of the market, estimated within each group of months. The average return is the average monthly return times twelve.",
        ],
        "source": SOURCE_MARKET,
        "tabs": [
            tab("Return per year", chart("bar", "Average return per year", list(groups), [
                {"name": "Momentum", "data": values(pd.Series({label: per_year(part["momentum"]) for label, part in groups.items()}), 4)}
            ])),
            tab("Market beta", chart("bar", "Beta against the market", betas.columns, [
                {"name": name, "data": values(betas.loc[name], 3)} for name in ["Winners", "Losers"]
            ], "ratio")),
        ],
    }

    # --- before and after the article of 1993, and small against large companies ---
    periods = pd.DataFrame({
        label: {
            "momentum": per_year(momentum.loc[start:end]),
            "t": t_value(momentum.loc[start:end]),
            "small": per_year(small.loc[start:end]),
            "large": per_year(large.loc[start:end]),
            "t large": t_value(large.loc[start:end]),
            "months": len(momentum.loc[start:end]),
        }
        for label, (start, end) in zip(PERIOD_LABELS, PERIODS)
    }).T
    after = momentum.loc["1990-01":]
    sample, until_2008, since_2009 = (momentum.loc[start:end] for start, end in PERIODS[1:])
    width = 1.96 * after.std() / np.sqrt(len(after)) * 12

    def difference(one: pd.Series, other: pd.Series) -> float:
        """The t-value of the difference between two averages."""
        return (one.mean() - other.mean()) / np.sqrt(one.var() / len(one) + other.var() / len(other))

    out["mom-periods"] = chart(
        "bar",
        "Momentum per period",
        periods.index,
        [
            {"name": "Momentum", "data": values(periods["momentum"], 4)},
            {"name": "Small", "data": values(periods["small"], 4)},
            {"name": "Large", "data": values(periods["large"], 4)},
        ],
        subtitle="Average return per year of US momentum before, during and after the sample of Jegadeesh and Titman's article of 1993 (1965 to 1989), with the years after it split at the end of 2008, and momentum among small and among large companies",
        note=[
            f"Over the whole period after the sample, January 1990 to December 2025, momentum was {per_year(after):.1%} a year with a t-value of {t_value(after):.1f}, against {periods['momentum'].iloc[1]:.1%} with a t-value of {periods['t'].iloc[1]:.1f} in the sample. The 95% interval around that {per_year(after):.1%} runs from {per_year(after) - width:.1%} to {per_year(after) + width:.1%}, and the difference between the two averages has a t-value of {difference(sample, after):.1f}.",
            f"The t-value is {periods['t'].iloc[0]:.1f} for January 1927 to December 1964, {periods['t'].iloc[2]:.1f} for January 1990 to December 2008 and {periods['t'].iloc[3]:.1f} for January 2009 to December 2025. The difference between the last two has a t-value of {difference(until_2008, since_2009):.1f}. Among large companies it is {t_value(large.loc['1990-01':]):.1f} for January 1990 to December 2025.",
            "Momentum among small companies is the small portfolio of past winners minus the small portfolio of past losers, and the same for large companies. Momentum is the average of the two.",
            "Jegadeesh and Titman sorted shares on their return over the past six months and held them for six months. French's portfolios sort on the past year without its last month and are formed again every month, so the figures here are not theirs. Averages are the average monthly return times twelve.",
        ],
        source=SOURCE,
    )

    # --- the sensitivity check: the same portfolio outside the United States ---
    toolkit = Toolkit(["SPY"], benchmark_ticker=None)
    regions = pd.DataFrame({"United States": momentum.loc["1990-11":]})
    for name in ["Developed ex US", "Europe", "Japan"]:
        monthly_mom = toolkit.performance.get_factor_returns(factors_to_calculate="MOM", region=name, period="monthly")["MOM"]
        regions[name] = monthly_mom.loc["1990-11":"2025-12"]
    region_level = pd.concat([pd.DataFrame(1.0, index=[regions.index[0] - 1], columns=regions.columns), (1 + regions).cumprod()])
    region_spans = {"Nov 1990 to Dec 2008": ("1990-11", "2008-12"), "Jan 2009 to Dec 2025": ("2009-01", "2025-12")}
    region_table = pd.DataFrame({label: regions.loc[start:end].mean() * 12 for label, (start, end) in region_spans.items()})
    region_table["all"] = regions.mean() * 12
    region_table["t"] = [t_value(regions[name]) for name in regions.columns]
    region_table["Mar to May 2009"] = [total(regions[name].loc["2009-03":"2009-05"]) for name in regions.columns]
    five = list(momentum.loc["1932-07":"1932-08"].index) + list(momentum.loc["2009-03":"2009-05"].index)
    region_falls = {name: falls(region_level[name]).iloc[0] for name in regions.columns}
    out["mom-regions"] = {
        "type": "tabs",
        "title": "Momentum in other markets",
        "subtitle": "Value of one dollar in momentum in the United States and in the developed markets outside it (log scale, month-end values, October 1990 to December 2025), and the average return per year of momentum in four markets before and after December 2008",
        "note": [
            "Outside the United States momentum is French's WML factor of the region in US dollars, winners minus losers, from French's monthly files. Europe and Japan are parts of Developed ex US.",
            f"Over November 1990 to December 2025 momentum was {region_table.loc['Developed ex US', 'all']:.1%} a year in the developed markets outside the United States (t-value {region_table.loc['Developed ex US', 't']:.1f}), {region_table.loc['Europe', 'all']:.1%} in Europe (t-value {region_table.loc['Europe', 't']:.1f}), {region_table.loc['Japan', 'all']:.1%} in Japan (t-value {region_table.loc['Japan', 't']:.1f}) and {region_table.loc['United States', 'all']:.1%} in the United States (t-value {region_table.loc['United States', 't']:.1f}).",
            f"Between March and May 2009 momentum lost {-region_table.loc['Developed ex US', 'Mar to May 2009']:.1%} outside the United States, {-region_table.loc['Europe', 'Mar to May 2009']:.1%} in Europe and {-region_table.loc['Japan', 'Mar to May 2009']:.1%} in Japan.",
            f"Without July and August 1932 and March to May 2009 US momentum compounds at {compound(momentum.drop(five)):.1%} a year from January 1927 to December 2025, against {compound(momentum):.1%} with them. Stopped at the high of February 2009 the average is {per_year(momentum.loc[:'2009-02']):.1%} a year (t-value {t_value(momentum.loc[:'2009-02']):.1f}).",
        ],
        "source": SOURCE_REGIONS,
        "tabs": [
            tab("Growth of one dollar", chart("line", "Value of one dollar", region_level.index, [
                {"name": "United States", "data": values(region_level["United States"], 3)},
                {"name": "Developed ex US", "data": values(region_level["Developed ex US"], 3)},
            ], "price", log=True)),
            tab("Before and after 2008", chart("bar", "Average return per year", region_table.index, [
                {"name": label, "data": values(region_table[label], 4)} for label in region_spans
            ])),
        ],
    }

    # the numbers the text uses
    pd.set_option("display.width", 250)
    french = monthly(obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Momentum_Factor_daily_CSV.zip").loc["1927-01-01":"2025-12-31"]["Mom"])
    print("months:", len(momentum), momentum.index[0], momentum.index[-1], "correlation with French's daily Mom compounded:", round(momentum.corr(french), 4), round(per_year(french), 4))
    print("all:", round(per_year(momentum), 4), "t", round(t_value(momentum), 2), "compound", round(compound(momentum), 4), "volatility", round(momentum.std() * np.sqrt(12), 4), "skew", round(momentum.skew(), 2), "share above zero", round((momentum > 0).mean(), 3))
    print("market excess:", round(per_year(market_excess), 4), "skew", round(market_excess.skew(), 2), "vol", round(market_excess.std() * np.sqrt(12), 4))
    print("levels:", {k: round(level[k], 2) for k in ["1932-05", "1942-10", "2009-02", "2009-05", "2010-01", "2025-12"]}, "fall at end 2025:", round(fall["2025-12"], 4))
    print(episodes.head(6).to_string())
    print("months high to low / back:", [((row.low - row.high).n, (row.back - row.high).n if not pd.isna(row.back) else None) for row in episodes.head(6).itertuples()])
    print(pd.DataFrame({"momentum": worst, "winners": winners[worst.index], "losers": losers[worst.index], "market": market[worst.index], "after fall": after_fall.reindex(worst.index)}).round(4).to_string())
    for label, table in sides.items():
        print(label, "\n", table.round(4).to_string())
    print({label: (len(part), round(per_year(part["momentum"]), 4), round(part["momentum"].mean(), 4)) for label, part in groups.items()})
    print({label: (len(part), round(per_year(part["momentum"]), 4)) for label, part in halves.items()})
    print(betas.round(3).to_string())
    print("two-year market return before Mar 2009:", round(two_years["2009-02"], 4), "before Jul 1932:", round(two_years["1932-06"], 4))
    print(periods.astype(float).round(4).to_string())
    print("after sample 1990-2025:", round(per_year(after), 4), "t", round(t_value(after), 2), "large", round(per_year(large.loc["1990-01":]), 4), "t", round(t_value(large.loc["1990-01":]), 2), "small", round(per_year(small.loc["1990-01":]), 4))
    print("95% interval after sample:", round(per_year(after) - width, 4), round(per_year(after) + width, 4))
    print("small / large all:", round(per_year(small), 4), round(per_year(large), 4), "decades:", decade.round(4).to_dict())
    print("without five months: average", round(per_year(momentum.drop(five)), 4), "compound", round(compound(momentum.drop(five)), 4), "level end", round(total(momentum.drop(five)) + 1, 2))
    print("to Feb 2009: average", round(per_year(momentum.loc[:"2009-02"]), 4), "t", round(t_value(momentum.loc[:"2009-02"]), 2), "compound", round(compound(momentum.loc[:"2009-02"]), 4))
    print(region_table.round(4).to_string())
    print({name: (str(row["high"]), str(row["low"]), str(row["back"]), round(row["depth"], 4)) for name, row in region_falls.items()}, region_level.iloc[-1].round(2).to_dict())
    years = (1 + momentum).groupby(momentum.index.year).prod() - 1
    print("worst years:", years.sort_values().head(5).round(4).to_dict(), "years below zero:", int((years < 0).sum()), "of", len(years))
    # the volatility of momentum itself over the six months before each month
    daily = (six_daily["SMALL HiPRIOR"] + six_daily["BIG HiPRIOR"]) / 2 - (six_daily["SMALL LoPRIOR"] + six_daily["BIG LoPRIOR"]) / 2
    realised = (daily.rolling(126).std() * np.sqrt(252)).dropna()
    realised = realised.groupby(realised.index.asfreq("M")).last().shift(1)
    both = pd.DataFrame({"momentum": momentum, "volatility": realised}).dropna()
    fifths = pd.qcut(both["volatility"], 5, labels=False)
    print("months with volatility:", len(both), both.index[0], "before Mar 2009:", round(realised["2009-03"], 4), "before Jul 1932:", round(realised["1932-07"], 4), "median", round(realised.median(), 4))
    print(both.groupby(fifths).agg(per_year=("momentum", lambda r: r.mean() * 12), worst=("momentum", "min"), volatility=("volatility", "mean"), months=("momentum", "size")).round(4).to_string())
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
