"""The charts of /articles/volatility-targeting-strategy.

Writes assets/data/article-charts/volatility-targeting-strategy.json and nothing else. The daily
returns of the US and three other stock markets and of Treasury bills come from Kenneth French's
factor files, read with the Finance Toolkit's loader:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/volatility-targeting-strategy.py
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

SLUG = "volatility-targeting-strategy"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END = "1926-08-01", "2025-12-31"
TARGET, CAP, COST, SPREAD = 0.15, 1.5, 0.001, 0.005
SOURCE = "Kenneth French Data Library, US stock market and Treasury bill returns, data to 31 December 2025"
PERIOD = "August 1926 to December 2025"
REGIONS = {"Europe": "Europe", "Japan": "Japan", "Asia Pacific ex Japan": "Asia_Pacific_ex_Japan"}
HOLD, RULE, MIX = "Market", "Volatility target", "Fixed mix"


def french(name: str) -> pd.DataFrame:
    data = obtain_fama_and_french_dataset(KEN_FRENCH_URL + name)
    return data[~data.index.duplicated()].loc[:END]


def weights(excess: pd.Series, target=TARGET, cap=CAP) -> pd.Series:
    """Money in shares per dollar: the target over last month's volatility, at most the cap."""
    month = excess.index.asfreq("M")
    volatility = excess.groupby(month).std() * 252**0.5
    scale = (target / volatility).clip(upper=cap).shift(1)
    return pd.Series(scale.reindex(month).to_numpy(), index=excess.index)


def follow(weight, excess, bills, cost=COST, spread=SPREAD) -> pd.Series:
    """Bills plus the weight times the market above bills, minus borrowing and trading costs."""
    borrowed = (weight - 1).clip(lower=0)
    return bills + weight * excess - borrowed * spread / 252 - weight.diff().abs().fillna(0) * cost


def days_per_year(returns) -> float:
    return len(returns) / (((returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1) / 365.25)


def yearly(returns) -> float:
    return (1 + returns).prod() ** (days_per_year(returns) / len(returns)) - 1


def measures(returns, bills) -> dict:
    value, excess, n = (1 + returns).cumprod(), returns - bills, days_per_year(returns) ** 0.5
    return {"return": yearly(returns), "volatility": returns.std() * n, "sharpe": excess.mean() / excess.std() * n,
            "largest fall": (value / np.maximum(value.cummax(), 1) - 1).min()}


def alpha(returns, market, bills) -> list[float]:
    """Beta, the return above what that beta earned per year, and its t-value."""
    x, y = market - bills, returns - bills
    beta, constant = np.polyfit(x, y, 1)
    rest = y - beta * x - constant
    return [beta, constant * days_per_year(returns), constant / (rest.std() / len(x) ** 0.5)]


def same_risk(returns, market, bills) -> pd.Series:
    """Market and bills in the fixed proportion that gives the same volatility as the returns."""
    share = returns.std() / market.std()
    return bills + share * (market - bills)


def chart(kind, label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def charts():
    out, facts = {}, {}
    data = french("F-F_Research_Data_Factors_daily_CSV.zip")
    all_excess, all_bills = data["Mkt-RF"], data["RF"]
    all_weight = weights(all_excess)
    weight = all_weight.loc[START:END]
    excess, bills = all_excess.loc[START:END], all_bills.loc[START:END]
    market = excess + bills
    assert not weight.isna().any() and not market.isna().any()
    rule = follow(weight, excess, bills)
    mix = same_risk(rule, market, bills)
    first = weight.groupby(weight.index.asfreq("M")).first()

    # 1. the value of 100 dollars and the fall from the peak
    value = pd.DataFrame({HOLD: market, RULE: rule, MIX: mix}).add(1).cumprod() * 100
    falls = value / value.cummax().clip(lower=100) - 1
    month = value.index.asfreq("M")
    facts["value"] = {**{n: measures(r, bills) for n, r in (("hold", market), ("rule", rule), ("mix", mix), ("gross", follow(weight, excess, bills, 0, 0)))},
                      "mix share": rule.std() / market.std(), "alpha": alpha(rule, market, bills), "average weight": weight.mean(),
                      "months borrowed": (first > 1).mean(), "months at cap": (first >= CAP - 1e-9).mean(), "lowest weight": weight.min(),
                      "turnover a year": weight.diff().abs().sum() / (len(weight) / days_per_year(weight)), "end values": value.iloc[-1].to_dict()}
    out["vtg-value"] = {
        "type": "tabs", "title": "A volatility target against holding US shares", "source": SOURCE,
        "note": [f"Each month the volatility target holds {TARGET:.0%} divided by the volatility of the market's daily returns in the month before, with at most {CAP:g} times the money in shares. Above 1 the rest is borrowed at the Treasury bill rate plus {SPREAD:.1%} a year, below 1 it sits in Treasury bills. Every dollar of shares bought or sold costs {COST:.1%}.",
                 f"The fixed mix holds {facts['value']['mix share']:.0%} in the market and the rest in Treasury bills every day, which gives it the same volatility as the volatility target, without costs.",
                 f"Measured against the market, the volatility target earned {facts['value']['alpha'][1]:.1%} a year more than its market exposure explains, with a t-value of {facts['value']['alpha'][2]:.1f}.",
                 f"A hundred dollars grew to about ${value[RULE].iloc[-1] / 1e6:.1f} million with the volatility target, ${value[HOLD].iloc[-1] / 1e6:.1f} million in the market and ${value[MIX].iloc[-1] / 1e6:.1f} million in the fixed mix. The largest fall of the fixed mix was {-facts['value']['mix']['largest fall']:.0%}.",
                 "The lines show the last day of each month. The largest falls in the text are between daily values."],
        "tabs": [chart("line", "Value of $100", "Value of $100", value.groupby(month).last(), "price", 2, subtitle=f"Dividends reinvested, logarithmic scale, end of month, {PERIOD}", log=True),
                 chart("line", "Fall from the peak", "Fall from the previous peak", falls.groupby(month).last(), subtitle=f"Share of the highest value before, end of month, {PERIOD}")],
    }

    # 2. calm and restless months: what came next
    monthly = lambda s: (1 + s).groupby(s.index.asfreq("M")).prod() - 1
    above = (monthly(market) - monthly(bills)) * 12
    volatility = all_excess.groupby(all_excess.index.asfreq("M")).std() * 252**0.5
    before = volatility.shift(1).reindex(above.index)
    after = volatility.reindex(above.index)
    fifth = pd.qcut(before, 5, labels=["Calmest", "Second", "Third", "Fourth", "Most volatile"])
    groups = pd.DataFrame({"Return above bills": above, "Volatility": after, "before": before}).groupby(fifth, observed=True).mean()
    groups["Return per unit of risk"] = groups["Return above bills"] / groups["Volatility"]
    facts["calm"] = {"groups": groups.T.to_dict(), "persistence": float(np.corrcoef(np.log(after), np.log(before))[0, 1]),
                     "halves": {name: pd.DataFrame({"r": above[a:z], "v": after[a:z]}).groupby(fifth[a:z], observed=True).mean().T.to_dict() for name, (a, z) in {"to 1986": ("1926", "1986"), "from 1987": ("1987", "2025")}.items()}}
    out["vtg-calm"] = {
        "type": "tabs", "title": "US shares after calm and after restless months", "source": SOURCE,
        "note": ["Every month from August 1926 is put in one of five equal groups by the volatility of the market's daily returns in the month before. The bars show the average of the month that followed.",
                 f"The calmest group had a volatility of {groups['before'].iloc[0]:.0%} a year in the month before and the most volatile group {groups['before'].iloc[-1]:.0%}. The correlation between the volatility of one month and the next, in logarithms, is {facts['calm']['persistence']:.2f}.",
                 "Return above bills is the average monthly return above Treasury bills times twelve."],
        "tabs": [chart("bar", "Return and risk", "Return and volatility in the month after", groups[["Return above bills", "Volatility"]], subtitle=f"Per year, by the volatility of the month before, {PERIOD}"),
                 chart("bar", "Return per unit of risk", "Return per unit of risk in the month after", groups[["Return per unit of risk"]], "ratio", subtitle=f"Return above bills divided by volatility, by the volatility of the month before, {PERIOD}")],
    }

    # 3. the risk over time and the money in shares
    rolling = pd.DataFrame({HOLD: market, RULE: rule}).rolling(252).std() * 252**0.5
    rolling = rolling.groupby(rolling.index.asfreq("M")).last().loc["1927-08":]
    per_year = pd.DataFrame({HOLD: market, RULE: rule}).groupby(market.index.year).std() * 252**0.5
    facts["risk"] = {"range": {c: [rolling[c].min(), str(rolling[c].idxmin()), rolling[c].max(), str(rolling[c].idxmax())] for c in rolling},
                     "years 10 to 20": ((per_year > 0.10) & (per_year < 0.20)).mean().to_dict(), "years above 25": (per_year > 0.25).sum().to_dict(),
                     "spread of yearly volatility": per_year.std().to_dict(), "lowest weights": first.nsmallest(5).to_dict()}
    markers = [{"x": "1932-07", "label": "1932"}, {"x": "1987-10", "label": "1987"}, {"x": "2008-10", "label": "2008"}, {"x": "2020-03", "label": "2020"}]
    out["vtg-risk"] = {
        "type": "tabs", "title": "Volatility of US shares with and without a volatility target", "source": SOURCE,
        "note": [f"Volatility is the standard deviation of daily returns over the past 252 trading days, times the square root of 252, shown at the end of each month. The target is {TARGET:.0%}.",
                 f"The money in shares is set on the first day of each month and stays the same during the month. It never goes above {CAP:g}."],
        "tabs": [chart("line", "Volatility", "Volatility over the past year", rolling, subtitle="Per year, end of month, July 1927 to December 2025", markers=markers),
                 chart("line", "Money in shares", "Money in shares per dollar with the volatility target", first.loc[START[:7]:].to_frame(RULE), "number", 3, subtitle=f"Set at the start of each month, {PERIOD}", markers=markers)],
    }

    # 4. by period, after the paper, and in other markets
    periods = {"1926-1949": ("1926-08", "1949"), "1950-1999": ("1950", "1999"), "2000-2015": ("2000", "2015"), "2016-2025": ("2016", "2025")}
    by_period, period_facts = {}, {}
    for name, (a, z) in periods.items():
        r, m, b = rule[a:z], market[a:z], bills[a:z]
        by_period[name] = {HOLD: measures(m, b)["sharpe"], RULE: measures(r, b)["sharpe"]}
        period_facts[name] = {"hold": measures(m, b), "rule": measures(r, b), "mix": yearly(same_risk(r, m, b)), "alpha": alpha(r, m, b), "average weight": weight[a:z].mean()}
    for name, (a, z) in {"to 1986": ("1926-08", "1986"), "from 1987": ("1987", "2025"), "to 2015": ("1926-08", "2015")}.items():
        r, m, b = rule[a:z], market[a:z], bills[a:z]
        period_facts[name] = {"hold": measures(m, b), "rule": measures(r, b), "mix": yearly(same_risk(r, m, b)), "alpha": alpha(r, m, b)}
    by_period = pd.DataFrame(by_period).T
    since = "1990-08-01"
    regions, falls_abroad, region_facts = {}, {}, {}
    for name in ("United States", *REGIONS):
        frame = data if name == "United States" else french(f"{REGIONS[name]}_3_Factors_Daily_CSV.zip")
        w = weights(frame["Mkt-RF"]).loc[since:]
        e, b = frame["Mkt-RF"].loc[since:], frame["RF"].loc[since:]
        r, m = follow(w, e, b), e + b
        region_facts[name] = {"hold": measures(m, b), "rule": measures(r, b), "mix": yearly(same_risk(r, m, b)), "alpha": alpha(r, m, b), "average weight": w.mean()}
        regions[name] = {HOLD: region_facts[name]["hold"]["sharpe"], RULE: region_facts[name]["rule"]["sharpe"]}
        falls_abroad[name] = {HOLD: region_facts[name]["hold"]["largest fall"], RULE: region_facts[name]["rule"]["largest fall"]}
    facts["periods"], facts["regions"] = period_facts, region_facts
    out["vtg-periods"] = {
        "type": "tabs", "title": "Return per unit of risk with and without a volatility target", "source": SOURCE.replace("US stock market", "stock market"),
        "note": ["Return per unit of risk is the average return above Treasury bills divided by the volatility, both per year (the Sharpe ratio).",
                 f"Alan Moreira and Tyler Muir's paper came out in 2016 as a working paper, so 2016 to 2025 is data their test could not use. Measured against the market, the volatility target earned {period_facts['2016-2025']['alpha'][1]:.1%} a year more than its market exposure explains in those years, with a t-value of {period_facts['2016-2025']['alpha'][2]:.1f}, against {period_facts['to 2015']['alpha'][1]:.1%} and {period_facts['to 2015']['alpha'][2]:.1f} up to 2015.",
                 "The other markets are Kenneth French's market returns in US dollars, with US Treasury bills as cash, and each target uses the volatility of its own market. The largest falls are between daily values."],
        "tabs": [chart("bar", "By period", "Return per unit of risk in the United States by period", by_period, "ratio", subtitle="Sharpe ratio per year, August 1926 to December 2025"),
                 chart("bar", "Other markets", "Return per unit of risk in four markets", pd.DataFrame(regions).T, "ratio", subtitle="Sharpe ratio per year in US dollars, August 1990 to December 2025"),
                 chart("bar", "Largest falls", "Largest fall in four markets", pd.DataFrame(falls_abroad).T, subtitle="Largest fall from a previous peak in US dollars, August 1990 to December 2025")],
    }

    # 5. the shocks that came too fast, and the rebounds that followed
    episodes = {"1929": ("1929-09-04", "1932-06-01"), "1940": ("1940-05-01", "1940-05-31"), "1987": ("1987-10-01", "1987-10-31"),
                "2008": ("2007-10-10", "2009-03-09"), "2020": ("2020-02-20", "2020-03-23"), "Rebound": ("2020-03-24", "2020-08-31")}
    shocks = pd.DataFrame({name: {HOLD: (1 + market[a:z]).prod() - 1, RULE: (1 + rule[a:z]).prod() - 1} for name, (a, z) in episodes.items()}).T
    without = {}
    for cap in (1.0, 2.0):
        w = weights(all_excess, cap=cap).loc[START:END]
        r = follow(w, excess, bills)
        without[f"cap {cap:g}"] = {**measures(r, bills), "mix": yearly(same_risk(r, market, bills)), "average weight": w.mean()}
    daily_weight = (TARGET / (all_excess.rolling(21).std() * 252**0.5)).clip(upper=CAP).shift(1).loc[START:END]
    without["daily"] = {**measures(follow(daily_weight, excess, bills), bills), "turnover a year": daily_weight.diff().abs().sum() / (len(daily_weight) / days_per_year(daily_weight))}
    facts["shocks"] = {"table": shocks.T.to_dict(), "weights": {name: [weight[a:z].iloc[0], weight[a:z].min()] for name, (a, z) in episodes.items()},
                       "worst months": {"rule": monthly(rule).nsmallest(3).to_dict(), "hold": monthly(market).nsmallest(3).to_dict()},
                       "skew": [monthly(market).skew(), monthly(rule).skew()], "variants": without}
    out["vtg-shocks"] = {
        **chart("bar", "", "The US stock market and the volatility target in six episodes", shocks), "source": SOURCE,
        "subtitle": "Return with dividends over each period, September 1929 to August 2020",
        "note": ["The bars for 1929, 2008 and 2020 run from the market's peak to its low: 4 September 1929 to 1 June 1932, 10 October 2007 to 9 March 2009 and 20 February to 23 March 2020. The rebound runs from 24 March to 31 August 2020. The bars for 1940 and 1987 are the months of May 1940 and October 1987.",
                 f"The volatility target held {facts['shocks']['weights']['1940'][0]:.1f} times its money in shares in May 1940 and {facts['shocks']['weights']['1987'][0]:.1f} times in October 1987, set by the calm month before."],
    }
    del out["vtg-shocks"]["label"]
    return out, facts


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value if isinstance(value, (str, int)) or value is None else round(float(value), 4)


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for key, entry in numbers.items():
        print(key, json.dumps(plain(entry)))
