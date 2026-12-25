"""The charts of /articles/idiosyncratic-volatility-puzzle.

Writes assets/data/article-charts/idiosyncratic-volatility-puzzle.json and nothing else. Kenneth
French's portfolios formed on residual variance (monthly) and his monthly factors come through the
Finance Toolkit without a key:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/idiosyncratic-volatility-puzzle.py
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

SLUG = "idiosyncratic-volatility-puzzle"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Kenneth French Data Library, portfolios formed on residual variance and Fama/French factors (monthly), data to 31 December 2025"
START, END = "1963-07", "2025-12"
PUBLISHED = "2006-01"
FIFTHS = {"Lo 20": "Calmest", "Qnt 2": "Second", "Qnt 3": "Middle", "Qnt 4": "Fourth", "Hi 20": "Most volatile"}
TENTHS = {
    "Lo 10": "1 (calmest)", "Dec 2": "2", "Dec 3": "3", "Dec 4": "4", "Dec 5": "5",
    "Dec 6": "6", "Dec 7": "7", "Dec 8": "8", "Dec 9": "9", "Hi 10": "10 (most volatile)",
}
SIZES = {
    "Smallest": ("SMALL LoVAR", "SMALL HiVAR"),
    "Second": ("ME2 VAR1", "ME2 VAR5"),
    "Middle": ("ME3 VAR1", "ME3 VAR5"),
    "Fourth": ("ME4 VAR1", "ME4 VAR5"),
    "Largest": ("BIG LoVAR", "BIG HiVAR"),
}
MODELS = {
    "Market": ["Mkt-RF"],
    "Plus size and value": ["Mkt-RF", "SMB", "HML"],
    "Plus momentum": ["Mkt-RF", "SMB", "HML", "MOM"],
    "Plus profitability and investment": ["Mkt-RF", "SMB", "HML", "RMW", "CMA"],
    "All six": ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"],
}
SORTING = (
    "At the end of every month Kenneth French sorts all US shares on the NYSE, AMEX and NASDAQ on their residual "
    "variance: the variance of the part of their daily returns over the 60 trading days before (at least 20) that "
    "the Fama/French three factors (market, size and value) do not explain. Breakpoints come from NYSE shares, so "
    "the most volatile groups hold many more, and smaller, companies. Each group is held for the next month."
)


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def french_monthly(file: str, section: str) -> pd.DataFrame:
    """One monthly section of a Kenneth French file, as numbers by month (returns as decimals)."""
    with zipfile.ZipFile(io.BytesIO(download_factor_file(KEN_FRENCH_URL + file))) as archive:
        lines = archive.open(archive.namelist()[0]).read().decode("latin-1").splitlines()
    header = next(number for number, line in enumerate(lines) if line.strip() == section) + 1
    rows = []
    for line in lines[header + 1 :]:
        if not line.strip() or not line.strip()[0].isdigit():
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header], *rows])), index_col=0, skipinitialspace=True)
    table.index = pd.PeriodIndex(pd.to_datetime(table.index.astype(str).str.strip(), format="%Y%m"), freq="M")
    table.columns = table.columns.str.strip()
    return table.mask(table <= -99.99) / 100


def fit(returns: pd.Series, factors: pd.DataFrame):
    return sm.OLS(returns, sm.add_constant(factors.loc[returns.index]), missing="drop").fit()


def t_value(returns: pd.Series) -> float:
    return float(returns.mean() / returns.std() * np.sqrt(returns.count()))


def main() -> None:
    toolkit = Toolkit(["SPY"], benchmark_ticker=None, start_date="1963-07-01", end_date="2025-12-31")
    factors = toolkit.performance.get_factor_returns(period="monthly", rounding=8).loc[START:END].astype(float)
    bills, market = factors["RF"], factors["Mkt-RF"]

    file = "Portfolios_Formed_on_RESVAR_CSV.zip"
    value = french_monthly(file, "Value Weighted Returns -- Monthly").loc[START:END]
    equal = french_monthly(file, "Equal Weighted Returns -- Monthly").loc[START:END]
    firms = french_monthly(file, "Number of Firms in Portfolios").loc[START:END] * 100
    size = french_monthly(file, "Average Firm Size").loc[START:END] * 100

    # 1. average return above bills of each tenth against what the CAPM predicts from its beta
    tenth_tabs = []
    for label, table in {"Value-weighted": value, "Equal-weighted": equal}.items():
        excess = table[list(TENTHS)].sub(bills, axis=0)
        beta = pd.Series({name: fit(excess[name], factors[["Mkt-RF"]]).params["Mkt-RF"] for name in TENTHS})
        actual = excess.mean() * 12
        predicted = beta * market.mean() * 12
        print(label, "tenths\n", pd.DataFrame({"beta": beta, "actual": actual, "capm": predicted}).round(4).to_string())
        tenth_tabs.append(
            {
                "type": "bar",
                "label": label,
                "title": f"Average return above Treasury bills per year, {label.lower()}",
                "x": list(TENTHS.values()),
                "series": [
                    {"name": "Actual", "data": values(actual, 4)},
                    {"name": "CAPM prediction", "data": values(predicted, 4)},
                ],
                "format": "percent",
            }
        )
    print("market above bills", round(market.mean() * 12, 4))
    value_excess = value.sub(bills, axis=0)
    hi10 = fit(value_excess["Hi 10"], factors[["Mkt-RF"]])
    tenths_chart = {
        "type": "tabs",
        "title": "Return above Treasury bills of US shares in ten groups by their own volatility",
        "subtitle": "Average return above one-month Treasury bills per year of ten groups of US shares sorted on residual volatility, next to what the CAPM predicts from each group's beta, July 1963 to December 2025",
        "source": SOURCE,
        "note": [
            SORTING,
            f"The CAPM prediction is the group's beta, from a regression of its monthly return above bills on the market's over the whole period, times the market's average return above bills of {market.mean() * 12:.1%} a year. Averages are the average month times twelve. The most volatile tenth, value-weighted, had a beta of {hi10.params['Mkt-RF']:.2f} and a CAPM alpha of {hi10.params['const'] * 12:.1%} a year (t-value {hi10.tvalues['const']:.1f}).",
            "Value-weighted groups weigh each share by its market value, equal-weighted groups give every share the same weight, so the many small companies count most.",
        ],
        "tabs": tenth_tabs,
    }

    # 2. by company size, and how many companies and how much market value each fifth holds
    by_size = french_monthly("25_Portfolios_ME_RESVAR_5x5_CSV.zip", "Average Value Weighted Returns -- Monthly").loc[START:END]
    calm = pd.Series({name: (by_size[low] - bills).mean() * 12 for name, (low, high) in SIZES.items()})
    wild = pd.Series({name: (by_size[high] - bills).mean() * 12 for name, (low, high) in SIZES.items()})
    gap_t = pd.Series({name: t_value(by_size[low] - by_size[high]) for name, (low, high) in SIZES.items()})
    print("by size\n", pd.DataFrame({"calmest": calm, "most volatile": wild, "t of gap": gap_t}).round(4).to_string())
    market_value = (firms * size)[list(FIFTHS)]
    value_share = market_value.div(market_value.sum(axis=1), axis=0).mean()
    firm_share = firms[list(FIFTHS)].div(firms[list(FIFTHS)].sum(axis=1), axis=0).mean()
    print("share of companies", firm_share.round(3).to_dict(), "share of market value", value_share.round(3).to_dict())
    print("companies on average", firms[list(FIFTHS)].mean().round(0).to_dict())
    size_chart = {
        "type": "tabs",
        "title": "Return above Treasury bills of the calmest and most volatile US shares by company size",
        "subtitle": "Average return above one-month Treasury bills per year of the calmest and the most volatile fifth by residual volatility within five size groups, value-weighted, and each volatility fifth's average share of companies and of market value, July 1963 to December 2025",
        "source": "Kenneth French Data Library, portfolios formed on residual variance and on size and residual variance (5x5), monthly, data to 31 December 2025",
        "note": [
            "The size groups are French's 25 portfolios formed every month on market value (NYSE fifths) and residual variance (NYSE fifths). t-values of the gap between the calmest and the most volatile group, from the smallest to the largest companies: " + ", ".join(f"{v:.1f}" for v in gap_t) + ".",
            "The shares of companies and of market value are averages over all month-ends of the number of companies and the number times their average market value in each fifth.",
        ],
        "tabs": [
            {
                "type": "bar",
                "label": "By company size",
                "title": "Average return above Treasury bills per year by company size",
                "x": list(SIZES),
                "series": [
                    {"name": "Calmest fifth", "data": values(calm, 4)},
                    {"name": "Most volatile fifth", "data": values(wild, 4)},
                ],
                "format": "percent",
            },
            {
                "type": "bar",
                "label": "Companies and market value",
                "title": "Share of companies and of market value",
                "x": list(FIFTHS.values()),
                "series": [
                    {"name": "Share of companies", "data": values(firm_share, 4)},
                    {"name": "Share of market value", "data": values(value_share, 4)},
                ],
                "format": "percent",
            },
        ],
    }

    # 3. value of one dollar in the calmest and the most volatile fifth and in the market
    total_market = market + bills
    growth = pd.DataFrame(
        {
            "calm": (1 + value["Lo 20"]).cumprod(),
            "wild": (1 + value["Hi 20"]).cumprod(),
            "market": (1 + total_market).cumprod(),
        }
    )
    year_end = growth[growth.index.month == 12]
    year_end.index = [str(p.year) for p in year_end.index]
    year_end = pd.concat([pd.DataFrame({"calm": [1.0], "wild": [1.0], "market": [1.0]}, index=["Jun 1963"]), year_end])
    years = len(value) / 12
    print("end values", growth.iloc[-1].round(1).to_dict(), "per year", ((growth.iloc[-1]) ** (1 / years) - 1).round(4).to_dict())
    periods = {}
    for name, (a, b) in {"before": (START, "2005-12"), "after": (PUBLISHED, END)}.items():
        wild_ex = value_excess["Hi 20"].loc[a:b]
        calm_ex = value_excess["Lo 20"].loc[a:b]
        m1 = fit(wild_ex, factors[["Mkt-RF"]])
        m5 = fit(wild_ex, factors[MODELS["Plus profitability and investment"]])
        periods[name] = {
            "wild": wild_ex.mean() * 12, "calm": calm_ex.mean() * 12, "market": market.loc[a:b].mean() * 12,
            "beta": m1.params["Mkt-RF"], "capm": m1.params["const"] * 12, "t capm": m1.tvalues["const"],
            "ff5": m5.params["const"] * 12, "t ff5": m5.tvalues["const"],
            "wild per year": (1 + value["Hi 20"].loc[a:b]).prod() ** (12 / len(wild_ex)) - 1,
            "calm per year": (1 + value["Lo 20"].loc[a:b]).prod() ** (12 / len(calm_ex)) - 1,
        }
    print("periods\n", pd.DataFrame(periods).round(4).to_string())
    growth_chart = {
        "type": "line",
        "title": "Value of one dollar in the calmest and the most volatile US shares and in the market",
        "subtitle": "Value of one dollar invested at the end of June 1963, with dividends reinvested, in the calmest and the most volatile fifth of US shares by residual volatility (value-weighted) and in the US market, year-end values to 2025 (log scale)",
        "source": SOURCE,
        "log": True,
        "x": list(year_end.index),
        "series": [
            {"name": "Calmest fifth", "data": values(year_end["calm"], 3)},
            {"name": "Most volatile fifth", "data": values(year_end["wild"], 3)},
            {"name": "US market", "data": values(year_end["market"], 3)},
        ],
        "format": "multiple",
        "markers": [{"x": "2006", "label": "Paper published"}],
        "note": [
            SORTING,
            f"From July 1963 to December 2005 the most volatile fifth had a CAPM alpha of {periods['before']['capm']:.1%} a year (t-value {periods['before']['t capm']:.1f}); from January 2006 to December 2025 it was {periods['after']['capm']:.1%} (t-value {periods['after']['t capm']:.1f}). Its compound return was {periods['before']['wild per year']:.1%} a year before 2006 and {periods['after']['wild per year']:.1%} after, against {periods['before']['calm per year']:.1%} and {periods['after']['calm per year']:.1%} for the calmest fifth.",
        ],
    }

    # 4. alpha of the most volatile fifth as more traits are taken into account, and before and after 2006
    alpha_series = []
    alpha_notes = []
    for label, table in {"Value-weighted": value, "Equal-weighted": equal}.items():
        excess = table["Hi 20"] - bills
        fits = {name: fit(excess, factors[columns]) for name, columns in MODELS.items()}
        alpha_series.append({"name": label, "data": values([f.params["const"] * 12 for f in fits.values()], 4)})
        alpha_notes.append(f"{label}: " + ", ".join(f"{f.tvalues['const']:.1f}" for f in fits.values()))
        print(label, {name: (round(f.params["const"] * 12, 4), round(f.tvalues["const"], 2)) for name, f in fits.items()})
        print(label, "loadings", fits["Plus profitability and investment"].params.round(2).to_dict())
    alpha_chart = {
        "type": "tabs",
        "title": "Alpha of the most volatile US shares against factor models",
        "subtitle": "Alpha per year of the most volatile fifth of US shares by residual volatility as more Fama/French factors are taken into account, value- and equal-weighted, July 1963 to December 2025, and before and after the paper of January 2006 (value-weighted)",
        "source": SOURCE,
        "note": [
            "Alpha is the intercept of a regression of the group's monthly return above one-month Treasury bills on the factors, times twelve: the part of its return the factors do not explain. Size is SMB, value HML, momentum MOM, profitability RMW and investment CMA.",
            "t-values of the alphas from left to right. " + "; ".join(alpha_notes) + f". Before 2006 (value-weighted): {periods['before']['t capm']:.1f} against the market and {periods['before']['t ff5']:.1f} against the five factors; from 2006: {periods['after']['t capm']:.1f} and {periods['after']['t ff5']:.1f}. A t-value between -2 and 2 means the alpha could simply be chance.",
        ],
        "tabs": [
            {
                "type": "bar",
                "label": "1963 to 2025",
                "title": "Alpha per year, July 1963 to December 2025",
                "x": list(MODELS),
                "series": alpha_series,
                "format": "percent",
            },
            {
                "type": "bar",
                "label": "Before and after 2006",
                "title": "Alpha per year before and after January 2006, value-weighted",
                "x": ["Market", "Five factors"],
                "series": [
                    {"name": "July 1963 to December 2005", "data": values([periods["before"]["capm"], periods["before"]["ff5"]], 4)},
                    {"name": "January 2006 to December 2025", "data": values([periods["after"]["capm"], periods["after"]["ff5"]], 4)},
                ],
                "format": "percent",
            },
        ],
    }

    charts = {
        "ivol-tenths": tenths_chart,
        "ivol-size": size_chart,
        "ivol-growth": growth_chart,
        "ivol-alpha": alpha_chart,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
