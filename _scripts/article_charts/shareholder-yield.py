"""The charts of /articles/shareholder-yield.

Writes assets/data/article-charts/shareholder-yield.json and nothing else.

The S&P 500 members at every month-end and their daily prices come from the cache of /articles/equal-weight-vs-cap-weight
(`/root/.cache/website-tools/equal-weight`) and the Fama-French factors from `dividend-aristocrats`; the monthly returns
of SYLD, RSP and the S&P 500 total return index are in SY_CACHE/funds.pkl (fetch_funds.py). The shareholder yield (net and gross), dividend yield, buyback yield, market cap and the payout
lines of the cash flow statement of every company that was a member since 1989 come from the Toolkit and are kept in
SY_CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python /root/.cache/website-tools/shareholder-yield/fetch.py
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/shareholder-yield.py

Every year at the end of September the members of that month are sorted into fifths on the yield of their fiscal year
of the year before, as the Toolkit's get_shareholder_yield calculates it (dividends plus shares bought back minus shares
issued, over the market value at the end of the fiscal year). The Toolkit labels a fiscal year with the calendar year
that holds most of it, so a label of the year before ends by May at the latest and is reported by the end of September.
Each fifth is held, equally weighted, from October to September (the last one to 31 December 2025). The test starts in
October 2010: before that the price history of the members that later left the index is too thin, and the average of
the members with data earned far more than the equal-weight S&P 500 (see the note of the first chart).
"""

import glob
import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "shareholder-yield"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHES = Path("/root/.cache/website-tools")
SY_CACHE = Path(os.environ.get("SY_CACHE", CACHES / "shareholder-yield"))

END = "data to 31 December 2025"
SOURCE = f"S&P 500 members, financial statements, dividends and daily prices via FinancialModelingPrep; {END}"
FACTOR_SOURCE = f"{SOURCE[:-len(END) - 2]}; Kenneth French Data Library, US research factors; {END}"
START, LAST = 2010, 2025
WHOLE = ("2010-10", "2025-12")
HALVES = {"Oct 2010 to Sep 2018": ("2010-10", "2018-09"), "Oct 2018 to Dec 2025": ("2018-10", "2025-12")}
FUND_START = "2013-06"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, fmt="percent", digits=4, **extra) -> dict:
    return {
        "type": kind,
        "title": title,
        "x": [str(i) for i in frame.index],
        "format": fmt,
        "series": [{"name": c, "data": values(frame[c], digits)} for c in frame],
        **extra,
    }


def per_year(returns) -> float:
    returns = returns.dropna()
    return float((1 + returns).prod() ** (12 / len(returns)) - 1)


def t_value(returns) -> float:
    returns = returns.dropna()
    return float(returns.mean() / returns.std() * np.sqrt(len(returns)))


def month_returns(table: pd.DataFrame) -> pd.DataFrame:
    if hasattr(table.index, "to_timestamp"):
        table.index = table.index.to_timestamp()
    month_end = table.resample("ME").last()
    # a price that stays exactly the same from one month-end to the next, two or more times in a row, is a gap in the data
    same = month_end.diff() == 0
    stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
    returns = month_end.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False))
    returns = returns.mask((returns > 3) | (returns < -0.95))
    returns.index = returns.index.to_period("M")
    return returns


def load():
    members = json.loads((CACHES / "equal-weight" / "members.json").read_text())
    files = sorted(glob.glob(str(CACHES / "equal-weight" / "prices_*.pkl")))
    adjusted = pd.concat([pd.read_pickle(p)["Close"] for p in files], axis=1)
    adjusted = adjusted.loc[:, ~adjusted.columns.duplicated()]
    returns = month_returns(adjusted).loc[:"2025-12"]

    parts = {k: [] for k in ["sy", "gross", "dy", "by", "mcap"]}
    flows = []
    for path in sorted(glob.glob(str(SY_CACHE / "s" / "s_*.pkl"))):
        data = pd.read_pickle(path)
        for k in parts:
            parts[k].append(data[k])
        flows.append(data["cf"])
    yields = {k: pd.concat(v).pipe(lambda d: d[~d.index.duplicated()]) for k, v in parts.items()}
    cf = pd.concat(flows)
    cf = cf[~cf.index.duplicated()]
    cf.columns = pd.PeriodIndex(cf.columns.astype(str), freq="Y")
    item = lambda name: cf.xs(name, level=1).reindex_like(yields["sy"])
    # Mebane Faber's version also counts the debt paid down: net debt issued, with the sign turned, over market value
    yields["faber"] = yields["sy"] + (-item("Net Debt Issued") / yields["mcap"])
    # unreliable years: the dividends in the cash flow statement are far from the dividend yield times the market value,
    # which points to a wrong share count in the market value, or both buyback lines are missing
    check = (-item("Common Dividends Paid") / yields["mcap"]) / yields["dy"]
    unreliable = ((yields["dy"] > 0.002) & ((check < 0.5) | (check > 2))) | (item("Common Stock Purchased").isna() & item("Common Stock Issued").isna())

    factors = pd.read_pickle(CACHES / "dividend-aristocrats" / "factors.pkl").loc[:"2025-12"]
    factors.index = pd.PeriodIndex(factors.index.astype(str), freq="M")
    funds = pd.read_pickle(SY_CACHE / "funds.pkl")
    return {"members": members, "returns": returns, "yields": yields, "unreliable": unreliable, "factors": factors, "funds": funds}


def backtest(data, month=9, keys=("sy", "dy", "by", "gross", "faber")):
    yields, returns, unreliable = data["yields"], data["returns"], data["unreliable"]
    groups = {k: {} for k in keys}
    average, by_value, average_by_value, turnover, coverage, medians = {}, {}, {}, [], {}, {}
    previous = set()
    for year in range(START, LAST + 1):
        formed = pd.Period(f"{year}-{month:02d}", "M")
        label = pd.Period(str(year - 1), "Y")
        hold = returns.loc[formed + 1:formed + 12]
        names = data["members"][str(formed)]
        sy = yields["sy"][label] if label in yields["sy"].columns else pd.Series(dtype=float)
        bad = unreliable[label] if label in unreliable.columns else pd.Series(dtype=bool)
        eligible = [t for t in names if t in returns.columns and pd.notna(returns.at[formed, t]) and pd.notna(sy.get(t)) and not bool(bad.get(t, True))]
        coverage[year] = (len(eligible), len(names))
        average[year] = hold[eligible].mean(axis=1)
        weights = yields["mcap"].loc[eligible, label].clip(lower=0)
        average_by_value[year] = (hold[eligible] * weights).sum(axis=1) / (hold[eligible].notna() * weights).sum(axis=1)
        for k in keys:
            score = yields[k].loc[eligible, label].dropna()
            fifth = pd.qcut(score.rank(method="first"), 5, labels=False)
            groups[k][year] = pd.DataFrame({f"Q{i + 1}": hold[fifth[fifth == i].index].mean(axis=1) for i in range(5)})
            if k == "sy":
                top = list(fifth[fifth == 4].index)
                turnover.append(len(set(top) - previous) / len(top))
                previous = set(top)
                medians[year] = [float(score[fifth == i].median()) for i in range(5)]
                w = weights.reindex(top)
                by_value[year] = (hold[top] * w).sum(axis=1) / (hold[top].notna() * w).sum(axis=1)
    join = lambda d: pd.concat(d.values())
    return {
        "groups": {k: join(v) for k, v in groups.items()}, "average": join(average), "by value": join(by_value),
        "average by value": join(average_by_value), "turnover": float(np.mean(turnover[1:])), "coverage": coverage, "medians": medians,
    }


def main() -> None:
    data = load()
    test = backtest(data)
    g, average = test["groups"], test["average"]
    out, facts = {}, {}
    a, b = WHOLE

    # 1. value of $1 in the best fifth on shareholder yield and on dividend yield and in the average member; return per year by fifth
    frame = pd.DataFrame({"Highest fifth on shareholder yield": g["sy"]["Q5"], "Highest fifth on dividend yield": g["dy"]["Q5"], "Average member": average}).loc[a:b]
    wealth = (1 + frame).cumprod()
    wealth = pd.concat([pd.DataFrame(1.0, index=[wealth.index[0] - 1], columns=wealth.columns), wealth])
    wealth.index = [str(m) for m in wealth.index]
    fifths = pd.DataFrame({"Shareholder yield": [per_year(g["sy"][f"Q{i}"].loc[a:b]) for i in range(1, 6)]},
                          index=["Lowest fifth", "Second", "Middle", "Fourth", "Highest fifth"])
    fifths["Average member"] = per_year(average.loc[a:b])
    covered = test["coverage"]
    out["shy-growth"] = {
        "type": "tabs",
        "title": "S&P 500 members sorted on shareholder yield and on dividend yield",
        "subtitle": "equally weighted, sorted every September, October 2010 to December 2025",
        "source": SOURCE,
        "note": [
            "At the end of every September the members of the S&P 500 are sorted into fifths on the shareholder yield of "
            "their fiscal year before: dividends plus the shares bought back minus the shares issued, over the market value "
            "at the end of that fiscal year. The highest fifth on dividend yield is sorted the same way on the dividend yield "
            "alone. Each fifth is held for twelve months with every company at the same weight, and the average member is "
            "every member with a yield and a price. Returns include dividends and are before costs.",
            f"The members that later left the index are included where the data reaches back: {covered[2010][0]} of "
            f"{covered[2010][1]} members in 2010, {covered[2015][0]} in 2015 and {covered[2025][0]} of {covered[2025][1]} in 2025. "
            "The test starts in 2010 because before that the members with data are mostly the ones that survived: from "
            "1991 to 2003 their average earned 14.8% a year against 8.2% for the S&P 500.",
        ],
        "tabs": [
            {**chart("line", "Value of $1", wealth, fmt="usd", digits=3), "label": "Value of $1",
             "subtitle": "value of $1 invested at the end of September 2010, equally weighted"},
            {**chart("bar", "Return per year by fifth on shareholder yield", fifths), "cards": False, "label": "By fifth",
             "subtitle": "return per year, equally weighted, October 2010 to December 2025"},
        ],
    }
    facts["value of $1 sy / dy / average"] = [round(float(wealth.iloc[-1, i]), 2) for i in range(3)]
    facts["per year sy fifths"] = [round(v * 100, 1) for v in fifths["Shareholder yield"]]
    facts["per year average / top dy"] = [round(per_year(average.loc[a:b]) * 100, 1), round(per_year(g["dy"]["Q5"].loc[a:b]) * 100, 1)]
    facts["t top sy - average / top sy - top dy / bottom sy - average"] = [round(t_value((g["sy"].Q5 - average).loc[a:b]), 1),
                                                                            round(t_value((g["sy"].Q5 - g["dy"].Q5).loc[a:b]), 1),
                                                                            round(t_value((g["sy"].Q1 - average).loc[a:b]), 1)]
    facts["coverage"] = {str(y): covered[y] for y in covered}
    facts["median yield per fifth 2010 / 2025"] = [[round(v * 100, 1) for v in test["medians"][y]] for y in (2010, 2025)]

    # 2. each part of the payout: highest fifth minus the average member, and lowest fifth minus the average member
    measures = {"Dividend yield": "dy", "Buyback yield": "by", "Shareholder yield": "sy", "Gross payout yield": "gross"}
    parts = pd.DataFrame({
        "Highest fifth minus average member": [per_year(g[k]["Q5"].loc[a:b]) - per_year(average.loc[a:b]) for k in measures.values()],
        "Lowest fifth minus average member": [None if k == "dy" else per_year(g[k]["Q1"].loc[a:b]) - per_year(average.loc[a:b]) for k in measures.values()],
    }, index=list(measures))
    out["shy-parts"] = {
        **chart("bar", "Highest and lowest fifth of the S&P 500 minus the average member, by measure of the payout", parts),
        "cards": False,
        "subtitle": "return per year, equally weighted, sorted every September, October 2010 to December 2025",
        "source": SOURCE,
        "note": [
            "Dividend yield: the dividends per share of the fiscal year over the share price at its end. Buyback yield: the "
            "shares bought back minus the shares issued in the cash flow statement, over the market value. Shareholder yield: "
            "the two added. Gross payout yield: dividends plus every share bought back, without subtracting the shares issued. "
            "The lowest fifth on dividend yield is left out, as about a fifth of the members pay no dividend and tie at zero.",
            "Month by month, the highest fifth on shareholder yield minus the average member has a t-value of "
            f"{facts['t top sy - average / top sy - top dy / bottom sy - average'][0]}, the highest fifth on shareholder yield "
            f"minus the highest fifth on dividend yield {facts['t top sy - average / top sy - top dy / bottom sy - average'][1]} "
            f"and the lowest fifth on shareholder yield minus the average member {facts['t top sy - average / top sy - top dy / bottom sy - average'][2]}.",
        ],
    }
    facts["parts"] = (parts * 100).round(1).to_dict()

    # 3. factor exposures of the highest fifth on shareholder yield minus the average member
    names = {"Mkt-RF": "Market", "SMB": "Small companies", "HML": "Value", "RMW": "Profitability", "CMA": "Low investment", "MOM": "Momentum"}
    spread = (g["sy"]["Q5"] - average).loc[a:b]
    X = sm.add_constant(data["factors"].loc[a:b, list(names)])
    model = sm.OLS(spread.loc[X.index], X).fit()
    conf = model.conf_int()
    out["shy-factors"] = {
        "type": "coef",
        "title": "Exposure of the highest fifth on shareholder yield, minus the average member, to the Fama-French factors and momentum",
        "subtitle": "coefficients of a regression of the monthly difference on six factors, October 2010 to December 2025, with 95% confidence intervals",
        "source": FACTOR_SOURCE,
        "x": list(names.values()),
        "coef": [round(float(model.params[k]), 3) for k in names],
        "low": [round(float(conf.loc[k, 0]), 3) for k in names],
        "high": [round(float(conf.loc[k, 1]), 3) for k in names],
        "p": [round(float(model.pvalues[k]), 4) for k in names],
        "note": [
            "The difference between the highest fifth and the average member is a long-short return, so a coefficient of "
            "zero on the market means the fifth moved with the average member. The other factors are long-short returns "
            "too: a positive coefficient means the fifth leaned towards small companies, cheap ones (value), profitable "
            "ones, companies that invest little or recent winners.",
            f"What is left after the factors, the alpha, is {model.params['const'] * 12 * 100:.1f}% a year (t-value "
            f"{model.tvalues['const']:.1f}). The six factors explain {model.rsquared * 100:.0f}% of the monthly differences.",
        ],
    }
    facts["factors"] = {k: [round(float(model.params[k]), 2), round(float(model.tvalues[k]), 1)] for k in model.params.index}
    facts["alpha per year"] = round(float(model.params["const"]) * 1200, 1)
    others = {}
    for name, y in {"top sy - top dy": g["sy"].Q5 - g["dy"].Q5, "bottom sy - average": g["sy"].Q1 - average, "top dy - average": g["dy"].Q5 - average}.items():
        m = sm.OLS(y.loc[a:b].loc[X.index], X).fit()
        others[name] = {"alpha": [round(float(m.params["const"]) * 1200, 1), round(float(m.tvalues["const"]), 1)],
                        **{k: round(float(m.params[k]), 2) for k in names}}
    facts["other regressions"] = others

    # 4. checks: the lead of the highest fifth over the average member, and the fund that follows the idea
    june = backtest(data, month=6, keys=("sy",))
    lead = lambda t, avg, x=a, y=b: per_year(t.loc[x:y]) - per_year(avg.loc[x:y])
    costs = 2 * 0.005 * test["turnover"]
    checks = {
        "As tested": lead(g["sy"].Q5, average),
        "First half, 2010 to 2018": lead(g["sy"].Q5, average, *HALVES["Oct 2010 to Sep 2018"]),
        "Second half, 2018 to 2025": lead(g["sy"].Q5, average, *HALVES["Oct 2018 to Dec 2025"]),
        "Sorted in June": lead(june["groups"]["sy"].Q5, june["average"], "2010-07", b),
        "After 0.5% costs per trade": lead(g["sy"].Q5, average) - costs,
        "Weighted by market value": lead(test["by value"], test["average by value"]),
        "Debt paid down counted too": lead(g["faber"].Q5, average),
    }
    checks = pd.DataFrame({"Highest fifth minus average member": checks})
    funds = data["funds"].loc[FUND_START:b].rename(columns={"SYLD": "Cambria Shareholder Yield ETF", "RSP": "Equal-weight S&P 500 fund", "^SP500TR": "S&P 500"})
    fund_wealth = (1 + funds).cumprod()
    fund_wealth = pd.concat([pd.DataFrame(1.0, index=[fund_wealth.index[0] - 1], columns=fund_wealth.columns), fund_wealth])
    fund_wealth.index = [str(m) for m in fund_wealth.index]
    out["shy-checks"] = {
        "type": "tabs",
        "title": "Checks of the shareholder yield test",
        "subtitle": "return per year, October 2010 to December 2025 unless stated",
        "source": SOURCE,
        "note": [
            "As tested: equally weighted, sorted at the end of every September. The halves split the test at the end of "
            "September 2018. Sorted in June: formed at the end of every June from 2010 instead. After costs: 0.5% for every "
            f"sale and purchase of the companies replaced each year, about {test['turnover'] * 100:.0f}% of the fifth. "
            "Weighted by market value: the highest fifth and the average member both weighted by market value. Debt paid "
            "down counted too: the shareholder yield plus the debt repaid minus the debt raised, over the market value.",
            "The Cambria Shareholder Yield ETF (SYLD) started on 14 May 2013. It holds about 100 US companies with equal "
            "weights, picked on dividends, buybacks and debt paid down, and its returns are after its fee of 0.59% a year. "
            "The two other funds are the Invesco S&P 500 Equal Weight ETF (RSP) and the S&P 500 total return index.",
        ],
        "tabs": [
            {**chart("hbar", "Highest fifth on shareholder yield minus the average member", checks), "label": "Checks",
             "subtitle": "return per year, October 2010 to December 2025 unless stated"},
            {**chart("line", "Value of $1", fund_wealth, fmt="usd", digits=3), "label": "The fund",
             "subtitle": "value of $1 invested at the end of May 2013, monthly, to December 2025"},
        ],
    }
    facts["checks"] = (checks.iloc[:, 0] * 100).round(1).to_dict()
    facts["turnover"] = round(test["turnover"] * 100)
    facts["by value top / average"] = [round(per_year(test["by value"].loc[a:b]) * 100, 1), round(per_year(test["average by value"].loc[a:b]) * 100, 1)]
    facts["faber top"] = round(per_year(g["faber"].Q5.loc[a:b]) * 100, 1)
    facts["backtest Jun 2013 to Dec 2025 top / faber top / average"] = [round(per_year(g[k].Q5.loc[FUND_START:b]) * 100, 1) for k in ("sy", "faber")] + [round(per_year(average.loc[FUND_START:b]) * 100, 1)]
    facts["funds Jun 2013 to Dec 2025 per year"] = {k: round(per_year(funds[k]) * 100, 1) for k in funds}
    facts["funds value of $1"] = {k: round(float(fund_wealth[k].iloc[-1]), 2) for k in fund_wealth}
    for name, (x, y) in {"pandemic": ("2020-01", "2020-03"), "2022": ("2022-01", "2022-09")}.items():
        total = lambda r: round(float((1 + r.loc[x:y]).prod() - 1) * 100)
        facts[f"fall {name} top sy / bottom sy / average"] = [total(g["sy"].Q5), total(g["sy"].Q1), total(average)]

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    order = ["shy-growth", "shy-parts", "shy-factors", "shy-checks"]
    OUTPUT.write_text(json.dumps({"charts": {k: out[k] for k in order}}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
