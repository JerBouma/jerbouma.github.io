"""The charts of /articles/value-premium-drawdown.

Writes assets/data/article-charts/value-premium-drawdown.json and nothing else. Kenneth French's
portfolios and factors come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/value-premium-drawdown.py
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

SLUG = "value-premium-drawdown"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Kenneth French Data Library, 6 portfolios formed on size and book-to-market (daily), data to 31 December 2025"
SOURCE_MARKET = "Kenneth French Data Library, 6 portfolios formed on size and book-to-market and Fama/French factors (daily), data to 31 December 2025"
SOURCE_REGIONS = "Kenneth French Data Library, 6 portfolios formed on size and book-to-market and Fama/French 3 factors of Developed ex US, Europe and Japan (regions: monthly files), data to 31 December 2025"
PERIODS = [("1926-07", "1963-06"), ("1963-07", "1990-12"), ("1991-01", "2006-12"), ("2007-01", "2025-12")]
PERIOD_LABELS = ["Jul 1926 to Jun 1963", "Jul 1963 to Dec 1990", "Jan 1991 to Dec 2006", "Jan 2007 to Dec 2025"]
BUILD = (
    "The value premium is the average return of the small and the large portfolio with a high book value for the price, "
    "minus the average return of the small and the large portfolio with a low one. This is how Fama and French build "
    "their HML factor. It is a paper portfolio that buys one group and sells the other, without costs."
)
SORT = (
    "French sorts all shares on the NYSE, AMEX and NASDAQ at the end of each June. High is the 30% of shares with the "
    "highest book value for the price, low the 30% with the lowest, and small and large are split at the median "
    "market value of the NYSE. The portfolios are value-weighted."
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

    # --- the data: daily returns to 31 December 2025, compounded into months ---
    six = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_2x3_daily_CSV.zip")
    # the file holds the value-weighted returns first and the equal-weighted ones after them
    six = monthly(six[~six.index.duplicated(keep="first")].loc[:"2025-12-31"])
    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc[:"2025-12-31"]
    market = monthly(factors["Mkt-RF"] + factors["RF"])
    market_excess = monthly(factors["Mkt-RF"] + factors["RF"]) - monthly(factors["RF"])

    value = (six["SMALL HiBM"] + six["BIG HiBM"]) / 2
    growth = (six["SMALL LoBM"] + six["BIG LoBM"]) / 2
    premium = value - growth
    small = six["SMALL HiBM"] - six["SMALL LoBM"]
    large = six["BIG HiBM"] - six["BIG LoBM"]

    # --- the value of one dollar in the premium, and the average per decade ---
    level = with_start((1 + premium).cumprod())
    decade = premium.groupby(premium.index.year // 10 * 10).mean() * 12
    decade.index = ["1926 to 1929"] + [f"{year}s" for year in decade.index[1:-1]] + ["2020 to 2025"]
    out["vp-growth"] = {
        "type": "tabs",
        "title": "The value premium of US shares",
        "subtitle": "Value of one dollar in a portfolio that buys US shares with a high book value for the price and sells those with a low one (log scale, month-end values, June 1926 to December 2025), and the average return per year of that portfolio per decade",
        "note": [
            BUILD,
            SORT,
            f"The average return is the average monthly return times twelve, {per_year(premium):.1%} a year over the {len(premium):,} months, with a t-value of {t_value(premium):.1f}. Compounded it is {compound(premium):.1%} a year.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Growth of one dollar", chart("line", "Value of one dollar", level.index, [{"name": "Value premium", "data": values(level, 3)}], "price", log=True)),
            tab("Per decade", chart("bar", "Average return per year", decade.index, [{"name": "Value premium", "data": values(decade, 4)}])),
        ],
    }

    # --- the falls from an earlier high, and the return over ten years ---
    fall = level / level.cummax() - 1
    episodes = falls(level)
    ten = (level / level.shift(120)) ** (1 / 10) - 1
    ten = ten.dropna()
    out["vp-falls"] = {
        "type": "tabs",
        "title": "Falls of the value premium",
        "subtitle": "Fall of the value of one dollar in the US value premium below its earlier month-end high, June 1926 to December 2025, and the compound return per year of the premium over the ten years before each month, June 1936 to December 2025",
        "note": [
            f"The high of December 2006 stands at ${level['2006-12']:.2f} for one dollar of June 1926, the low of September 2020 at ${level['2020-09']:.2f} and the end of December 2025 at ${level['2025-12']:.2f}.",
            f"The return over ten years was below zero in {int((ten < 0).sum())} of the {len(ten):,} ten-year periods. Four of those end between December 1999 and March 2000 and the others from April 2012 on.",
            BUILD,
        ],
        "source": SOURCE,
        "tabs": [
            tab("Fall from the high", chart("line", "Fall below the earlier high", fall.index, [{"name": "Value premium", "data": values(fall, 4), "area": "down"}])),
            tab("Ten-year return", chart("line", "Return per year over the ten years before", ten.index, [{"name": "Value premium", "data": values(ten, 4)}])),
        ],
    }

    # --- the two sides of the premium: what the cheap and the expensive shares returned ---
    names = {"SMALL HiBM": "Small, cheap", "BIG HiBM": "Large, cheap", "SMALL LoBM": "Small, expensive", "BIG LoBM": "Large, expensive"}
    spans = {"Jan 2007 to Sep 2020": ("2007-01", "2020-09"), "Jul 1926 to Dec 2006": ("1926-07", "2006-12")}
    sides = pd.DataFrame({
        label: {**{name: compound(six[column].loc[start:end]) for column, name in names.items()}, "Market": compound(market.loc[start:end])}
        for label, (start, end) in spans.items()
    })
    both = pd.DataFrame({
        label: {"cheap": compound(value.loc[start:end]), "expensive": compound(growth.loc[start:end]), "market": compound(market.loc[start:end])}
        for label, (start, end) in spans.items()
    })
    out["vp-sides"] = chart(
        "bar",
        "Return of cheap and expensive shares",
        sides.index,
        [{"name": label, "data": values(sides[label], 4)} for label in sides.columns],
        subtitle="Compound return per year of four portfolios of US shares, sorted on size and on book value for the price, and of the market, from January 2007 to September 2020 and from July 1926 to December 2006",
        note=[
            "Cheap is a high book value for the price and expensive a low one. " + SORT,
            f"The average of the two cheap portfolios returned {both.loc['cheap', 'Jan 2007 to Sep 2020']:.1%} a year between January 2007 and September 2020 and the average of the two expensive ones {both.loc['expensive', 'Jan 2007 to Sep 2020']:.1%}. Before 2007 that was {both.loc['cheap', 'Jul 1926 to Dec 2006']:.1%} and {both.loc['expensive', 'Jul 1926 to Dec 2006']:.1%}. From October 2020 to December 2025 it was {compound(value.loc['2020-10':]):.1%} and {compound(growth.loc['2020-10':]):.1%}, and the average premium over those months has a t-value of {t_value(premium.loc['2020-10':]):.1f}.",
            "Returns include dividends and are before costs and taxes. The market is the value-weighted return of all shares.",
        ],
        source=SOURCE_MARKET,
    )

    # --- before and after the article of 1992, and small against large companies ---
    periods = pd.DataFrame({
        label: {
            "premium": per_year(premium.loc[start:end]),
            "t": t_value(premium.loc[start:end]),
            "small": per_year(small.loc[start:end]),
            "large": per_year(large.loc[start:end]),
            "t large": t_value(large.loc[start:end]),
            "months": len(premium.loc[start:end]),
        }
        for label, (start, end) in zip(PERIOD_LABELS, PERIODS)
    }).T
    after = premium.loc["1991-01":]
    width = 1.96 * after.std() / np.sqrt(len(after)) * 12
    sample = premium.loc["1963-07":"1990-12"]
    difference = (sample.mean() - after.mean()) / np.sqrt(sample.var() / len(sample) + after.var() / len(after))
    out["vp-periods"] = chart(
        "bar",
        "The value premium per period",
        periods.index,
        [
            {"name": "Value premium", "data": values(periods["premium"], 4)},
            {"name": "Small", "data": values(periods["small"], 4)},
            {"name": "Large", "data": values(periods["large"], 4)},
        ],
        subtitle="Average return per year of the US value premium before, during and after the sample of Fama and French's article of 1992 (July 1963 to December 1990), with the years after it split at the high of December 2006, and the premium among small and among large companies",
        note=[
            f"Over the whole period after the sample, January 1991 to December 2025, the premium was {per_year(after):.1%} a year with a t-value of {t_value(after):.1f}, against {periods['premium'].iloc[1]:.1%} with a t-value of {periods['t'].iloc[1]:.1f} in the sample. The 95% interval around that {per_year(after):.1%} runs from {per_year(after) - width:.1%} to {per_year(after) + width:.1%}, and the difference between the two averages has a t-value of {difference:.1f}.",
            "The premium among small companies is the small portfolio with a high book value for the price minus the small one with a low book value, and the same for large companies. The value premium is the average of the two.",
            "Averages are the average monthly return times twelve.",
        ],
        source=SOURCE,
    )

    # --- the sensitivity check: the same premium outside the United States ---
    toolkit = Toolkit(["SPY"], benchmark_ticker=None)
    regions = pd.DataFrame({"United States": premium.loc["1990-07":]})
    for name in ["Developed ex US", "Europe", "Japan"]:
        monthly_hml = toolkit.performance.get_factor_returns(factors_to_calculate="HML", region=name, period="monthly")["HML"]
        regions[name] = monthly_hml.loc["1990-07":"2025-12"]
    region_level = pd.concat([pd.DataFrame(1.0, index=[regions.index[0] - 1], columns=regions.columns), (1 + regions).cumprod()])
    region_spans = {"Jul 1990 to Dec 2006": ("1990-07", "2006-12"), "Jan 2007 to Dec 2025": ("2007-01", "2025-12")}
    region_table = pd.DataFrame({label: regions.loc[start:end].mean() * 12 for label, (start, end) in region_spans.items()})
    region_table["all"] = regions.mean() * 12
    region_table["t"] = [t_value(regions[name]) for name in regions.columns]
    region_falls = {name: falls(region_level[name]).iloc[0] for name in regions.columns}
    out["vp-regions"] = {
        "type": "tabs",
        "title": "The value premium in other markets",
        "subtitle": "Value of one dollar in the value premium of the United States and of the developed markets outside it (log scale, month-end values, June 1990 to December 2025), and the average return per year of the premium in four markets before and after December 2006",
        "note": [
            "Outside the United States the premium is French's HML factor of the region in US dollars, from French's monthly files. Developed ex US holds 22 developed markets without the United States, and Europe and Japan are parts of it.",
            f"Over July 1990 to December 2025 the premium was {region_table.loc['Developed ex US', 'all']:.1%} a year in the developed markets outside the United States (t-value {region_table.loc['Developed ex US', 't']:.1f}) and {region_table.loc['United States', 'all']:.1%} in the United States (t-value {region_table.loc['United States', 't']:.1f}). With the series from July 1926 stopped at December 2006 the US premium is {per_year(premium.loc[:'2006-12']):.1%} a year (t-value {t_value(premium.loc[:'2006-12']):.1f}), and to December 2025 it is {per_year(premium):.1%} (t-value {t_value(premium):.1f}).",
            f"The deepest fall outside the United States was {-region_falls['Developed ex US']['depth']:.1%}, from {region_falls['Developed ex US']['high'].strftime('%B %Y')} to {region_falls['Developed ex US']['low'].strftime('%B %Y')}, and that of Europe alone {-region_falls['Europe']['depth']:.1%}, from {region_falls['Europe']['high'].strftime('%B %Y')} to {region_falls['Europe']['low'].strftime('%B %Y')}.",
        ],
        "source": SOURCE_REGIONS,
        "tabs": [
            tab("Growth of one dollar", chart("line", "Value of one dollar", region_level.index, [
                {"name": "United States", "data": values(region_level["United States"], 3)},
                {"name": "Developed ex US", "data": values(region_level["Developed ex US"], 3)},
            ], "price", log=True)),
            tab("Before and after 2006", chart("bar", "Average return per year", region_table.index, [
                {"name": label, "data": values(region_table[label], 4)} for label in region_spans
            ])),
        ],
    }

    # the numbers the text uses
    daily_hml = monthly(factors["HML"])
    print("months:", len(premium), premium.index[0], premium.index[-1], "correlation with French's daily HML compounded:", round(premium.corr(daily_hml), 4), round(per_year(daily_hml), 4))
    print("all:", round(per_year(premium), 4), "t", round(t_value(premium), 2), "compound", round(compound(premium), 4), "volatility", round(premium.std() * np.sqrt(12), 4), "share of months above zero", round((premium > 0).mean(), 3))
    print("to 2006:", round(per_year(premium.loc[:"2006-12"]), 4), "t", round(t_value(premium.loc[:"2006-12"]), 2))
    print("level 2006-12, 2020-09, 2025-12:", round(level["2006-12"], 2), round(level["2020-09"], 2), round(level["2025-12"], 2), "fall at end 2025:", round(fall["2025-12"], 4))
    print(episodes.head(6).to_string())
    print("months high to low:", [(row.low - row.high).n for row in episodes.head(4).itertuples()], "to back:", [(row.back - row.high).n if not pd.isna(row.back) else None for row in episodes.head(4).itertuples()])
    print("ten-year: below zero", int((ten < 0).sum()), "of", len(ten), "lowest", round(ten.min(), 4), ten.idxmin(), "per year:", ten[ten < 0].index.year.value_counts().sort_index().to_dict())
    print("ten years to 2025-12:", round(ten["2025-12"], 4), "first below zero:", ten[ten < 0].index[0], "below zero before 2012:", [str(m) for m in ten[ten < 0].index if m.year < 2012], "first after:", [str(m) for m in ten[ten < 0].index if m.year >= 2012][:2])
    print(sides.round(4).to_string())
    print(both.round(4).to_string())
    print("2007 to 2020-09: premium per year", round(per_year(premium.loc["2007-01":"2020-09"]), 4), "compound", round(compound(premium.loc["2007-01":"2020-09"]), 4), "months above zero", round((premium.loc["2007-01":"2020-09"] > 0).mean(), 3))
    print("2020-10 to 2025-12:", round(per_year(premium.loc["2020-10":]), 4), "cheap", round(compound(value.loc["2020-10":]), 4), "expensive", round(compound(growth.loc["2020-10":]), 4))
    print(periods.astype(float).round(4).to_string())
    print("after sample 1991-2025:", round(per_year(after), 4), "t", round(t_value(after), 2), "small", round(per_year(small.loc["1991-01":]), 4), "t", round(t_value(small.loc["1991-01":]), 2), "large", round(per_year(large.loc["1991-01":]), 4), "t", round(t_value(large.loc["1991-01":]), 2))
    print("small / large all:", round(per_year(small), 4), round(per_year(large), 4))
    print("95% interval after sample:", round(per_year(after) - width, 4), round(per_year(after) + width, 4))
    beta = premium.cov(market_excess) / market_excess.var()
    print("beta of premium against market:", round(beta, 3))
    print(region_table.round(4).to_string())
    print({name: (str(row["high"]), str(row["low"]), round(float(row["depth"]), 4), "back at the high: " + str(row["back"])) for name, row in region_falls.items()})
    print("region level end:", region_level.iloc[-1].round(2).to_dict(), "decades:", decade.round(4).to_dict())
    print("below the high at the end:", (region_level / region_level.cummax() - 1).iloc[-1].round(4).to_dict())
    print("t-value 2020-10 to 2025-12:", round(t_value(premium.loc["2020-10":]), 2), "market", round(compound(market.loc["2020-10":]), 4), "regions after 2006, t:", {name: round(t_value(regions[name].loc["2007-01":]), 2) for name in regions.columns})
    years = (1 + premium).groupby(premium.index.year).prod() - 1
    print("calendar years below zero 2007-2020:", int((years.loc[2007:2020] < 0).sum()), "of 14; 2020:", round(years[2020], 4), "2021, 2022:", round(years[2021], 4), round(years[2022], 4))
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
