"""The charts of /articles/quality-factor-returns.

Writes assets/data/article-charts/quality-factor-returns.json and nothing else. Kenneth French's
portfolios formed on operating profitability (monthly) and his factors (daily) come through the
Finance Toolkit without a key; fund prices come from FinancialModelingPrep through the Finance
Toolkit (key from the environment, never written):

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/quality-factor-returns.py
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

SLUG = "quality-factor-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

LIBRARY = "Kenneth French Data Library"
END = "data to 31 December 2025"
SORTING = (
    "Every June Kenneth French sorts all US shares on operating profitability: sales minus the cost of goods sold, overhead and interest, "
    "divided by book equity. The five groups use breakpoints from NYSE shares and are weighted by market value. Returns include dividends "
    "and are before costs."
)
FACTOR = (
    "The factor buys the 30% of companies with the highest operating profitability and sells the 30% with the lowest, half in small and "
    "half in large companies. Returns are before costs."
)
FIFTHS = {"Lo 20": "Least profitable", "Qnt 2": "Second", "Qnt 3": "Middle", "Qnt 4": "Fourth", "Hi 20": "Most profitable"}
LEAST, MOST = "Least profitable", "Most profitable"
FALLS = {
    "1973-74": ("1973-01", "1974-09"), "1987": ("1987-09", "1987-11"), "2000-02": ("2000-04", "2002-09"),
    "2007-09": ("2007-11", "2009-02"), "2020": ("2020-02", "2020-03"), "2022": ("2022-01", "2022-09"),
}
REGIONS = {"Europe": "Europe", "Asia Pacific ex Japan": "Asia_Pacific_ex_Japan", "Japan": "Japan"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": [{"name": c, "data": values(frame[c], digits)} for c in frame], **extra}


def french_monthly(file: str, section: str = "Value Weight", number: int = 0) -> pd.DataFrame:
    """The numbered monthly table of a Kenneth French file whose title starts with Average/Number and holds section."""
    with zipfile.ZipFile(io.BytesIO(download_factor_file(KEN_FRENCH_URL + file))) as archive:
        lines = archive.open(archive.namelist()[0]).read().decode("latin-1").splitlines()
    header = [i for i, line in enumerate(lines) if section in line and ("Monthly" in line or "Firms" in line) and "," not in line][number] + 1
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
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def french_daily(file: str) -> pd.DataFrame:
    data = obtain_fama_and_french_dataset(KEN_FRENCH_URL + file)
    return monthly(data[~data.index.duplicated(keep="first")].loc[:"2025-12-31"])


def per_year(returns) -> float:
    return float((1 + returns).prod() ** (12 / len(returns)) - 1)


def average(returns) -> list:
    """Average return per year with its t-value."""
    return [returns.mean() * 12, returns.mean() / returns.std() * np.sqrt(len(returns))]


def growth(returns: pd.DataFrame) -> pd.DataFrame:
    """Value of one dollar, with the month before the first return."""
    wealth = (1 + returns).cumprod()
    first = pd.DataFrame(1.0, index=[wealth.index[0] - 1], columns=wealth.columns)
    return pd.concat([first, wealth])


def year_ends(wealth: pd.DataFrame) -> pd.DataFrame:
    """The first month and every December, labelled by year."""
    kept = wealth[(wealth.index.month == 12) | (wealth.index == wealth.index[0])].copy()
    kept.index = [str(m) if m.month != 12 else str(m.year) for m in kept.index]
    return kept


def charts():
    out, facts = {}, {}
    sorted_file = "Portfolios_Formed_on_OP_CSV.zip"
    fifths = french_monthly(sorted_file).loc["1963-07":"2025-12", list(FIFTHS)].rename(columns=FIFTHS)
    equal = french_monthly(sorted_file, "Equal Weight").loc["1963-07":"2025-12", list(FIFTHS)].rename(columns=FIFTHS)
    firms = french_monthly(sorted_file, "Number of Firms")[list(FIFTHS)].rename(columns=FIFTHS) * 100
    factors = french_daily("F-F_Research_Data_5_Factors_2x3_daily_CSV.zip").loc["1963-07":]
    bills, rmw = factors["RF"], factors["RMW"]
    groups = fifths.assign(Market=factors["Mkt-RF"] + bills)
    gap = fifths[MOST] - fifths[LEAST]
    facts["months"] = len(groups)

    # 1. the five groups and the market
    for name in groups:
        fit = sm.OLS(groups[name] - bills, sm.add_constant(factors["Mkt-RF"])).fit()
        wealth = (1 + groups[name]).cumprod()
        facts[name] = {"per year": per_year(groups[name]), "volatility": groups[name].std() * np.sqrt(12), "one dollar": wealth.iloc[-1], "beta": fit.params["Mkt-RF"],
                       "alpha": fit.params["const"] * 12, "t": fit.tvalues["const"], "deepest fall": (wealth / wealth.cummax() - 1).min()}
    facts["bills"] = per_year(bills)
    facts["gap"] = average(gap)
    facts["most against market"], facts["least against market"] = average(fifths[MOST] - groups["Market"]), average(fifths[LEAST] - groups["Market"])
    facts["equal weights"] = {**{c: per_year(equal[c]) for c in equal}, "gap": average(equal[MOST] - equal[LEAST])}
    facts["firms"] = firms.loc["2025-12"].to_dict()
    returns = pd.DataFrame({"Return": {name: per_year(groups[name]) for name in groups}, "Volatility": {name: facts[name]["volatility"] for name in groups}})
    out["qf-fifths"] = {
        "type": "tabs", "title": "US shares sorted on the profitability of the company", "source": f"{LIBRARY}, portfolios formed on operating profitability (monthly) and Fama/French factors (daily), {END}",
        "note": [SORTING,
                 f"The most profitable fifth beat the least profitable one by {facts['gap'][0]:.1%} a year in average monthly returns (t-value {facts['gap'][1]:.1f}). Adjusted for market risk the most profitable fifth earned {facts[MOST]['alpha']:.1%} a year (t-value {facts[MOST]['t']:.1f}) and the least profitable one {facts[LEAST]['alpha']:.1%} (t-value {facts[LEAST]['t']:.1f}).",
                 f"With the same weight for every company, the gap between the most and the least profitable fifth in compound return shrinks to {facts['equal weights'][MOST] - facts['equal weights'][LEAST]:.1%} a year from {facts[MOST]['per year'] - facts[LEAST]['per year']:.1%}. At the end of 2025 the least profitable fifth held {facts['firms'][LEAST]:,.0f} companies and the most profitable one {facts['firms'][MOST]:,.0f}."],
        "tabs": [chart("bar", "Return and volatility", "Return and volatility by profitability", returns, subtitle="Per year, compound return with dividends, July 1963 to December 2025"),
                 chart("line", "Value of $1", "Value of $1 by profitability", year_ends(growth(groups[[MOST, "Market", LEAST]])), "price", 2, log=True, subtitle="Year-end values with dividends, from the end of June 1963, log scale")],
    }

    # 2. the same price
    file = "25_Portfolios_BEME_OP_5x5_CSV.zip"
    both = french_monthly(file).loc["1963-07":"2025-12"]
    counts = (french_monthly(file, "Number of Firms") * 100).loc["1963-07":"2025-12"].mean()
    names = ["Most expensive", "Second", "Middle", "Fourth", "Cheapest"]
    cells = pd.DataFrame({LEAST: {n: per_year(both.iloc[:, i * 5]) for i, n in enumerate(names)}, MOST: {n: per_year(both.iloc[:, i * 5 + 4]) for i, n in enumerate(names)}})
    facts["same price"] = {n: {**cells.loc[n].to_dict(), "gap": average(both.iloc[:, i * 5 + 4] - both.iloc[:, i * 5]), "firms": [counts.iloc[i * 5], counts.iloc[i * 5 + 4]]} for i, n in enumerate(names)}
    facts["missing months"] = int(both.isna().sum().sum())
    out["qf-price"] = {
        **chart("bar", "", "Return on profitable and unprofitable companies at a similar valuation", cells),
        "subtitle": "Compound return per year with dividends, US shares in five groups by book value for the price, July 1963 to December 2025", "source": f"{LIBRARY}, 25 portfolios formed on book-to-market and operating profitability (monthly), {END}",
        "note": ["Shares are sorted every June on book value divided by market value and, separately, on operating profitability. The most expensive fifth has the lowest book value for its price. Each bar is one of the 25 combinations, weighted by market value.",
                 f"The groups differ a lot in size. On average {facts['same price']['Cheapest']['firms'][1]:.0f} companies were both cheapest and most profitable, against {facts['same price']['Cheapest']['firms'][0]:.0f} that were cheapest and least profitable. The t-values of the gaps are, from expensive to cheap, " + ", ".join(f"{facts['same price'][n]['gap'][1]:.1f}" for n in names) + ".",
                 f"One-month Treasury bills returned {facts['bills']:.1%} a year over the same period."],
    }
    del out["qf-price"]["label"]

    # 3. the falls and the dot-com years
    three = groups[[MOST, "Market", LEAST]]
    falls = pd.DataFrame({name: (1 + three.loc[a:b]).prod() - 1 for name, (a, b) in FALLS.items()}).T
    facts["falls"] = falls.to_dict("index")
    facts["factor in falls"] = {name: (1 + rmw.loc[a:b]).prod() - 1 for name, (a, b) in FALLS.items()}
    facts["boom Jan 1998 to Feb 2000"] = ((1 + three.loc["1998-01":"2000-02"]).prod() - 1).to_dict()
    dotcom = growth(three.loc["1998-01":"2003-12"]) * 100
    facts["dot-com end"] = dotcom.iloc[-1].to_dict()
    out["qf-falls"] = {
        "type": "tabs", "title": "Profitable and unprofitable companies in falling markets", "source": f"{LIBRARY}, portfolios formed on operating profitability (monthly) and Fama/French factors (daily), {END}",
        "note": [SORTING, "Each fall runs from the month-end high of the US market with dividends to its month-end low."],
        "tabs": [chart("bar", "Six market falls", "Return over six falls of the US market", falls, subtitle="Total return with dividends from the market's month-end high to its low"),
                 chart("line", "1998 to 2003", "Value of $100 around the dot-com bubble", dotcom, "price", 2, subtitle="Month-end values with dividends, December 1997 to December 2003")],
    }

    # 4. the factor, before and after 2013, and in other markets
    wealth = growth(pd.DataFrame({"Profitability factor": rmw}))
    series = wealth.iloc[:, 0]
    low = (series / series.cummax() - 1).idxmin()
    high = series.loc[:low].idxmax()
    facts["factor"] = {"all": average(rmw), "to 2013": average(rmw.loc[:"2013-12"]), "from 2014": average(rmw.loc["2014-01":]), "one dollar": series.iloc[-1], "fall": series[low] / series[high] - 1, "high": str(high), "low": str(low),
                       "back": str(series.loc[low:][series.loc[low:] >= series[high]].index[0]), "without the fall of 2000 to 2002": average(rmw.drop(rmw.loc["2000-04":"2002-09"].index))}
    facts["factor t difference"] = float((rmw.loc[:"2013-12"].mean() - rmw.loc["2014-01":].mean()) / np.sqrt(rmw.loc[:"2013-12"].var() / len(rmw.loc[:"2013-12"]) + rmw.loc["2014-01":].var() / len(rmw.loc["2014-01":])))
    facts["gap by period"] = {"to 2013": average(gap.loc[:"2013-12"]), "from 2014": average(gap.loc["2014-01":]), "without the fall of 2000 to 2002": average(gap.drop(gap.loc["2000-04":"2002-09"].index))}
    decades = pd.DataFrame({"Profitability factor": rmw.groupby(rmw.index.year // 10 * 10).mean() * 12})
    decades.index = [{1960: "1963-69", 2020: "2020-25"}.get(d, f"{d}s") for d in decades.index]
    facts["decades"] = decades.iloc[:, 0].to_dict()
    regional = {"United States": rmw.loc["1990-07":]} | {name: french_daily(f"{file}_5_Factors_Daily_CSV.zip")["RMW"].loc["1990-07":] for name, file in REGIONS.items()}
    facts["regions"] = {name: {"all": average(r), "to 2013": average(r.loc[:"2013-12"]), "from 2014": average(r.loc["2014-01":])} for name, r in regional.items()}
    split = pd.DataFrame({"Jul 1990 to 2013": {n: f["to 2013"][0] for n, f in facts["regions"].items()}, "2014 to 2025": {n: f["from 2014"][0] for n, f in facts["regions"].items()}})
    t_values = "; ".join(f"{n} {f['to 2013'][1]:.1f} and {f['from 2014'][1]:.1f}" for n, f in facts["regions"].items())
    out["qf-factor"] = {
        "type": "tabs", "title": "The profitability factor (RMW)", "source": f"{LIBRARY}, Fama/French five factors of the US, Europe, Japan and Asia Pacific ex Japan (daily), {END}",
        "note": [FACTOR, f"The average for the US is {facts['factor']['to 2013'][0]:.1%} a year to 2013 (t-value {facts['factor']['to 2013'][1]:.1f}) and {facts['factor']['from 2014'][0]:.1%} from 2014 (t-value {facts['factor']['from 2014'][1]:.1f}). The t-value of the difference is {abs(facts['factor t difference']):.1f}.",
                 f"The factors outside the US start in July 1990 and are in dollars. The t-values before and after 2013 are: {t_values}.",
                 f"The gap between the most and the least profitable fifth was {facts['gap by period']['to 2013'][0]:.1%} a year to 2013 and {facts['gap by period']['from 2014'][0]:.1%} from 2014. The factor's deepest fall was {abs(facts['factor']['fall']):.1%}, from {pd.Period(facts['factor']['high']).strftime('%B %Y')} to {pd.Period(facts['factor']['low']).strftime('%B %Y')}."],
        "tabs": [chart("line", "Value of $1", "Value of $1 in the US profitability factor", year_ends(wealth), "price", 2, area=True, subtitle="Year-end values, from the end of June 1963"),
                 chart("bar", "By decade", "Return on the US profitability factor by decade", decades, subtitle="Average monthly return times twelve, July 1963 to December 2025"),
                 chart("bar", "Four markets", "Return on the profitability factor in four markets", split, subtitle="Average monthly return times twelve, before and after the end of 2013")],
    }

    # 5. the funds
    toolkit = Toolkit(["QUAL", "SPY", "IWQU.L", "IWDA.L"], api_key=KEY, start_date="2013-07-01", end_date="2025-12-31", benchmark_ticker=None)
    prices = toolkit.get_historical_data(period="monthly")["Return"].astype(float)
    prices.index = pd.PeriodIndex(prices.index, freq="M")
    america = pd.DataFrame({"French's most profitable fifth": fifths[MOST], "Quality fund (QUAL)": prices["QUAL"], "S&P 500 fund (SPY)": prices["SPY"]}).loc["2013-08":"2025-12"]
    world = pd.DataFrame({"World quality fund (IWQU)": prices["IWQU.L"], "World index fund (IWDA)": prices["IWDA.L"]}).loc["2014-11":"2025-12"]
    facts["funds"] = {name: {"per year": per_year(frame[name]), "volatility": frame[name].std() * np.sqrt(12), "missing": int(frame[name].isna().sum()), "2022": (1 + frame[name].loc["2022-01":"2022-09"]).prod() - 1, "2020": (1 + frame[name].loc["2020-02":"2020-03"]).prod() - 1} for frame in (america, world) for name in frame}
    facts["fund gaps"] = {"QUAL": average(prices["QUAL"].loc["2013-08":] - prices["SPY"].loc["2013-08":]), "IWQU": average(world.iloc[:, 0] - world.iloc[:, 1])}
    sample = pd.concat([(prices["QUAL"] - bills).rename("fund"), factors[["Mkt-RF", "SMB", "HML", "RMW", "CMA"]]], axis=1).loc["2013-08":"2025-12"]
    fit = sm.OLS(sample["fund"], sm.add_constant(sample.iloc[:, 1:])).fit()
    facts["QUAL on the factors"] = {"loading": fit.params["RMW"], "t": fit.tvalues["RMW"]}
    out["qf-funds"] = {
        "type": "tabs", "title": "Quality funds and the index", "source": f"Fund prices with dividends via FinancialModelingPrep; {LIBRARY}, portfolios formed on operating profitability (monthly), {END}",
        "note": ["QUAL is the iShares MSCI USA Quality Factor ETF, listed in July 2013, and IWQU the world version for European investors, from October 2014. Fund returns are after fees, and those of French's portfolio before costs. The world funds are measured in dollars.",
                 f"Measured with the five factors of Fama and French, QUAL moved by {fit.params['RMW']:.2f}% for every 1% return on the profitability factor. Its average lead over SPY has a t-value of {facts['fund gaps']['QUAL'][1]:.1f}, and that of IWQU over IWDA {facts['fund gaps']['IWQU'][1]:.1f}.",
                 f"From January to September 2022 QUAL lost {abs(facts['funds']['Quality fund (QUAL)']['2022']):.1%} and SPY {abs(facts['funds']['S&P 500 fund (SPY)']['2022']):.1%}."],
        "tabs": [chart("line", "United States", "Value of $100 in US quality", growth(america) * 100, "price", 2, subtitle="Month-end values with dividends, July 2013 to December 2025"),
                 chart("line", "World", "Value of $100 in world quality", growth(world) * 100, "price", 2, subtitle="Month-end values with dividends, October 2014 to December 2025")],
    }
    return out, facts


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value if isinstance(value, (str, int)) else round(float(value), 4)


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for key, entry in numbers.items():
        print(key, json.dumps(plain(entry)))
