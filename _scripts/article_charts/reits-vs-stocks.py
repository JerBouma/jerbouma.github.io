"""The charts of /articles/reits-vs-stocks.

Writes assets/data/article-charts/reits-vs-stocks.json and nothing else. The REIT returns come straight from
Nareit's monthly index file (FTSE Nareit U.S. Real Estate Index Series), until the Finance Toolkit has them as
get_reit_index_returns. US shares and Treasury bills are Kenneth French's market and risk-free returns, and the
REIT funds' prices come from FinancialModelingPrep or Yahoo Finance, both through the Finance Toolkit
(FINANCIAL_MODELING_PREP_API_KEY in the environment):

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/reits-vs-stocks.py
"""

import io
import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
import statsmodels.api as sm
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "reits-vs-stocks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
NAREIT_URL = "https://www.reit.com/sites/default/files/returns/MonthlyHistoricalReturns.xls"
NAREIT = "Nareit, FTSE Nareit U.S. Real Estate Index Series"
FRENCH = "Kenneth French Data Library"
END = "data to 31 December 2025"
START, STOP = "1972-01", "2025-12"
SHARES = (0.0, 0.10, 0.20, 0.30, 1.0)

# columns of the sheet "Index Data": All Equity REITs total and price return, Mortgage REITs total return
COLUMNS = {22: "All Equity REITs", 24: "All Equity REITs price", 36: "Mortgage REITs"}


def nareit() -> pd.DataFrame:
    """Monthly returns of the Nareit indices as decimals, January 1972 to December 2025."""
    raw = requests.get(NAREIT_URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=120).content
    sheet = pd.read_excel(io.BytesIO(raw), sheet_name="Index Data", header=None)
    dates = pd.to_datetime(sheet[0], errors="coerce")
    rows = sheet[dates.notna()]
    out = rows[list(COLUMNS)].astype(float) / 100
    out.columns = list(COLUMNS.values())
    out.index = pd.PeriodIndex(dates[dates.notna()], freq="M")
    return out.loc[START:STOP]


def load() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    toolkit = Toolkit(["FRESX", "VGSIX", "^GSPC"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                      start_date="1970-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"], period="monthly")
    factors.index = pd.PeriodIndex(factors.index, freq="M")
    factors = factors.loc[START:STOP]
    history = toolkit.get_historical_data(period="monthly")
    funds = history["Adj Close"][["FRESX", "VGSIX"]].pct_change()
    funds["S&P 500 price"] = history["Close"]["^GSPC"].pct_change()
    funds.index = pd.PeriodIndex(funds.index, freq="M")
    reits = nareit()
    returns = pd.DataFrame({
        "REITs": reits["All Equity REITs"], "Stocks": factors["Mkt-RF"] + factors["RF"],
        "REIT prices": reits["All Equity REITs price"], "Mortgage REITs": reits["Mortgage REITs"],
    })
    return returns, factors, funds.loc[:STOP]


def per_year(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


def volatility(x):
    return x.std() * np.sqrt(12)


def falls(x):
    wealth = (1 + x).cumprod()
    return wealth / wealth.cummax() - 1


def values(series, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def line(label, title, frame, fmt="percent", digits=4, **extra):
    out = {"type": "line", "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
           "series": [{"name": c, "data": values(frame[c], digits)} for c in frame], **extra}
    return out if label else {k: v for k, v in out.items() if k != "label"}


def bar(label, title, names, numbers, name, fmt="percent", **extra):
    return {"type": "bar", "label": label, "title": title, "x": names, "format": fmt,
            "series": [{"name": name, "data": [round(float(v), 5) for v in numbers]}], **extra}


def charts() -> tuple[dict, dict]:
    r, factors, funds = load()
    out, facts = {}, {}

    # 1. growth of a dollar and the worst falls
    wealth = (1 + r[["REITs", "Stocks"]]).cumprod()
    wealth.loc[pd.Period("1971-12", "M")] = 1.0
    wealth = wealth.sort_index()
    drop = pd.DataFrame({c: falls(r[c]) for c in ("REITs", "Stocks")})
    gap = r["REITs"] - r["Stocks"]
    for c in ("REITs", "Stocks"):
        facts[f"{c} per year"] = per_year(r[c])
        facts[f"{c} volatility"] = volatility(r[c])
        facts[f"{c} worst fall"] = drop[c].min()
        facts[f"{c} worst month"] = str(drop[c].idxmin())
        facts[f"{c} dollar"] = wealth[c].iloc[-1]
    facts["monthly gap t-value"] = gap.mean() / gap.std() * np.sqrt(len(gap))
    out["rvs-growth"] = {
        "type": "tabs", "title": "US equity REITs and US stocks", "source": f"{NAREIT}; {FRENCH}, {END}",
        "note": [
            "REITs are the FTSE Nareit All Equity REITs index: the listed US equity REITs, weighted by market value. Stocks "
            "are Kenneth French's US market portfolio, the US common shares on the New York Stock Exchange, the American "
            "Stock Exchange and Nasdaq weighted by market value, which leaves REITs out. Both "
            "are total returns with dividends reinvested, before costs and taxes, in US dollars.",
            f"From January 1972 to December 2025 REITs returned {facts['REITs per year']:.1%} a year and stocks "
            f"{facts['Stocks per year']:.1%}. The gap in the average monthly return has a t-value of "
            f"{facts['monthly gap t-value']:.2f}, far too small to tell apart from chance.",
        ],
        "tabs": [
            line("Growth of $1", "Growth of $1 invested in January 1972", wealth.rename(columns={"REITs": "Equity REITs", "Stocks": "US stocks"}),
                 fmt="number", digits=3, log=True, min=0.5, subtitle="Total return in US dollars, log scale, December 1971 = $1, to December 2025",
                 markers=[{"x": "1974-12", "label": "1974"}, {"x": "2000-03", "label": "Dot-com peak"}, {"x": "2009-02", "label": "2009 low"}]),
            line("Fall from the high", "Fall from the previous high", drop.rename(columns={"REITs": "Equity REITs", "Stocks": "US stocks"}),
                 subtitle="Total return, % below the previous high, January 1972 to December 2025",
                 markers=[{"x": "1974-12", "label": "1974"}, {"x": "2009-02", "label": "2009 low"}]),
        ],
    }

    # 2. the lead over every ten years
    ten = ((1 + r[["REITs", "Stocks"]]).rolling(120).apply(np.prod, raw=True) ** (1 / 10) - 1).dropna()
    lead = (ten["REITs"] - ten["Stocks"]).rename("REITs minus stocks")
    facts["ten-year spans"] = len(lead)
    facts["share REITs ahead"] = (lead > 0).mean()
    facts["largest lead"], facts["largest lead month"] = lead.max(), str(lead.idxmax())
    facts["largest lag"], facts["largest lag month"] = lead.min(), str(lead.idxmin())
    facts["lead Dec 2025"] = lead.iloc[-1]
    facts["sign changes"] = int((np.sign(lead).diff().fillna(0) != 0).sum())
    for a, z in (("1972-01", "1985-12"), ("1986-01", "1999-12"), ("2000-01", "2012-12"), ("2013-01", "2025-12")):
        facts[f"{a[:4]}-{z[:4]}"] = (per_year(r.loc[a:z, "REITs"]), per_year(r.loc[a:z, "Stocks"]))
    spec = line("", "Ten-year return of equity REITs minus US stocks", lead.to_frame(),
                subtitle="Return per year over the past ten years, percentage points, December 1981 to December 2025",
                markers=[{"x": "2000-03", "label": "Dot-com peak"}, {"x": "2010-03", "label": "2010"}])
    spec["series"][0]["area"] = True
    spec.update({"source": f"{NAREIT}; {FRENCH}, {END}", "note": [
        "Each point is the total return per year of equity REITs over the past ten years minus that of US stocks, before "
        "costs. The ten-year spans move forward one month at a time, so neighbouring points share most of their months.",
        f"REITs were ahead in {facts['share REITs ahead']:.0%} of the {facts['ten-year spans']} spans. Their largest lead was "
        f"{facts['largest lead']*100:.1f} percentage points a year, in the ten years to March 2010, and their largest lag "
        f"{-facts['largest lag']*100:.1f} points, in the ten years to March 2000.",
    ]})
    out["rvs-gap"] = spec

    # 3. how closely REITs moved with stocks, and their exposure to stock factors
    correlation = r["REITs"].rolling(60).corr(r["Stocks"]).dropna().rename("Correlation")
    facts["correlation"] = r["REITs"].corr(r["Stocks"])
    facts["correlation low"], facts["correlation low month"] = correlation.min(), str(correlation.idxmin())
    facts["correlation 1991-12"] = correlation.loc["1991-12"]
    facts["correlation 2025-12"] = correlation.loc["2025-12"]
    down = r["Stocks"] < 0
    facts["correlation stocks down"] = r.loc[down, "REITs"].corr(r.loc[down, "Stocks"])
    facts["correlation stocks up"] = r.loc[~down, "REITs"].corr(r.loc[~down, "Stocks"])
    calm = r.drop(r.loc["2007-01":"2009-12"].index)
    falling = calm["Stocks"] < 0
    facts["correlation stocks down ex crisis"] = calm.loc[falling, "REITs"].corr(calm.loc[falling, "Stocks"])
    facts["correlation stocks up ex crisis"] = calm.loc[~falling, "REITs"].corr(calm.loc[~falling, "Stocks"])
    excess = r["REITs"] - factors["RF"]
    model = sm.OLS(excess, sm.add_constant(factors[["Mkt-RF", "SMB", "HML"]])).fit()
    ci = model.conf_int()
    names = {"Mkt-RF": "Market", "SMB": "Small minus big", "HML": "Value minus growth"}
    facts["exposures"] = model.params.round(3).to_dict()
    facts["exposure t"] = model.tvalues.round(2).to_dict()
    facts["r squared"] = model.rsquared
    facts["alpha per year"] = model.params["const"] * 12
    for a, z in (("1972-01", "1991-12"), ("1992-01", "2025-12")):
        part = sm.OLS(excess.loc[a:z], sm.add_constant(factors.loc[a:z, ["Mkt-RF", "SMB", "HML"]])).fit()
        facts[f"exposures {a[:4]}-{z[:4]}"] = part.params.round(3).to_dict()
        facts[f"r squared {a[:4]}-{z[:4]}"] = part.rsquared
    out["rvs-corr"] = {
        "type": "tabs", "title": "How equity REITs moved with US stocks", "source": f"{NAREIT}; {FRENCH}, {END}",
        "note": [
            "Correlation runs from -1 to 1: at 1 two series always move up and down together, at 0 they move independently. "
            "Each point uses the monthly total returns of the past five years.",
            f"Over the whole period the correlation was {facts['correlation stocks down']:.2f} in months when stocks fell and "
            f"{facts['correlation stocks up']:.2f} in months when they rose. Without 2007 to 2009 it was "
            f"{facts['correlation stocks down ex crisis']:.2f} and {facts['correlation stocks up ex crisis']:.2f}.",
            f"The exposures come from a regression of the monthly return of equity REITs above Treasury bills on Kenneth "
            f"French's market, size (small minus big) and value (high minus low book-to-market) factors, January 1972 to "
            f"December 2025, with 95% confidence intervals. The three factors explain {facts['r squared']:.0%} of the "
            f"monthly swings of REITs. What is left, the alpha, is {facts['alpha per year']:.1%} a year, with a t-value of "
            f"{facts['exposure t']['const']:.2f}.",
        ],
        "tabs": [
            line("Correlation", "Five-year correlation of equity REITs with US stocks", correlation.to_frame(), fmt="ratio", digits=3,
                 subtitle="Correlation of monthly total returns over the past five years, December 1976 to December 2025",
                 markers=[{"x": "1993-12", "label": "REIT listings"}, {"x": "2008-09", "label": "Lehman"}]),
            {"type": "coef", "label": "Exposure to stock factors", "title": "Exposure of equity REITs to stock market factors",
             "subtitle": "Regression coefficients on monthly returns, January 1972 to December 2025",
             "x": [names[k] for k in names], "coef": [round(float(model.params[k]), 3) for k in names],
             "low": [round(float(ci.loc[k, 0]), 3) for k in names], "high": [round(float(ci.loc[k, 1]), 3) for k in names],
             "p": [round(float(model.pvalues[k]), 4) for k in names]},
        ],
    }

    # 4. a slice of the shares in REITs
    mixes = pd.DataFrame({("Stocks" if s == 0 else "REITs only" if s == 1 else f"{s:.0%} REITs"): (1 - s) * r["Stocks"] + s * r["REITs"] for s in SHARES})
    labels = list(mixes)
    table = pd.DataFrame({"Return": mixes.apply(per_year), "Volatility": mixes.apply(volatility), "Worst fall": mixes.apply(lambda x: falls(x).min())})
    facts["mixes"] = table.round(4).to_dict("index")
    crash = mixes.loc["2007-11":"2009-02"]
    facts["2007-11 to 2009-02"] = ((1 + crash).prod() - 1).round(3).to_dict()
    calm = mixes.loc["1972-01":"2006-12"]
    facts["worst fall to 2006"] = calm.apply(lambda x: falls(x).min()).round(3).to_dict()
    out["rvs-mix"] = {
        "type": "tabs", "title": "US stocks with a share in equity REITs", "source": f"{NAREIT}; {FRENCH}, {END}",
        "note": [
            "The REITs replace part of the stocks, and the mix is restored every month. Returns are total returns before "
            "costs and taxes. Volatility is the standard deviation of monthly returns times the square root of twelve. The "
            "worst fall is the largest drop from a high to a later low.",
            f"From November 2007 to February 2009 stocks alone lost {-facts['2007-11 to 2009-02']['Stocks']:.0%} and the mix "
            f"with a fifth in REITs {-facts['2007-11 to 2009-02']['20% REITs']:.0%}. Before 2007 the worst fall of that mix "
            f"was {-facts['worst fall to 2006']['20% REITs']:.0%}, against {-facts['worst fall to 2006']['Stocks']:.0%} for stocks alone.",
        ],
        "tabs": [
            bar("Volatility", "Volatility by share in REITs", labels, table["Volatility"], "Volatility",
                subtitle="Volatility per year of monthly total returns, January 1972 to December 2025"),
            bar("Worst fall", "Worst fall by share in REITs", labels, table["Worst fall"], "Worst fall",
                subtitle="Largest fall from a high to a later low, total return, January 1972 to December 2025"),
            bar("Return", "Return by share in REITs", labels, table["Return"], "Return per year",
                subtitle="Total return per year, January 1972 to December 2025"),
        ],
    }

    # 5. checks: dividends, mortgage REITs, start dates and a real fund
    kinds = pd.DataFrame({"Equity REITs": r["REITs"], "Equity REITs, price only": r["REIT prices"], "Mortgage REITs": r["Mortgage REITs"]})
    growth = (1 + kinds).cumprod()
    growth.loc[pd.Period("1971-12", "M")] = 1.0
    growth = growth.sort_index()
    for c in kinds:
        facts[f"{c} per year"] = per_year(kinds[c])
        facts[f"{c} worst fall"] = falls(kinds[c]).min()
    facts["mortgage fall to 1974"] = falls(kinds["Mortgage REITs"].loc[:"1979-12"]).min()
    facts["equity fall to 1974"] = falls(kinds["Equity REITs"].loc[:"1979-12"]).min()
    starts = {"From 1972": "1972-01", "From 1981": "1981-01", "From 1991": "1991-01", "From 2001": "2001-01", "From 2011": "2011-01"}
    by_start = pd.DataFrame({k: r.loc[v:, ["REITs", "Stocks"]].apply(per_year) for k, v in starts.items()}).T
    facts["by start"] = by_start.round(4).to_dict("index")
    facts["S&P 500 price per year"] = per_year(funds["S&P 500 price"].loc[START:STOP])
    facts["to 2009-12"] = r.loc[:"2009-12", ["REITs", "Stocks"]].apply(per_year).round(4).to_dict()
    for fund, start in (("FRESX", "1987-01"), ("VGSIX", "1996-06")):
        both = pd.concat([funds[fund].rename("fund"), r["REITs"]], axis=1).loc[start:].dropna()
        facts[f"{fund} {start}"] = {"fund": round(per_year(both["fund"]), 4), "index": round(per_year(both["REITs"]), 4),
                                    "correlation": round(both.corr().iloc[0, 1], 3), "months": len(both)}
    out["rvs-checks"] = {
        "type": "tabs", "title": "Equity REITs with and without dividends, mortgage REITs and the start date",
        "source": f"{NAREIT}; {FRENCH}, {END}",
        "note": [
            "Equity REITs own and rent out buildings. Mortgage REITs lend against property or hold mortgage securities. "
            "The price-only line leaves out the dividends, as a price index does.",
            f"Two real REIT funds, after their costs, came close to the index. The Fidelity Real Estate Investment fund "
            f"returned {facts['FRESX 1987-01']['fund']:.1%} a year from January 1987, against {facts['FRESX 1987-01']['index']:.1%} "
            f"for the index, and the Vanguard Real Estate Index fund {facts['VGSIX 1996-06']['fund']:.1%} from June 1996, "
            f"against {facts['VGSIX 1996-06']['index']:.1%}.",
        ],
        "tabs": [
            line("Dividends and mortgage REITs", "Growth of $1 invested in January 1972", growth, fmt="number", digits=3, log=True,
                 subtitle="US dollars, log scale, December 1971 = $1, to December 2025"),
            {"type": "bar", "label": "By start year", "title": "Return per year from five start years to December 2025",
             "subtitle": "Total return per year from January of the year shown to December 2025",
             "x": list(by_start.index), "format": "percent",
             "series": [{"name": "Equity REITs", "data": values(by_start["REITs"])}, {"name": "US stocks", "data": values(by_start["Stocks"])}]},
        ],
    }
    return out, facts


def main():
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    for key, value in facts.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
