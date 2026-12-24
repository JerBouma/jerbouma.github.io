"""The charts of /articles/betting-against-beta.

Writes assets/data/article-charts/betting-against-beta.json and nothing else. Kenneth French's
portfolios formed on beta (monthly) and his monthly factors come through the Finance Toolkit
without a key:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/betting-against-beta.py
"""

import io
import json
import logging
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, download_factor_file

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "betting-against-beta"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Kenneth French Data Library, portfolios formed on beta and Fama/French factors (monthly), data to 31 December 2025"
FIFTHS = {"Lo 20": "Lowest beta", "Qnt 2": "Second", "Qnt 3": "Middle", "Qnt 4": "Fourth", "Hi 20": "Highest beta"}
START, END = "1963-07", "2025-12"
PAPER_END = "2012-03"
SORTING = (
    "At the end of every June Kenneth French sorts all US shares on the NYSE, AMEX and NASDAQ on their beta, "
    "estimated with the Scholes-Williams method on the 60 months before (at least 24), with breakpoints from NYSE "
    "shares, into five groups that are held for the next twelve months."
)
BUILD = (
    "The trade holds the lowest-beta fifth, scaled up to a beta of one, and sells short the highest-beta fifth, "
    "scaled down to a beta of one, both as returns above one-month Treasury bills: (lowest fifth minus bills) / "
    "its beta minus (highest fifth minus bills) / its beta. Each fifth's beta is its regression on the market over "
    "the 60 months before (at least 36), known at the start of the month, so the trade starts in July 1966."
)


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def french_monthly(file: str, section: str) -> pd.DataFrame:
    """One monthly section of a Kenneth French file, as decimal returns by month."""
    with zipfile.ZipFile(io.BytesIO(download_factor_file(KEN_FRENCH_URL + file))) as archive:
        lines = archive.open(archive.namelist()[0]).read().decode("latin-1").splitlines()
    header = next(number for number, line in enumerate(lines) if line.strip() == section) + 1
    rows = []
    for line in lines[header + 1 :]:
        if not line.strip() or not line.strip()[0].isdigit():
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header], *rows])), index_col=0, skipinitialspace=True)
    table.index = pd.PeriodIndex(pd.to_datetime(table.index.astype(str), format="%Y%m"), freq="M")
    table.columns = table.columns.str.strip()
    return table.mask(table <= -99.99) / 100


def betting_against_beta(fifths: pd.DataFrame, market: pd.Series, bills: pd.Series):
    """The beta-neutral trade: the lowest fifth levered to beta one minus the highest fifth cut to beta one."""
    excess = fifths[["Lo 20", "Hi 20"]].sub(bills, axis=0)
    betas = pd.DataFrame(
        {
            name: excess[name].rolling(60, min_periods=36).cov(market) / market.rolling(60, min_periods=36).var()
            for name in excess
        }
    ).shift(1)
    trade = (excess["Lo 20"] / betas["Lo 20"] - excess["Hi 20"] / betas["Hi 20"]).dropna()
    return trade, betas.loc[trade.index]


def t_value(returns: pd.Series) -> float:
    return float(returns.mean() / returns.std() * np.sqrt(len(returns)))


def main() -> None:
    toolkit = Toolkit(["SPY"], benchmark_ticker=None, start_date="1963-07-01", end_date="2025-12-31")
    factors = toolkit.performance.get_factor_returns(period="monthly", rounding=8).loc[START:END]
    bills, market = factors["RF"], factors["Mkt-RF"]

    file = "Portfolios_Formed_on_BETA_CSV.zip"
    value = french_monthly(file, "Value Weighted Returns -- Monthly").loc[START:END]
    equal = french_monthly(file, "Equal Weighted Returns -- Monthly").loc[START:END]

    # 1. average return above bills of each fifth against what the CAPM predicts from its beta
    excess = value[list(FIFTHS)].sub(bills, axis=0)
    beta = pd.Series({name: sm.OLS(excess[name], sm.add_constant(market)).fit().params["Mkt-RF"] for name in FIFTHS})
    actual = excess.mean() * 12
    predicted = beta * market.mean() * 12
    print("fifths", pd.DataFrame({"beta": beta, "actual": actual, "capm": predicted}).round(4).to_string())
    print("market above bills", round(market.mean() * 12, 4))

    line = {
        "type": "tabs",
        "title": "Return above Treasury bills of US shares in five groups by beta",
        "subtitle": "Average return above one-month Treasury bills per year of five value-weighted groups of US shares sorted on beta, next to what the CAPM predicts from each group's beta, and each group's beta, July 1963 to December 2025",
        "source": SOURCE,
        "note": [
            SORTING,
            f"The CAPM prediction is the group's beta, from a regression of its monthly return above bills on the market's over the whole period, times the market's average return above bills of {market.mean() * 12:.1%} a year. Averages are the average month times twelve.",
        ],
        "tabs": [
            {
                "type": "bar",
                "label": "Return above bills",
                "title": "Average return above Treasury bills per year",
                "x": list(FIFTHS.values()),
                "series": [
                    {"name": "Actual", "data": values(actual, 4)},
                    {"name": "CAPM prediction", "data": values(predicted, 4)},
                ],
                "format": "percent",
            },
            {
                "type": "bar",
                "label": "Beta",
                "title": "Beta against the US market",
                "x": list(FIFTHS.values()),
                "series": [{"name": "Beta", "data": values(beta, 3)}],
                "format": "ratio",
            },
        ],
    }

    # 2. the trade, value- and equal-weighted, against the market above bills
    trade, betas = betting_against_beta(value, market, bills)
    trade_equal, _ = betting_against_beta(equal, market, bills)
    market_part = market.loc[trade.index]
    growth = pd.DataFrame(
        {
            "trade": (1 + trade).cumprod(),
            "market": (1 + market_part).cumprod(),
        }
    )
    year_end = growth[growth.index.month == 12]
    first = pd.DataFrame({"trade": [1.0], "market": [1.0]}, index=["Jun 1966"])
    year_end.index = [str(p.year) for p in year_end.index]
    year_end = pd.concat([first, year_end])
    wealth = growth["trade"]
    deepest = wealth / wealth.cummax() - 1
    capm = sm.OLS(trade, sm.add_constant(market_part)).fit()
    print(
        "trade value", "avg", round(trade.mean() * 12, 4), "vol", round(trade.std() * np.sqrt(12), 4),
        "end", round(wealth.iloc[-1], 2), "market end", round(growth["market"].iloc[-1], 2),
        "market avg", round(market_part.mean() * 12, 4), "beta", round(capm.params.iloc[1], 3),
        "capm alpha", round(capm.params.iloc[0] * 12, 4), "t", round(capm.tvalues.iloc[0], 2),
    )
    print("peak", wealth.idxmax(), round(wealth.max(), 2), "deepest", deepest.idxmin(), round(deepest.min(), 4))
    print("leverage long", round((1 / betas["Lo 20"]).mean(), 2), "short", round((1 / betas["Hi 20"]).mean(), 2))
    print("sharpe value", round(trade.mean() / trade.std() * np.sqrt(12), 2), "equal", round(trade_equal.mean() / trade_equal.std() * np.sqrt(12), 2))

    growth_chart = {
        "type": "line",
        "title": "Value of one dollar in the betting against beta trade and in the market",
        "subtitle": "Value of one dollar of return above one-month Treasury bills, reinvested, from the end of June 1966, value-weighted, year-end values to 2025 (log scale)",
        "source": SOURCE,
        "log": True,
        "x": list(year_end.index),
        "series": [
            {"name": "Betting against beta", "data": values(year_end["trade"], 3)},
            {"name": "Market above bills", "data": values(year_end["market"], 3)},
        ],
        "format": "multiple",
        "markers": [{"x": "2012", "label": "Paper's data ends"}, {"x": "2019", "label": "Peak"}],
        "note": [
            SORTING,
            BUILD,
            f"From July 1966 to December 2025 the trade returned {trade.mean() * 12:.1%} a year on average with a volatility of {trade.std() * np.sqrt(12):.1%}, a Sharpe ratio of {trade.mean() / trade.std() * np.sqrt(12):.2f}. Its beta against the market over the whole period was {capm.params.iloc[1]:.2f}, and its CAPM alpha of {capm.params.iloc[0] * 12:.1%} a year has a t-value of {capm.tvalues.iloc[0]:.1f}. The low-beta side was levered about {(1 / betas['Lo 20']).mean():.1f} times on average and the high-beta side cut to about {(1 / betas['Hi 20']).mean():.1f} times. Both lines are returns above bills, so they leave out the interest on the money itself.",
        ],
    }

    # 3. before and after the paper's data, value- and equal-weighted
    halves = {}
    for name, series in {"Value-weighted": trade, "Equal-weighted": trade_equal}.items():
        before, after = series.loc[:PAPER_END], series.loc[f"{int(PAPER_END[:4])}-04":]
        difference = sm.OLS(series, sm.add_constant((series.index > pd.Period(PAPER_END, "M")).astype(float))).fit()
        halves[name] = {
            "before": before.mean() * 12,
            "after": after.mean() * 12,
            "t before": t_value(before),
            "t after": t_value(after),
            "t difference": float(difference.tvalues.iloc[1]),
            "all": series.mean() * 12,
            "t all": t_value(series),
        }
    print("halves", pd.DataFrame(halves).round(4).to_string())
    value_half, equal_half = halves["Value-weighted"], halves["Equal-weighted"]
    # within five size groups: the same trade from the lowest and highest beta fifth of each size fifth
    file_size = "25_Portfolios_ME_BETA_5x5_CSV.zip"
    by_size = french_monthly(file_size, "Average Value Weighted Returns -- Monthly").loc[START:END]
    sizes = {
        "Smallest": ("SMALL LoBETA", "SMALL HiBETA"),
        "Second": ("ME2 BETA1", "ME2 BETA5"),
        "Middle": ("ME3 BETA1", "ME3 BETA5"),
        "Fourth": ("ME4 BETA1", "ME4 BETA5"),
        "Largest": ("BIG LoBETA", "BIG HiBETA"),
    }
    size_trades = {}
    for name, (low, high) in sizes.items():
        pair = by_size[[low, high]].rename(columns={low: "Lo 20", high: "Hi 20"})
        size_trades[name], _ = betting_against_beta(pair, market, bills)
    size_average = pd.Series({name: series.mean() * 12 for name, series in size_trades.items()})
    size_t = pd.Series({name: t_value(series) for name, series in size_trades.items()})
    size_six = pd.Series(
        {
            name: sm.OLS(series, sm.add_constant(factors.loc[series.index, ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]])).fit().params.iloc[0] * 12
            for name, series in size_trades.items()
        }
    )
    print("by size", pd.DataFrame({"average": size_average, "t": size_t, "six-factor alpha": size_six}).round(4).to_string())

    halves_chart = {
        "type": "tabs",
        "title": "Average return of the betting against beta trade by weighting and company size",
        "subtitle": "Average return per year of the trade, value-weighted and equal-weighted, July 1966 to March 2012 (the end of Frazzini and Pedersen's data) and April 2012 to December 2025, and value-weighted within five size groups of US shares, July 1966 to December 2025",
        "source": "Kenneth French Data Library, portfolios formed on beta, on size and beta (5x5) and Fama/French factors (monthly), data to 31 December 2025",
        "note": [
            "Value-weighted groups weigh each share by its market value, so the largest companies count most; equal-weighted groups give every share the same weight, so the many small companies count most. The trade is built the same way from both.",
            f"t-values of the average: value-weighted {value_half['t before']:.1f} before and {value_half['t after']:.1f} after, equal-weighted {equal_half['t before']:.1f} and {equal_half['t after']:.1f}. The t-value of the change between the two periods is {value_half['t difference']:.1f} value-weighted and {equal_half['t difference']:.1f} equal-weighted, so neither drop is distinguishable from chance. Over the whole period the equal-weighted trade returned {equal_half['all']:.1%} a year (t-value {equal_half['t all']:.1f}).",
            "The size groups are French's 25 portfolios formed every June on market value (NYSE quintiles) and, within each, on beta; the trade uses the lowest and highest beta group of each size group. t-values from the smallest to the largest: " + ", ".join(f"{v:.1f}" for v in size_t) + ".",
        ],
        "tabs": [
            {
                "type": "bar",
                "label": "Before and after",
                "title": "Average return per year before and after April 2012",
                "x": ["Value-weighted", "Equal-weighted"],
                "series": [
                    {"name": "July 1966 to March 2012", "data": values([value_half["before"], equal_half["before"]], 4)},
                    {"name": "April 2012 to December 2025", "data": values([value_half["after"], equal_half["after"]], 4)},
                ],
                "format": "percent",
            },
            {
                "type": "bar",
                "label": "By company size",
                "title": "Average return per year within five size groups",
                "x": list(sizes),
                "series": [{"name": "Betting against beta", "data": values(size_average, 4)}],
                "format": "percent",
            },
        ],
    }

    # 4. year by year, with the cost of borrowing above the bill rate
    years = pd.DataFrame(
        {
            "trade": (1 + trade).groupby(trade.index.year).prod() - 1,
            "market": (1 + market_part).groupby(market_part.index.year).prod() - 1,
        }
    ).loc[1967:]
    borrowed = (1 / betas["Lo 20"] - 1).clip(lower=0)
    costs = {}
    for spread in (0.01, 0.02):
        costs[spread] = {
            "value": (trade - spread / 12 * borrowed).mean() * 12,
            "equal": (trade_equal - spread / 12 * (1 / betting_against_beta(equal, market, bills)[1]["Lo 20"] - 1).clip(lower=0)).mean() * 12,
        }
    print("costs", costs)
    six = sm.OLS(trade, sm.add_constant(factors.loc[trade.index, ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]])).fit()
    six_equal = sm.OLS(trade_equal, sm.add_constant(factors.loc[trade_equal.index, ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]])).fit()
    print("six-factor alpha value", round(six.params.iloc[0] * 12, 4), round(six.tvalues.iloc[0], 2), "equal", round(six_equal.params.iloc[0] * 12, 4), round(six_equal.tvalues.iloc[0], 2))
    print("loadings", six.params.round(3).to_dict())
    print("fall 2019-09 to 2025-10", round(wealth.loc["2025-10"] / wealth.loc["2019-09"] - 1, 4))
    print(years.loc[[1999, 2000, 2009, 2020, 2022, 2023, 2024, 2025]].round(3).to_string())
    print("years trade down", int((years["trade"] < 0).sum()), "of", len(years), "; down while market up", int(((years["trade"] < 0) & (years["market"] > 0)).sum()))

    years_chart = {
        "type": "tabs",
        "title": "Yearly return and fall from the peak of the betting against beta trade",
        "subtitle": "Return per calendar year of the value-weighted trade and of the market above one-month Treasury bills, and the trade's fall from its previous high at each month-end, 1967 to 2025",
        "source": SOURCE,
        "note": [
            BUILD,
            f"The trade fell {deepest.min():.0%} from its high at the end of September 2019 to its low at the end of October 2025. Borrowing the money for the low-beta side at 1 percentage point above the bill rate lowers its average return from {trade.mean() * 12:.1%} to {costs[0.01]['value']:.1%} a year; trading costs and the cost of borrowing shares to sell short are not taken off.",
        ],
        "tabs": [
            {
                "type": "bar",
                "label": "Yearly return",
                "title": "Return per year",
                "x": [str(year) for year in years.index],
                "series": [
                    {"name": "Betting against beta", "data": values(years["trade"], 4)},
                    {"name": "Market above bills", "data": values(years["market"], 4)},
                ],
                "format": "percent",
                "markers": [{"x": "1999", "label": "Dot-com"}, {"x": "2009", "label": "Rebound"}, {"x": "2023", "label": "2023-24"}],
            },
            {
                "type": "line",
                "label": "Fall from the peak",
                "title": "Fall from the previous high",
                "x": [p.strftime("%b %Y") for p in deepest.index],
                "series": [{"name": "Betting against beta", "data": values(deepest, 4)}],
                "format": "percent",
                "area": True,
            },
        ],
    }

    charts = {
        "bta-line": line,
        "bta-growth": growth_chart,
        "bta-halves": halves_chart,
        "bta-years": years_chart,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
