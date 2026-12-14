"""The charts of /articles/factor-crowding.

Writes assets/data/article-charts/factor-crowding.json and nothing else. Kenneth French's factors
and portfolios (daily) come through the Finance Toolkit without a key:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/factor-crowding.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "factor-crowding"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
LIBRARY = "Kenneth French Data Library"
END = "data to 31 December 2025"
NAMES = {"HML": "Value", "Mom": "Momentum", "RMW": "Profitability", "CMA": "Investment"}
# the month in which the paper that made the factor known appeared
PUBLISHED = {"Size": "1981-03", "Value": "1992-06", "Momentum": "1993-03", "Investment": "2008-08", "Profitability": "2013-04"}
REGIONS = ("Europe", "Japan", "Asia_Pacific_ex_Japan")
FIFTHS = ["Lowest", "Second", "Middle", "Fourth", "Highest"]


def french(file: str) -> pd.DataFrame:
    data = obtain_fama_and_french_dataset(KEN_FRENCH_URL + file)
    return data[~data.index.duplicated(keep="first")].loc[:"2025-12-31"]


def compound(daily, freq: str):
    if freq == "W":
        return (1 + daily).groupby(daily.index.to_timestamp().to_period("W-FRI")).prod() - 1
    return (1 + daily).groupby(daily.index.asfreq("M")).prod() - 1


def average(returns) -> list:
    return [returns.mean() * 12, returns.mean() / returns.std() * np.sqrt(len(returns))]


def difference(a, b) -> float:
    return float((a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b)))


def chart(kind, label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    out = {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
           "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}
    if not label:
        del out["label"]
    return out


def comovement(portfolios, controls) -> pd.Series:
    """Average correlation of weekly returns over 52 weeks among the five size groups of the top
    fifth and among those of the bottom fifth, after removing the control factors."""
    weekly = compound(portfolios, "W")
    factors = controls.loc[weekly.index]
    weeks = weekly.index
    result = {}
    for end in range(52, len(weeks) + 1):
        month = weeks[end - 1].end_time.to_period("M")
        if end < len(weeks) and weeks[end].end_time.to_period("M") == month:
            continue
        x = np.column_stack([np.ones(52), factors.values[end - 52 : end]])
        sides = []
        for column in (0, 4):
            y = weekly.iloc[end - 52 : end, [size * 5 + column for size in range(5)]].fillna(0).values
            rest = y - x @ np.linalg.lstsq(x, y, rcond=None)[0]
            sides.append(np.corrcoef(rest.T)[np.triu_indices(5, 1)].mean())
        result[month] = np.mean(sides)
    series = pd.Series(result)
    series.index = pd.PeriodIndex(series.index, freq="M")
    return series.loc[:"2025-12"]


def newey_west(y, x, lags) -> pd.Series:
    data = pd.concat([y.rename("y"), x], axis=1).sort_index().astype(float).dropna()
    z = data.iloc[:, 1:]
    return sm.OLS(data["y"], sm.add_constant((z - z.mean()) / z.std())).fit(cov_type="HAC", cov_kwds={"maxlags": lags}).tvalues


def charts():
    out, facts = {}, {}
    five = french("F-F_Research_Data_5_Factors_2x3_daily_CSV.zip")
    three = french("F-F_Research_Data_Factors_daily_CSV.zip")
    momentum = french("F-F_Momentum_Factor_daily_CSV.zip")["Mom"]
    daily = five.join(momentum)[list(NAMES)].rename(columns=NAMES)
    market = five["Mkt-RF"] + five["RF"]

    # 1. August 2007
    mix = daily.mean(axis=1)
    usual = mix.loc["2006-08-07":"2007-08-06"].std()
    august = pd.DataFrame({"Average of four factors": mix, "US stock market": market}).loc["2007-08-06":"2007-08-31"]
    path = pd.concat([pd.DataFrame(0.0, index=[pd.Period("2007-08-03", "D")], columns=august.columns), (1 + august).cumprod() - 1])
    path.index = [f"{p.day} Aug" for p in path.index]
    three_days = (1 + daily.loc["2007-08-07":"2007-08-09"]).prod() - 1
    split = pd.DataFrame({"7 to 9 August": three_days, "10 August": daily.loc["2007-08-10"]})
    rolling3 = (1 + mix).rolling(3).apply(np.prod, raw=True) - 1
    facts["august"] = {"mix 7-9": (1 + mix.loc["2007-08-07":"2007-08-09"]).prod() - 1, "market 7-9": (1 + market.loc["2007-08-07":"2007-08-09"]).prod() - 1,
                       "by day": {str(k): [v, v / usual, market[k]] for k, v in mix.loc["2007-08-06":"2007-08-13"].items()}, "usual day": usual,
                       "rank of 3 days since 1963": int((rolling3 < rolling3["2007-08-09"]).sum()) + 1, "month": path.iloc[-1].to_dict(),
                       "last larger loss": [str(rolling3.loc[:"2007-08-08"][rolling3.loc[:"2007-08-08"] < rolling3["2007-08-09"]].index[-1]), [str(i) for i in rolling3.loc["2007-08-10":][rolling3.loc["2007-08-10":] < rolling3["2007-08-09"]].index[:1]]]}
    out["crw-august"] = {
        "type": "tabs", "title": "US factor returns in August 2007", "source": f"{LIBRARY}, Fama/French five factors and momentum factor (daily)",
        "note": ["Each factor buys one group of US shares and sells the opposite group for the same amount: cheap minus expensive (value), past winners minus past losers (momentum), profitable minus unprofitable and slow minus fast growing companies (investment). Returns are before costs and without borrowed money.",
                 f"The average of the four moved by {usual:.2%} on a usual day in the year before (standard deviation). The profitability and investment factors were published years later, so the average describes shares that many models liked, and no fund held exactly this mix."],
        "tabs": [chart("line", "The month", "Four factors and the US stock market in August 2007", path, digits=5, subtitle="Cumulative return from the close of 3 August to 31 August 2007"),
                 chart("bar", "By factor", "Four US factors in the week of 6 August 2007", split, digits=5, subtitle="Return over three days, 7 to 9 August 2007, and on 10 August 2007")],
    }

    # 2. before and after publication
    old = compound(three[["SMB", "HML"]].join(momentum), "M").loc["1963-07":]
    new = compound(five[["RMW", "CMA"]], "M")
    factors = pd.DataFrame({"Size": old["SMB"], "Value": old["HML"], "Momentum": old["Mom"], "Investment": new["CMA"], "Profitability": new["RMW"]})
    rows, facts["published"] = {}, {}
    for name, month in PUBLISHED.items():
        before, after = factors[name].loc[:month], factors[name].loc[pd.Period(month) + 1 :]
        rows[f"{name} ({month[:4]})"] = {"Before publication": before.mean() * 12, "After publication": after.mean() * 12}
        facts["published"][name] = {"before": average(before), "after": average(after), "t of the difference": difference(before, after)}
    table = pd.DataFrame(rows).T
    facts["published"]["average"] = [table.iloc[:, 0].mean(), table.iloc[:, 1].mean(), table.iloc[:, 1].mean() / table.iloc[:, 0].mean() - 1]
    ts = "; ".join(f"{n} {f['before'][1]:.1f} and {round(f['after'][1], 1) + 0.0:.1f}" for n, f in facts["published"].items() if n != "average")
    out["crw-published"] = {
        **chart("bar", "", "Five US factors before and after publication", table), "subtitle": "Average monthly return times twelve, July 1963 to December 2025, with the year of publication",
        "source": f"{LIBRARY}, Fama/French factors and momentum factor (daily), {END}",
        "note": ["Publication is the month of the paper that made the factor known: Banz for size (March 1981), Fama and French for value (June 1992), Jegadeesh and Titman for momentum (March 1993), Cooper, Gulen and Schill for investment (August 2008) and Novy-Marx for profitability (April 2013). Returns are before costs.",
                 f"The t-values before and after publication are: {ts}."],
    }

    # 3. the same factor in four markets
    world = {"US": daily}
    for region in REGIONS:
        frame = french(f"{region}_5_Factors_Daily_CSV.zip")[["HML", "RMW", "CMA"]].join(french(f"{region}_MOM_Factor_Daily_CSV.zip").iloc[:, 0].rename("Mom"))
        world[region] = frame.rename(columns=NAMES)
    world = {r: compound(f, "M").loc["1990-11":] for r, f in world.items()}
    pairs = np.triu_indices(4, 1)
    halves = {"1990 to 2008": slice("1990-11", "2008-05"), "2008 to 2025": slice("2008-06", "2025-12")}
    rows, rolling, facts["regions"] = {}, {}, {}
    for name in NAMES.values():
        sample = pd.DataFrame({r: f[name] for r, f in world.items()})
        rows[name] = {h: sample.loc[s].corr().values[pairs].mean() for h, s in halves.items()}
        if name == "Momentum":
            later = sample.loc["2008-06":]
            facts["momentum 2009"] = {"per market": ((1 + later.loc["2009"]).prod() - 1).to_dict(), "correlation without 2009": later[later.index.year != 2009].corr().values[pairs].mean()}
        rolling[name] = pd.Series({sample.index[i]: sample.iloc[i - 59 : i + 1].corr().values[pairs].mean() for i in range(59, len(sample))})
        facts["regions"][name] = {h: {"correlation": rows[name][h], "volatility saved by spreading": 1 - sample.loc[s].mean(axis=1).std() / sample.loc[s].std().mean()} for h, s in halves.items()}
        facts["regions"][name]["months in half"] = [len(sample.loc[s]) for s in halves.values()]
    monthly = compound(daily, "M")
    facts["mix of four US factors"] = {h: {"volatility saved": 1 - monthly.loc[s].mean(axis=1).std() / monthly.loc[s].std().mean(), "correlation": monthly.loc[s].corr().values[pairs].mean()} for h, s in {**halves, "1963 to 1990": slice("1963-07", "1990-10")}.items()}
    lines = pd.DataFrame(rolling)[["Momentum", "Value"]]
    facts["rolling"] = {n: [str(lines[n].idxmin()), lines[n].min(), str(lines[n].idxmax()), lines[n].max(), lines[n].iloc[-1]] for n in lines}
    out["crw-regions"] = {
        "type": "tabs", "title": "Correlation of the same factor in four markets", "source": f"{LIBRARY}, factors of the US, Europe, Japan and Asia Pacific ex Japan (daily), {END}",
        "note": ["The average of the six correlations between the United States, Europe, Japan and the rest of developed Asia, from monthly returns in dollars. 0 means that the markets moved separately and 1 that they moved together. The two periods are equally long: November 1990 to May 2008 and June 2008 to December 2025.", f"Without 2009 the correlation of momentum in the second period is {facts['momentum 2009']['correlation without 2009']:.2f}."],
        "tabs": [chart("bar", "Two halves", "Correlation of each factor between four markets", pd.DataFrame(rows).T, "ratio", 3, subtitle="Average correlation of monthly returns, November 1990 to May 2008 and June 2008 to December 2025"),
                 chart("line", "Over time", "Correlation of momentum and value between four markets", lines, "ratio", 3, subtitle="Average correlation over the past 60 months, October 1995 to December 2025")],
    }

    # 4. how closely the shares in a factor move together
    weekly = compound(three, "W")
    winners = comovement(french("25_Portfolios_ME_Prior_12_2_Daily_CSV.zip"), weekly[["Mkt-RF", "SMB", "HML"]])
    cheap = comovement(french("25_Portfolios_5x5_Daily_CSV.zip"), weekly[["Mkt-RF", "SMB"]])
    shown = winners.loc["1963-07":]
    facts["measure"] = {"average": shown.mean(), "median": shown.median(), "July 2007": shown["2007-07"], "rank July 2007": (shown < shown["2007-07"]).mean(), "before 2007-07 percentile": (winners.loc[:"2007-06"] < winners["2007-07"]).mean(),
                        "highest": [[str(k), v] for k, v in shown.nlargest(12).items()], "lowest": [str(shown.idxmin()), shown.min()], "1990s": shown.loc["1990":"1999"].mean(), "2000-2025": shown.loc["2000":].mean(),
                        "December 2025": shown.iloc[-1], "by year": shown.groupby(shown.index.year).mean().round(2).to_dict()}
    out["crw-measure"] = {
        **chart("line", "", "How closely US momentum shares move together", pd.DataFrame({"Co-movement": shown}), "ratio", 3, area=True), "subtitle": "Average correlation of weekly returns over the past year, after market, size and value, July 1963 to December 2025",
        "source": f"{LIBRARY}, 25 portfolios formed on size and prior return and Fama/French three factors (daily), {END}",
        "note": ["Kenneth French splits past winners and past losers into five groups by company size. The line is the average correlation among the five winner groups and among the five loser groups, over 52 weeks, after a regression on the market, size and value factors. It is a simpler version of the measure of Lou and Polk, who use the correlations between individual shares.",
                 f"The average is {shown.mean():.2f}. The highest reading is {shown.max():.2f} ({shown.idxmax().strftime('%B %Y')}) and the lowest {shown.min():.2f} ({shown.idxmin().strftime('%B %Y')})."],
    }

    # 5. what came after
    returns = {"Momentum": (winners, compound(momentum, "M")), "Value": (cheap, compound(three["HML"], "M"))}
    volatility = three["Mkt-RF"].rolling(252).std().groupby(three.index.asfreq("M")).last() * np.sqrt(252)
    past_market = compound(three["Mkt-RF"], "M").rolling(24).mean()
    buckets, realtime, facts["after"] = {}, {}, {}
    for name, (measure, factor) in returns.items():
        later = (factor.rolling(12).mean() * 12).shift(-12).rename("later")
        data = pd.concat([measure.rename("measure"), later], axis=1).sort_index().loc["1963-07":].astype(float).dropna()
        data["fifth"] = pd.qcut(data["measure"], 5, labels=FIFTHS)
        buckets[name] = data.groupby("fifth", observed=True)["later"].mean()
        rank = measure.expanding(240).apply(lambda v: (v[:-1] < v[-1]).mean(), raw=True).dropna()
        following = pd.concat([rank.rename("rank"), factor.shift(-1).rename("next")], axis=1).sort_index().loc["1963-07":].astype(float).dropna()
        high = following["rank"] >= 0.8
        realtime[name] = {"After a reading in the highest fifth": following["next"][high].mean() * 12, "After any other reading": following["next"][~high].mean() * 12}
        window = measure.rolling(241).apply(lambda v: (v[:-1] < v[-1]).mean(), raw=True).dropna().rename("rank")
        recent = pd.concat([window, factor.shift(-1).rename("next")], axis=1).sort_index().loc["1963-07":].astype(float).dropna()
        top = recent["rank"] >= 0.8
        twenty = [recent["next"][top].mean() * 12, recent["next"][~top].mean() * 12, difference(recent["next"][~top], recent["next"][top])]
        calm = data.drop(data.loc["1999-01":"2002-12"].index.union(data.loc["2008-01":"2009-12"].index))
        calm["fifth"] = pd.qcut(calm["measure"], 5, labels=FIFTHS)
        controls = pd.concat([measure.rename("measure"), volatility.rename("volatility"), past_market.rename("market")], axis=1)
        facts["after"][name] = {"fifths": buckets[name].to_dict(), "t": newey_west(data["later"], data["measure"], 12)["measure"], "t with volatility and past market": newey_west(data["later"], controls, 12).to_dict(),
                                "real time": realtime[name], "months high": int(high.sum()), "months": len(high), "t real time": difference(following["next"][~high], following["next"][high]),
                                "without 1999-2002 and 2008-09": calm.groupby("fifth", observed=True)["later"].mean().to_dict(), "correlation with volatility": measure.loc["1963-07":].corr(volatility.loc["1963-07":]),
                                "volatility by fifth": volatility.reindex(data.index).groupby(data["fifth"], observed=True).mean().to_dict(), "real time, last 20 years only": twenty}
    a, b = facts["after"]["Momentum"], facts["after"]["Value"]
    out["crw-after"] = {
        "type": "tabs", "title": "Factor returns after low and high co-movement", "source": f"{LIBRARY}, 25 portfolios formed on size and prior return and on size and book-to-market, and Fama/French factors (daily), {END}",
        "note": ["The months are split into five groups by how closely the shares in the factor moved together over the past year. For value the correlation is measured after the market and the size factor only, because the value factor itself would remove nearly all of it.",
                 f"The t-value of the link with the next twelve months, corrected for overlapping periods, is {a['t']:.1f} for momentum and {b['t']:.1f} for value. With market volatility and the market return of the past two years next to it, it is {a['t with volatility and past market']['measure']:.1f} for momentum.",
                 f"In the second tab a reading counts as high when it is above 80% of all earlier readings since 1927. That was the case in {a['months high']} of {a['months']} months for momentum and {b['months high']} for value. The t-value of the difference is {a['t real time']:.1f} for momentum and {abs(b['t real time']):.1f} for value. When the reading is only compared with the twenty years before it, momentum earned {a['real time, last 20 years only'][0]:.1%} a year after high readings and {a['real time, last 20 years only'][1]:.1%} after the others (t-value {a['real time, last 20 years only'][2]:.1f})."],
        "tabs": [chart("bar", "With hindsight", "US factor returns in the year after low and high co-movement", pd.DataFrame(buckets), subtitle="Average return per year over the next twelve months, measured from July 1963 to December 2024"),
                 chart("bar", "At the time", "US factor returns in the month after a high reading", pd.DataFrame(realtime).T, subtitle="Average return in the next month times twelve, July 1963 to December 2025")],
    }
    facts["volatility Jul 2007"] = float(volatility["2007-07"])
    return out, facts


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value if isinstance(value, (str, int)) or value is None else round(float(value), 5)


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for key, entry in numbers.items():
        print(key, json.dumps(plain(entry)))
