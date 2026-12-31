"""The charts of /articles/inflation-hedges-compared.

Writes assets/data/article-charts/inflation-hedges-compared.json and nothing else. US consumer prices and
ten-year bond yields come from Robert Shiller's US stock market data, US share and Treasury bill returns from
Kenneth French's data library, gold and 21 other commodity prices from the World Bank's monthly commodity
prices (The Pink Sheet), TIPS real yields from the Federal Reserve's TIPS yield curve and the fund prices
(TIP, IEF, GSG) from Yahoo Finance, all through the Finance Toolkit. The REIT returns come straight from
Nareit's monthly index file (FTSE Nareit U.S. Real Estate Index Series) until the Finance Toolkit has them as
get_reit_index_returns. Needs FINANCIAL_MODELING_PREP_API_KEY in the environment for the factor returns:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/inflation-hedges-compared.py

With --facts it also prints the numbers used in the text.
"""

import io
import json
import logging
import os
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from financetoolkit import Economics, FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "inflation-hedges-compared"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
NAREIT_URL = "https://www.reit.com/sites/default/files/returns/MonthlyHistoricalReturns.xls"
SHILLER = "Robert Shiller, US stock market data"
FRENCH = "Kenneth French Data Library"
WORLD_BANK = "World Bank, Commodity Price Data (The Pink Sheet)"
NAREIT_COPY = Path("/root/.cache/website-tools/inflation-hedges-compared/nareit-all-equity-reits.csv")
NAREIT = "Nareit, FTSE Nareit U.S. Real Estate Index Series"
END = "data to 31 December 2025"
START, STOP = "1972-01", "2025-12"
NAMES = ["Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
         "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel", "Zinc",
         "Gold", "Platinum", "Silver"]

# the US inflation surges of Neville, Draaisma, Funnell, Harvey and Van Hemert (2021) since 1972, and the one
# after their data ends (April 2021), dated with their rule: from the month inflation rises past 2% (or picks up
# again after falling below half its 24-month high) to the peak, when that peak is 5% or more
SURGES = {
    "1972 to 1974": ("1972-07", "1974-12"),
    "1977 to 1980": ("1977-02", "1980-03"),
    "1987 to 1990": ("1987-02", "1990-11"),
    "2007 to 2008": ("2007-09", "2008-07"),
    "2021 to 2022": ("2021-03", "2022-06"),
}
ASSETS = ["Shares", "Bonds", "Gold", "Commodities", "REITs"]


def rebalanced(prices: pd.DataFrame) -> pd.Series:
    """The value of an equally weighted basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


def nareit() -> pd.Series:
    """Monthly total returns of the FTSE Nareit All Equity REITs index as decimals.

    Nareit's site sometimes answers with a browser check instead of the file; then the copy saved by an earlier
    run is used.
    """
    raw = requests.get(NAREIT_URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=120).content
    if raw[:8] != bytes.fromhex("d0cf11e0a1b11ae1"):
        saved = pd.read_csv(NAREIT_COPY, index_col=0)["All Equity REITs"]
        saved.index = saved.index.astype(str)
        return saved
    sheet = pd.read_excel(io.BytesIO(raw), sheet_name="Index Data", header=None)
    dates = pd.to_datetime(sheet[0], errors="coerce")
    out = sheet.loc[dates.notna(), 22].astype(float) / 100
    out.index = dates[dates.notna()].dt.strftime("%Y-%m")
    NAREIT_COPY.parent.mkdir(parents=True, exist_ok=True)
    out.loc[START:STOP].rename("All Equity REITs").to_csv(NAREIT_COPY)
    return out


def load():
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
    prices = economics.get_commodity_prices(rounding=None)[NAMES].astype(float)
    shiller.index, prices.index = shiller.index.astype(str), prices.index.astype(str)

    market = Toolkit(["SPY"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1971-01-01",
                     end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    factors = market.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
    factors.index = factors.index.astype(str)
    toolkit = Toolkit(["TIP", "IEF", "GSG"], start_date="2003-12-01", end_date="2025-12-31",
                      enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    daily = toolkit.get_historical_data(period="daily")["Adj Close"]
    daily.index = daily.index.astype(str)
    funds = daily.groupby(daily.index.str[:7]).last()

    fixed_income = FixedIncome(start_date="2003-01-01", end_date="2025-12-31")
    real_yield = fixed_income.get_federal_reserve_yield_curve(curve="real", period="monthly")["10Y"]
    real_yield.index = real_yield.index.astype(str)

    cpi, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
    before = rate.shift(1)
    discount = (1 + rate / 12) ** -119
    bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1
    bills = factors["RF"]
    returns = pd.DataFrame({
        "Shares": factors["Mkt-RF"] + factors["RF"],
        "Bonds": bonds,
        "Gold": prices["Gold"].pct_change(),
        "Commodities": rebalanced(prices.loc["1971-12":STOP]).pct_change() + bills,
        "REITs": nareit(),
        "TIPS": funds["TIP"].pct_change(),
        "IEF": funds["IEF"].pct_change(),
        "GSG": funds["GSG"].pct_change(),
        "inflation": cpi.pct_change(),
    }).loc[START:STOP]
    return returns, cpi, real_yield, funds


def real_returns(returns: pd.DataFrame) -> pd.DataFrame:
    return (1 + returns.drop(columns="inflation")).div(1 + returns["inflation"], axis=0) - 1


def per_year(r: pd.Series) -> float:
    r = r.dropna()
    return float((1 + r).prod() ** (12 / len(r)) - 1) if len(r) else np.nan


def cumulative(r: pd.Series) -> float:
    return float((1 + r).prod() - 1) if r.notna().all() else np.nan


def surge_mask(index) -> pd.Series:
    mask = pd.Series(False, index=index)
    for a, b in SURGES.values():
        mask.loc[a:b] = True
    return mask


def r4(x):
    return None if x is None or (isinstance(x, float) and np.isnan(x)) else round(float(x), 4)


def build(returns, cpi, real_yield, funds):
    real = real_returns(returns)
    mask = surge_mask(real.index)
    charts, facts = {}, {}

    # 1. pooled: per year after inflation in the surges and in all other months
    inside = {a: per_year(real.loc[mask, a]) for a in ASSETS}
    outside = {a: per_year(real.loc[~mask, a]) for a in ASSETS}
    full = {a: per_year(real[a]) for a in ASSETS}
    yearly = (1 + returns).groupby(returns.index.str[:4]).prod() - 1
    yearly_real = (1 + yearly.drop(columns="inflation")).div(1 + yearly["inflation"], axis=0) - 1
    high = yearly["inflation"] > 0.05
    years_high = {a: float((1 + yearly_real.loc[high, a]).prod() ** (1 / high.sum()) - 1) for a in ASSETS}
    years_other = {a: float((1 + yearly_real.loc[~high, a]).prod() ** (1 / (~high).sum()) - 1) for a in ASSETS}
    charts["ihc-surges"] = {
        "type": "tabs",
        "title": "US asset returns after inflation in inflation surges",
        "source": f"{FRENCH}; {SHILLER}; {WORLD_BANK}; {NAREIT}, {END}",
        "note": [
            "The five surges are the periods in which US consumer price inflation over 12 months rose to a peak of 5% or more, dated with the rule of Neville, Draaisma, Funnell, Harvey and Van Hemert (2021): July 1972 to December 1974, February 1977 to March 1980, February 1987 to November 1990, September 2007 to July 2008 and March 2021 to June 2022. The last one came after their data ends and is dated with their rule. Together they are 141 of the 648 months from January 1972 to December 2025.",
            "Shares are the US stock market with dividends (Kenneth French), bonds a ten-year US government bond bought at par every month, gold the London price, commodities an equally weighted basket of 22 World Bank prices plus Treasury bill interest, and REITs the FTSE Nareit All Equity REITs index with dividends. All returns are after US consumer price inflation and before costs and taxes.",
            "Calendar years with inflation above 5% from December to December are 1973 to 1975, 1977 to 1981, 1990, 2021 and 2022: 11 of the 54 years.",
        ],
        "tabs": [
            {"type": "bar", "label": "Surges and other months",
             "subtitle": "Return per year after US inflation, in the five inflation surges and in all other months, January 1972 to December 2025",
             "x": ASSETS, "format": "percent",
             "series": [{"name": "In the five surges", "data": [r4(inside[a]) for a in ASSETS]},
                        {"name": "In all other months", "data": [r4(outside[a]) for a in ASSETS]}]},
            {"type": "bar", "label": "Calendar years",
             "subtitle": "Return per year after US inflation, in calendar years with inflation above 5% and in all other years, 1972 to 2025",
             "x": ASSETS, "format": "percent",
             "series": [{"name": "Years above 5%", "data": [r4(years_high[a]) for a in ASSETS]},
                        {"name": "Other years", "data": [r4(years_other[a]) for a in ASSETS]}]},
        ],
    }
    facts["surges"] = {"inside": inside, "outside": outside, "full_1972_2025": full, "months": int(mask.sum()),
                       "years_high": list(yearly.index[high]), "calendar_high": years_high, "calendar_other": years_other}

    # 2. each surge on its own, cumulative after inflation
    each = {name: {a: cumulative(real.loc[a_:b_, a]) for a in ASSETS + ["TIPS"]} for name, (a_, b_) in SURGES.items()}
    inflation = {name: float((1 + returns.loc[a:b, "inflation"]).prod() - 1) for name, (a, b) in SURGES.items()}
    tabs = []
    for name, (a, b) in SURGES.items():
        assets = ASSETS + (["TIPS"] if not np.isnan(each[name]["TIPS"]) else [])
        months = len(real.loc[a:b])
        tabs.append({"type": "bar", "label": name.replace(" to ", "-"),
                     "subtitle": f"Total return after US inflation from {pd.Period(a).strftime('%B %Y')} to {pd.Period(b).strftime('%B %Y')} ({months} months), when prices rose {inflation[name]:.0%}",
                     "x": assets, "format": "percent",
                     "series": [{"name": "Return after inflation", "data": [r4(each[name][x]) for x in assets]}]})
    charts["ihc-each"] = {
        "type": "tabs",
        "title": "US asset returns after inflation in each inflation surge",
        "source": f"{FRENCH}; {SHILLER}; {WORLD_BANK}; {NAREIT}; TIP fund prices via Yahoo Finance, {END}",
        "note": [
            "Each bar is the total return over the whole surge after US consumer price inflation, before costs and taxes. TIPS are the iShares TIPS Bond ETF (TIP), with distributions and after its fee, from December 2003, so they appear in the last two surges only.",
            "The surge of 2021 to 2022 came after the data of Neville and co-authors ends (April 2021), which makes it a test of their result on new data.",
        ],
        "tabs": tabs,
    }
    facts["each"] = each
    facts["inflation_in_surge"] = inflation

    # 3. TIPS in the last surge, and the real yield
    window = funds.loc["2021-02":STOP, ["TIP", "IEF"]]
    level = pd.DataFrame({
        "TIPS fund": window["TIP"] / window["TIP"].iloc[0] * 100,
        "Treasury fund": window["IEF"] / window["IEF"].iloc[0] * 100,
        "Consumer prices": cpi.loc["2021-02":STOP] / cpi.loc["2021-02"] * 100,
    })
    ry = real_yield.loc["2004-01":STOP]
    charts["ihc-tips"] = {
        "type": "tabs",
        "title": "TIPS and nominal Treasuries in the inflation surge of 2021 and 2022",
        "source": f"Fund prices with distributions via Yahoo Finance; {SHILLER}; Federal Reserve, TIPS yield curve (Gürkaynak, Sack and Wright), {END}",
        "note": [
            "TIP holds US Treasury Inflation-Protected Securities of all maturities and IEF nominal US government bonds of seven to ten years. Both are total returns with distributions, after the funds' fees, at the end of each month.",
            "The real yield is the ten-year zero-coupon yield of the Federal Reserve's fitted TIPS curve, at the end of each month: the return above inflation that a TIPS bond bought at that point pays if it is held to maturity.",
        ],
        "tabs": [
            {"type": "line", "label": "Fund values",
             "subtitle": "Total return of two US government bond funds and the US consumer price index, February 2021 = 100, monthly, February 2021 to December 2025",
             "x": list(level.index), "format": "number",
             "series": [{"name": c, "data": [r4(v) for v in level[c]]} for c in level.columns],
             "markers": [{"x": "2022-06", "label": "Inflation peaks"}]},
            {"type": "line", "label": "Real yield",
             "subtitle": "Ten-year US TIPS real yield, end of month, January 2004 to December 2025",
             "x": list(ry.index), "format": "percent", "area": True,
             "series": [{"name": "Ten-year real yield", "data": [r4(v) for v in ry]}],
             "markers": [{"x": "2007-09", "label": "2007 surge"}, {"x": "2021-03", "label": "2021 surge"}]},
        ],
    }
    facts["tips"] = {
        "real_yield": {m: float(real_yield.loc[m]) for m in ["2007-08", "2008-07", "2021-02", "2022-06", "2022-12", "2025-12"]},
        "surge_2021_nominal": {c: float(window[c].loc["2022-06"] / window[c].iloc[0] - 1) for c in ["TIP", "IEF"]},
        "cpi_2021_surge": float(cpi.loc["2022-06"] / cpi.loc["2021-02"] - 1),
        "to_2025_real": {c: float(level[c].iloc[-1] / level["Consumer prices"].iloc[-1] - 1) for c in level.columns[:2]},
    }

    # 4. long spans: share of rolling 10- and 20-year spans with a gain after inflation
    spans = {}
    for years in (10, 20):
        roll = np.exp(np.log1p(real[ASSETS]).rolling(12 * years).sum()) ** (1 / years) - 1
        spans[years] = {a: float((roll[a].dropna() > 0).mean()) for a in ASSETS}
        spans[f"{years} worst"] = {a: float(roll[a].min()) for a in ASSETS}
        spans[f"{years} count"] = int(roll["Shares"].notna().sum())
    charts["ihc-long"] = {
        "type": "tabs",
        "title": "How often US assets beat inflation over long spans",
        "source": f"{FRENCH}; {SHILLER}; {WORLD_BANK}; {NAREIT}, {END}",
        "note": [
            "Each span starts at the end of a month, from January 1972, and the last ends in December 2025: 529 ten-year and 409 twenty-year spans. They overlap, so they hold far fewer independent periods than their number suggests: 54 years hold about five separate ten-year periods and two to three twenty-year ones.",
            "Returns are after US consumer price inflation and before costs and taxes. Commodities are a basket of prices plus bill interest, before the cost of rolling futures, which an investor in a fund pays.",
        ],
        "tabs": [
            {"type": "bar", "label": f"{years} years",
             "subtitle": f"Share of rolling {years}-year spans with a gain after US inflation, 1972 to 2025",
             "x": ASSETS, "format": "percent",
             "series": [{"name": f"{years}-year spans with a gain", "data": [r4(spans[years][a]) for a in ASSETS]}]}
            for years in (20, 10)
        ],
    }
    facts["spans"] = spans

    # 5. checks: a rule that only knows inflation after it is published, and the commodity fund
    yoy = cpi.pct_change(12).loc[START:STOP]
    starts, below = [], 0
    for month, value in yoy.items():
        if value >= 0.05 and below >= 12:
            starts.append(month)
        below = below + 1 if value < 0.05 else 0
    after = pd.Series(False, index=real.index)
    positions = list(real.index)
    for month in starts:
        i = positions.index(month)
        after.iloc[i + 1:i + 13] = True
    late = {a: per_year(real.loc[after, a]) for a in ASSETS}
    since = real.loc["2006-08":STOP]
    fund_mask = surge_mask(since.index)
    fund = {
        "GSG fund": {"surges": per_year(since.loc[fund_mask, "GSG"]), "other": per_year(since.loc[~fund_mask, "GSG"]), "all": per_year(since["GSG"])},
        "Commodity basket": {"surges": per_year(since.loc[fund_mask, "Commodities"]), "other": per_year(since.loc[~fund_mask, "Commodities"]), "all": per_year(since["Commodities"])},
    }
    charts["ihc-checks"] = {
        "type": "tabs",
        "title": "Checks on the inflation hedges",
        "source": f"{FRENCH}; {SHILLER}; {WORLD_BANK}; {NAREIT}; GSG fund prices via Yahoo Finance, {END}",
        "note": [
            "The late buyer holds each asset for the 12 months after the month in which US inflation over 12 months first reached 5% after at least a year below it: from May 1973, May 1989, July 2008 and July 2021. Inflation above 5% ran on from 1973 into the 1980s, so the surge of 1977 to 1980 has no signal of its own.",
            "GSG is the iShares S&P GSCI Commodity-Indexed Trust, with its fee and the cost of rolling futures, from August 2006, its first full month. The basket is the same 22 World Bank prices plus bill interest as in the other charts.",
        ],
        "tabs": [
            {"type": "bar", "label": "Buying late",
             "subtitle": "Return per year after US inflation in the 12 months after inflation first reached 5%, four episodes, 1973 to 2022, and in the five surges",
             "x": ASSETS, "format": "percent",
             "series": [{"name": "After inflation reached 5%", "data": [r4(late[a]) for a in ASSETS]},
                        {"name": "In the five surges", "data": [r4(inside[a]) for a in ASSETS]}]},
            {"type": "bar", "label": "A commodity fund",
             "subtitle": "Return per year after US inflation of a commodity fund and the commodity basket, August 2006 to December 2025",
             "x": ["In the two surges", "In all other months", "All months"], "format": "percent",
             "series": [{"name": k, "data": [r4(v["surges"]), r4(v["other"]), r4(v["all"])]} for k, v in fund.items()]},
        ],
    }
    facts["late"] = {"starts": starts, "returns": late}
    facts["fund"] = fund
    return charts, facts


def main():
    returns, cpi, real_yield, funds = load()
    charts, facts = build(returns, cpi, real_yield, funds)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    if "--facts" in sys.argv:
        print(json.dumps(facts, indent=1, default=lambda v: round(float(v), 4)))


if __name__ == "__main__":
    main()
