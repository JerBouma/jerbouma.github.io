"""The charts of /articles/small-cap-effect.

Writes assets/data/article-charts/small-cap-effect.json and nothing else. Kenneth French's
portfolios and factors come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/small-cap-effect.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "small-cap-effect"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Kenneth French Data Library, 6 portfolios formed on size and book-to-market (daily), data to 31 December 2025"
SOURCE_DECILES = "Kenneth French Data Library, portfolios formed on size (daily), data to 31 December 2025"
SOURCE_PERIODS = "Kenneth French Data Library, 6 portfolios formed on size and book-to-market, portfolios formed on size and Fama/French factors (daily), data to 31 December 2025"
SOURCE_REGIONS = "Kenneth French Data Library, 6 portfolios formed on size and book-to-market and Fama/French 3 factors of Developed ex US, Europe, Japan and Asia Pacific ex Japan (daily), data to 31 December 2025"
PUBLISHED = "1981-03"
PERIODS = [("1926-07", "1975-12"), ("1976-01", "1981-02"), ("1981-03", "1999-12"), ("2000-01", "2025-12")]
PERIOD_LABELS = ["Jul 1926 to Dec 1975", "Jan 1976 to Feb 1981", "Mar 1981 to Dec 1999", "Jan 2000 to Dec 2025"]
DECILES = ["Lo 10", "Dec 2", "Dec 3", "Dec 4", "Dec 5", "Dec 6", "Dec 7", "Dec 8", "Dec 9", "Hi 10"]
DECILE_LABELS = ["Smallest", "2", "3", "4", "5", "6", "7", "8", "9", "Largest"]
BUILD = (
    "The size premium is the average return of the three portfolios of small companies minus the average return of "
    "the three portfolios of large companies, each split into cheap, middle and expensive on book value for the price. "
    "This is how Fama and French build their SMB factor (small minus big). It is a paper portfolio that buys one group "
    "and sells the other, without costs."
)
SORT = (
    "French sorts all shares on the NYSE, AMEX and NASDAQ on market value at the end of each June, and splits small "
    "from large at the median market value of the NYSE. The portfolios are value-weighted."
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


def t_difference(first: pd.Series, second: pd.Series) -> float:
    """The t-value of the difference between two average returns."""
    return (first.mean() - second.mean()) / np.sqrt(first.var() / len(first) + second.var() / len(second))


def compound(returns: pd.Series) -> float:
    """The compound return per year."""
    return (1 + returns).prod() ** (12 / len(returns)) - 1


def with_start(level: pd.Series) -> pd.Series:
    """A value of one dollar with the month before the first return in front, at 1."""
    start = pd.Series([1.0], index=[level.index[0] - 1])
    return pd.concat([start, level])


def alpha_beta(returns: pd.Series, market_excess: pd.Series) -> tuple:
    """The CAPM alpha per year, its t-value and the beta of a long-short return against the market's excess return."""
    x = market_excess.loc[returns.index]
    beta = returns.cov(x) / x.var()
    residual = returns - beta * x
    alpha = residual.mean()
    se = np.sqrt(((residual - alpha) ** 2).sum() / (len(returns) - 2)) * np.sqrt(1 / len(returns) + x.mean() ** 2 / ((x - x.mean()) ** 2).sum())
    return alpha * 12, alpha / se, beta


def charts() -> dict:
    out = {}

    # --- the data: daily returns to 31 December 2025, compounded into months ---
    six = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_2x3_daily_CSV.zip")
    # the file holds the value-weighted returns first and the equal-weighted ones after them
    six = monthly(six[~six.index.duplicated(keep="first")].loc[:"2025-12-31"])
    size = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "Portfolios_Formed_on_ME_daily_CSV.zip")
    deciles = monthly(size[~size.index.duplicated(keep="first")].loc[:"2025-12-31"])[DECILES]
    deciles_equal = monthly(size[size.index.duplicated(keep="first")].loc[:"2025-12-31"])[DECILES]
    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc[:"2025-12-31"]
    market_excess = monthly(factors["Mkt-RF"] + factors["RF"]) - monthly(factors["RF"])

    small = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1)
    large = six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)
    premium = small - large
    spread = deciles["Lo 10"] - deciles["Hi 10"]

    # --- the value of one dollar in the premium, its fall below the high, and the average per decade ---
    level = with_start((1 + premium).cumprod())
    fall = level / level.cummax() - 1
    decade = premium.groupby(premium.index.year // 10 * 10).mean() * 12
    decade.index = ["1926 to 1929"] + [f"{year}s" for year in decade.index[1:-1]] + ["2020 to 2025"]
    high = level.loc[:"1999-03"].idxmax()
    low = level.loc[high:].loc[:"2020-12"].idxmin()
    back = level.loc[low:][level.loc[low:] >= level[high]].index[0]
    out["sz-growth"] = {
        "type": "tabs",
        "title": "The size premium of US shares",
        "subtitle": "Value of one dollar in a portfolio that buys small US companies and sells large ones (log scale, month-end values, June 1926 to December 2025), its fall below the earlier high, and the average return per year of that portfolio per decade",
        "note": [
            BUILD,
            SORT,
            f"The average return is the average monthly return times twelve, {per_year(premium):.1%} a year over the {len(premium):,} months, with a t-value of {t_value(premium):.1f}. Compounded it is {compound(premium):.1%} a year. The high of {high.strftime('%B %Y')} stands at ${level[high]:.2f} for one dollar of June 1926 and was reached again in {back.strftime('%B %Y')}.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Growth of one dollar", chart("line", "Value of one dollar", level.index, [{"name": "Size premium", "data": values(level, 3)}], "price", log=True)),
            tab("Fall from the high", chart("line", "Fall below the earlier high", fall.index, [{"name": "Size premium", "data": values(fall, 4), "area": "down"}])),
            tab("Per decade", chart("bar", "Average return per year", decade.index, [{"name": "Size premium", "data": values(decade, 4)}])),
        ],
    }

    # --- the ten size deciles before and after March 1981 ---
    spans = {"Jul 1926 to Feb 1981": ("1926-07", "1981-02"), "Mar 1981 to Dec 2025": ("1981-03", "2025-12")}
    by_decile = pd.DataFrame({label: deciles.loc[start:end].apply(compound) for label, (start, end) in spans.items()})
    by_decile.index = DECILE_LABELS
    out["sz-deciles"] = chart(
        "bar",
        "Return of US shares by size",
        by_decile.index,
        [{"name": label, "data": values(by_decile[label], 4)} for label in by_decile.columns],
        subtitle="Compound return per year of ten portfolios of US shares sorted on market value, from the smallest tenth to the largest, from July 1926 to February 1981 and from March 1981 to December 2025",
        note=[
            "French sorts all shares on the NYSE, AMEX and NASDAQ on market value at the end of each June, with the breakpoints of the tenths taken from NYSE shares. The smallest tenth therefore holds many more companies than the largest. The portfolios are value-weighted.",
            "Returns include dividends and are before costs and taxes. March 1981 is the month Rolf Banz's article on the size effect appeared in the Journal of Financial Economics.",
            f"The smallest tenth minus the largest was {per_year(spread.loc[:'1981-02']):.1%} a year before March 1981 (t-value {t_value(spread.loc[:'1981-02']):.1f}) and {per_year(spread.loc[PUBLISHED:]):.1%} after (t-value {t_value(spread.loc[PUBLISHED:]):.1f}). The t-value of the difference between the two is {t_difference(spread.loc[:'1981-02'], spread.loc[PUBLISHED:]):.1f}.",
        ],
        source=SOURCE_DECILES,
    )

    # --- the premium per period, with the five years before publication apart ---
    periods = pd.DataFrame({
        label: {
            "premium": per_year(premium.loc[start:end]),
            "t": t_value(premium.loc[start:end]),
            "spread": per_year(spread.loc[start:end]),
            "t spread": t_value(spread.loc[start:end]),
            "small": compound(small.loc[start:end]),
            "large": compound(large.loc[start:end]),
            "months": len(premium.loc[start:end]),
        }
        for label, (start, end) in zip(PERIOD_LABELS, PERIODS)
    }).T
    before, after = premium.loc[:"1981-02"], premium.loc[PUBLISHED:]
    capm = {
        "before": alpha_beta(before, market_excess),
        "after": alpha_beta(after, market_excess),
        "all": alpha_beta(premium, market_excess),
    }
    out["sz-periods"] = chart(
        "bar",
        "The size premium per period",
        periods.index,
        [
            {"name": "Size premium", "data": values(periods["premium"], 4)},
            {"name": "Smallest minus largest tenth", "data": values(periods["spread"], 4)},
        ],
        subtitle="Average return per year of the US size premium and of the smallest tenth of US shares minus the largest, before and after Rolf Banz's article of March 1981, with the five years before it apart",
        note=[
            f"Before March 1981 the size premium was {per_year(before):.1%} a year with a t-value of {t_value(before):.1f}, and from March 1981 to December 2025 {per_year(after):.1%} with a t-value of {t_value(after):.1f}. The t-value of the difference between the two is {t_difference(before, after):.1f}. From July 1926 to December 1975 alone the t-value is {t_value(premium.loc[:'1975-12']):.1f}.",
            f"Small companies move more with the market than large ones: the premium has a beta of {capm['all'][2]:.2f}. Adjusted for that with the capital asset pricing model it was {capm['before'][0]:.1%} a year before March 1981 (t-value {capm['before'][1]:.1f}) and {capm['after'][0]:.1%} after (t-value {capm['after'][1]:.1f}).",
            "Averages are the average monthly return times twelve.",
        ],
        source=SOURCE_PERIODS,
    )

    # --- the sensitivity check: the same premium outside the United States ---
    files = {
        "Developed ex US": "Developed_ex_US_3_Factors_Daily_CSV.zip",
        "Europe": "Europe_3_Factors_Daily_CSV.zip",
        "Japan": "Japan_3_Factors_Daily_CSV.zip",
        "Asia Pacific ex Japan": "Asia_Pacific_ex_Japan_3_Factors_Daily_CSV.zip",
    }
    regions = pd.DataFrame({"United States": premium.loc["1990-07":]})
    for name, file in files.items():
        regions[name] = monthly(obtain_fama_and_french_dataset(KEN_FRENCH_URL + file).loc[:"2025-12-31"]["SMB"])
    region_level = pd.concat([pd.DataFrame(1.0, index=[regions.index[0] - 1], columns=regions.columns), (1 + regions).cumprod()])
    region_table = pd.DataFrame({"premium": regions.mean() * 12, "t": [t_value(regions[name]) for name in regions.columns]})
    out["sz-regions"] = {
        "type": "tabs",
        "title": "The size premium in other markets",
        "subtitle": "Value of one dollar in the size premium of the United States and of the developed markets outside it (month-end values, June 1990 to December 2025), and the average return per year of the premium in five markets over the same months",
        "note": [
            "Outside the United States the premium is French's SMB factor of the region in US dollars, compounded from daily returns into months. Developed ex US holds 22 developed markets without the United States; Europe, Japan and Asia Pacific ex Japan are parts of it.",
            f"Over July 1990 to December 2025 the premium was {region_table.loc['Developed ex US', 'premium']:.1%} a year in the developed markets outside the United States (t-value {region_table.loc['Developed ex US', 't']:.1f}) and {region_table.loc['United States', 'premium']:.1%} in the United States (t-value {region_table.loc['United States', 't']:.1f}). The t-value is {region_table.loc['Europe', 't']:.1f} for Europe, {region_table.loc['Japan', 't']:.1f} for Japan and {region_table.loc['Asia Pacific ex Japan', 't']:.1f} for Asia Pacific ex Japan.",
        ],
        "source": SOURCE_REGIONS,
        "tabs": [
            tab("Growth of one dollar", chart("line", "Value of one dollar", region_level.index, [
                {"name": "United States", "data": values(region_level["United States"], 3)},
                {"name": "Developed ex US", "data": values(region_level["Developed ex US"], 3)},
            ], "price")),
            tab("Five markets", chart("bar", "Average return per year", region_table.index, [
                {"name": "Jul 1990 to Dec 2025", "data": values(region_table["premium"], 4)},
            ])),
        ],
    }

    # --- where it misleads: January, and equal weights compounded from daily returns ---
    january_before, january_after = before[before.index.month == 1], after[after.index.month == 1]
    january = pd.DataFrame({
        label: {
            "January": premium.loc[start:end][premium.loc[start:end].index.month == 1].mean(),
            "Other eleven months": premium.loc[start:end][premium.loc[start:end].index.month != 1].mean() * 11,
        }
        for label, (start, end) in spans.items()
    })
    share_january = before[before.index.month == 1].sum() / before.sum()
    out["sz-january"] = chart(
        "bar",
        "The size premium in January and the rest of the year",
        january.index,
        [{"name": label, "data": values(january[label], 4)} for label in january.columns],
        subtitle="Average return of the US size premium in January, and the sum of its average returns in the other eleven months, from July 1926 to February 1981 and from March 1981 to December 2025",
        note=[
            f"Before March 1981, {share_january:.0%} of the sum of all monthly returns of the premium came in the {len(january_before)} Januaries. The t-value of the average January is {t_value(january_before):.1f} before March 1981 and {t_value(january_after):.1f} after.",
            f"The smallest tenth of US shares returned {compound(deciles['Lo 10'].loc[:'1981-02']):.1%} a year from July 1926 to February 1981 with value weights. With equal weights, compounded from daily returns, it shows {compound(deciles_equal['Lo 10'].loc[:'1981-02']):.1%} a year, a number no investor could have earned.",
        ],
        source=SOURCE,
    )

    # the numbers the text uses
    print("months:", len(premium), premium.index[0], premium.index[-1], "correlation with French's daily SMB compounded:", round(premium.corr(monthly(factors["SMB"])), 4), round(per_year(monthly(factors["SMB"])), 4))
    print("all:", round(per_year(premium), 4), "t", round(t_value(premium), 2), "compound", round(compound(premium), 4), "volatility", round(premium.std() * np.sqrt(12), 4))
    print("level end", round(level.iloc[-1], 2), "high", high, round(level[high], 2), "low", low, round(level[low], 2), "fall", round(fall[low], 4), "back", back, "months", (back - high).n, "fall at end", round(fall.iloc[-1], 4), "max", level.idxmax(), round(level.max(), 2))
    print("level 1981-02", round(level["1981-02"], 2), "1975-12", round(level["1975-12"], 2))
    print("decades", decade.round(4).to_dict())
    print(by_decile.round(4).to_string())
    print(periods.astype(float).round(4).to_string())
    print("before/after:", round(per_year(before), 4), round(t_value(before), 2), round(per_year(after), 4), round(t_value(after), 2), "spread", round(per_year(spread.loc[:"1981-02"]), 4), round(t_value(spread.loc[:"1981-02"]), 2), round(per_year(spread.loc[PUBLISHED:]), 4), round(t_value(spread.loc[PUBLISHED:]), 2))
    print("t of the difference before/after: premium", round(t_difference(before, after), 2), "spread", round(t_difference(spread.loc[:"1981-02"], spread.loc[PUBLISHED:]), 2))
    width = 1.96 * after.std() / np.sqrt(len(after)) * 12
    print("95% interval after:", round(per_year(after) - width, 4), round(per_year(after) + width, 4))
    print("capm:", {k: tuple(round(float(x), 3) for x in v) for k, v in capm.items()})
    ten = ((level / level.shift(120)) ** 0.1 - 1).dropna()
    print("ten-year below zero: before", round((ten.loc[:"1981-02"] < 0).mean(), 3), "after", round((ten.loc[PUBLISHED:] < 0).mean(), 3))
    print(region_table.round(4).to_string(), "\nregion level end", region_level.iloc[-1].round(2).to_dict())
    print(january.round(4).to_string(), "share january before", round(share_january, 3))
    print("january t before/after", round(t_value(january_before), 2), round(t_value(january_after), 2), "rest t", round(t_value(before[before.index.month != 1]), 2), round(t_value(after[after.index.month != 1]), 2))
    print("smallest decile VW vs EW before:", round(compound(deciles["Lo 10"].loc[:"1981-02"]), 4), round(compound(deciles_equal["Lo 10"].loc[:"1981-02"]), 4), "after", round(compound(deciles["Lo 10"].loc[PUBLISHED:]), 4), round(compound(deciles_equal["Lo 10"].loc[PUBLISHED:]), 4))
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
