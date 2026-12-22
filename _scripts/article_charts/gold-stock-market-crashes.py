"""The charts of /articles/gold-stock-market-crashes.

Writes assets/data/article-charts/gold-stock-market-crashes.json and nothing else. Everything comes through the
Finance Toolkit:

- the World Bank's monthly gold price (monthly average, US dollars per troy ounce, `Economics.get_commodity_prices`);
- Robert Shiller's monthly S&P 500 data: price, consumer prices, the 10-year Treasury yield and the real total return
  (`Economics.get_shiller_stock_market_data`);
- daily closes of the S&P 500 (^GSPC) from 1970 and of gold futures (GCUSD) from August 2006, via FinancialModelingPrep
  (`Toolkit.get_historical_data`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/gold-stock-market-crashes.py

A bear market is a fall of the S&P 500 of at least 20% from a record close, measured on daily closes from the record
to the lowest close before the next record. Gold over a bear market is the change in the World Bank's monthly average
price from the month of the peak to the month of the low. The 10-year Treasury is a bond bought at par and rolled every
month at Shiller's long interest rate.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "gold-stock-market-crashes"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE_MONTHLY = "World Bank Commodity Price Data (The Pink Sheet); Robert Shiller, US stock market data; daily S&P 500 closes via FinancialModelingPrep; data to 31 December 2025"
SOURCE_DAILY = "Daily S&P 500 and gold futures closes via FinancialModelingPrep; data to 31 December 2025"
SOURCE_SHILLER = "World Bank Commodity Price Data (The Pink Sheet); Robert Shiller, US stock market data; data to 31 December 2025"
LABELS = {
    "1973": "1973-74",
    "1980": "1980-82",
    "1987": "1987",
    "1990": "1990",
    "1998": "1998",
    "2000": "2000-02",
    "2007": "2007-09",
    "2018": "2018",
    "2020": "2020",
    "2022": "2022",
    "2025": "2025",
}


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def load():
    from financetoolkit import Economics, Toolkit

    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
    shiller = economics.get_shiller_stock_market_data().astype(float)
    toolkit = Toolkit(
        ["^GSPC", "GCUSD"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="1970-01-01",
        end_date="2025-12-31",
        benchmark_ticker=None,
        progress_bar=False,
    )
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    gold.index = gold.index.to_timestamp()
    shiller.index = shiller.index.to_timestamp()
    return gold.loc[:"2025-12"], shiller.loc[:"2025-12"], close.loc[:"2025-12-31"]


def bear_markets(spx, threshold):
    """Falls of at least `threshold` from a record close, from the record to the lowest close before the next one."""
    record = spx.cummax()
    after = spx.loc["1971-08-15":]
    episodes, falling = [], False
    peak = record.loc[: after.index[0]].idxmax()
    low_value, low_day = after.iloc[0], after.index[0]
    for day, value in after.items():
        if value == record[day]:
            if falling:
                episodes.append((peak, low_day))
            falling, peak, low_value, low_day = False, day, value, day
        else:
            if value < low_value:
                low_value, low_day = value, day
            if value / record[day] - 1 <= -threshold:
                falling = True
    if falling:
        episodes.append((peak, low_day))
    return episodes


def bond_index(shiller):
    rate = shiller["Long Interest Rate"]
    before, discount = rate.shift(1), (1 + rate / 12) ** -119
    return (1 + ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)).cumprod()


def episode_table(episodes, spx, gold, bond):
    rows = []
    for peak, low in episodes:
        first, last = peak.to_period("M").to_timestamp(), low.to_period("M").to_timestamp()
        rows.append(
            {
                "label": LABELS[str(peak.year)],
                "peak": peak.date().isoformat(),
                "low": low.date().isoformat(),
                "S&P 500": spx[low] / spx[peak] - 1,
                "Gold": gold[last] / gold[first] - 1,
                "10-year Treasury": bond[last] / bond[first] - 1,
            }
        )
    return pd.DataFrame(rows)


def main():
    gold, shiller, close = load()
    spx = close["^GSPC"].dropna()
    gold_daily = close["GCUSD"].dropna()
    bond = bond_index(shiller)
    charts = {}

    # 1. Each bear market since 1971
    bears = episode_table(bear_markets(spx, 0.20), spx, gold, bond)
    wider = episode_table(bear_markets(spx, 0.15), spx, gold, bond)
    print(bears.round(3).to_string())
    print(wider.round(3).to_string())
    charts["gcr-bears"] = {
        "type": "tabs",
        "title": "Gold in US bear markets",
        "tabs": [
            {
                "label": "Gold and the S&P 500",
                "type": "bar",
                "title": "Gold and the S&P 500 in each bear market since 1971",
                "subtitle": "Change from the S&P 500's record close to its lowest close, falls of 20% or more, 1973 to 2022",
                "source": SOURCE_MONTHLY,
                "format": "percent",
                "x": bears["label"].tolist(),
                "series": [
                    {"name": "S&P 500", "data": [r(v) for v in bears["S&P 500"]]},
                    {"name": "Gold", "data": [r(v) for v in bears["Gold"]]},
                ],
            },
            {
                "label": "Gold and bonds",
                "type": "bar",
                "title": "Gold and 10-year Treasuries in each bear market since 1971",
                "subtitle": "Change from the month of the S&P 500's record to the month of its low, falls of 20% or more, 1973 to 2022",
                "source": SOURCE_MONTHLY,
                "format": "percent",
                "x": bears["label"].tolist(),
                "series": [
                    {"name": "10-year Treasury", "data": [r(v) for v in bears["10-year Treasury"]]},
                    {"name": "Gold", "data": [r(v) for v in bears["Gold"]]},
                ],
            },
            {
                "label": "Falls of 15% or more",
                "type": "bar",
                "title": "Gold and the S&P 500 in each fall of 15% or more since 1971",
                "subtitle": "Change from the S&P 500's record close to its lowest close, falls of 15% or more, 1973 to 2025",
                "source": SOURCE_MONTHLY,
                "format": "percent",
                "x": wider["label"].tolist(),
                "series": [
                    {"name": "S&P 500", "data": [r(v) for v in wider["S&P 500"]]},
                    {"name": "Gold", "data": [r(v) for v in wider["Gold"]]},
                ],
            },
        ],
        "note": [
            "A bear market is a fall of the S&P 500 of at least 20% from a record close, from the record to the lowest close before the next record (price index, daily closes). The 1987 fall runs to 4 December 1987, the lowest close after the crash of 19 October.",
            "Gold is the World Bank's average price of the month of the record and of the month of the low, so it can differ from the change between the two days. Where daily gold prices exist (from 2006) the difference is small: in 2020 gold lost 2.7% between the two days and 0.3% between the two months.",
            "The 10-year Treasury is a bond bought at par and sold a month later at Shiller's long interest rate, with its interest, rolled every month. Private US citizens could not own gold bullion until 31 December 1974.",
        ],
    }

    # 2. Gold in the worst months of US shares
    total_return = shiller["Real Total Return Price"] * shiller["Consumer Price Index"]
    monthly = pd.DataFrame({"Shares": total_return.pct_change(), "Gold": gold.pct_change()}).loc["1971-09":"2025-12"].dropna()
    monthly["Tenth"] = pd.qcut(monthly["Shares"], 10, labels=False) + 1
    by_tenth = monthly.groupby("Tenth")["Gold"].mean()
    worst = monthly[monthly["Tenth"] == 1]["Gold"]
    t_value = (worst.mean() - monthly["Gold"].mean()) / (worst.std() / np.sqrt(len(worst)))
    print("correlation", monthly[["Shares", "Gold"]].corr().iloc[0, 1], "worst tenth", worst.mean(), "all", monthly["Gold"].mean(), "t", t_value, "rose", (worst > 0).mean())
    halves = {}
    for name, (a, b) in {"1971 to 1999": ("1971-09", "1999-12"), "2000 to 2025": ("2000-01", "2025-12")}.items():
        part = monthly.loc[a:b]
        cut = part["Shares"].quantile(0.1)
        halves[name] = (part[part["Shares"] <= cut]["Gold"].mean(), part["Gold"].mean())
        print(name, halves[name], len(part[part["Shares"] <= cut]))
    from_1975 = monthly.loc["1975-01":]
    cut = from_1975["Shares"].quantile(0.1)
    print("from 1975", from_1975[from_1975["Shares"] <= cut]["Gold"].mean(), from_1975["Gold"].mean())
    tenth_names = ["Worst"] + [str(i) for i in range(2, 10)] + ["Best"]
    charts["gcr-months"] = {
        "type": "tabs",
        "title": "Gold in good and bad months for US shares",
        "tabs": [
            {
                "label": "By month of the S&P 500",
                "type": "bar",
                "title": "Average monthly change of the gold price, by how the S&P 500 did that month",
                "subtitle": "Months sorted into ten groups by the S&P 500's total return, from the worst tenth to the best, September 1971 to December 2025",
                "source": SOURCE_SHILLER,
                "format": "percent",
                "x": tenth_names,
                "series": [{"name": "Gold", "data": [r(v, 5) for v in by_tenth]}],
            },
            {
                "label": "Before and after 2000",
                "type": "bar",
                "title": "Average monthly change of the gold price in the worst months for shares and in all months",
                "subtitle": "Worst tenth of months for the S&P 500's total return in each period, September 1971 to December 1999 and January 2000 to December 2025",
                "source": SOURCE_SHILLER,
                "format": "percent",
                "x": list(halves),
                "series": [
                    {"name": "Worst tenth of months", "data": [r(v[0], 5) for v in halves.values()]},
                    {"name": "All months", "data": [r(v[1], 5) for v in halves.values()]},
                ],
            },
        ],
        "note": [
            f"Monthly changes of the World Bank's average gold price and of Shiller's S&P 500 with dividends reinvested ({len(monthly)} months). Both are averages over each month, which smooths a fall that starts and ends within a month.",
            f"Over the whole period gold rose {monthly['Gold'].mean() * 100:.1f}% in the average month and {worst.mean() * 100:.1f}% in the worst tenth of months for shares, a gap that could simply be chance (t-value {t_value:.1f}). The correlation between the two monthly changes is {monthly[['Shares', 'Gold']].corr().iloc[0, 1]:.2f}.",
        ],
    }

    # 3. Gold day by day in three bear markets since 2006
    tabs = []
    marks = {
        "2007": [{"x": "2008-09-15", "label": "Lehman Brothers fails"}],
        "2020": [{"x": "2020-03-11", "label": "Pandemic declared"}],
        "2022": [{"x": "2022-03-16", "label": "First Fed rate rise"}],
    }
    for peak, low in bear_markets(spx, 0.20):
        if peak.year < 2006:
            continue
        stocks = spx.loc[peak:low] / spx[peak] * 100
        metal = gold_daily.reindex(stocks.index).ffill()
        metal = metal / metal.iloc[0] * 100
        own = gold_daily.loc[peak:low]
        own_fall = (own / own.cummax() - 1).min()
        print(peak.date(), low.date(), "gold", metal.iloc[-1], "own fall", own_fall, own.idxmax().date(), (own / own.cummax() - 1).idxmin().date())
        tabs.append(
            {
                "label": LABELS[str(peak.year)],
                "type": "line",
                "title": f"Gold and the S&P 500, {LABELS[str(peak.year)]}",
                "subtitle": f"Daily closes, {peak.strftime('%-d %B %Y')} (the S&P 500's record) = 100, to {low.strftime('%-d %B %Y')} (its low)",
                "source": SOURCE_DAILY,
                "format": "number",
                "x": [d.date().isoformat() for d in stocks.index],
                "series": [
                    {"name": "S&P 500", "data": [r(v, 1) for v in stocks]},
                    {"name": "Gold", "data": [r(v, 1) for v in metal]},
                ],
                "markers": marks[str(peak.year)],
            }
        )
    lehman = gold_daily.loc["2008-09-12":"2008-11-20"]
    stocks_lehman = spx.loc["2008-09-12":"2008-11-20"]
    print("Lehman to 20 Nov 2008: gold", lehman.iloc[-1] / lehman.iloc[0] - 1, "S&P", stocks_lehman.iloc[-1] / stocks_lehman.iloc[0] - 1)
    daily = pd.DataFrame({"Shares": spx.pct_change(), "Gold": gold_daily.pct_change()}).loc["2006-09":].dropna()
    worst_days = daily[daily["Shares"] <= daily["Shares"].quantile(0.01)]
    print("worst 1% days", len(worst_days), "gold rose on", (worst_days["Gold"] > 0).mean())
    charts["gcr-daily"] = {
        "type": "tabs",
        "title": "Gold day by day in three bear markets",
        "tabs": tabs,
        "note": [
            "Gold is the front-month gold futures price in US dollars (GCUSD), which FinancialModelingPrep has from August 2006. Futures and US shares close at different times of the day, so single days can differ; the path over weeks is what counts.",
            f"Between the failure of Lehman Brothers and the low of 20 November 2008 the S&P 500 lost {abs(stocks_lehman.iloc[-1] / stocks_lehman.iloc[0] - 1) * 100:.0f}% and gold {abs(lehman.iloc[-1] / lehman.iloc[0] - 1) * 100:.0f}%. From its high of 22 September to 13 November 2008, gold lost {abs(lehman.loc['2008-11-13'] / lehman.max() - 1) * 100:.0f}% and the S&P 500 {abs(spx['2008-11-13'] / spx['2008-09-22'] - 1) * 100:.0f}%.",
        ],
    }

    # 4. Shares with and without a tenth in gold
    mix = pd.DataFrame({"Shares": monthly["Shares"], "Gold": monthly["Gold"]})
    portfolios = {"S&P 500": mix["Shares"], "90% S&P 500, 10% gold": 0.9 * mix["Shares"] + 0.1 * mix["Gold"]}
    drawdowns = {}
    for name, returns in portfolios.items():
        level = (1 + returns).cumprod()
        years = len(returns) / 12
        drawdowns[name] = level / level.cummax() - 1
        print(name, "per year", level.iloc[-1] ** (1 / years) - 1, "vol", returns.std() * np.sqrt(12), "worst", drawdowns[name].min())
        late = returns.loc["1975-01":]
        print("   from 1975", (1 + late).prod() ** (12 / len(late)) - 1, late.std() * np.sqrt(12))
    levels = {name: (1 + returns).cumprod() for name, returns in portfolios.items()}
    each = {name: [] for name in portfolios}
    for _, row in bears.iterrows():
        first, last = pd.Timestamp(row["peak"]).to_period("M").to_timestamp(), pd.Timestamp(row["low"]).to_period("M").to_timestamp()
        for name, level in levels.items():
            each[name].append(level[last] / level[first] - 1)
    print(pd.DataFrame(each, index=bears["label"]).round(3))
    charts["gcr-mix"] = {
        "type": "tabs",
        "title": "Shares alone and with a tenth in gold",
        "tabs": [
            {
                "label": "In each bear market",
                "type": "bar",
                "title": "Shares alone and with a tenth in gold in each bear market since 1971",
                "subtitle": "Change from the month of the S&P 500's record to the month of its low, S&P 500 with dividends and 90% S&P 500 with 10% gold rebalanced every month, 1973 to 2022",
                "source": SOURCE_SHILLER,
                "format": "percent",
                "x": bears["label"].tolist(),
                "series": [{"name": name, "data": [r(v) for v in values]} for name, values in each.items()],
            },
            {
                "label": "Fall from the high",
                "type": "line",
                "title": "Shares alone and with a tenth in gold: fall from the previous high",
                "subtitle": "S&P 500 with dividends, and 90% S&P 500 with 10% gold rebalanced every month, % below the previous high, September 1971 to December 2025",
                "source": SOURCE_SHILLER,
                "format": "percent",
                "x": [d.strftime("%Y-%m") for d in mix.index],
                "series": [{"name": name, "data": [r(v) for v in series]} for name, series in drawdowns.items()],
            },
        ],
        "note": [
            "Monthly averages of the S&P 500 with dividends reinvested and of the gold price, before costs and taxes. Monthly averages show a smaller fall than daily closes: 49% instead of 57% at worst, in 2007-09.",
            "Measured from 1975, after the ban on private gold ownership in the US ended, the tenth in gold cost a little under half a percentage point of return a year.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
