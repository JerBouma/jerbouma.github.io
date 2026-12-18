"""The charts of /articles/investment-factor-cma.

Writes assets/data/article-charts/investment-factor-cma.json and nothing else. Kenneth French's
portfolios formed on investment (monthly), his breakpoints (yearly) and his factors (daily) come
through the Finance Toolkit without a key; balance sheets and prices come from
FinancialModelingPrep through the Finance Toolkit (key from the environment, never written):

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/investment-factor-cma.py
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

SLUG = "investment-factor-cma"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

LIBRARY = "Kenneth French Data Library"
END = "data to 31 December 2025"
SORTING = (
    "Every June Kenneth French sorts all US shares on investment: the growth of total assets over the last fiscal year that ended in the "
    "calendar year before. The limits between the groups come from NYSE shares and the groups are weighted by market value. Returns include "
    "dividends and are before costs."
)
FIFTHS = {"Lo 20": "Slowest", "Qnt 2": "Second", "Qnt 3": "Middle", "Qnt 4": "Fourth", "Hi 20": "Fastest"}
SLOW, FAST = "Slowest", "Fastest"
SIZES = ["Smallest", "Second", "Middle", "Fourth", "Largest"]
REGIONS = {"Europe": "Europe", "Asia Pacific ex Japan": "Asia_Pacific_ex_Japan", "Japan": "Japan"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": [{"name": c, "data": values(frame[c], digits)} for c in frame], **extra}


def french_lines(file: str) -> list:
    with zipfile.ZipFile(io.BytesIO(download_factor_file(KEN_FRENCH_URL + file))) as archive:
        return archive.open(archive.namelist()[0]).read().decode("latin-1").splitlines()


def french_monthly(file: str, section: str = "Value Weight") -> pd.DataFrame:
    """The first monthly table of a Kenneth French file whose title holds section."""
    lines = french_lines(file)
    header = [i for i, line in enumerate(lines) if section in line and ("Monthly" in line or "Firms" in line) and "," not in line][0] + 1
    rows = []
    for line in lines[header + 1 :]:
        if not line.strip() or not line.strip()[0].isdigit():
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header], *rows])), index_col=0, skipinitialspace=True)
    table.index = pd.PeriodIndex(pd.to_datetime(table.index.astype(str), format="%Y%m"), freq="M")
    table.columns = table.columns.str.strip()
    return table.mask(table <= -99.99) / 100


def french_breakpoints(file: str) -> pd.DataFrame:
    """Every fifth NYSE percentile per June, by year of the sort."""
    rows = [line.split(",") for line in french_lines(file) if line[:4].isdigit() and "," in line]
    return pd.DataFrame({int(r[0]): [float(v) / 100 for v in r[2:22]] for r in rows}, index=range(5, 101, 5)).T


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


def difference(a, b) -> float:
    return float((a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b)))


def growth(returns: pd.DataFrame) -> pd.DataFrame:
    """Value of one dollar, with the month before the first return."""
    wealth = (1 + returns).cumprod()
    return pd.concat([pd.DataFrame(1.0, index=[wealth.index[0] - 1], columns=wealth.columns), wealth])


def year_ends(wealth: pd.DataFrame) -> pd.DataFrame:
    """The first month and every December, labelled by year."""
    kept = wealth[(wealth.index.month == 12) | (wealth.index == wealth.index[0])].copy()
    kept.index = [str(m) if m.month != 12 else str(m.year) for m in kept.index]
    return kept


def charts():
    out, facts = {}, {}
    file = "Portfolios_Formed_on_INV_CSV.zip"
    fifths = french_monthly(file).loc["1963-07":"2025-12", list(FIFTHS)].rename(columns=FIFTHS)
    equal = french_monthly(file, "Equal Weight").loc["1963-07":"2025-12", list(FIFTHS)].rename(columns=FIFTHS)
    factors = french_daily("F-F_Research_Data_5_Factors_2x3_daily_CSV.zip").loc["1963-07":]
    bills, cma, hml = factors["RF"], factors["CMA"], factors["HML"]
    groups = fifths.assign(Market=factors["Mkt-RF"] + bills)
    gap = fifths[SLOW] - fifths[FAST]

    # 1. the five groups and the market
    for name in groups:
        fit = sm.OLS(groups[name] - bills, sm.add_constant(factors["Mkt-RF"])).fit()
        wealth = (1 + groups[name]).cumprod()
        facts[name] = {"per year": per_year(groups[name]), "volatility": groups[name].std() * np.sqrt(12), "one dollar": wealth.iloc[-1], "beta": fit.params["Mkt-RF"],
                       "alpha": fit.params["const"] * 12, "t": fit.tvalues["const"], "to 2013": per_year(groups[name].loc[:"2013-12"]), "from 2014": per_year(groups[name].loc["2014-01":]),
                       "Apr 2000 to Sep 2002": (1 + groups[name].loc["2000-04":"2002-09"]).prod() - 1, "Jan to Sep 2022": (1 + groups[name].loc["2022-01":"2022-09"]).prod() - 1}
    facts["bills"] = per_year(bills)
    facts["gap"] = {"all": average(gap), "to 2013": average(gap.loc[:"2013-12"]), "from 2014": average(gap.loc["2014-01":])}
    facts["equal weights"] = {**{c: per_year(equal[c]) for c in equal}, "gap": average(equal[SLOW] - equal[FAST])}
    returns = pd.DataFrame({"Return": {n: per_year(groups[n]) for n in groups}, "Volatility": {n: facts[n]["volatility"] for n in groups}})
    out["inv-fifths"] = {
        "type": "tabs", "title": "US shares sorted on the asset growth of the company", "source": f"{LIBRARY}, portfolios formed on investment (monthly) and Fama/French factors (daily), {END}",
        "note": [SORTING,
                 f"The slowest fifth beat the fastest one by {facts['gap']['all'][0]:.1%} a year in average monthly returns (t-value {facts['gap']['all'][1]:.1f}). Adjusted for market risk the slowest fifth earned {facts[SLOW]['alpha']:.1%} a year (t-value {facts[SLOW]['t']:.1f}) and the fastest one {facts[FAST]['alpha']:.1%} (t-value {facts[FAST]['t']:.1f}). The fastest fifth had a beta of {facts[FAST]['beta']:.1f}: it moved by about that much for every 1% of the market."],
        "tabs": [chart("bar", "Return and volatility", "Return and volatility by asset growth", returns, digits=5, subtitle="Per year, compound return with dividends, July 1963 to December 2025"),
                 chart("line", "Value of $1", "Value of $1 by asset growth", year_ends(growth(groups[[SLOW, "Market", FAST]])), "price", 2, log=True, subtitle="Year-end values with dividends, from the end of June 1963, log scale")],
    }

    # 2. small and large companies
    both = french_monthly("25_Portfolios_ME_INV_5x5_CSV.zip").loc["1963-07":"2025-12"]
    counts = (french_monthly("25_Portfolios_ME_INV_5x5_CSV.zip", "Number of Firms") * 100).loc["1963-07":"2025-12"].mean()
    facts["missing months"] = int(both.isna().sum().sum())

    def cells(sample):
        return pd.DataFrame({SLOW: {n: per_year(sample.iloc[:, i * 5]) for i, n in enumerate(SIZES)}, FAST: {n: per_year(sample.iloc[:, i * 5 + 4]) for i, n in enumerate(SIZES)}})

    periods = {"1963 to 2025": both, "1963 to 2013": both.loc[:"2013-12"], "2014 to 2025": both.loc["2014-01":]}
    facts["sizes"] = {p: {n: {**cells(s).loc[n].to_dict(), "gap": average(s.iloc[:, i * 5] - s.iloc[:, i * 5 + 4])} for i, n in enumerate(SIZES)} for p, s in periods.items()}
    facts["firms by size"] = {n: [counts.iloc[i * 5], counts.iloc[i * 5 + 4]] for i, n in enumerate(SIZES)}
    ts = "; ".join(f"{p} " + ", ".join(f"{facts['sizes'][p][n]['gap'][1]:.1f}" for n in SIZES) for p in periods)
    starts = {"1963 to 2025": "July 1963 to December 2025", "1963 to 2013": "July 1963 to December 2013", "2014 to 2025": "January 2014 to December 2025"}
    out["inv-size"] = {
        "type": "tabs", "title": "Slow and fast asset growth among small and large companies", "source": f"{LIBRARY}, 25 portfolios formed on size and investment (monthly), {END}",
        "note": ["Shares are sorted every June on market value and, separately, on the growth of total assets. The limits come from NYSE shares, so the smallest fifth has many more companies than the largest. Each bar is one of the 25 combinations, weighted by market value.",
                 f"The t-values of the gaps between slow and fast, from the smallest to the largest companies, are: {ts}. The smallest fifth held about {round(facts['firms by size']['Smallest'][1], -2):.0f} fast-growing companies on average."],
        "tabs": [chart("bar", p, "Return on slow and fast growers by company size", cells(s), digits=5, subtitle=f"Compound return per year with dividends, US shares in five groups by market value, {starts[p]}") for p, s in periods.items()],
    }

    # 3. the factor, before and after 2013, and in other markets
    wealth = growth(pd.DataFrame({"Investment factor": cma}))
    series = wealth.iloc[:, 0]
    drawdown = series / series.cummax() - 1
    high = series.idxmax()
    facts["factor"] = {"all": average(cma), "to 2013": average(cma.loc[:"2013-12"]), "from 2014": average(cma.loc["2014-01":]), "one dollar": series.iloc[-1], "high": [str(high), series.max()],
                       "deepest": [drawdown.min(), str(drawdown.idxmin())], "end": drawdown.iloc[-1], "t of the difference": difference(cma.loc[:"2013-12"], cma.loc["2014-01":]),
                       "without Apr 2000 to Sep 2002": average(cma.drop(cma.loc["2000-04":"2002-09"].index)), "Apr 2000 to Sep 2002": (1 + cma.loc["2000-04":"2002-09"]).prod() - 1,
                       "2022": (1 + cma.loc["2022"]).prod() - 1, "2023 to 2025": (1 + cma.loc["2023-01":]).prod() - 1}
    decades = pd.DataFrame({"Investment factor": cma.groupby(cma.index.year // 10 * 10).mean() * 12})
    decades.index = [{1960: "1963-69", 2020: "2020-25"}.get(d, f"{d}s") for d in decades.index]
    facts["decades"] = decades.iloc[:, 0].to_dict()
    regional = {"United States": cma.loc["1990-07":]} | {n: french_daily(f"{f}_5_Factors_Daily_CSV.zip")["CMA"].loc["1990-07":] for n, f in REGIONS.items()}
    facts["regions"] = {n: {"all": average(r), "to 2013": average(r.loc[:"2013-12"]), "from 2014": average(r.loc["2014-01":])} for n, r in regional.items()}
    split = pd.DataFrame({"Jul 1990 to 2013": {n: f["to 2013"][0] for n, f in facts["regions"].items()}, "2014 to 2025": {n: f["from 2014"][0] for n, f in facts["regions"].items()}})
    out["inv-factor"] = {
        "type": "tabs", "title": "The investment factor (CMA)", "source": f"{LIBRARY}, Fama/French five factors of the US, Europe, Japan and Asia Pacific ex Japan (daily), {END}",
        "note": ["The factor buys the 30% of companies with the slowest asset growth and sells the 30% with the fastest, half in small and half in large companies. Returns are before costs.",
                 f"The average for the US is {facts['factor']['to 2013'][0]:.1%} a year to 2013 (t-value {facts['factor']['to 2013'][1]:.1f}) and {facts['factor']['from 2014'][0]:.1%} from 2014 (t-value {facts['factor']['from 2014'][1]:.1f}). The t-value of the difference is {abs(facts['factor']['t of the difference']):.1f}.",
                 "The factors outside the US start in July 1990 and are in dollars. The t-values before and after 2013 are: " + "; ".join(f"{n} {f['to 2013'][1]:.1f} and {f['from 2014'][1]:.1f}" for n, f in facts["regions"].items()) + ".",
                 f"From April 2000 to September 2002 the fastest fifth lost {-facts[FAST]['Apr 2000 to Sep 2002']:.1%} and the slowest {-facts[SLOW]['Apr 2000 to Sep 2002']:.1%}. Without those 30 months the US factor averaged {facts['factor']['without Apr 2000 to Sep 2002'][0]:.1%} a year from 1963 to 2025 instead of {facts['factor']['all'][0]:.1%}. In 2022 it gained {facts['factor']['2022']:.1%}."],
        "tabs": [chart("line", "Value of $1", "Value of $1 in the US investment factor", year_ends(wealth), "price", 2, area=True, subtitle="Year-end values, from the end of June 1963"),
                 chart("bar", "By decade", "Return on the US investment factor by decade", decades, subtitle="Average monthly return times twelve, July 1963 to December 2025"),
                 chart("bar", "Four markets", "Return on the investment factor in four markets", split, subtitle="Average monthly return times twelve, before and after the end of 2013")],
    }

    # 4. two large companies against the limit of the fastest fifth
    names = {"AMZN": "Amazon", "AAPL": "Apple", "META": "Meta", "GOOGL": "Alphabet", "MSFT": "Microsoft"}
    toolkit = Toolkit(list(names), api_key=KEY, start_date="2012-01-01", end_date="2025-12-31", benchmark_ticker=None)
    assets = toolkit.get_balance_sheet_statement().xs("Total Assets", level=1).T.astype(float)
    assets.index = [int(str(y)) for y in assets.index]
    grown = assets.pct_change(fill_method=None).rename(columns=names).loc[2013:2024]
    limit = french_breakpoints("INV_Breakpoints_CSV.zip")
    limits = pd.DataFrame({"fast": limit[80], "slow": limit[20]})
    limits.index = limits.index - 1  # the June sort uses the fiscal year that ended in the year before
    facts["limit"] = limits.loc[2013:2024].round(3).to_dict()
    facts["asset growth"] = grown.round(3).to_dict()
    facts["years among the fastest fifth, of 12"] = {n: int((grown[n] > limits.loc[2013:2024, "fast"]).sum()) for n in grown}
    prices = toolkit.get_historical_data(period="monthly")["Return"].astype(float)
    prices.index = pd.PeriodIndex(prices.index, freq="M")
    facts["shares Jul 2014 to 2025"] = {names[t]: per_year(prices[t].loc["2014-07":"2025-12"]) for t in names} | {"Market": per_year(groups["Market"].loc["2014-07":])}
    lines = grown[["Amazon", "Apple"]].assign(**{"Limit of the fastest fifth": limits["fast"]})
    out["inv-companies"] = {
        **chart("line", "", "Asset growth of Amazon and Apple", lines), "subtitle": "Growth of total assets per fiscal year, 2013 to 2024, with the limit above which a company joins the fastest fifth",
        "source": f"Company filings via FinancialModelingPrep; {LIBRARY}, investment breakpoints (yearly), {END}",
        "note": ["The limit is the growth that 80% of the companies on the New York Stock Exchange stayed below. Kenneth French sorts every June on the fiscal year that ended in the calendar year before, so the growth of 2024 decides the group from July 2025. Apple's fiscal year ends in September.",
                 "The number of years above the limit, out of twelve: " + ", ".join(f"{n} {k}" for n, k in facts["years among the fastest fifth, of 12"].items()) + ".",
                 "Share returns per year from July 2014 to December 2025: " + f"Amazon {facts['shares Jul 2014 to 2025']['Amazon']:.1%}, Apple {facts['shares Jul 2014 to 2025']['Apple']:.1%}, the US market {facts['shares Jul 2014 to 2025']['Market']:.1%}."],
    }
    del out["inv-companies"]["label"]

    # 5. next to value
    facts["correlation with value"] = {"all": cma.corr(hml), "to 2013": cma.loc[:"2013-12"].corr(hml.loc[:"2013-12"]), "from 2014": cma.loc["2014-01":].corr(hml.loc["2014-01":])}
    facts["value"] = {"all": average(hml), "to 2013": average(hml.loc[:"2013-12"]), "from 2014": average(hml.loc["2014-01":])}
    for target, other, label in ((cma, hml, "investment after value"), (hml, cma, "value after investment")):
        facts[label] = {}
        for p, part in {"all": slice("1963-07", "2025-12"), "to 2013": slice("1963-07", "2013-12"), "from 2014": slice("2014-01", "2025-12")}.items():
            fit = sm.OLS(target.loc[part], sm.add_constant(pd.concat([factors["Mkt-RF"], other], axis=1).loc[part])).fit()
            facts[label][p] = [fit.params["const"] * 12, fit.tvalues["const"], fit.rsquared]
    pair = year_ends(growth(pd.DataFrame({"Investment factor": cma, "Value factor": hml})))
    a, b = facts["investment after value"], facts["value after investment"]
    out["inv-value"] = {
        **chart("line", "", "The investment factor and the value factor", pair, "price", 2), "subtitle": "Value of $1 at year-end, from the end of June 1963",
        "source": f"{LIBRARY}, Fama/French five factors (daily), {END}",
        "note": ["The value factor (HML) buys shares with a high book value for their price and sells those with a low one, half in small and half in large companies. Returns are before costs.",
                 f"The correlation of the monthly returns is {facts['correlation with value']['all']:.2f}. After the market and the value factor, the investment factor has {a['all'][0]:.1%} a year left (t-value {a['all'][1]:.1f}); up to 2013 {a['to 2013'][0]:.1%} (t-value {a['to 2013'][1]:.1f}) and from 2014 {a['from 2014'][0]:.1%} (t-value {a['from 2014'][1]:.1f}). The other way round, value has {b['all'][0]:.1%} left (t-value {b['all'][1]:.1f})."],
    }
    del out["inv-value"]["label"]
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
