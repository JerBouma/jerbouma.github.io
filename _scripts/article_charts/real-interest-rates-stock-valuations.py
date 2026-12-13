"""The charts of /articles/real-interest-rates-stock-valuations.

Writes assets/data/article-charts/real-interest-rates-stock-valuations.json and nothing else. Needs a
free FRED key in FRED_API_KEY for the Cleveland Fed's inflation expectations; the rest works without one.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/real-interest-rates-stock-valuations.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "real-interest-rates-stock-valuations"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SHILLER = "Robert Shiller, US stock market data"
END = "data to 31 December 2025"
COUNTRIES = ["Australia", "Belgium", "Denmark", "Finland", "France", "Germany", "Italy", "Japan", "Netherlands", "Norway", "Portugal", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States"]


def values(series, digits: int = 5) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def line(label, title, frame, fmt, digits=5, **extra) -> dict:
    return {"type": "line", "label": label, "title": title, "x": list(frame.index), "format": fmt, "series": [{"name": c, "data": values(frame[c], digits)} for c in frame], **extra}


def corr(a, b, start, end) -> float:
    return float(pd.concat([a, b], axis=1).loc[start:end].dropna().corr().iloc[0, 1])


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8)
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)
    cape, log_cape = shiller["CAPE"], np.log(shiller["CAPE"])
    cpi, bond = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
    dividend_yield = shiller["Dividend"] / shiller["Price"]
    inflation = cpi / cpi.shift(12) - 1

    expected = economics.get_model_inflation_expectations(maturity_years=[10])["10Y"].astype(float)
    expected.index = expected.index.astype(str)
    linked = economics.get_real_yield_curve("United States")["United States"]["10Y"].astype(float).dropna()
    linked = linked.groupby(linked.index.astype(str).str[:7]).mean()

    modelled = (bond - expected).dropna()
    past_ten = bond - ((cpi / cpi.shift(120)) ** (1 / 10) - 1)
    past_year = bond - inflation

    # 1. the real yield and CAPE from 1982
    frame = pd.DataFrame({"After expected inflation": modelled, "Inflation-linked bond": linked}).loc["1982-01":"2025-12"]
    for start in ("1982-01", "1990-01", "1992-01", "2003-01"):
        facts[f"corr modelled {start}"] = corr(modelled, log_cape, start, "2025-12")
    facts["corr linked"] = corr(linked, log_cape, "2003-01", "2025-12")
    facts["months"] = pd.DataFrame({"modelled": modelled, "linked": linked, "past10": past_ten, "past1": past_year, "cape": cape, "dy": dividend_yield, "real price": shiller["Real Price"]}).loc[["1982-01", "1982-06", "1982-07", "1991-12", "1999-12", "2000-01", "2012-12", "2020-07", "2021-12", "2022-10", "2023-10", "2025-12"]].round(4).T.to_dict()
    z = pd.DataFrame({"c": log_cape, "r": modelled}).dropna().loc[:"2025-12"]
    z["t"] = range(len(z))
    for cols in (["r"], ["t"], ["r", "t"]):
        fit = sm.OLS(z["c"], sm.add_constant(z[cols])).fit(cov_type="HAC", cov_kwds={"maxlags": 60})
        facts[f"log CAPE on {cols}"] = {"r2": fit.rsquared, "t": fit.tvalues.round(2).to_dict()}
    out["rrs-yields"] = {
        "type": "tabs", "title": "The US real 10-year yield and CAPE", "subtitle": "Monthly averages, January 1982 to December 2025", "source": f"{SHILLER}; Federal Reserve Bank of Cleveland via FRED; US Treasury, {END}",
        "note": ["The first line is the 10-year Treasury yield minus the inflation the Cleveland Fed's model expects over ten years. The other line is the yield of the 10-year inflation-linked Treasury, from January 2003.",
                 "CAPE is the price divided by the average of ten years of earnings after inflation.",
                 f"The correlation is between the first line and the logarithm of CAPE: {facts['corr modelled 1982-01']:.2f} from 1982 and {facts['corr modelled 1992-01']:.2f} from 1992."],
        "tabs": [line("Real yield", "US real 10-year yield", frame, "percent", directLabels=False), line("CAPE", "CAPE of US shares", cape.loc["1982-01":"2025-12"].to_frame("CAPE"), "number", 2)],
    }

    # 2. the median CAPE per level of the real yield
    tabs, counts = [], []
    edges, names = [-1, 0, 0.01, 0.02, 0.03, 0.04, 0.05, 1], ["Below 0%", "0 to 1%", "1 to 2%", "2 to 3%", "3 to 4%", "4 to 5%", "Above 5%"]
    for start, end in (("1881-01", "1959-12"), ("1960-01", "2025-12")):
        label = f"{start[:4]} to {end[:4]}"
        part = pd.DataFrame({"r": past_ten, "c": cape, "i": inflation}).loc[start:end].dropna()
        group = part.groupby(pd.cut(part["r"], edges, labels=names), observed=False)
        facts[f"median {label}"] = group["c"].agg(["median", "count"]).join(group["i"].median()).round(3).to_dict("index")
        facts[f"corr past10 {label}"] = corr(past_ten, log_cape, start, end)
        counts.append(f"{label}: " + ", ".join(str(n) for n in group["c"].count()))
        tabs.append({"type": "bar", "label": label, "title": f"Median CAPE, {label}", "x": names, "format": "number", "series": [{"name": "Median CAPE", "data": values(group["c"].median(), 2)}]})
    whole = pd.DataFrame({"i": inflation, "c": cape}).loc["1881-01":"2025-12"].dropna()
    inames = ["Below 0%", "0 to 2%", "2 to 3%", "3 to 4%", "4 to 6%", "6 to 8%", "Above 8%"]
    group = whole.groupby(pd.cut(whole["i"], [-1, 0, 0.02, 0.03, 0.04, 0.06, 0.08, 1], labels=inames), observed=False)["c"]
    facts["median by inflation"] = group.agg(["median", "count"]).round(2).to_dict("index")
    tabs.append({"type": "bar", "label": "By inflation", "title": "Median CAPE by inflation, 1881 to 2025", "x": inames, "format": "number", "series": [{"name": "Median CAPE", "data": values(group.median(), 2)}]})
    out["rrs-levels"] = {
        "type": "tabs", "title": "Median CAPE per level of the real yield", "subtitle": "Real yield: long-term US government bond yield minus average inflation of the past ten years", "source": f"{SHILLER}, {END}",
        "note": ["Months per group, from low to high. " + ". ".join(counts) + ".",
                 "Past inflation stands in for expected inflation, because no measure of expectations goes back to 1881. Before 1953 the yield is that of long-term government bonds in Shiller's data.",
                 f"The correlation of this real yield with the logarithm of CAPE is {facts['corr past10 1881 to 1959']:.2f} from 1881 to 1959 and {facts['corr past10 1960 to 2025']:.2f} from 1960 to 2025.",
                 "The third tab groups all months by inflation over the past twelve months."],
        "tabs": tabs,
    }

    # 3. what a formula with a fixed growth rate and risk premium makes of the same change in the real yield
    start = "2021-12"
    implied = cape[start] * dividend_yield[start] / (dividend_yield[start] + linked - linked[start])
    frame = pd.DataFrame({"Actual": cape, "Formula": implied}).loc[start:"2025-12"]
    facts["formula"] = frame.loc[["2021-12", "2022-10", "2025-12"]].round(2).T.to_dict()
    facts["corr 12m changes 2022-2025"] = corr(linked.diff(12), log_cape.diff(12), "2022-01", "2025-12")
    facts["corr 12m changes 2004-2021"] = corr(linked.diff(12), log_cape.diff(12), "2004-01", "2021-12")
    facts["corr 12m changes modelled"] = corr(modelled.diff(12), log_cape.diff(12), "1983-01", "2025-12")
    rest = (dividend_yield - modelled).dropna().loc[:"2025-12"]
    facts["rest"] = rest.loc[["1982-07", "1999-12", "2000-01", "2020-07", "2021-12", "2025-12"]].round(4).to_dict()
    facts["rest averages"] = {"1982-1999": rest.loc["1982":"1999-12"].mean(), "2010-2021": rest.loc["2010-01":"2021-12"].mean(), "max": (rest.idxmax(), rest.max()), "min": (rest.idxmin(), rest.min())}
    facts["corr rest and real yield"] = corr(rest, modelled, "1982-01", "2025-12")
    parts = pd.DataFrame({"Dividend yield": dividend_yield, "Real yield": modelled, "Risk premium minus growth": rest}).loc["1982-01":"2025-12"]
    facts["averages"] = {k: parts.loc[a:b].mean().round(4).to_dict() for k, (a, b) in {"1982-1991": ("1982-01", "1991-12"), "1992-2001": ("1992-01", "2001-12"), "2012-2021": ("2012-01", "2021-12"), "2023-2025": ("2023-01", "2025-12")}.items()}
    out["rrs-formula"] = {
        "type": "tabs", "title": "CAPE and what the discount formula gives", "subtitle": "United States, monthly averages", "source": f"{SHILLER}; US Treasury; Federal Reserve Bank of Cleveland via FRED, {END}",
        "note": ["In the formula of Gordon and Shapiro the dividend yield equals the real yield plus a risk premium minus the real growth of dividends. 'Formula' starts at the dividend yield of December 2021, 1.3%, and changes only the 10-year inflation-linked yield.",
                 "The second tab turns it around: the dividend yield minus the real yield (after the Cleveland Fed's expected inflation) is what the risk premium and growth must have added up to.",
                 "Companies also pay out cash by buying back shares, so the dividend yield is lower than the full payout, and the level of the last line is too low for recent decades. Adding buybacks makes the formula react less strongly."],
        "tabs": [line("CAPE", "CAPE and the formula, December 2021 to December 2025", frame, "number", 2), line("Parts", "Dividend yield split into its parts, 1982 to 2025", parts, "percent")],
    }

    # 4. sixteen markets: the return in years and decades in which the real yield fell or rose
    long = Economics(start_date="1900-01-01", end_date="2020-12-31", rounding=8)
    shares = long.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)[COUNTRIES]
    yields = long.get_long_term_interest_rate(COUNTRIES, period="yearly").astype(float)[COUNTRIES]
    prices = long.get_inflation_rate(COUNTRIES, period="yearly").astype(float)[COUNTRIES]
    for frame in (shares, yields, prices):
        frame.index = frame.index.astype(str).astype(int)
    real = yields - (np.exp(np.log1p(prices).rolling(10).mean()) - 1)
    table, means = {}, {}
    for horizon in (1, 5, 10):
        returns = np.exp(np.log1p(shares).rolling(horizon).mean()) - 1
        both = pd.DataFrame({"change": real.diff(horizon).loc[1960:2020].stack(), "return": returns.loc[1960:2020].stack()}).dropna()
        table[f"{horizon} year" + ("s" if horizon > 1 else "")] = {"Real yield fell": both.loc[both["change"] < 0, "return"].mean(), "Real yield rose": both.loc[both["change"] > 0, "return"].mean()}
        facts[f"world corr {horizon}"] = (both.corr().iloc[0, 1], len(both))
        us = both.xs("United States", level=1)
        facts[f"US {horizon}"] = us.groupby(us["change"] < 0)["return"].mean().to_dict()
        fewer = both.groupby(level=1).apply(lambda g: g.loc[g["change"] < 0, "return"].mean() > g.loc[g["change"] > 0, "return"].mean())
        facts[f"markets higher when fell {horizon}"] = int(fewer.sum())
        inner = both.groupby(level=0).mean().corr().iloc[0, 1]
        within = (both - both.groupby(level=0).transform("mean")).corr().iloc[0, 1]
        facts[f"between/within {horizon}"] = (inner, within)
    facts["world"] = table
    decades = pd.DataFrame([{"change": real.loc[e, c] - real.loc[e - 10, c], "return": np.expm1(np.log1p(shares[c].loc[e - 9:e]).mean())} for e in range(1970, 2021, 10) for c in COUNTRIES]).dropna()
    facts["separate decades"] = {"corr": decades.corr().iloc[0, 1], "fell": (decades.loc[decades["change"] < 0, "return"].agg(["mean", "median", "count"])).to_dict(), "rose": decades.loc[decades["change"] > 0, "return"].agg(["mean", "median", "count"]).to_dict()}
    table = pd.DataFrame(table).T
    d = facts["separate decades"]
    out["rrs-world"] = {
        "type": "bar", "title": "Return on shares when the real yield fell or rose", "subtitle": "Sixteen countries, average return per year after inflation, periods of 1, 5 and 10 years ending in 1960 to 2020", "source": "Jordà-Schularick-Taylor Macrohistory Database (R6); Global Macro Database, data to 31 December 2020",
        "note": ["The real yield is the long-term government bond yield minus average inflation of the past ten years, both per calendar year. The data on share returns ends in 2020. For periods of one year the difference has a t-statistic of 3.0, with standard errors that allow for years in which all markets moved together. For ten years it is -0.7.",
                 f"Periods of 5 and 10 years overlap. Taking only the six separate decades from 1960 to 2020 for each country gives {d['fell']['mean']:.1%} a year for the {d['fell']['count']:.0f} with a falling real yield and {d['rose']['mean']:.1%} for the {d['rose']['count']:.0f} with a rising one, a difference that could simply be chance."],
        "x": list(table.index), "format": "percent", "series": [{"name": c, "data": values(table[c])} for c in table],
    }

    # 5. the correlation over moving windows, and the measures side by side
    rolling = past_ten.rolling(120).corr(log_cape).loc["1890-12":"2025-12"]
    facts["rolling"] = {"min": (rolling.idxmin(), rolling.min()), "max": (rolling.idxmax(), rolling.max()), "share positive": float((rolling > 0).mean()), "last": rolling.iloc[-1]}
    measures = pd.DataFrame({"Inflation-linked bond": linked, "Past ten years": past_ten, "Past twelve months": past_year}).loc["2003-01":"2025-12"]
    out["rrs-windows"] = {
        "type": "tabs", "title": "Correlation of the real yield and CAPE", "subtitle": "United States, monthly, over the ten years up to each month; the second tab compares measures of the real yield", "source": f"{SHILLER}; US Treasury, {END}",
        "note": ["The real yield in the first tab is the bond yield minus average inflation of the past ten years, and CAPE is in logarithms.",
                 f"From 1982, on the yield after expected inflation, a straight line through the real yield explains {facts['log CAPE on ['+repr('r')+']']['r2']:.0%} of the differences in CAPE and a straight line through time {facts['log CAPE on ['+repr('t')+']']['r2']:.0%}. With both in one equation neither can be told apart from chance (t-statistics of {facts['log CAPE on ['+repr('r')+', '+repr('t')+']']['t']['r']:.1f} and {facts['log CAPE on ['+repr('r')+', '+repr('t')+']']['t']['t']:.1f}, with Newey-West standard errors of 60 lags)."],
        "tabs": [line("Correlation", "Ten-year correlation of the real yield and CAPE", rolling.to_frame("Correlation"), "ratio", 3, area=True), line("Three measures", "Three measures of the US real 10-year yield, 2003 to 2025", measures, "percent")],
    }
    return out, facts


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(numbers, indent=1, default=lambda v: round(float(v), 5) if not isinstance(v, str) else v))
