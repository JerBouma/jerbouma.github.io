"""The charts of /articles/granger-causality-oil-stocks.

Writes assets/data/article-charts/granger-causality-oil-stocks.json and nothing else. The monthly crude oil
price is the World Bank's average of Brent, Dubai and WTI; the stock indices and the WTI front-month future
are month-end closes from Yahoo Finance, all through the Finance Toolkit:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/granger-causality-oil-stocks.py

Every test pairs this month's change in one series with next month's change in the other. The share returns
are month-end to month-end, so a monthly average oil price of month t is fully known before the share
return of month t+1 starts. The other direction (shares this month, oil next month) is run on month-end
futures too, because a monthly average of month t+1 still holds oil moves made late in month t.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "granger-causality-oil-stocks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SPLIT = pd.Period("2003-05", "M")  # the first month after the data of Driesprong, Jacobsen and Maat
MARKETS = {
    "^GSPC": "US (S&P 500)",
    "^FTSE": "UK (FTSE 100)",
    "^GDAXI": "Germany (DAX)",
    "^FCHI": "France (CAC 40)",
    "^AEX": "Netherlands (AEX)",
    "^SSMI": "Switzerland (SMI)",
    "^N225": "Japan (Nikkei 225)",
    "^HSI": "Hong Kong (Hang Seng)",
    "^GSPTSE": "Canada (S&P/TSX)",
    "^AXJO": "Australia (S&P/ASX 200)",
}
CRISES = list(pd.period_range("2008-09", "2009-03", freq="M")) + list(pd.period_range("2020-02", "2020-06", freq="M"))
WB_SOURCE = "World Bank Commodity Price Data (Pink Sheet); S&P 500 via Yahoo Finance; data to 31 December 2025"


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def month_end_returns(close):
    s = close.dropna()
    s = s.resample("ME").last()
    out = s.pct_change()
    out.index = out.index.to_period("M")
    return out


def pair(oil, shares):
    d = pd.DataFrame({"Oil": oil, "Shares": shares}).dropna()
    d["Shares next month"] = d["Shares"].shift(-1)
    d["Oil next month"] = d["Oil"].shift(-1)
    return d


def slope(d, y="Shares next month", x="Oil"):
    """OLS slope of y on x with robust (HC1) errors, through the Toolkit."""
    z = d[[y, x]].dropna()
    fit = Econometrics(data=z, changes="none").get_ols(dependent_ticker=y, independent_tickers=x, cov_type="HC1")
    return fit, len(z)


def ols_values(fit, x):
    """The coefficient and t-value of x from the Toolkit's OLS table."""
    f = fit.copy()
    if isinstance(f.columns, pd.MultiIndex):
        f.columns = [" ".join(map(str, c)) for c in f.columns]
    coef = tval = np.nan
    for idx in f.index:
        key = " ".join(map(str, idx)) if isinstance(idx, tuple) else str(idx)
        if x in key:
            row = f.loc[idx]
            for c in f.columns:
                cl = str(c).lower()
                if "coef" in cl and np.isnan(coef):
                    coef = row[c]
                if ("t-stat" in cl or "t stat" in cl or cl.endswith("t-value") or cl == "t") and np.isnan(tval):
                    tval = row[c]
    return float(coef), float(tval)


def fp(p):
    return "p below 0.0001" if p < 0.0001 else f"p = {p:.4f}"


def granger(d):
    g = Econometrics(data=d[["Oil", "Shares"]], changes="none").get_granger_causality(max_lag=1)
    return {
        "oil to shares F": r(g.loc[("Shares", "Oil"), "F-Statistic"], 2),
        "oil to shares p": fp(g.loc[("Shares", "Oil"), "P-Value"]),
        "shares to oil F": r(g.loc[("Oil", "Shares"), "F-Statistic"], 2),
        "shares to oil p": fp(g.loc[("Oil", "Shares"), "P-Value"]),
    }


def main():
    economics = Economics(start_date="1959-12-01", end_date="2025-12-31")
    oil_level = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"].astype(float)
    oil = oil_level.pct_change()

    toolkit = Toolkit(list(MARKETS) + ["CL=F"], api_key=KEY, start_date="1959-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance", progress_bar=False)
    historical = toolkit.get_historical_data(period="daily")
    if hasattr(historical.index, "to_timestamp"):
        historical.index = historical.index.to_timestamp()
    close = historical["Close"].loc[:"2025-12-31"]
    shares = {t: month_end_returns(close[t]) for t in MARKETS}
    futures = month_end_returns(close["CL=F"])
    log = {}

    us = pair(oil, shares["^GSPC"]).loc["1960-01":"2025-11"]
    periods = {
        "1960 to 1985": ("1960-01", "1985-12"),
        "1986 to April 2003": ("1986-01", "2003-04"),
        "May 2003 to 2025": ("2003-05", "2025-11"),
        "1960 to 2025": ("1960-01", "2025-11"),
    }

    # 1. correlations both ways, by period
    corr_oil_next, corr_sh_next = [], []
    log["periods"] = {}
    for name, (a, b) in periods.items():
        z = us.loc[a:b].dropna()
        c1, c2 = z["Oil"].corr(z["Shares next month"]), z["Shares"].corr(z["Oil next month"])
        corr_oil_next.append(r(c1, 3))
        corr_sh_next.append(r(c2, 3))
        g = granger(pd.concat([z, us.loc[[pd.Period(b, "M") + 1]]]) if pd.Period(b, "M") + 1 in us.index else z)
        fit, n = slope(z)
        coef, tval = ols_values(fit, "Oil")
        fit2, _ = slope(z, "Oil next month", "Shares")
        coef2, tval2 = ols_values(fit2, "Shares")
        log["periods"][name] = {"months": n, "corr oil->next shares": c1, "corr shares->next oil": c2, "slope": coef, "t": tval, "slope shares->oil": coef2, "t2": tval2, **g,
                                "flat oil months": float((z["Oil"].abs() < 0.005).mean())}
    periods_chart = {
        "type": "bar",
        "title": "Correlation of oil and US shares a month apart, by period",
        "subtitle": "Monthly changes: this month's oil price with next month's S&P 500 return, and this month's S&P 500 return with next month's oil price, 1960 to 2025",
        "source": WB_SOURCE,
        "format": "ratio",
        "x": list(periods),
        "series": [
            {"name": "Oil, then shares", "data": corr_oil_next},
            {"name": "Shares, then oil", "data": corr_sh_next},
        ],
        "note": [
            "Oil is the World Bank's monthly average of Brent, Dubai and WTI in US dollars; the S&P 500 return runs from one month-end close to the next, without dividends. A correlation of 0 means the first month says nothing about the second; 1 would mean they move in step.",
            "The Granger test adds last month's change of one series to a forecast of the other from its own last month, and asks whether the forecast improves. Oil to shares: F = {f1a} ({p1a}) from 1986 to April 2003, F = {f1b} ({p1b}) from May 2003 and F = {f1c} ({p1c}) for 1960 to 2025. Shares to oil, 1960 to 2025: F = {f2c} ({p2c}).",
            "Before the mid-1980s the World Bank average moved by less than half a percent in {flat60}% of the months from 1960 to 1985, against {flat86}% from 1986 to April 2003, because most oil was sold at official prices that changed only now and then.",
        ],
    }

    # 2. ten-year rolling slope and the slope by period, as the change in next month's return after a 10% rise in oil
    x = us.loc["1986-01":"2025-11"].dropna()
    roll_x, roll_y = [], []
    for i in range(120, len(x) + 1):
        w = x.iloc[i - 120:i]
        b = np.cov(w["Oil"], w["Shares next month"])[0, 1] / np.var(w["Oil"], ddof=1)
        roll_x.append(str(w.index[-1] + 1))  # the window ends with the share return of this month
        roll_y.append(r(0.10 * b, 4))
    by_period = {}
    for name, (a, b) in {"1973 to 1985": ("1973-10", "1985-12"), "1986 to April 2003": ("1986-01", "2003-04"), "May 2003 to 2025": ("2003-05", "2025-11")}.items():
        z = us.loc[a:b].dropna()
        fit, n = slope(z)
        coef, tval = ols_values(fit, "Oil")
        by_period[name] = (coef, tval, n)
    log["by period"] = by_period
    # the change from before to after May 2003, 1986 to 2025: an interaction term
    z = us.loc["1986-01":"2025-11"].dropna().copy()
    z["After"] = (z.index >= SPLIT).astype(float)
    z["Oil after"] = z["Oil"] * z["After"]
    fit = Econometrics(data=z[["Shares next month", "Oil", "After", "Oil after"]], changes="none").get_ols(dependent_ticker="Shares next month", independent_tickers=["Oil", "After", "Oil after"], cov_type="HC1")
    log["change"] = ols_values(fit, "Oil after")
    log["ols table"] = str(fit)

    def change_t(d, start):
        """t-value of the change in the slope at May 2003, in one regression from start to 2025."""
        z = d.loc[start:"2025-11"].dropna().copy()
        z["After"] = (z.index >= SPLIT).astype(float)
        z["Oil after"] = z["Oil"] * z["After"]
        f = Econometrics(data=z[["Shares next month", "Oil", "After", "Oil after"]], changes="none").get_ols(dependent_ticker="Shares next month", independent_tickers=["Oil", "After", "Oil after"], cov_type="HC1")
        return ols_values(f, "Oil after")[1]

    extra = {}
    for name, (a_, b_) in {"paper window": ("1973-10", "2003-04"), "before the crash": ("2003-05", "2008-08"), "after the crash": ("2009-04", "2025-11")}.items():
        f, n = slope(us.loc[a_:b_].dropna())
        extra[name] = ols_values(f, "Oil")
    extra["change from 1973"] = change_t(us, "1973-10")
    log["extra"] = extra
    roll_chart = {
        "type": "tabs",
        "title": "Next month's S&P 500 return after a 10% rise in oil",
        "tabs": [
            {
                "label": "Ten-year windows",
                "type": "line",
                "title": "Next month's S&P 500 return after a 10% rise in oil, ten-year windows",
                "subtitle": "Slope of next month's return on this month's oil price change, times 10%, over the ten years to each month, 1996 to 2025",
                "format": "percent",
                "x": roll_x,
                "series": [{"name": "Change in next month's return", "data": roll_y}],
                "markers": [{"x": "2003-05", "label": "Their data end"}, {"x": "2008-09", "label": "Lehman"}],
            },
            {
                "label": "By period",
                "type": "bar",
                "title": "Next month's S&P 500 return after a 10% rise in oil, by period",
                "subtitle": "Slope of next month's return on this month's oil price change, times 10%, October 1973 to December 2025",
                "format": "percent",
                "x": list(by_period),
                "series": [{"name": "Change in next month's return", "data": [r(0.10 * v[0], 4) for v in by_period.values()]}],
            },
        ],
        "source": WB_SOURCE,
        "note": [
            "A value of -0.8% means that after a month in which oil rose 10%, the S&P 500 returned 0.8 percentage points less the next month than after a month in which oil did not move. Each point on the first tab covers the 120 months up to it.",
            "Robust t-values of the slope: 1973 to 1985 {t73}, 1986 to April 2003 {t86}, May 2003 to 2025 {t03}. The change in the slope from the first period since 1986 to the second has a t-value of {tchg}.",
            "Over the paper's whole window, October 1973 to April 2003, the slope in this data is {c73} (t-value {tp}), and the change at May 2003 measured from 1973 has a t-value of {tc73}. From May 2003 to August 2008, before the crash, it is {c0308} (t-value {t0308}); from April 2009 to 2025, after it, {c09} (t-value {t09}). The ten-year windows stay negative until 2008 because each still holds mostly months from before 2003.",
            "Driesprong, Jacobsen and Maat estimated -0.086 for the US from October 1973 to April 2003, with month-end prices of Arab Light crude and MSCI's US index with dividends.",
        ],
    }

    # 3. other markets, before and after May 2003
    before, after, log["markets"] = [], [], {}
    for t, name in MARKETS.items():
        d = pair(oil, shares[t])
        z1, z2 = d.loc["1986-01":"2003-04"].dropna(), d.loc["2003-05":"2025-11"].dropna()
        (f1, n1), (f2, n2) = slope(z1), slope(z2)
        c1, t1 = ols_values(f1, "Oil")
        c2, t2 = ols_values(f2, "Oil")
        before.append(r(0.10 * c1, 4))
        after.append(r(0.10 * c2, 4))
        log["markets"][name] = {"first": str(z1.index[0]), "before": c1, "t before": t1, "after": c2, "t after": t2, "t change": change_t(d, "1986-01"),
                                "before the crash": ols_values(slope(d.loc["2003-05":"2008-08"].dropna())[0], "Oil")}
    markets_chart = {
        "type": "bar",
        "title": "Next month's stock market return after a 10% rise in oil, by market",
        "subtitle": "Slope of next month's index return in local currency on this month's oil price change, times 10%, 1986 to April 2003 and May 2003 to December 2025",
        "source": "World Bank Commodity Price Data (Pink Sheet); stock indices via Yahoo Finance; data to 31 December 2025",
        "format": "percent",
        "x": list(MARKETS.values()),
        "series": [{"name": "1986 to April 2003", "data": before}, {"name": "May 2003 to 2025", "data": after}],
        "note": [
            "The indices are price indices without dividends. Those with a shorter history start later: Germany 1988, France 1990, Switzerland 1990, the Netherlands and Australia 1992, Hong Kong 1987.",
            "Robust t-values before May 2003: " + ", ".join(f"{k.split(' (')[0]} {v['t before']:.1f}" for k, v in log["markets"].items()) + ". After: " + ", ".join(f"{k.split(' (')[0]} {v['t after']:.1f}" for k, v in log["markets"].items()) + ". The change between the two periods: " + ", ".join(f"{k.split(' (')[0]} {v['t change']:.1f}" for k, v in log["markets"].items()) + ".",
        ],
    }

    # 4. the two crashes, month by month (month-end closes)
    sp_me = shares["^GSPC"]
    crash_tabs = []
    for label, a, b in [("2008 and 2009", "2008-06", "2009-06"), ("2020", "2020-01", "2020-07")]:
        idx = pd.period_range(a, b, freq="M")
        crash_tabs.append({
            "label": label,
            "type": "bar",
            "title": f"Monthly change of the S&P 500 and the oil price, {label}",
            "subtitle": f"Month-end to month-end, S&P 500 and WTI front-month future, {idx[0].strftime('%B %Y')} to {idx[-1].strftime('%B %Y')}",
            "format": "percent",
            "x": [p.strftime("%b %Y") for p in idx],
            "series": [
                {"name": "S&P 500", "data": [r(sp_me.get(p), 4) for p in idx]},
                {"name": "Oil (WTI future)", "data": [r(futures.get(p), 4) for p in idx]},
            ],
        })
    crash_chart = {
        "type": "tabs",
        "title": "Monthly change of the S&P 500 and the oil price in the two crashes",
        "tabs": crash_tabs,
        "source": "S&P 500 and NYMEX WTI crude oil front-month future via Yahoo Finance",
        "note": ["The future rolls to the next contract each month, so its month-end change mixes the price move with the step from one contract to the next. On 20 April 2020 the expiring May contract closed below zero; the month-end prices used here are those of the next contract."],
    }

    # 5. where it misleads: how the lead of shares over oil after May 2003 depends on the price used and on the crisis months
    fut = pair(futures, sp_me).loc["2003-05":"2025-11"].dropna()
    wb = us.loc["2003-05":"2025-11"].dropna()
    no_crisis = ~fut.index.isin(CRISES)
    no_apr20 = fut.index != pd.Period("2020-04", "M")
    lead = {
        "Monthly average oil price": wb["Shares"].corr(wb["Oil next month"]),
        "Month-end oil future": fut["Shares"].corr(fut["Oil next month"]),
        "Month-end future, without April 2020": fut[no_apr20]["Shares"].corr(fut[no_apr20]["Oil next month"]),
        "Month-end future, without the 12 crash months": fut[no_crisis]["Shares"].corr(fut[no_crisis]["Oil next month"]),
    }
    log["lead"] = lead
    log["granger futures"] = granger(fut)
    log["granger futures no crisis"] = granger(fut[no_crisis])
    log["granger wb after"] = granger(wb)
    for nm, zz in (("fut", fut), ("fut no crisis", fut[no_crisis])):
        f_, _ = slope(zz, "Oil next month", "Shares")
        log["slope shares->oil " + nm] = ols_values(f_, "Shares")
    lead_chart = {
        "type": "hbar",
        "title": "Correlation of this month's S&P 500 return with next month's oil price change",
        "subtitle": "May 2003 to December 2025, by the oil price used and the months left out",
        "source": "World Bank Commodity Price Data (Pink Sheet); S&P 500 and NYMEX WTI front-month future via Yahoo Finance; data to 31 December 2025",
        "format": "ratio",
        "x": list(lead),
        "series": [{"name": "Correlation", "data": [r(v, 3) for v in lead.values()]}],
        "note": [
            "The 12 crash months are September 2008 to March 2009, after Lehman Brothers failed, and February to June 2020, when the pandemic spread.",
            "Granger test, shares to oil, month-end future: F = {gf} ({gp}) with every month and F = {gfn} ({gpn}) without the crash months. With the monthly average: F = {gw} ({gwp}). With errors that allow for the large swings of the crash months, the slope of next month's oil on this month's shares has a t-value of {rt} with every month and {rtn} without the crash months.",
        ],
    }

    # fill in the statistics in the notes
    p = log["periods"]
    periods_chart["note"][1] = periods_chart["note"][1].format(
        f1a=p["1986 to April 2003"]["oil to shares F"], p1a=p["1986 to April 2003"]["oil to shares p"],
        f1b=p["May 2003 to 2025"]["oil to shares F"], p1b=p["May 2003 to 2025"]["oil to shares p"],
        f1c=p["1960 to 2025"]["oil to shares F"], p1c=p["1960 to 2025"]["oil to shares p"],
        f2c=p["1960 to 2025"]["shares to oil F"], p2c=p["1960 to 2025"]["shares to oil p"])
    periods_chart["note"][2] = periods_chart["note"][2].format(flat60=round(100 * p["1960 to 1985"]["flat oil months"]), flat86=round(100 * p["1986 to April 2003"]["flat oil months"]))
    ex = log["extra"]
    roll_chart["note"][2] = roll_chart["note"][2].format(c73=f"{ex['paper window'][0]:.3f}", tp=f"{ex['paper window'][1]:.1f}", tc73=f"{ex['change from 1973']:.1f}", c0308=f"{ex['before the crash'][0]:.3f}", t0308=f"{ex['before the crash'][1]:.1f}", c09=f"{ex['after the crash'][0]:.3f}", t09=f"{ex['after the crash'][1]:.1f}")
    roll_chart["note"][1] = roll_chart["note"][1].format(t73=f"{by_period['1973 to 1985'][1]:.1f}", t86=f"{by_period['1986 to April 2003'][1]:.1f}", t03=f"{by_period['May 2003 to 2025'][1]:.1f}", tchg=f"{log['change'][1]:.1f}")
    gf, gn, gw = log["granger futures"], log["granger futures no crisis"], log["granger wb after"]
    lead_chart["note"][1] = lead_chart["note"][1].format(gf=gf["shares to oil F"], gp=gf["shares to oil p"], gfn=gn["shares to oil F"], gpn=gn["shares to oil p"], gw=gw["shares to oil F"], gwp=gw["shares to oil p"], rt=f"{log['slope shares->oil fut'][1]:.1f}", rtn=f"{log['slope shares->oil fut no crisis'][1]:.1f}")

    charts = {"gco-periods": periods_chart, "gco-roll": roll_chart, "gco-markets": markets_chart, "gco-crashes": crash_chart, "gco-lead": lead_chart}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(log, indent=1, default=str))


if __name__ == "__main__":
    main()
