"""The charts of /articles/net-share-issuance.

Writes assets/data/article-charts/net-share-issuance.json and nothing else. Kenneth French's
portfolios formed on net share issues (monthly, with the number of firms and their average size)
and his factors (daily) come through the Finance Toolkit's downloader without a key:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/net-share-issuance.py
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
from financetoolkit.performance.performance_model import (
    KEN_FRENCH_URL,
    download_factor_file,
    obtain_fama_and_french_dataset,
)

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "net-share-issuance"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

LIBRARY = "Kenneth French Data Library"
END = "data to 31 December 2025"
SORTING = (
    "Every June Kenneth French sorts all US shares on net share issues: the change in the number of shares outstanding, adjusted for splits, "
    "between the two fiscal year-ends before. Companies with fewer shares are net buyers, those with the same number are no change, and the "
    "companies with more shares are split into five groups with limits from NYSE shares. Groups are weighted by market value, and returns "
    "include dividends and are before costs."
)
GROUPS = {"< 0": "Net buyers", "ZERO": "No change", "Lo 20": "Issued least", "Qnt 2": "Second", "Qnt 3": "Middle", "Qnt 4": "Fourth", "Hi 20": "Issued most"}
BUY, MOST = "Net buyers", "Issued most"
SIZES = ["Smallest", "Second", "Middle", "Fourth", "Largest"]
PUBLISHED = "2008-01"  # Pontiff and Woodgate, Journal of Finance, April 2008


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": [{"name": c, "data": values(frame[c], digits)} for c in frame], **extra}


def french_lines(file: str) -> list:
    with zipfile.ZipFile(io.BytesIO(download_factor_file(KEN_FRENCH_URL + file))) as archive:
        return archive.open(archive.namelist()[0]).read().decode("latin-1").splitlines()


def french_table(lines: list, title: str) -> pd.DataFrame:
    """The monthly table of a Kenneth French file that follows the line starting with title."""
    header = [i for i, line in enumerate(lines) if line.strip().startswith(title)][0] + 1
    rows = []
    for line in lines[header + 1 :]:
        if not line.strip() or not line.strip()[0].isdigit():
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header], *rows])), index_col=0, skipinitialspace=True)
    table.index = pd.PeriodIndex(pd.to_datetime(table.index.astype(str).str.strip(), format="%Y%m"), freq="M")
    table.columns = table.columns.str.strip()
    return table.mask(table <= -99.99)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def per_year(returns) -> float:
    return float((1 + returns).prod() ** (12 / len(returns)) - 1)


def average(returns) -> list:
    """Average return per year with its t-value."""
    return [returns.mean() * 12, returns.mean() / returns.std() * np.sqrt(len(returns))]


def difference(a, b) -> float:
    return float((a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b)))


def alpha(excess, factors) -> list:
    fit = sm.OLS(excess, sm.add_constant(factors.loc[excess.index])).fit()
    return [fit.params["const"] * 12, fit.tvalues["const"], fit.params.get("Mkt-RF", np.nan)]


def growth(returns: pd.DataFrame) -> pd.DataFrame:
    wealth = (1 + returns).cumprod()
    return pd.concat([pd.DataFrame(1.0, index=[wealth.index[0] - 1], columns=wealth.columns), wealth])


def year_ends(wealth: pd.DataFrame) -> pd.DataFrame:
    kept = wealth[(wealth.index.month == 12) | (wealth.index == wealth.index[0])].copy()
    kept.index = [str(m) if m.month != 12 else str(m.year) for m in kept.index]
    return kept


def charts():
    out, facts = {}, {}
    lines = french_lines("Portfolios_Formed_on_NI_CSV.zip")
    groups = (french_table(lines, "Value Weighted Returns -- Monthly") / 100).loc["1963-07":"2025-12", list(GROUPS)].rename(columns=GROUPS)
    equal = (french_table(lines, "Equal Weighted Returns -- Monthly") / 100).loc["1963-07":"2025-12", list(GROUPS)].rename(columns=GROUPS)
    firms = french_table(lines, "Number of Firms in Portfolios")[list(GROUPS)].rename(columns=GROUPS)
    size = french_table(lines, "Average Firm Size")[list(GROUPS)].rename(columns=GROUPS)
    daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_5_Factors_2x3_daily_CSV.zip")
    factors = monthly(daily[~daily.index.duplicated(keep="first")].loc["1963-07-01":"2025-12-31"])
    momentum = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Momentum_Factor_daily_CSV.zip")
    factors["MOM"] = monthly(momentum[~momentum.index.duplicated(keep="first")].loc["1963-07-01":"2025-12-31"]).iloc[:, 0]
    bills = factors["RF"]
    market = factors["Mkt-RF"] + bills
    gap = groups[BUY] - groups[MOST]
    before, after = slice("1963-07", "2007-12"), slice(PUBLISHED, "2025-12")

    # 1. the seven groups and the market
    table = groups.assign(Market=market)
    facts["per year"] = {c: per_year(table[c]) for c in table} | {"Treasury bills": per_year(bills)}
    facts["volatility"] = {c: table[c].std() * np.sqrt(12) for c in table}
    facts["equal weights"] = {c: per_year(equal[c]) for c in equal}
    facts["gap"] = {"all": average(gap), "equal weights": average(equal[BUY] - equal[MOST])}
    wealth = growth(table[[BUY, "Market", MOST]].assign(**{"Treasury bills": bills}))
    facts["one dollar"] = wealth.iloc[-1].to_dict()
    for name in (BUY, MOST, "No change"):
        facts[f"alpha {name}"] = alpha(groups[name] - bills, factors[["Mkt-RF"]])
    bars = pd.DataFrame({"Return": {n: facts["per year"][n] for n in table}, "Volatility": facts["volatility"]})
    out["nsi-groups"] = {
        "type": "tabs", "title": "US shares sorted on net share issues", "source": f"{LIBRARY}, portfolios formed on net share issues (monthly) and Fama/French factors (daily), {END}",
        "note": [SORTING,
                 f"Net buyers beat the companies that issued the most by {facts['gap']['all'][0]:.1%} a year in average monthly returns (t-value {facts['gap']['all'][1]:.1f}). "
                 f"Adjusted for market risk, net buyers earned {facts[f'alpha {BUY}'][0]:.1%} a year (t-value {facts[f'alpha {BUY}'][1]:.1f}) and the heaviest issuers {facts[f'alpha {MOST}'][0]:.1%} (t-value {facts[f'alpha {MOST}'][1]:.1f}), with a beta of {facts[f'alpha {MOST}'][2]:.1f}.",
                 f"With every company at the same weight, net buyers returned {facts['equal weights'][BUY]:.1%} a year and the heaviest issuers {facts['equal weights'][MOST]:.1%}. Treasury bills returned {facts['per year']['Treasury bills']:.1%} a year."],
        "tabs": [chart("bar", "Return and volatility", "Return and volatility by net share issues", bars, digits=5, subtitle="Per year, compound return with dividends, July 1963 to December 2025"),
                 chart("line", "Value of $1", "Value of $1 by net share issues", year_ends(wealth), "price", 2, log=True, subtitle="Year-end values with dividends, from the end of June 1963, log scale")],
    }

    # 2. small and large companies
    both = french_table(french_lines("25_Portfolios_ME_NI_5x5_CSV.zip"), "Average Value Weighted Returns -- Monthly").loc["1963-07":"2025-12"] / 100

    def cells(sample):
        return pd.DataFrame({BUY: {n: per_year(sample.iloc[:, i * 7]) for i, n in enumerate(SIZES)}, MOST: {n: per_year(sample.iloc[:, i * 7 + 6]) for i, n in enumerate(SIZES)}})

    periods = {"1963 to 2025": both, "1963 to 2007": both.loc[before], "2008 to 2025": both.loc[after]}
    facts["sizes"] = {p: {n: {**cells(s).loc[n].to_dict(), "gap": average(s.iloc[:, i * 7] - s.iloc[:, i * 7 + 6])} for i, n in enumerate(SIZES)} for p, s in periods.items()}
    ts = "; ".join(f"{p} " + ", ".join(f"{facts['sizes'][p][n]['gap'][1]:.1f}" for n in SIZES) for p in periods)
    starts = {"1963 to 2025": "July 1963 to December 2025", "1963 to 2007": "July 1963 to December 2007", "2008 to 2025": "January 2008 to December 2025"}
    out["nsi-size"] = {
        "type": "tabs", "title": "Net buyers and heavy issuers among small and large companies", "source": f"{LIBRARY}, portfolios formed on size and net share issues (monthly), {END}",
        "note": ["Shares are sorted every June on market value and, separately, on net share issues, with limits from NYSE shares, so the smallest fifth holds many more companies than the largest. Each bar is one combination, weighted by market value.",
                 f"The t-values of the gaps between net buyers and the heaviest issuers, from the smallest to the largest companies: {ts}."],
        "tabs": [chart("bar", p, "Return on net buyers and heavy issuers by company size", cells(s), digits=5, subtitle=f"Compound return per year with dividends, US shares in five groups by market value, {starts[p]}") for p, s in periods.items()],
    }

    # 3. before and after the 2008 paper
    facts["gap periods"] = {"to 2007": average(gap.loc[before]), "from 2008": average(gap.loc[after]), "t of the difference": difference(gap.loc[before], gap.loc[after])}
    facts["periods"] = {p: {c: per_year(table[c].loc[s]) for c in (BUY, "Market", MOST)} for p, s in (("to 2007", before), ("from 2008", after))}
    facts["market-adjusted"] = {p: {n: alpha((groups[n] - bills).loc[s], factors[["Mkt-RF"]]) for n in (BUY, MOST)} | {"gap": alpha(gap.loc[s], factors[["Mkt-RF"]])} for p, s in (("to 2007", before), ("from 2008", after))}
    decades = pd.DataFrame({"Net buyers minus heaviest issuers": gap.groupby(gap.index.year // 10 * 10).mean() * 12})
    decades.index = [{1960: "1963-69", 2020: "2020-25"}.get(d, f"{d}s") for d in decades.index]
    facts["decades"] = decades.iloc[:, 0].to_dict()
    split = pd.DataFrame({"1963 to 2007": facts["periods"]["to 2007"], "2008 to 2025": facts["periods"]["from 2008"]})
    adjusted = pd.DataFrame({"1963 to 2007": {n: facts["market-adjusted"]["to 2007"][n][0] for n in (BUY, MOST)}, "2008 to 2025": {n: facts["market-adjusted"]["from 2008"][n][0] for n in (BUY, MOST)}})
    m = facts["market-adjusted"]
    out["nsi-time"] = {
        "type": "tabs", "title": "Net buyers and heavy issuers before and after 2008", "source": f"{LIBRARY}, portfolios formed on net share issues (monthly) and Fama/French factors (daily), {END}",
        "note": ["Jeffrey Pontiff and Artemiza Woodgate published their test of share issuance in the Journal of Finance in April 2008, so 2008 to 2025 is data their paper had not seen.",
                 f"The gap in average monthly returns was {facts['gap periods']['to 2007'][0]:.1%} a year to 2007 (t-value {facts['gap periods']['to 2007'][1]:.1f}) and {facts['gap periods']['from 2008'][0]:.1%} from 2008 (t-value {facts['gap periods']['from 2008'][1]:.1f}); the t-value of the change is {abs(facts['gap periods']['t of the difference']):.1f}.",
                 f"Adjusted for market risk, the return per year that the market doesn't explain: heaviest issuers {m['to 2007'][MOST][0]:.1%} to 2007 (t-value {m['to 2007'][MOST][1]:.1f}) and {m['from 2008'][MOST][0]:.1%} from 2008 (t-value {m['from 2008'][MOST][1]:.1f}), with a beta of {m['from 2008'][MOST][2]:.1f} from 2008; net buyers {m['to 2007'][BUY][0]:.1%} (t-value {m['to 2007'][BUY][1]:.1f}) and {m['from 2008'][BUY][0]:.1%} (t-value {m['from 2008'][BUY][1]:.1f})."],
        "tabs": [chart("bar", "Before and after", "Return before and after 2008", split, digits=5, subtitle="Compound return per year with dividends, July 1963 to December 2007 and January 2008 to December 2025"),
                 chart("bar", "Adjusted for market risk", "Return the market doesn't explain", adjusted, digits=5, subtitle="Constant of a regression of the monthly return above Treasury bills on the market, times twelve, per year"),
                 chart("bar", "By decade", "Net buyers minus the heaviest issuers by decade", decades, subtitle="Average monthly return times twelve, July 1963 to December 2025")],
    }

    # 4. what else explains it, and who the net buyers are
    sets = {"Before risk": None, "Market": ["Mkt-RF"], "Three factors": ["Mkt-RF", "SMB", "HML"], "Five factors": ["Mkt-RF", "SMB", "HML", "RMW", "CMA"], "Five and momentum": ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]}
    facts["left"] = {n: (average(gap) if c is None else alpha(gap, factors[c])[:2]) for n, c in sets.items()}
    facts["left from 2008"] = {n: (average(gap.loc[after]) if c is None else alpha(gap.loc[after], factors[c])[:2]) for n, c in sets.items()}
    fit = sm.OLS(gap, sm.add_constant(factors[sets["Five factors"]])).fit()
    facts["five-factor loadings"] = fit.params.drop("const").to_dict()
    facts["correlation"] = {c: gap.corr(factors[c]) for c in ("HML", "RMW", "CMA", "MOM")}
    facts["without 1999-2002"] = average(gap.drop(gap.loc["1999-01":"2002-12"].index))
    facts["Apr 2000 to Sep 2002"] = {c: (1 + table[c].loc["2000-04":"2002-09"]).prod() - 1 for c in (BUY, "Market", MOST)}
    facts["2022"] = {c: (1 + table[c].loc["2022"]).prod() - 1 for c in (BUY, "Market", MOST)}
    left = pd.DataFrame({"Gap per year": {n: v[0] for n, v in facts["left"].items()}})
    july = [p for p in firms.index if p.month == 7 and 1963 <= p.year <= 2025]
    value = (firms * size).loc[july]
    shares = pd.DataFrame({BUY: value[BUY] / value.sum(axis=1), MOST: value[MOST] / value.sum(axis=1)})
    shares.index = [str(p.year) for p in shares.index]
    facts["share of market value"] = shares.loc[["1963", "1982", "1985", "1990", "2000", "2007", "2015", "2024", "2025"]].to_dict()
    facts["share of companies, net buyers"] = (firms.loc[july, BUY] / firms.loc[july].sum(axis=1)).iloc[[0, 19, -1]].to_dict()
    lf = facts["left"]
    out["nsi-factors"] = {
        "type": "tabs", "title": "What the gap between net buyers and heavy issuers has in common with other factors", "source": f"{LIBRARY}, portfolios formed on net share issues (monthly), Fama/French five factors and momentum factor (daily), {END}",
        "note": ["Each bar is the constant of a regression of the monthly gap between net buyers and the heaviest issuers on the factors named, times twelve: the part of the gap those factors don't explain. The three factors are the market, size and value; the five add profitability (RMW) and investment (CMA).",
                 "t-values: " + ", ".join(f"{n.lower()} {v[1]:.1f}" for n, v in lf.items()) + f". From 2008 the five-factor gap is {facts['left from 2008']['Five factors'][0]:.1%} a year (t-value {facts['left from 2008']['Five factors'][1]:.1f}).",
                 "The share of market value is the number of firms times their average market value at the end of June, the month of the sort. It counts each group's companies, not the shares they issued or bought."],
        "tabs": [chart("bar", "What is left", "Gap per year after other factors", left, digits=5, subtitle="Net buyers minus the heaviest issuers, average monthly return times twelve, July 1963 to December 2025"),
                 chart("line", "Share of market value", "Net buyers and heavy issuers as a share of US market value", shares, digits=4, subtitle="Share of the market value of all sorted US shares, end of June, 1963 to 2025",
                       markers=[{"x": "1982", "label": "Rule 10b-18"}])],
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
