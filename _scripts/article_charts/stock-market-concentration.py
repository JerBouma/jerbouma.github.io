"""The charts of /articles/stock-market-concentration.

Writes assets/data/article-charts/stock-market-concentration.json and nothing else. Through the Finance Toolkit:

- the S&P 500 members at every year-end from 2000 to 2025 (`Discovery.get_index_constituents`), their month-end
  closes from FinancialModelingPrep and the basic weighted average shares of their yearly income statements;
- for the 30 largest companies of each year-end, the month-end closes and total-return closes (dividends reinvested)
  from Yahoo Finance (`get_historical_data(enforce_source="YahooFinance")`), because FinancialModelingPrep repeats an
  old close for months on end for some of them (Intel from 2003 to 2006) and has no dividends for General Electric
  from 2001 to 2006;
- FinancialModelingPrep's daily market capitalisation of those 30 names, used where the price times the year's
  average shares differs from it by more than 8% (a merger or a large buyback in the year: AIG, JPMorgan in 2004,
  Procter & Gamble in 2005, AT&T and General Electric in 2015, Broadcom in 2023), except for Berkshire Hathaway,
  whose FinancialModelingPrep value counts the company about 1.7 times over, and Bank of America in 2005, whose
  FinancialModelingPrep value already counts the MBNA shares issued on 1 January 2006;
- Kenneth French's market return (Mkt-RF plus RF, `toolkit.performance.get_factor_returns`) and his portfolios formed
  on size: the number of firms and their average market value per NYSE size decile, which add up to the market value
  of all US common stocks in CRSP, and the value-weighted returns of the deciles from July 1926.

The ten largest companies are counted once each (Alphabet's two share classes are one company), with Berkshire
Hathaway added before it joined the S&P 500 in 2010. The raw data is cached in CACHE.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/stock-market-concentration.py
"""

import io
import json
import logging
import os
import time
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import requests

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "stock-market-concentration"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("MCN_CACHE", "/root/.cache/website-tools/market-concentration"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
FIRST, LAST = 2000, 2025
KEN_FRENCH_URL = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
DATA_END = "data to 31 December 2025"
SOURCE_SHARE = ("S&P 500 members, prices and income statements via FinancialModelingPrep and Yahoo Finance; "
                f"Kenneth French Data Library, portfolios formed on size (CRSP); {DATA_END}")
SOURCE_RETURNS = ("Prices with dividends via Yahoo Finance; Kenneth French Data Library, market return and "
                  f"portfolios formed on size (CRSP); {DATA_END}")
DECILES = ["Lo 10", "2-Dec", "3-Dec", "4-Dec", "5-Dec", "6-Dec", "7-Dec", "8-Dec", "9-Dec", "Hi 10"]
FMP_WRONG = {"BRK-B"}  # FMP's market cap counts Berkshire about 1.7 times over
KEEP_OWN = {("BAC", 2005)}  # FMP's value counts MBNA's shares a day early


def r(x, digits=4):
    return None if x is None or pd.isna(x) or np.isinf(x) else round(float(x), digits)


def values(series, digits=4):
    return [r(v, digits) for v in series]


def cagr(returns):
    returns = pd.Series(returns).dropna()
    return (1 + returns).prod() ** (1 / len(returns)) - 1


# ---------------------------------------------------------------- data

def members():
    path = CACHE / "members.pkl"
    if not path.exists():
        from financetoolkit import Discovery

        discovery = Discovery(api_key=KEY)
        pd.to_pickle({y: discovery.get_index_constituents("S&P 500", date=f"{y}-12-31") for y in range(1989, LAST + 1)}, path)
    return pd.read_pickle(path)


def fmp_panel(member_lists):
    """Month-end closes and basic weighted average shares of every member, in groups of 50 (cached)."""
    from financetoolkit import Toolkit

    tickers = sorted(set().union(*[set(m.index) for m in member_lists.values()]) | {"BRK-B"})
    (CACHE / "px").mkdir(parents=True, exist_ok=True)
    (CACHE / "is").mkdir(parents=True, exist_ok=True)
    for i in range(0, len(tickers), 50):
        group = tickers[i:i + 50]
        prices, statements = CACHE / "px" / f"{i:05d}.pkl", CACHE / "is" / f"{i:05d}.pkl"
        if not prices.exists():
            toolkit = Toolkit(group, api_key=KEY, start_date="1989-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            pd.to_pickle(toolkit.get_historical_data(period="monthly")[["Close", "Adj Close"]], prices)
        if not statements.exists():
            toolkit = Toolkit(group, api_key=KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            pd.to_pickle(toolkit.get_income_statement(), statements)
    close = pd.concat([pd.read_pickle(f)["Close"] for f in sorted((CACHE / "px").glob("*.pkl"))], axis=1)
    close = close.loc[:, ~close.columns.duplicated()]
    close.index = close.index.astype(str)
    statements = pd.concat([pd.read_pickle(f) for f in sorted((CACHE / "is").glob("*.pkl"))])
    basic = statements.xs("Weighted Average Shares", level=1)
    diluted = statements.xs("Weighted Average Shares Diluted", level=1)
    basic, diluted = basic[~basic.index.duplicated()], diluted[~diluted.index.duplicated()]
    return close, basic.where(basic > 0, diluted)


def shares_at(shares, tickers, year):
    """The basic shares of the latest fiscal year that ended in or before the year."""
    columns = [p for p in shares.columns if p.year <= year]
    return shares.reindex(tickers)[columns].ffill(axis=1).iloc[:, -1]


def year_end_values(member_lists, close, shares, prices=None, fmp_caps=None):
    """Market value of every member at each year-end, one line per company, largest first."""
    out = {}
    for year in range(FIRST, LAST + 1):
        table = member_lists[year]
        tickers = list(table.index) + (["BRK-B"] if "BRK-B" not in table.index else [])
        price = close.loc[f"{year}-12"].reindex(tickers)
        if prices is not None:
            better = prices.loc[f"{year}-12"].reindex(tickers)
            price = better.where(better.notna(), price)
        value = (price * shares_at(shares, tickers, year)).dropna()
        value = value[value > 0]
        if fmp_caps is not None:
            for ticker in value.index:
                cap = fmp_caps.get(f"{ticker}|{year}")
                if cap and ticker not in FMP_WRONG and (ticker, year) not in KEEP_OWN and abs(value[ticker] / cap - 1) > 0.08:
                    value[ticker] = cap
        company = table["CIK"].astype(str).reindex(value.index).fillna("BRK")
        company = company.where(~company.isin(["nan", "None", ""]), value.index)
        frame = pd.DataFrame({"value": value, "company": company}).sort_values("value", ascending=False)
        out[year] = frame.drop_duplicates("company")["value"]
    return out


def yahoo_prices(largest):
    path = CACHE / "yahoo.pkl"
    if not path.exists():
        from financetoolkit import Toolkit

        names = sorted(set(sum([list(largest[y].index[:30]) for y in largest], [])))
        toolkit = Toolkit(names, api_key=KEY, start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
        data = toolkit.get_historical_data(period="monthly", enforce_source="YahooFinance")
        pd.to_pickle((data["Close"], data["Adj Close"], None), path)
    close, adjusted, _ = pd.read_pickle(path)
    close.index, adjusted.index = close.index.astype(str), adjusted.index.astype(str)
    return close, adjusted


def fmp_market_caps(largest):
    path = CACHE / "fmpcap.json"
    caps = json.loads(path.read_text()) if path.exists() else {}
    for year, value in largest.items():
        for ticker in value.index[:30]:
            key = f"{ticker}|{year}"
            if key in caps:
                continue
            for wait in (0, 5, 20):
                time.sleep(wait)
                try:
                    answer = requests.get("https://financialmodelingprep.com/stable/historical-market-capitalization",
                                          params={"symbol": ticker, "from": f"{year}-12-24", "to": f"{year}-12-31", "apikey": KEY}, timeout=30).json()
                    break
                except requests.RequestException:
                    answer = None
            caps[key] = answer[0]["marketCap"] if isinstance(answer, list) and answer else None
            path.write_text(json.dumps(caps))
    return caps


def french_size():
    """Number of firms, average firm size and value-weighted returns of the NYSE size deciles, monthly from July 1926."""
    path = CACHE / "french" / "Portfolios_Formed_on_ME.csv"
    if not path.exists():
        answer = requests.get(KEN_FRENCH_URL + "Portfolios_Formed_on_ME_CSV.zip", headers={"User-Agent": "Mozilla/5.0"}, timeout=60)
        answer.raise_for_status()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(zipfile.ZipFile(io.BytesIO(answer.content)).read("Portfolios_Formed_on_ME.csv"))
    lines = path.read_text().splitlines()

    def table(title):
        start = [i for i, line in enumerate(lines) if line.strip() == title][0]
        header = [h.strip() for h in lines[start + 1].split(",")]
        rows = []
        for line in lines[start + 2:]:
            parts = line.split(",")
            if len(parts) < 5 or not parts[0].strip().isdigit():
                break
            rows.append(parts)
        frame = pd.DataFrame(rows, columns=header).set_index(header[0]).astype(float)
        frame.index = pd.PeriodIndex([f"{d.strip()[:4]}-{d.strip()[4:]}" for d in frame.index], freq="M")
        return frame[DECILES]

    return table("Number of Firms in Portfolios"), table("Average Firm Size"), table("Average Value Weight Returns -- Monthly") / 100


def market_returns():
    path = CACHE / "factors.pkl"
    if not path.exists():
        from financetoolkit import Toolkit

        toolkit = Toolkit(["SPY"], api_key=KEY, start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
        pd.to_pickle(toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly"), path)
    factors = pd.read_pickle(path)
    factors.index = factors.index.astype(str)
    return (factors["Mkt-RF"] + factors["RF"]).loc[:"2025-12"]


# ---------------------------------------------------------------- main

def main():
    member_lists = members()
    close, shares = fmp_panel(member_lists)
    first = year_end_values(member_lists, close, shares)
    yahoo_close, yahoo_total = yahoo_prices(first)
    caps = fmp_market_caps(year_end_values(member_lists, close, shares, yahoo_close))
    largest = year_end_values(member_lists, close, shares, yahoo_close, caps)

    firms, size, decile_returns = french_size()
    total_us = (firms * size).sum(axis=1) * 1e6  # the row of a month holds the values at the end of the month before
    market = market_returns()

    years = list(range(FIRST, LAST + 1))
    us_total = {y: total_us[pd.Period(f"{y + 1}-01", "M")] for y in years}
    top_ten = {y: largest[y].iloc[:10] for y in years}
    print("top ten 2024 $B", (top_ten[2024] / 1e9).round(0).to_dict())
    share = pd.Series({y: top_ten[y].sum() / us_total[y] for y in years})
    share_top1 = pd.Series({y: largest[y].iloc[0] / us_total[y] for y in years})
    share_sp = pd.Series({y: top_ten[y].sum() / largest[y].sum() for y in years if y >= 2015})
    effective = pd.Series({y: 1 / ((largest[y] / us_total[y]) ** 2).sum() for y in years})
    charts = {}

    for y in (2000, 2002, 2007, 2014, 2019, 2024, 2025):
        print(y, "top ten", r(share[y], 3), "largest", largest[y].index[0], r(share_top1[y], 3), "effective", round(effective[y]),
              "US total $T", r(us_total[y] / 1e12, 1), "names", " ".join(top_ten[y].index))
    print("S&P 500 share", share_sp.round(3).to_dict())
    print("lowest share", share.idxmin(), r(share.min(), 3))

    # 1. the share of the ten largest
    x = [str(y) for y in years]
    charts["mcn-share"] = {
        "type": "tabs",
        "title": "Share of the ten largest US companies",
        "tabs": [
            {"label": "Whole US market", "type": "line", "title": "Share of the ten largest US companies in the US stock market",
             "subtitle": "Market value of the ten largest companies as a share of all US common stocks, at each year-end, 2000 to 2025",
             "x": x, "format": "percent", "yname": "Share of the market",
             "series": [{"name": "Ten largest", "data": values(share), "area": True},
                        {"name": "Largest one", "data": values(share_top1)}],
             "source": SOURCE_SHARE,
             "note": ["Each company is counted once, with all its shares: the closing price at the year-end times the average number of shares of its latest fiscal year, or FinancialModelingPrep's market value where a merger or buyback in the year makes the average wrong. Alphabet's two listed share classes are one company, and Berkshire Hathaway is included before it joined the S&P 500 in 2010.",
                      "The market is every US common stock in CRSP, the total of Kenneth French's portfolios formed on size (the number of firms times their average market value). It leaves out foreign companies and funds."]},
            {"label": "S&P 500", "type": "line", "title": "Share of the ten largest companies in the S&P 500",
             "subtitle": "Market value of the ten largest S&P 500 companies as a share of all S&P 500 companies, at each year-end, 2015 to 2025",
             "x": [str(y) for y in share_sp.index], "format": "percent", "yname": "Share of the index",
             "series": [{"name": "Ten largest", "data": values(share_sp), "area": True}],
             "source": SOURCE_SHARE,
             "note": ["Counted with all shares, as in the first tab. S&P weighs its index by the shares that are freely traded, which gives the largest companies a little less weight. Before 2015 the data misses too many companies that later left the index to add up the whole S&P 500."]},
            {"label": "Effective number", "type": "line", "title": "Effective number of companies in the US stock market",
             "subtitle": "The number of equal-sized companies that would be as concentrated as the market, at each year-end, 2000 to 2025",
             "x": x, "format": "number", "yname": "Companies",
             "series": [{"name": "Effective number", "data": values(effective, 1)}],
             "source": SOURCE_SHARE,
             "note": ["One divided by the sum of the squared market weights of the companies (the inverse of the Herfindahl index). A market of 100 companies of equal size has an effective number of 100; the more the largest weigh, the lower it is."]},
        ],
    }

    # 2. the ten largest against the rest in the year after
    rows = {}
    for y in years[:-1]:
        weights = top_ten[y] / top_ten[y].sum()
        months = [str(p) for p in pd.period_range(f"{y + 1}-01", f"{y + 1}-12", freq="M")]
        prices = yahoo_total.reindex(columns=weights.index).loc[[f"{y}-12"] + months]
        monthly = prices.pct_change().iloc[1:]
        monthly = monthly.apply(lambda column: column.fillna(market.loc[months]))  # not needed from 2000, kept for safety
        top_return = (weights * (1 + monthly).prod()).sum() - 1
        market_return = (1 + market.loc[months]).prod() - 1
        rest_return = (market_return - share[y] * top_return) / (1 - share[y])
        rows[y + 1] = {"top": top_return, "rest": rest_return, "market": market_return, "weight": share[y],
                       "missing": int(prices.isna().any().sum())}
    yearly = pd.DataFrame(rows).T
    yearly["gap"] = yearly["top"] - yearly["rest"]
    print(yearly.round(3).to_string())
    full, before, after = yearly.loc[2001:2025], yearly.loc[2001:2012], yearly.loc[2013:2025]
    for name, part in (("2001-2025", full), ("2001-2012", before), ("2013-2025", after)):
        gap = part["gap"]
        print(name, "ten", r(cagr(part["top"]), 4), "rest", r(cagr(part["rest"]), 4), "market", r(cagr(part["market"]), 4),
              "years ahead", int((gap > 0).sum()), len(gap), "mean gap", r(gap.mean(), 4), "t", r(gap.mean() / gap.std() * np.sqrt(len(gap)), 2))
    without = yearly.loc[2001:2022]
    print("2001-2022 ten", r(cagr(without["top"]), 4), "rest", r(cagr(without["rest"]), 4))
    wealth = pd.DataFrame({"top": (1 + yearly["top"]).cumprod(), "rest": (1 + yearly["rest"]).cumprod()})
    print("$1 in ten", r(wealth["top"].iloc[-1], 2), "rest", r(wealth["rest"].iloc[-1], 2))
    print("ratio 2012", r(wealth.loc[2012, "top"] / wealth.loc[2012, "rest"], 3), "lowest ratio", (wealth["top"] / wealth["rest"]).idxmin(), r((wealth["top"] / wealth["rest"]).min(), 3))
    print("corr share and next-year gap", r(yearly["weight"].corr(yearly["gap"]), 2))

    charts["mcn-after"] = {
        "type": "tabs",
        "title": "The ten largest US companies against the rest of the market",
        "tabs": [
            {"label": "Year by year", "type": "bar", "title": "Return of the ten largest US companies minus the rest of the market",
             "subtitle": "The ten largest at each year-end, held for the next calendar year, with dividends, percentage points, 2001 to 2025",
             "x": [str(y) for y in yearly.index], "format": "percent",
             "series": [{"name": "Ten largest minus the rest", "data": values(yearly["gap"])}],
             "source": SOURCE_RETURNS,
             "note": ["The ten largest are held at their weights of the year-end before, without trading during the year. The rest is the whole US market (Kenneth French's market return) with the ten taken out at those weights.",
                      f"The gap averaged {yearly['gap'].mean() * 100:.1f} percentage points a year from 2001 to 2025, with a t-value of {yearly['gap'].mean() / yearly['gap'].std() * np.sqrt(len(yearly)):.1f}."]},
            {"label": "Value of $1", "type": "line", "title": "Value of $1 in the ten largest US companies and in the rest of the market",
             "subtitle": "The ten largest at each year-end, held for the next calendar year, with dividends, end of 2000 = $1, to December 2025",
             "x": ["2000"] + [str(y) for y in wealth.index], "format": "price",
             "series": [{"name": "Ten largest", "data": [1.0] + values(wealth["top"], 3)},
                        {"name": "Rest of the market", "data": [1.0] + values(wealth["rest"], 3)}],
             "markers": [{"x": "2012", "label": "Arnott and Wu"}],
             "source": SOURCE_RETURNS},
        ],
    }

    # 3. the ten largest's part of the market's return
    contribution = pd.DataFrame({"Ten largest": yearly["weight"] * yearly["top"],
                                 "The other companies": (1 - yearly["weight"]) * yearly["rest"]})
    contribution_share = (contribution["Ten largest"] / yearly["market"])
    print("contribution share", contribution_share.round(2).to_dict())
    for y in (2022, 2023, 2024, 2025, 2008):
        print(y, "market", r(yearly.loc[y, "market"], 3), "from ten", r(contribution.loc[y, "Ten largest"], 3), "weight", r(yearly.loc[y, "weight"], 3))
    charts["mcn-move"] = {
        "type": "bar", "stack": True,
        "title": "Return of the US stock market, split by company size",
        "subtitle": "Percentage points of the market's yearly return from the ten largest companies of the year-end before and from all others, 2001 to 2025",
        "x": [str(y) for y in contribution.index], "format": "percent",
        "series": [{"name": name, "data": values(contribution[name])} for name in contribution.columns],
        "source": SOURCE_RETURNS,
        "note": ["Each part is the weight at the start of the year times the return in the year; the two add up to the market's return with dividends (Kenneth French's market return)."],
    }

    # 4. the long check: the largest tenth of companies since 1926
    weights_by_decile = (firms * size)
    weights_by_decile = weights_by_decile.div(weights_by_decile.sum(axis=1), axis=0)
    rest_deciles = DECILES[:-1]
    rest = (decile_returns[rest_deciles] * weights_by_decile[rest_deciles]).sum(axis=1) / weights_by_decile[rest_deciles].sum(axis=1)
    largest_tenth = decile_returns["Hi 10"]
    long = pd.DataFrame({"largest": largest_tenth, "rest": rest}).loc["1926-07":"2025-12"]
    yearly_long = (1 + long).groupby(long.index.year).prod() - 1
    yearly_long = yearly_long.loc[1927:2025]
    for a, b in ((1927, 2025), (1927, 2000), (2001, 2025), (2001, 2012), (2013, 2025), (1927, 1999)):
        part = yearly_long.loc[a:b]
        gap = part["largest"] - part["rest"]
        print("largest tenth", a, b, r(cagr(part["largest"]), 4), "rest", r(cagr(part["rest"]), 4), "years ahead", int((gap > 0).sum()), len(gap),
              "t", r(gap.mean() / gap.std() * np.sqrt(len(gap)), 2))
    print("firms in largest tenth 1927, 2025", int(firms.loc["1927-01", "Hi 10"]), int(firms.loc["2025-12", "Hi 10"]))
    rolling = ((1 + yearly_long).rolling(10).apply(np.prod, raw=True) ** 0.1 - 1)
    rolling_gap = (rolling["largest"] - rolling["rest"]).dropna()
    print("ten-year spans ahead", int((rolling_gap > 0).sum()), len(rolling_gap), "lowest", rolling_gap.idxmin(), r(rolling_gap.min(), 4), "highest", rolling_gap.idxmax(), r(rolling_gap.max(), 4), "2025", r(rolling_gap.loc[2025], 4))
    charts["mcn-long"] = {
        "type": "bar",
        "title": "Return of the largest tenth of US companies minus the rest, over ten years",
        "subtitle": "Return a year over the ten years to each year-end, percentage points, with dividends, 1936 to 2025",
        "x": [str(y) for y in rolling_gap.index], "format": "percent",
        "series": [{"name": "Largest tenth minus the rest", "data": values(rolling_gap)}],
        "markers": [{"x": "2000", "label": "Dot-com peak"}],
        "source": f"Kenneth French Data Library, portfolios formed on size (CRSP); {DATA_END}",
        "note": ["The largest tenth is the top decile of Kenneth French's portfolios formed on size: the companies above the 90th percentile of NYSE market values, re-formed every June, about 200 to 300 companies in most years. The rest is the other nine deciles, weighted by their market values.",
                 "Every company that was listed counts, including the ones that later disappeared, so the comparison has no survivors' bias."],
    }

    # 5. the largest company against the market over the next ten years
    for y in range(FIRST, 2016):
        ticker = largest[y].index[0]
        months = [str(p) for p in pd.period_range(f"{y}-12", f"{y + 10}-12", freq="M")]
        own = yahoo_total.loc[months, ticker]
        print("largest", y, ticker, r((own.iloc[-1] / own.iloc[0]) ** 0.1 - 1, 4), "market", r((1 + market.loc[months[1:]]).prod() ** 0.1 - 1, 4))

    # checks of the ten names against the 1999 peak and the top-ten list of 2025
    print("in both 2000 and 2025 top ten", set(top_ten[2000].index) & set(top_ten[2025].index))

    # tabs charts carry their source and notes at the top level, where the renderer shows them
    for chart in charts.values():
        if chart["type"] != "tabs":
            continue
        notes = []
        for tab in chart["tabs"]:
            chart.setdefault("source", tab.get("source"))
            tab.pop("source", None)
            for paragraph in tab.pop("note", []):
                if paragraph not in notes:
                    notes.append(paragraph)
        if notes:
            chart["note"] = notes

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
