"""The charts of /articles/capm-beta-test.

Writes assets/data/article-charts/capm-beta-test.json and nothing else. Kenneth French's
industry portfolios and factors come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/capm-beta-test.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "capm-beta-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Kenneth French Data Library, 49 industry portfolios and Fama/French factors (daily), data to 31 December 2025"
BOTH_SOURCES = "Kenneth French Data Library, 49 industry portfolios, Fama/French factors (daily) and five factors (monthly), data to 31 December 2025"
GROUPS = ["Lowest beta", "Second", "Middle", "Fourth", "Highest beta"]
PERIODS = [("1932", "1964"), ("1965", "1992"), ("1993", "2025")]
SORTING = (
    "At the end of every year from 1931 to 2024 the industries are sorted on their beta against the market over the "
    "60 months before, and put into five groups of equal size. Each group holds its industries in equal parts through "
    "the next calendar year."
)
INDUSTRIES = "The industries are Kenneth French's 49 value-weighted industry portfolios of all shares on the NYSE, AMEX and NASDAQ."


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def bars(title, frame, names, fmt="percent", digits=4, kind="bar", **extra) -> dict:
    """A bar or line chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def monthly(daily: pd.DataFrame | pd.Series):
    """Daily returns compounded into calendar months."""
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def t_value(returns: pd.Series) -> float:
    """The t-value of an average monthly return against zero."""
    return returns.mean() / (returns.std() / np.sqrt(len(returns)))


def capm(returns: pd.Series, market: pd.Series) -> dict:
    """The regression of a monthly excess return on the market's: beta, and alpha per year with its interval."""
    fit = stats.linregress(market.to_numpy(), returns.to_numpy())
    width = stats.t.ppf(0.975, len(returns) - 2) * fit.intercept_stderr
    t = fit.intercept / fit.intercept_stderr
    return {
        "beta": fit.slope,
        "alpha": fit.intercept * 12,
        "low": (fit.intercept - width) * 12,
        "high": (fit.intercept + width) * 12,
        "t": t,
        "p": 2 * stats.t.sf(abs(t), len(returns) - 2),
    }


def coefficients(title, table, **extra) -> dict:
    """A coefficient chart of alphas in percentage points per year."""
    spec = {
        "type": "coef",
        "title": title,
        "x": list(table.index),
        "coef": values(table["alpha"] * 100, 3),
        "low": values(table["low"] * 100, 3),
        "high": values(table["high"] * 100, 3),
        "p": values(table["p"], 5),
    }
    spec.update(extra)
    return spec


def charts() -> dict:
    out = {}

    # --- the data: daily returns to 31 December 2025, compounded into months ---
    industries = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "49_Industry_Portfolios_daily_CSV.zip")
    # the file holds the value-weighted returns first and the equal-weighted ones after them
    industries = industries[~industries.index.duplicated(keep="first")].loc[:"2025-12-31"]
    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc[:"2025-12-31"]

    bills = monthly(factors["RF"])
    market = monthly(factors["Mkt-RF"] + factors["RF"]) - bills
    excess = monthly(industries).sub(bills, axis=0)

    # --- five groups of industries by their beta over the 60 months before ---
    groups = pd.DataFrame(index=excess.loc["1932":"2025"].index, columns=GROUPS, dtype=float)
    beta_before, counts = {}, {}
    for year in range(1932, 2026):
        window = slice(f"{year - 5}-01", f"{year - 1}-12")
        past, past_market, held = excess.loc[window], market.loc[window], excess.loc[str(year)]
        betas = past.apply(lambda column: column.cov(past_market)) / past_market.var()
        complete = (past.notna().sum() == 60) & held.notna().all()
        betas = betas[complete]
        group = pd.qcut(betas.rank(method="first"), 5, labels=GROUPS)
        counts[year] = len(betas)
        for name in GROUPS:
            members = group[group == name].index
            groups.loc[str(year), name] = held[members].mean(axis=1).to_numpy()
            beta_before[(year, name)] = betas[members].mean()
    beta_before = pd.Series(beta_before).unstack()[GROUPS]
    market_held = market.loc["1932":"2025"]
    premium = market_held.mean() * 12

    table = pd.DataFrame({name: capm(groups[name], market_held) for name in GROUPS}).T
    table["before"] = beta_before.mean()
    table["return"] = groups.mean() * 12
    table["capm"] = table["beta"] * premium
    table["volatility"] = groups.std() * np.sqrt(12)
    table["sharpe"] = table["return"] / table["volatility"]
    line = np.polyfit(table["beta"], table["return"], 1)
    r_squared = pd.Series({name: groups[name].corr(market_held) ** 2 for name in GROUPS})
    low_minus_high = capm(groups["Lowest beta"] - groups["Highest beta"], market_held)
    gap_t = t_value(groups["Highest beta"] - groups["Lowest beta"])

    out["cb-line"] = {
        "type": "tabs",
        "title": "Return of five groups of industries by beta",
        "subtitle": "US industries sorted on their beta over the 60 months before, in five groups: average return per year above one-month Treasury bills next to the return the CAPM gives for the group's beta, and the beta before and after the sorting, January 1932 to December 2025",
        "note": [
            SORTING + " " + INDUSTRIES + f" Between {min(counts.values())} and {max(counts.values())} of them have the 60 months of returns in a given year.",
            f"The return is the average monthly return above Treasury bills times twelve. The CAPM return is the group's beta after the sorting times the market's return above Treasury bills, which was {premium:.1%} a year.",
            f"A least-squares line through the five groups rises {line[0] * 100:.1f} percentage points for one unit of beta and stands at {line[1]:.1%} for a beta of zero. The difference in average return between the highest and the lowest group has a t-value of {gap_t:.1f}.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Return", bars("Return per year above Treasury bills", table, {"return": "Return", "capm": "CAPM"})),
            tab("Beta", bars("Beta against the market", table, {"before": "Before the sorting", "beta": "After the sorting"}, "ratio", 3)),
        ],
    }

    out["cb-alpha"] = coefficients(
        "CAPM alpha of five groups of industries by beta",
        table,
        subtitle="Return per year that the CAPM does not explain, in percentage points, with its 95% interval: the intercept of a regression of each group's monthly return above Treasury bills on the market's, January 1932 to December 2025",
        note=[
            "A coloured bar differs from zero at the 5% level. The regressions use 1,128 monthly returns and plain least-squares standard errors.",
            f"The betas of the five groups in these regressions are {', '.join(f'{b:.2f}' for b in table['beta'][:-1])} and {table['beta'].iloc[-1]:.2f}, with an R-squared between {r_squared.min():.2f} and {r_squared.max():.2f}.",
            f"The alpha of the lowest group has a t-value of {table['t'].iloc[0]:.1f} and that of the highest {table['t'].iloc[-1]:.1f}. The lowest group minus the highest has an alpha of {low_minus_high['alpha'] * 100:.1f} points a year with a t-value of {low_minus_high['t']:.1f}.",
            SORTING,
        ],
        source=SOURCE,
    )

    # --- beta as a measure of risk: the months in which the market fell and rose ---
    fell, rose = market_held < 0, market_held >= 0
    worst = market_held <= market_held.quantile(0.1)
    months = pd.DataFrame({"fell": groups[fell].mean(), "rose": groups[rose].mean(), "worst": groups[worst].mean()})
    months.loc["Market"] = [market_held[fell].mean(), market_held[rose].mean(), market_held[worst].mean()]
    out["cb-months"] = {
        "type": "tabs",
        "title": "Five groups of industries by beta in falling and rising months",
        "subtitle": "Average monthly return above Treasury bills of five groups of US industries sorted on beta and of the market, in the months in which the market fell, in the months in which it rose and in the tenth of months with its lowest return, January 1932 to December 2025",
        "note": [
            f"The market had a return below that of Treasury bills in {int(fell.sum())} of the 1,128 months and above it in {int(rose.sum())}. The worst tenth holds {int(worst.sum())} months.",
            SORTING,
        ],
        "source": SOURCE,
        "tabs": [
            tab("Falling and rising months", bars("Average return in the month", months, {"fell": "Market fell", "rose": "Market rose"})),
            tab("Worst tenth of months", bars("Average return in the month", months, {"worst": "Worst tenth of months"})),
        ],
    }

    # --- what the risk did to the growth of a dollar ---
    total = groups.add(bills.loc["1932":"2025"], axis=0)
    total["Market"] = market_held + bills.loc["1932":"2025"]
    level = (1 + total).cumprod()
    year_end = level[level.index.month == 12]
    year_end.index = year_end.index.year.astype(str)
    year_end = pd.concat([pd.DataFrame(1.0, index=["1931"], columns=level.columns), year_end])
    growth = level.iloc[-1] ** (12 / len(level)) - 1
    deepest = (level / level.cummax() - 1).min()
    risk = pd.DataFrame({"volatility": total.std() * np.sqrt(12), "deepest": deepest, "growth": growth})
    out["cb-growth"] = {
        "type": "tabs",
        "title": "Growth and risk of the lowest and highest beta group",
        "subtitle": "Value of one dollar put at the end of 1931 into the fifth of US industries with the lowest beta and into the fifth with the highest, with all returns reinvested (log scale, year-end values to 2025), and the volatility per year of the five groups",
        "note": [
            f"Compounded over the 94 years the lowest group returned {growth['Lowest beta']:.1%} a year and the highest {growth['Highest beta']:.1%}, before costs and taxes. The deepest fall from an earlier month-end high was {-deepest['Lowest beta']:.1%} for the lowest group and {-deepest['Highest beta']:.1%} for the highest.",
            "Volatility is the standard deviation of the monthly returns times the square root of twelve.",
            SORTING,
        ],
        "source": SOURCE,
        "tabs": [
            tab("Growth of one dollar", bars("Value of one dollar", year_end, {"Lowest beta": "Lowest beta", "Highest beta": "Highest beta"}, "price", 2, kind="line", log=True)),
            tab("Volatility", bars("Volatility per year", risk.loc[GROUPS], {"volatility": "Volatility"})),
        ],
    }

    # --- the sensitivity check: three periods, and four other portfolios ---
    periods = {}
    for start, end in PERIODS:
        part, part_market = groups.loc[start:end], market_held.loc[start:end]
        part_betas = pd.Series({name: capm(part[name], part_market)["beta"] for name in GROUPS})
        slope = np.polyfit(part_betas, part.mean() * 12, 1)[0]
        # the same slope month by month, for its t-value against zero and against the market's return
        centred = part_betas - part_betas.mean()
        reward = part @ (centred / (centred**2).sum())
        periods[f"{start} to {end}"] = {"slope": slope, "premium": part_market.mean() * 12, "low": part["Lowest beta"].mean() * 12, "high": part["Highest beta"].mean() * 12, "t_zero": t_value(reward), "t_market": t_value(reward - part_market)}
    periods = pd.DataFrame(periods).T

    toolkit = Toolkit(["SPY"], benchmark_ticker=None)
    five = toolkit.performance.get_factor_returns(period="monthly").loc["1963-07":"2025-12"]
    names = {"SMB": "Small companies", "HML": "Cheap shares", "RMW": "Profitable companies", "CMA": "Low investment"}
    factor_table = pd.DataFrame({label: capm(five[column], five["Mkt-RF"]) for column, label in names.items()}).T
    factor_table["return"] = [five[column].mean() * 12 for column in names]

    out["cb-periods"] = {
        "type": "tabs",
        "title": "The reward for beta per period and in four other portfolios",
        "subtitle": "Return per year for one unit of beta across five groups of US industries sorted on beta, next to the market's return above Treasury bills, in three periods between 1932 and 2025, and the CAPM alpha in percentage points per year of four Fama/French factor portfolios, July 1963 to December 2025",
        "note": [
            "The return for one unit of beta is the slope of a least-squares line through the average return and the beta of the five groups in that period. In the CAPM it equals the market's return above Treasury bills. "
            f"In the three periods its t-value is {', '.join(f'{t:.1f}' for t in periods['t_zero'][:-1])} and {periods['t_zero'].iloc[-1]:.1f} against zero, and {', '.join(f'{t:.1f}' for t in periods['t_market'][:-1])} and {periods['t_market'].iloc[-1]:.1f} against the market's return.",
            "The four portfolios buy one kind of share and sell the opposite kind: small companies against large ones, a high book value for the price against a low one, a high operating profit against a low one, and low investment against high. Their betas are "
            + ", ".join(f"{b:.2f}" for b in factor_table["beta"][:-1])
            + f" and {factor_table['beta'].iloc[-1]:.2f}. A coloured bar differs from zero at the 5% level.",
        ],
        "source": BOTH_SOURCES,
        "tabs": [
            tab("Three periods", bars("Return per year for one unit of beta", periods, {"slope": "Reward for beta", "premium": "Market above Treasury bills"})),
            tab("Other portfolios", coefficients("CAPM alpha per year, percentage points", factor_table)),
        ],
    }

    # the numbers the text uses
    since_1963 = groups.loc["1963-07":]
    print("industries per year:", min(counts.values()), max(counts.values()), "months:", len(groups))
    print("market premium:", round(premium, 4), "volatility:", round(market_held.std() * np.sqrt(12), 4))
    print(table.astype(float).round(4).T.to_string())
    print("returns exact:", (table["return"] * 100).round(3).tolist(), "sharpe market:", round(premium / (market_held.std() * np.sqrt(12)), 3))
    print("line: slope, intercept", line.round(4))
    print("gap predicted / actual:", round(table["capm"].iloc[-1] - table["capm"].iloc[0], 4), round(table["return"].iloc[-1] - table["return"].iloc[0], 4))
    print("lowest minus highest:", {k: round(v, 4) for k, v in low_minus_high.items()})
    print(months.round(4).T.to_string())
    print("fell, rose, worst:", int(fell.sum()), int(rose.sum()), int(worst.sum()))
    print(risk.round(4).T.to_string())
    print("value of one dollar:", level.iloc[-1].round(0).to_dict())
    print(periods.round(4).to_string())
    print("since July 1963:", (since_1963.mean() * 12).round(4).to_dict(), "market", round(market_held.loc["1963-07":].mean() * 12, 4))
    print(factor_table.astype(float).round(4).to_string(), "market", round(five["Mkt-RF"].mean() * 12, 4), len(five))
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
