"""The charts of /articles/low-volatility-anomaly.

Writes assets/data/article-charts/low-volatility-anomaly.json and nothing else. Kenneth French's
portfolios formed on variance (monthly) and his daily factors come through the Finance Toolkit
without a key; fund prices come from FinancialModelingPrep through the Finance Toolkit (key from
the environment, never written):

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/low-volatility-anomaly.py
"""

import io
import json
import logging
import os
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import (
    KEN_FRENCH_URL,
    download_factor_file,
    obtain_fama_and_french_dataset,
)

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "low-volatility-anomaly"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

SOURCE = "Kenneth French Data Library, portfolios formed on variance (monthly) and Fama/French factors (daily), data to 31 December 2025"
SOURCE_FACTORS = (
    "Kenneth French Data Library, portfolios formed on variance (monthly), Fama/French five factors and momentum "
    "factor (daily), data to 31 December 2025"
)
SOURCE_FUNDS = (
    "iShares and Invesco fund prices with dividends (monthly) via FinancialModelingPrep; Kenneth French Data Library, "
    "one-month Treasury bill; data to 31 December 2025"
)
SORTING = (
    "At the end of every month Kenneth French sorts all US shares on the NYSE, AMEX and NASDAQ on the variance of "
    "their daily returns over the 60 trading days before, with breakpoints from NYSE shares, into five groups. Each "
    "group is value-weighted and held for the next month."
)
FIFTHS = {"Lo 20": "Lowest fifth", "Qnt 2": "Second", "Qnt 3": "Middle", "Qnt 4": "Fourth", "Hi 20": "Highest fifth"}
FUNDS = {"USMV": "SPY", "SPLV": "SPY", "ACWV": "ACWI", "EFAV": "EFA", "EEMV": "EEM"}
FUND_NAMES = {
    "USMV": "USMV",
    "SPLV": "SPLV",
    "ACWV": "ACWV",
    "EFAV": "EFAV",
    "EEMV": "EEMV",
}
PERIODS = [("1963-07", "1975-12"), ("1976-01", "2006-12"), ("2007-01", "2025-12")]


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt="percent", digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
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


def french_monthly(file: str, section: str = "Value Weighted Returns -- Monthly") -> pd.DataFrame:
    """One section of a monthly Kenneth French file, as decimal returns by month."""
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


def monthly(daily):
    """Daily returns compounded into calendar months."""
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def per_year(returns: pd.Series) -> float:
    """Compound growth per year of monthly returns."""
    return float((1 + returns).prod() ** (12 / len(returns)) - 1)


def summary(returns: pd.Series, bills: pd.Series) -> dict:
    wealth = (1 + returns).cumprod()
    volatility = returns.std() * np.sqrt(12)
    return {
        "average": returns.mean() * 12,
        "compound": per_year(returns),
        "volatility": volatility,
        "sharpe": (returns - bills.loc[returns.index]).mean() * 12 / volatility,
        "deepest fall": (wealth / wealth.cummax() - 1).min(),
        "one dollar": wealth.iloc[-1],
    }


def charts():
    out, facts = {}, {}
    fifths = french_monthly("Portfolios_Formed_on_VAR_CSV.zip").loc["1963-07":"2025-12"][list(FIFTHS)]
    firms = french_monthly("Portfolios_Formed_on_VAR_CSV.zip", "Number of Firms in Portfolios") * 100
    daily = obtain_fama_and_french_dataset().loc["1963-07-01":"2025-12-31"]
    factors = pd.DataFrame({column: monthly(daily[column]) for column in daily.columns})
    momentum = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Momentum_Factor_daily_CSV.zip")
    factors["Mom"] = monthly(momentum.loc["1963-07-01":"2025-12-31"].iloc[:, 0])
    bills = factors["RF"]
    market = factors["Mkt-RF"] + bills
    facts["months"] = len(market)
    facts["firms Dec 2025"] = firms.loc["2025-12", list(FIFTHS)].to_dict()

    # 1. return, volatility and Sharpe ratio of the five fifths and the market
    table = pd.DataFrame({FIFTHS[c]: summary(fifths[c], bills) for c in FIFTHS})
    table["Market"] = summary(market, bills)
    table = table.T
    facts["fifths"] = table.round(4).to_dict(orient="index")
    equal = french_monthly("Portfolios_Formed_on_VAR_CSV.zip", "Equal Weighted Returns -- Monthly").loc["1963-07":"2025-12"]
    facts["equal weighted"] = {FIFTHS[c]: round(per_year(equal[c]), 4) for c in FIFTHS}
    for column in FIFTHS:
        fit = sm.OLS(fifths[column] - bills, sm.add_constant(factors["Mkt-RF"])).fit()
        facts.setdefault("capm", {})[FIFTHS[column]] = {
            "beta": round(fit.params["Mkt-RF"], 2),
            "alpha": round(fit.params["const"] * 12, 4),
            "t": round(fit.tvalues["const"], 2),
        }
    out["lv-fifths"] = {
        "type": "tabs",
        "title": "Return and risk of US shares in five groups by volatility",
        "subtitle": "Compound return per year, volatility per year and Sharpe ratio of five value-weighted groups of US shares sorted each month on the variance of their daily returns over the 60 trading days before, and of the whole market, July 1963 to December 2025",
        "note": [
            SORTING,
            "Volatility is the standard deviation of the monthly returns times the square root of twelve. The Sharpe ratio is the average return above one-month Treasury bills per year divided by the volatility.",
            f"The average monthly return times twelve was {table.loc['Lowest fifth', 'average']:.1%} for the lowest fifth and {table.loc['Highest fifth', 'average']:.1%} for the highest; compounding widens the gap because the highest fifth swung more.",
            f"With equal weights instead of value weights the lowest fifth compounded {facts['equal weighted']['Lowest fifth']:.1%} a year and the highest {facts['equal weighted']['Highest fifth']:.1%}.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Return per year", chart("bar", "Compound return per year", table, {"compound": "Return per year"}, digits=3)),
            tab("Volatility", chart("bar", "Volatility per year", table, {"volatility": "Volatility"}, digits=3)),
            tab("Sharpe ratio", chart("bar", "Sharpe ratio", table, {"sharpe": "Sharpe ratio"}, fmt="ratio")),
        ],
    }

    # 2. value of one dollar, and the six largest falls of the market
    picked = pd.DataFrame({"Lowest fifth": fifths["Lo 20"], "Market": market, "Highest fifth": fifths["Hi 20"]})
    wealth = (1 + picked).cumprod()
    start = pd.DataFrame([[1.0, 1.0, 1.0]], columns=picked.columns, index=pd.PeriodIndex(["1963-06"], freq="M"))
    wealth = pd.concat([start, wealth])
    yearly = wealth[(wealth.index.month == 12) | (wealth.index == wealth.index[0])]
    yearly.index = [str(p.year) if p.month == 12 else "Jun 1963" for p in yearly.index]
    falls = {
        "1973-74": ("1973-01", "1974-09"),
        "1987": ("1987-09", "1987-11"),
        "2000-02": ("2000-04", "2002-09"),
        "2007-09": ("2007-11", "2009-02"),
        "2020": ("2020-02", "2020-03"),
        "2022": ("2022-01", "2022-09"),
    }
    bear = pd.DataFrame({name: (1 + picked.loc[a:b]).prod() - 1 for name, (a, b) in falls.items()}).T
    facts["falls"] = bear.round(3).to_dict(orient="index")
    fell = market < bills
    facts["months market below bills"] = {
        "count": int(fell.sum()),
        "lowest": round(fifths["Lo 20"][fell].mean(), 4),
        "market": round(market[fell].mean(), 4),
        "highest": round(fifths["Hi 20"][fell].mean(), 4),
    }
    out["lv-growth"] = {
        "type": "tabs",
        "title": "Growth of the lowest and highest volatility fifth and the market",
        "subtitle": "Value of one dollar put in at the end of June 1963 with all returns reinvested (log scale, year-end values to 2025), and the return of each over six falls of the US market, July 1963 to December 2025",
        "note": [
            SORTING,
            f"The deepest fall from an earlier month-end high was {table.loc['Lowest fifth', 'deepest fall']:.1%} for the lowest fifth, {table.loc['Market', 'deepest fall']:.1%} for the market and {table.loc['Highest fifth', 'deepest fall']:.1%} for the highest fifth.",
            "The falls run from the market's month-end high to its month-end low: January 1973 to September 1974, September to November 1987, April 2000 to September 2002, November 2007 to February 2009, February to March 2020 and January to September 2022.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Growth of one dollar", chart("line", "Value of one dollar", yearly, {c: c for c in yearly.columns}, fmt="price", digits=2, log=True)),
            tab("Six market falls", chart("bar", "Return over six falls of the US market", bear, {c: c for c in bear.columns})),
        ],
    }

    # 3. alpha of lowest minus highest fifth against five factor models
    spread = fifths["Lo 20"] - fifths["Hi 20"]
    models = {
        "CAPM": ["Mkt-RF"],
        "Three factors": ["Mkt-RF", "SMB", "HML"],
        "Three factors and momentum": ["Mkt-RF", "SMB", "HML", "Mom"],
        "Five factors": ["Mkt-RF", "SMB", "HML", "RMW", "CMA"],
        "Five factors and momentum": ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "Mom"],
    }
    rows = {}
    for name, columns in models.items():
        fit = sm.OLS(spread, sm.add_constant(factors[columns])).fit()
        low, high = fit.conf_int().loc["const"]
        rows[name] = {
            "coef": fit.params["const"] * 12 * 100,
            "low": low * 12 * 100,
            "high": high * 12 * 100,
            "p": fit.pvalues["const"],
            "t": fit.tvalues["const"],
            "r2": fit.rsquared,
            "loadings": fit.params.drop("const").round(2).to_dict(),
        }
    facts["alphas"] = {k: {kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in v.items()} for k, v in rows.items()}
    five = sm.OLS(spread, sm.add_constant(factors[models["Five factors"]])).fit()
    facts["average spread t"] = round(spread.mean() / spread.std() * np.sqrt(len(spread)), 2)
    facts["bills"] = round(per_year(bills), 4)
    parts = {c: five.params[c] * factors[c].mean() * 12 for c in models["Five factors"]}
    parts["Alpha"] = five.params["const"] * 12
    facts["average spread"] = round(spread.mean() * 12, 4)
    facts["five-factor parts"] = {k: round(v, 4) for k, v in parts.items()}
    out["lv-alpha"] = {
        "type": "coef",
        "title": "Alpha of the lowest minus the highest volatility fifth",
        "x": list(rows),
        "coef": [round(r["coef"], 3) for r in rows.values()],
        "low": [round(r["low"], 3) for r in rows.values()],
        "high": [round(r["high"], 3) for r in rows.values()],
        "p": [round(r["p"], 5) for r in rows.values()],
        "subtitle": "Return per year that each model does not explain, in percentage points, with its 95% interval: the intercept of a regression of the monthly return of the lowest volatility fifth minus the highest on the factors of each model, July 1963 to December 2025",
        "note": [
            f"A coloured bar differs from zero at the 5% level. The regressions use {len(spread)} monthly returns and plain least-squares standard errors. The t-value of the alpha is {rows['CAPM']['t']:.1f} against the CAPM, {rows['Three factors']['t']:.1f} against three factors, {rows['Three factors and momentum']['t']:.1f} with momentum added and {rows['Five factors']['t']:.1f} against five factors.",
            f"In the five-factor model the spread loads {rows['Five factors']['loadings']['RMW']:.2f} on profitability (RMW) and {rows['Five factors']['loadings']['CMA']:.2f} on investment (CMA). Times the average return of those factors, that is {parts['RMW']:.1%} and {parts['CMA']:.1%} a year of the spread's average of {spread.mean() * 12:.1%}. That average itself has a t-value of {facts['average spread t']:.1f}.",
            SORTING,
        ],
        "source": SOURCE_FACTORS,
    }

    # 4. the rolling ten-year gap, and three periods around publication
    window = 120

    def rolling(series):
        return (1 + series).rolling(window).apply(np.prod, raw=True) ** (12 / window) - 1

    gaps = pd.DataFrame(
        {
            "Against the market": rolling(fifths["Lo 20"]) - rolling(market),
            "Against the highest fifth": rolling(fifths["Lo 20"]) - rolling(fifths["Hi 20"]),
        }
    )
    gaps = gaps[gaps.index.month == 12].dropna()
    gaps.index = [str(p.year) for p in gaps.index]
    facts["rolling share above zero"] = (gaps > 0).mean().round(3).to_dict()
    facts["rolling min max"] = {c: {"min": round(gaps[c].min(), 3), "min year": gaps[c].idxmin(), "max": round(gaps[c].max(), 3), "max year": gaps[c].idxmax()} for c in gaps}
    facts["last ten years"] = gaps.iloc[-1].round(4).to_dict()
    facts["last calendar years"] = {
        str(year): {c: round(float((1 + picked[c].loc[str(year)]).prod() - 1), 3) for c in picked} for year in range(2023, 2026)
    }
    periods = {}
    for a, b in PERIODS:
        part = slice(a, b)
        periods[f"{a} to {b}"] = {
            "lowest": per_year(fifths["Lo 20"].loc[part]),
            "highest": per_year(fifths["Hi 20"].loc[part]),
            "market": per_year(market.loc[part]),
            "sharpe lowest": summary(fifths["Lo 20"].loc[part], bills)["sharpe"],
            "sharpe market": summary(market.loc[part], bills)["sharpe"],
            "vol lowest": fifths["Lo 20"].loc[part].std() * np.sqrt(12),
            "vol market": market.loc[part].std() * np.sqrt(12),
        }
    facts["periods"] = {k: {kk: round(vv, 4) for kk, vv in v.items()} for k, v in periods.items()}
    out["lv-rolling"] = chart(
        "line",
        "Ten-year return gap of the lowest volatility fifth",
        gaps,
        {c: c for c in gaps.columns},
        subtitle="Compound return per year over the ten years to each year-end of the lowest volatility fifth of US shares minus that of the market and minus that of the highest fifth, in percentage points, 1973 to 2025",
        note=[
            f"The lowest fifth was ahead of the market in {(gaps['Against the market'] > 0).sum()} of the {len(gaps)} ten-year windows and ahead of the highest fifth in {(gaps['Against the highest fifth'] > 0).sum()}.",
            SORTING,
        ],
        source=SOURCE,
    )

    # 5. low-volatility funds against their parent index funds, after fees
    tickers = list(FUNDS) + sorted(set(FUNDS.values()))
    toolkit = Toolkit(tickers, api_key=KEY, start_date="2011-12-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    prices = toolkit.get_historical_data(period="monthly")
    returns = prices["Return"].loc["2012-01":"2025-12"]
    fund_rows = {}
    for fund, parent in FUNDS.items():
        a, b = summary(returns[fund], bills), summary(returns[parent], bills)
        fund_rows[FUND_NAMES[fund]] = {
            "fund return": a["compound"],
            "parent return": b["compound"],
            "fund volatility": a["volatility"],
            "parent volatility": b["volatility"],
            "fund sharpe": a["sharpe"],
            "parent sharpe": b["sharpe"],
            "fund fall": a["deepest fall"],
            "parent fall": b["deepest fall"],
            "beta": np.cov(returns[fund], returns[parent])[0, 1] / returns[parent].var(),
        }
    funds = pd.DataFrame(fund_rows).T
    facts["funds"] = funds.round(4).to_dict(orient="index")
    lowest_same = fifths["Lo 20"].loc["2012-01":"2025-12"]
    facts["french 2012-2025"] = {
        "lowest": round(per_year(lowest_same), 4),
        "market": round(per_year(market.loc["2012-01":"2025-12"]), 4),
        "highest": round(per_year(fifths["Hi 20"].loc["2012-01":"2025-12"]), 4),
        "sharpe lowest": round(summary(lowest_same, bills)["sharpe"], 3),
        "sharpe market": round(summary(market.loc["2012-01":"2025-12"], bills)["sharpe"], 3),
    }
    out["lv-funds"] = {
        "type": "tabs",
        "title": "Minimum and low volatility funds against their parent index funds",
        "subtitle": "Compound return per year with dividends and after fund fees, volatility per year and Sharpe ratio of five low-volatility funds and the index fund of the market they pick from, January 2012 to December 2025",
        "note": [
            "USMV and SPLV hold US shares and are compared with SPY, ACWV holds shares worldwide (against ACWI), EFAV developed markets outside the US (against EFA) and EEMV emerging markets (against EEM). All returns are in US dollars, from month-end prices adjusted for dividends, and are after the funds' own fees.",
            "USMV, ACWV, EFAV and EEMV follow MSCI minimum volatility indices, which minimise the volatility of the whole portfolio under limits on sector and country weights. SPLV holds the 100 shares of the S&P 500 with the lowest volatility over the past year.",
        ],
        "source": SOURCE_FUNDS,
        "tabs": [
            tab("Return per year", chart("bar", "Compound return per year", funds, {"fund return": "Low-volatility fund", "parent return": "Parent index fund"})),
            tab("Volatility", chart("bar", "Volatility per year", funds, {"fund volatility": "Low-volatility fund", "parent volatility": "Parent index fund"})),
            tab("Sharpe ratio", chart("bar", "Sharpe ratio", funds, {"fund sharpe": "Low-volatility fund", "parent sharpe": "Parent index fund"}, fmt="ratio")),
        ],
    }
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
