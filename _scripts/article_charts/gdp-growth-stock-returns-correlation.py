"""The charts of /articles/gdp-growth-stock-returns-correlation.

Writes assets/data/article-charts/gdp-growth-stock-returns-correlation.json and nothing else. Everything comes
through the Finance Toolkit:

- US real GDP, yearly, from the Global Macro Database (`Economics.get_gross_domestic_product`, inflation adjusted);
- US real GDP growth, quarterly, from the OECD (`Economics.get_gross_domestic_product_growth`);
- Robert Shiller's US stock market data for the S&P 500 with dividends after inflation
  (`Economics.get_shiller_stock_market_data`);
- the yearly real equity returns of the Jorda-Schularick-Taylor Macrohistory Database
  (`Economics.get_long_run_asset_returns`) and the real GDP of the same countries from the Global Macro Database.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gdp-growth-stock-returns-correlation.py

The yearly return is December to December of Shiller's real total return price (monthly averages of daily closes).
The quarterly return runs from the last month of one quarter to the last month of the next.
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "gdp-growth-stock-returns-correlation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US = "United States"
SHILLER = "Robert Shiller, US stock market data"
GMDB = "Global Macro Database, real GDP"
OECD = "OECD, Quarterly National Accounts"
JST = "Jordà-Schularick-Taylor Macrohistory Database (R6)"
END = "data to 31 December 2025"
COUNTRIES = [
    "Australia", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Ireland", "Italy", "Japan",
    "Netherlands", "Norway", "Portugal", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States",
]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def yearly(series):
    series = series.astype(float).copy()
    series.index = [int(str(i)[:4]) for i in series.index]
    return series


def tstat(c, n):
    return c * np.sqrt((n - 2) / (1 - c**2))


def load():
    from financetoolkit import Economics

    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    gdp = economics.get_gross_domestic_product(countries=COUNTRIES, inflation_adjusted=True)
    quarterly = economics.get_gross_domestic_product_growth(countries=US)[US].astype(float)
    shiller = economics.get_shiller_stock_market_data()["Real Total Return Price"].astype(float)
    equity = economics.get_long_run_asset_returns(asset_class="equity", countries=COUNTRIES, real=True, accept_licence=True)
    quarterly.index = pd.PeriodIndex(quarterly.index.astype(str), freq="Q")
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    return gdp, quarterly, shiller, equity


def main():
    gdp, quarterly, shiller, equity = load()
    growth = yearly(gdp[US]).pct_change()
    december = shiller[shiller.index.month == 12]
    december.index = december.index.year
    ret = december.pct_change()
    average = shiller.groupby(shiller.index.year).mean().pct_change()

    data = pd.DataFrame({"growth": growth, "return": ret, "average": average, "next": growth.shift(-1)}).loc[1930:2025]
    charts = {}

    # 1. The years the economy shrank
    shrank = data[data["growth"] < 0]
    print("years GDP shrank", len(shrank), "shares up", int((shrank["return"] > 0).sum()), "average", round(shrank["return"].mean(), 4))
    print(shrank[["growth", "return"]].round(3).to_string())
    charts["gyr-shrink"] = {
        "type": "bar",
        "title": "The S&P 500 in the years the US economy shrank",
        "subtitle": "Return of the S&P 500 with dividends, after inflation, in each year US real GDP fell, 1930 to 2025",
        "source": f"{SHILLER}; {GMDB}; {END}",
        "format": "percent",
        "x": [str(y) for y in shrank.index],
        "series": [{"name": "Real return of the S&P 500", "data": [r(v) for v in shrank["return"]]}],
        "note": [
            f"Real GDP fell in {len(shrank)} of the {len(data)} years from 1930 to 2025. The S&P 500 rose in {int((shrank['return'] > 0).sum())} of them, and over all {len(shrank)} it returned {shrank['return'].mean():.1%} on average after inflation.",
            "The return runs from December to December of Shiller's monthly prices, which are averages of the daily closes, with dividends reinvested and deflated by the consumer price index. GDP is the total over the calendar year, after inflation.",
        ],
    }

    # 2. Fifths of the years by this year's and next year's growth
    tabs = []
    stats = {}
    for key, label, span in [("growth", "Same year's growth", (1930, 2025)), ("next", "Next year's growth", (1930, 2024))]:
        part = data.loc[span[0] : span[1], [key, "return"]].dropna().copy()
        part["fifth"] = pd.qcut(part[key], 5, labels=False)
        table = part.groupby("fifth").agg(growth=(key, "mean"), ret=("return", "mean"), n=("return", "size"))
        print(label, table.round(3).to_string())
        corr = part["return"].corr(part[key])
        stats[key] = (corr, len(part))
        names = ["Slowest", "Second", "Middle", "Fourth", "Fastest"]
        tabs.append(
            {
                "label": label,
                "type": "bar",
                "title": f"The S&P 500 sorted by the {label.lower()}",
                "subtitle": f"Average return of the S&P 500 with dividends, after inflation, in the years sorted into fifths by US real GDP growth in the {'same' if key == 'growth' else 'next'} year (average growth of each fifth in brackets), {span[0]} to {span[1]}",
                "source": f"{SHILLER}; {GMDB}; {END}",
                "format": "percent",
                "cards": False,
                "x": [f"{n}\n({g:.1%})" for n, g in zip(names, table["growth"])],
                "series": [{"name": "Average real return", "data": [r(v) for v in table["ret"]]}],
            }
        )
    for key, (corr, n) in stats.items():
        print(key, "corr", round(corr, 3), "n", n, "t", round(tstat(corr, n), 2))
    since = data.loc[1950:2025]
    same50, next50 = since["return"].corr(since["growth"]), since["return"].corr(since["next"])
    early = data.loc[1930:1949]
    print("1950-2025 same", round(same50, 3), "next", round(next50, 3), "| 1930-1949 same", round(early["return"].corr(early["growth"]), 3), "next", round(early["return"].corr(early["next"]), 3))
    print("year averages: same", round(data["average"].corr(data["growth"]), 3), "next", round(data["average"].corr(data["next"]), 3), "| since 1950 same", round(since["average"].corr(since["growth"]), 3), "next", round(since["average"].corr(since["next"]), 3))
    tabs[0]["note"] = [
        f"The correlation between the year's return and the year's growth is {stats['growth'][0]:.2f} over {stats['growth'][1]} years (t-value {tstat(*stats['growth']):.1f}), and {same50:.2f} from 1950 to 2025.",
        "Each fifth holds 19 or 20 years; the growth under each bar is its average real GDP growth.",
    ]
    tabs[1]["note"] = [
        f"The correlation between the year's return and the next year's growth is {stats['next'][0]:.2f} over {stats['next'][1]} years (t-value {tstat(*stats['next']):.1f}), and {next50:.2f} from 1950 to 2024.",
        "Each fifth holds 19 years; the growth under each bar is the average real GDP growth of the following year.",
    ]
    charts["gyr-fifths"] = {"type": "tabs", "title": "The S&P 500 sorted by US economic growth", "source": f"{SHILLER}; {GMDB}; {END}", "note": [tabs[0]["note"][0], tabs[1]["note"][0], "Each fifth holds 19 or 20 years; the figure under each bar is its average real GDP growth, of the same year in the first tab and of the next year in the second."], "tabs": tabs}

    # 3. Quarterly returns against growth from four quarters earlier to four later
    quarter_end = shiller[shiller.index.month % 3 == 0]
    quarter_end.index = quarter_end.index.asfreq("Q")
    qret = quarter_end.pct_change()
    q = pd.DataFrame({"return": qret, "growth": quarterly}).loc["1947Q2":"2025Q4"].dropna()
    leads = list(range(-4, 5))
    corrs = [q["return"].corr(quarterly.shift(-k).reindex(q.index)) for k in leads]
    for k, c in zip(leads, corrs):
        print("lead", k, round(c, 3))
    labels = {0: "Same quarter", 1: "1 quarter later", -1: "1 quarter earlier"}
    x = [labels.get(k, f"{abs(k)} quarters {'later' if k > 0 else 'earlier'}") for k in leads]
    no2020 = q.drop([p for p in q.index if p.year == 2020])
    print("without 2020", [(k, round(no2020["return"].corr(quarterly.shift(-k).reindex(no2020.index)), 3)) for k in range(0, 3)])
    charts["gyr-lead"] = {
        "type": "bar",
        "title": "Quarterly S&P 500 returns against US GDP growth before and after",
        "subtitle": "Correlation of the S&P 500's quarterly return with dividends, after inflation, with US real GDP growth from four quarters earlier to four quarters later, 1947 to 2025",
        "source": f"{SHILLER}; {OECD}; {END}",
        "format": "number",
        "highlight": int(np.argmax(corrs)),
        "x": x,
        "series": [{"name": "Correlation", "data": [r(c, 2) for c in corrs]}],
        "note": [
            f"A correlation runs from -1 to 1: 1 means the two always moved together, 0 that there was no link. Over {len(q)} quarters a correlation needs to be above about 0.11 before it is too large to be chance, so the same-quarter link sits at that edge and the one with the next quarter (t-value {tstat(max(corrs), len(q)):.1f}) is well past it.",
            "The quarterly return runs from the last month of one quarter to the last month of the next, using Shiller's monthly averages of daily closes. GDP growth is on the quarter before, seasonally adjusted and not annualized.",
        ],
    }

    # 4. Sixteen countries, 1950 to 2020
    growth_all = gdp.astype(float).copy()
    growth_all.index = [int(str(i)[:4]) for i in growth_all.index]
    growth_all = growth_all.pct_change()
    equity = equity.astype(float).copy()
    equity.index = [int(str(i)[:4]) for i in equity.index]
    rows = {}
    for country in equity.columns:
        d = pd.DataFrame({"return": equity[country], "growth": growth_all[country], "next": growth_all[country].shift(-1)}).loc[1950:2020].dropna()
        rows[country] = {"same": d["return"].corr(d["growth"]), "next": d["return"].corr(d["next"]), "n": len(d)}
    table = pd.DataFrame(rows).T.sort_values("next", ascending=False)
    print(table.round(2).to_string())
    print("median same", round(table["same"].median(), 3), "next", round(table["next"].median(), 3), "next above same", int((table["next"] > table["same"]).sum()))
    before = {}
    for country in equity.columns:
        d = pd.DataFrame({"return": equity[country], "growth": growth_all[country], "next": growth_all[country].shift(-1)}).loc[1872:1949].dropna()
        before[country] = {"same": d["return"].corr(d["growth"]), "next": d["return"].corr(d["next"])}
    before = pd.DataFrame(before).T
    print("1872-1949 median same", round(before["same"].median(), 3), "next", round(before["next"].median(), 3), "next above same", int((before["next"] > before["same"]).sum()))
    charts["gyr-countries"] = {
        "type": "bar",
        "title": "Stock returns against this year's and next year's growth in 16 countries",
        "subtitle": "Correlation of the yearly stock market return with dividends, after inflation, with real GDP growth in the same year and in the next year, 1950 to 2020",
        "source": f"{JST}; {GMDB}; data to 2020",
        "format": "number",
        "x": table.index.tolist(),
        "series": [
            {"name": "Same year", "data": [r(v, 2) for v in table["same"]]},
            {"name": "Next year", "data": [r(v, 2) for v in table["next"]]},
        ],
        "note": [
            f"The median correlation was {table['same'].median():.2f} with the same year's growth and {table['next'].median():.2f} with the next year's; the next year's was higher in {int((table['next'] > table['same']).sum())} of the 16 countries. With 70 years per country, a correlation above about 0.24 is too large to be chance.",
            "The Jordà-Schularick-Taylor returns end in 2020. Before 1950 there was no consistent lead: from 1872 to 1949 the median correlation was "
            f"{before['same'].median():.2f} with the same year's growth and {before['next'].median():.2f} with the next year's, and the next year's was higher in {int((before['next'] > before['same']).sum())} of the 16 countries, in years of wars and rougher GDP estimates.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
