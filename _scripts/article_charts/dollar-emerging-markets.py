"""The charts of /articles/dollar-emerging-markets.

Writes assets/data/article-charts/dollar-emerging-markets.json and nothing else. Everything comes through the
Finance Toolkit:

- monthly total returns of the Vanguard Emerging Markets Stock Index Fund (VEIEX, from May 1994) and the Vanguard
  500 Index Fund (VFINX), from adjusted daily closes (`Toolkit.get_historical_data`, Yahoo Finance);
- the ICE US Dollar Index (DX-Y.NYB), daily closes via Yahoo Finance;
- the stock market indices of seven emerging markets (Brazil, Mexico, South Korea, Taiwan, India, Indonesia, China)
  and five developed ones (Germany, United Kingdom, Japan, France, Australia), price indices in their own currency;
- the Bank for International Settlements' daily exchange rates per US dollar (`Economics.get_exchange_rates`);
- the Developed ex US market return of Kenneth French's data library, Mkt-RF plus RF (`get_factor_returns`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/dollar-emerging-markets.py

Months run from June 1994 (the first full month of VEIEX) to December 2025; the country panel from August 1997,
when every index has data. The dollar's swings are dated by a 20% rule on month-end closes: a high is confirmed once
the index has fallen 20% from it, a low once it has risen 20%.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "dollar-emerging-markets"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
SOURCE = ("Vanguard Emerging Markets Stock Index Fund (VEIEX) and Vanguard 500 Index Fund (VFINX) with dividends, "
          "ICE US Dollar Index, all via Yahoo Finance; data to 31 December 2025")
SOURCE_TENTHS = ("Vanguard Emerging Markets Stock Index Fund (VEIEX) and Vanguard 500 Index Fund (VFINX) with "
                 "dividends, ICE US Dollar Index, all via Yahoo Finance; Kenneth R. French Data Library, Developed ex US "
                 "market return; data to 31 December 2025")
EMERGING = {"^BVSP": "Brazil", "^MXX": "Mexico", "^KS11": "South Korea", "^TWII": "Taiwan", "^BSESN": "India",
            "^JKSE": "Indonesia", "000001.SS": "China"}
DEVELOPED = {"^GDAXI": "Germany", "^FTSE": "United Kingdom", "^N225": "Japan", "^FCHI": "France", "^AXJO": "Australia"}


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def monthly(frame):
    frame = frame.copy()
    frame.index = pd.to_datetime(frame.index.astype(str))
    frame = frame[frame.index.dayofweek < 5]
    return frame.resample("ME").last()


def swings(level, threshold=0.2):
    """Highs and lows of a monthly series, each confirmed by a move of `threshold` the other way."""
    points, trend, ext_day, ext = [], None, level.index[0], level.iloc[0]
    start = level.iloc[0]
    for day, value in level.items():
        if trend is None:
            if value / start - 1 >= threshold:
                trend, ext_day, ext = "up", day, value
            elif value / start - 1 <= -threshold:
                trend, ext_day, ext = "down", day, value
        elif trend == "up":
            if value > ext:
                ext_day, ext = day, value
            elif value / ext - 1 <= -threshold:
                points.append((ext_day, "high"))
                trend, ext_day, ext = "down", day, value
        else:
            if value < ext:
                ext_day, ext = day, value
            elif value / ext - 1 >= threshold:
                points.append((ext_day, "low"))
                trend, ext_day, ext = "up", day, value
    return points


def main():
    toolkit = Toolkit(["VEIEX", "VFINX", "DX-Y.NYB"] + list(EMERGING) + list(DEVELOPED), api_key=KEY,
                      start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None,
                      enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    adjusted, close = monthly(history["Adj Close"]), monthly(history["Close"])

    economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
    fx = economics.get_exchange_rates(countries=list(EMERGING.values())).astype(float)
    fx.index = pd.to_datetime(fx.index.astype(str))
    fx = fx.ffill().resample("ME").last()

    factors = toolkit.performance.get_factor_returns(region="Developed ex US", period="monthly")
    factors.index = pd.to_datetime(factors.index.astype(str)).to_period("M").to_timestamp("M")
    developed = (factors["Mkt-RF"] + factors["RF"]).astype(float)

    returns = adjusted[["VEIEX", "VFINX"]].pct_change()
    returns["Dollar"] = close["DX-Y.NYB"].pct_change()
    returns["Developed"] = developed.reindex(returns.index)
    returns = returns.loc["1994-06":"2025-12"]
    em, us, dollar = returns["VEIEX"], returns["VFINX"], returns["Dollar"]
    charts = {}

    # 1. returns by tenth of months ranked on the dollar's change
    tenth = pd.qcut(dollar, 10, labels=False) + 1
    by_tenth = returns.groupby(tenth).mean()
    x_tenths = [f"{i}" for i in range(1, 11)]
    top, bottom = tenth == 10, tenth == 1
    gap = em - us
    fit = sm.OLS(gap, sm.add_constant(dollar)).fit()
    print("months", len(returns), "top tenth", returns[top].mean().round(4).to_dict())
    print("bottom tenth", returns[bottom].mean().round(4).to_dict(), "other", returns[~top].mean().round(4).to_dict())
    print("EM minus US on dollar", fit.params.round(3).to_dict(), fit.tvalues.round(1).to_dict())
    test = stats.ttest_ind(gap[top], gap[~top], equal_var=False)
    print("top tenth gap vs other months t", round(test.statistic, 1))
    common = dict(title="Average monthly return by the dollar's move",
                  subtitle="total return in US dollars, months from June 1994 to December 2025 in ten groups by the "
                           "dollar index's change, 1 = fell most, 10 = rose most",
                  xname="Tenth of months by the dollar's change", format="percent")
    charts["dem-tenths"] = {
        "type": "tabs", "title": common["title"], "source": SOURCE_TENTHS,
        "note": [
            f"Each group holds 37 or 38 of the 379 months. In the tenth of months in which the dollar index rose most "
            f"(by {by_tenth.loc[10, 'Dollar']:.1%} on average) the emerging markets fund returned "
            f"{by_tenth.loc[10, 'VEIEX']:.1%} and the S&P 500 fund {by_tenth.loc[10, 'VFINX']:.1%}.",
            f"Regressed on the dollar index's monthly change, the return of the emerging markets fund minus the "
            f"S&P 500 fund has a slope of {fit.params['Dollar']:.2f} (t-value {fit.tvalues['Dollar']:.1f}).",
            "Developed ex US is Kenneth French's market return of the developed markets outside the US, in US dollars.",
        ],
        "tabs": [
            dict(common, type="bar", label="Emerging and US", x=x_tenths, series=[
                {"name": "Emerging markets", "data": [r(v) for v in by_tenth["VEIEX"]]},
                {"name": "S&P 500", "data": [r(v) for v in by_tenth["VFINX"]]}]),
            dict(common, type="bar", label="With other developed markets", x=x_tenths, series=[
                {"name": "Emerging markets", "data": [r(v) for v in by_tenth["VEIEX"]]},
                {"name": "Developed ex US", "data": [r(v) for v in by_tenth["Developed"]]},
                {"name": "S&P 500", "data": [r(v) for v in by_tenth["VFINX"]]}]),
        ],
    }
    dev_fit = sm.OLS(returns["Developed"] - us, sm.add_constant(dollar)).fit()
    em_dev = sm.OLS(em - returns["Developed"], sm.add_constant(dollar)).fit()
    print("Developed minus US on dollar", round(dev_fit.params["Dollar"], 2), round(dev_fit.tvalues["Dollar"], 1))
    print("EM minus developed on dollar", round(em_dev.params["Dollar"], 2), round(em_dev.tvalues["Dollar"], 1))

    # 2. rolling five-year correlation with the dollar
    rolling_em = em.rolling(60).corr(dollar).dropna()
    rolling_us = us.rolling(60).corr(dollar).reindex(rolling_em.index)
    before, after = returns.loc[:"2007-12"], returns.loc["2008-01":]
    late = returns.loc["2010-01":]
    for label, part in [("before 2008", before), ("from 2008", after), ("from 2010", late),
                        ("to 2014", returns.loc[:"2014-12"]), ("from 2015", returns.loc["2015-01":])]:
        g = sm.OLS(part["VEIEX"] - part["VFINX"], sm.add_constant(part["Dollar"])).fit()
        print(label, "corr EM", round(part["VEIEX"].corr(part["Dollar"]), 2), "corr US",
              round(part["VFINX"].corr(part["Dollar"]), 2), "gap slope", round(g.params["Dollar"], 2),
              round(g.tvalues["Dollar"], 1))
    inter = returns.assign(post=(returns.index >= "2008-01-01").astype(float))
    inter["dollar_post"] = inter["Dollar"] * inter["post"]
    fit_i = sm.OLS(inter["VEIEX"], sm.add_constant(inter[["Dollar", "post", "dollar_post"]])).fit()
    print("EM slope change from 2008", round(fit_i.params["dollar_post"], 2), round(fit_i.tvalues["dollar_post"], 1))
    charts["dem-corr"] = {
        "type": "line", "title": "Correlation of share returns with the dollar index",
        "subtitle": "monthly returns in US dollars, over the five years to each month, May 1999 to December 2025",
        "x": [d.strftime("%Y-%m") for d in rolling_em.index],
        "series": [{"name": "Emerging markets", "data": [r(v, 3) for v in rolling_em]},
                   {"name": "S&P 500", "data": [r(v, 3) for v in rolling_us]}],
        "format": "ratio", "source": SOURCE,
        "markers": [{"x": "2008-09", "label": "Lehman Brothers fails"}],
        "note": [
            f"A correlation of -1 would mean the two always moved in opposite directions, 0 no link. Over single "
            f"months, the correlation of the emerging markets fund with the dollar index was "
            f"{before['VEIEX'].corr(before['Dollar']):.2f} from June 1994 to December 2007 and "
            f"{after['VEIEX'].corr(after['Dollar']):.2f} from January 2008 to December 2025.",
            f"The split at 2008 was chosen after looking at the data. The change in the fund's slope on the dollar "
            f"has a t-value of {fit_i.tvalues['dollar_post']:.1f}; without 2008 and 2009 the later correlation is "
            f"{late['VEIEX'].corr(late['Dollar']):.2f}.",
        ],
    }

    # 3. local share prices and currencies against the dollar, after the S&P 500's move
    panel = pd.DataFrame({"Dollar": close["DX-Y.NYB"].pct_change(), "US": adjusted["VFINX"].pct_change()})
    local = pd.DataFrame({name: close[t].pct_change() for t, name in {**EMERGING, **DEVELOPED}.items()})
    currency = pd.DataFrame({name: (1 / fx[name]).pct_change() for name in EMERGING.values()})
    panel, local, currency = (f.loc["1997-08":"2025-12"] for f in (panel, local, currency))
    x_panel = sm.add_constant(panel[["Dollar", "US"]])
    share_slope = {m: sm.OLS(local[m], x_panel, missing="drop").fit().params["Dollar"] for m in local}
    fx_slope = {m: sm.OLS(currency[m], x_panel, missing="drop").fit().params["Dollar"] for m in currency}
    em_local = sm.OLS(local[list(EMERGING.values())].mean(axis=1), x_panel).fit()
    dev_local = sm.OLS(local[list(DEVELOPED.values())].mean(axis=1), x_panel).fit()
    em_fx = sm.OLS(currency.mean(axis=1), x_panel).fit()
    em_local_raw = sm.OLS(local[list(EMERGING.values())].mean(axis=1), sm.add_constant(panel["Dollar"])).fit()
    em_fx_raw = sm.OLS(currency.mean(axis=1), sm.add_constant(panel["Dollar"])).fit()
    print("EM local", em_local.params.round(2).to_dict(), em_local.tvalues.round(1).to_dict())
    print("developed local", dev_local.params.round(2).to_dict(), dev_local.tvalues.round(1).to_dict())
    print("EM currencies", em_fx.params.round(2).to_dict(), em_fx.tvalues.round(1).to_dict())
    print("without the S&P 500: EM local", round(em_local_raw.params["Dollar"], 2), "currencies",
          round(em_fx_raw.params["Dollar"], 2))
    print({k: round(v, 2) for k, v in share_slope.items()}, {k: round(v, 2) for k, v in fx_slope.items()})
    strongest = panel["Dollar"] >= panel["Dollar"].quantile(0.9)
    top_local = local[list(EMERGING.values())][strongest].mean(axis=1).mean()
    top_fx = currency[strongest].mean(axis=1).mean()
    print("strongest tenth of dollar months", strongest.sum(), "EM local", round(top_local, 4), "currencies", round(top_fx, 4))
    order = list(EMERGING.values()) + list(DEVELOPED.values())
    panel_source = ("Stock market indices in their own currency and ICE US Dollar Index via Yahoo Finance; Bank for "
                    "International Settlements, exchange rates; Vanguard 500 Index Fund (VFINX); data to 31 December 2025")
    charts["dem-local"] = {
        "type": "tabs", "title": "Change for a 10% rise in the dollar index", "source": panel_source,
        "note": [
            "Each bar is the slope of a regression of the monthly change on the dollar index's monthly change and the "
            "S&P 500 fund's return in the same month, August 1997 to December 2025, multiplied by ten. It shows what "
            "came with a rise of the dollar beyond what Wall Street did that month.",
            f"Averaged over the seven markets, share prices in their own currency moved by "
            f"{em_local.params['Dollar'] * 10:.1f}% (t-value {em_local.tvalues['Dollar']:.1f}) and the currencies by "
            f"{em_fx.params['Dollar'] * 10:.1f}% (t-value {em_fx.tvalues['Dollar']:.1f}). Averaged over the five "
            f"developed markets, share prices moved by {dev_local.params['Dollar'] * 10:.1f}% "
            f"(t-value {dev_local.tvalues['Dollar']:.1f}). In the tenth of months in which the dollar index rose most, emerging market share prices fell "
            f"{-top_local:.1%} in their own currency on average and their currencies {-top_fx:.1%}, so a currency "
            f"hedge would have removed about half of the loss.",
            "The indices are price indices without dividends, and China is the Shanghai Composite. The currencies of "
            "the developed markets are left out: the euro, pound and yen make up most of the dollar index itself.",
        ],
        "tabs": [
            {"type": "bar", "label": "Share prices in own currency",
             "title": "Change in share prices for a 10% rise in the dollar index",
             "subtitle": "in each market's own currency, beyond the S&P 500's move, monthly, August 1997 to December 2025",
             "x": order, "series": [{"name": "Share prices", "data": [r(share_slope[m] / 10) for m in order]}],
             "format": "percent"},
            {"type": "bar", "label": "Emerging market currencies",
             "title": "Change in emerging market currencies for a 10% rise in the dollar index",
             "subtitle": "value in US dollars, beyond the S&P 500's move, monthly, August 1997 to December 2025",
             "x": list(EMERGING.values()),
             "series": [{"name": "Currency", "data": [r(fx_slope[m] / 10) for m in EMERGING.values()]}],
             "format": "percent"},
        ],
    }

    # 4. the dollar's long swings
    level = close["DX-Y.NYB"].loc["1994-05":"2025-12"]
    growth = adjusted[["VEIEX", "VFINX"]].loc["1994-05":"2025-12"]
    points = swings(level)
    print("swings", [(str(d.date()), k, round(level[d], 1)) for d, k in points])
    edges = [level.index[0]] + [d for d, _ in points] + [level.index[-1]]
    for a, b in zip(edges[:-1], edges[1:]):
        print(a.date(), b.date(), "dollar", round(level[b] / level[a] - 1, 3), "EM", round(growth.VEIEX[b] / growth.VEIEX[a], 2),
              "US", round(growth.VFINX[b] / growth.VFINX[a], 2))
    peak_2022 = level.loc["2022"].idxmax()
    print("from", peak_2022.date(), "dollar", round(level.iloc[-1] / level[peak_2022] - 1, 3), "EM",
          round(growth.VEIEX.iloc[-1] / growth.VEIEX[peak_2022] - 1, 2), "US", round(growth.VFINX.iloc[-1] / growth.VFINX[peak_2022] - 1, 2))
    relative = (growth.VEIEX / growth.VEIEX.iloc[0]) / (growth.VFINX / growth.VFINX.iloc[0]) * 100
    print("relative", {str(d.date()): round(relative[d]) for d in edges + [peak_2022]})
    charts["dem-cycles"] = {
        "type": "line", "title": "Emerging markets against US shares, and the dollar index",
        "subtitle": "total return of the emerging markets fund relative to the S&P 500 fund (May 1994 = 100) and the "
                    "dollar index (right axis), month-end, May 1994 to December 2025",
        "x": [d.strftime("%Y-%m") for d in level.index],
        "series": [{"name": "Emerging markets relative to US", "data": [r(v, 1) for v in relative]},
                   {"name": "Dollar index", "data": [r(v, 1) for v in level], "axis": 1}],
        "format": "number", "format2": "number", "source": SOURCE,
        "markers": [{"x": d.strftime("%Y-%m"), "label": f"Dollar {kind}"} for d, kind in points]
                   + [{"x": peak_2022.strftime("%Y-%m"), "label": "2022 high"}],
        "note": [
            "A high or low of the dollar index counts once the index has moved 20% the other way from it, on "
            "month-end closes. The first span starts in May 1994, when the emerging markets fund began, not at a "
            "turning point, and the dollar's rise from 2008 had not been followed by a fall of 20% by December 2025.",
            "The relative line is the fund's growth divided by the S&P 500 fund's: it falls when emerging markets "
            "do worse than US shares, whatever both do.",
        ],
    }

    # 5. calendar years
    yearly = adjusted[["VEIEX", "VFINX"]].resample("YE").last().pct_change().loc["1995":"2025"]
    yearly["Dollar"] = close["DX-Y.NYB"].resample("YE").last().pct_change().loc["1995":"2025"]
    yearly["Gap"] = yearly.VEIEX - yearly.VFINX
    up = yearly[yearly.Dollar > 0]
    down = yearly[yearly.Dollar <= 0]
    t_years = stats.ttest_ind(up.Gap, down.Gap, equal_var=False)
    nxt = yearly.Gap.shift(-1)
    t_next = stats.ttest_ind(nxt[yearly.Dollar > 0].dropna(), nxt[yearly.Dollar <= 0].dropna(), equal_var=False)
    print("up years", len(up), round(up.Gap.mean(), 3), (up.Gap < 0).sum(), "down years", len(down), round(down.Gap.mean(), 3),
          (down.Gap > 0).sum(), "t", round(t_years.statistic, 1), "corr", round(yearly.Gap.corr(yearly.Dollar), 2))
    print("next year after up", round(nxt[yearly.Dollar > 0].mean(), 3), "after down", round(nxt[yearly.Dollar <= 0].mean(), 3),
          "t", round(t_next.statistic, 1), "corr", round(nxt.corr(yearly.Dollar), 2))
    print(yearly.round(3).to_string())
    years = [str(d.year) for d in yearly.index]
    charts["dem-years"] = {
        "type": "scatter", "title": "Emerging markets minus US shares against the dollar index, by year",
        "subtitle": "calendar-year total return of the emerging markets fund minus the S&P 500 fund, against the "
                    "dollar index's change, 1995 to 2025",
        "xname": "Change in the dollar index", "yname": "Emerging markets minus S&P 500",
        "xformat": "percent", "yformat": "percent", "highlight": years.index("2005"),
        "points": [{"name": y, "x": r(d), "y": r(g)} for y, d, g in zip(years, yearly.Dollar, yearly.Gap)],
        "source": SOURCE,
        "note": [
            f"In the {len(up)} years in which the dollar index rose, emerging markets trailed the S&P 500 fund by "
            f"{-up.Gap.mean():.0%} on average; in the {len(down)} years in which it fell, they led by "
            f"{down.Gap.mean():.0%}. The difference has a t-value of {-t_years.statistic:.1f}, so with 31 years it "
            f"could be chance.",
            f"The dollar's change in one year says little about the next: after a rising year emerging markets "
            f"trailed by {-nxt[yearly.Dollar > 0].mean():.0%} on average the following year, after a falling year "
            f"they led by {nxt[yearly.Dollar <= 0].mean():.0%} (t-value {-t_next.statistic:.1f}).",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
