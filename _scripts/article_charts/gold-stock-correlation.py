"""The charts of /articles/gold-stock-correlation.

Writes assets/data/article-charts/gold-stock-correlation.json and nothing else. Everything comes through the
Finance Toolkit:

- the World Bank's monthly gold price (monthly average, US dollars per troy ounce, and in pounds, euros and yen,
  `Economics.get_commodity_prices`);
- Robert Shiller's monthly S&P 500 data: price and dividends (`Economics.get_shiller_stock_market_data`);
- daily closes of the FTSE 100, the DAX and the Nikkei 225 via FinancialModelingPrep (`Toolkit.get_historical_data`),
  averaged per month so that they match the monthly average gold price.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/gold-stock-correlation.py

The S&P 500 return is Shiller's monthly total return, (price + dividend / 12) over last month's price. Correlations
are Pearson correlations of monthly returns. The chance range of a five-year correlation comes from shifting the gold
series in a circle against the S&P 500 by 60 months or more, which keeps both series' own patterns but breaks the link
between them.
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

SLUG = "gold-stock-correlation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE_US = "World Bank Commodity Price Data (The Pink Sheet); Robert Shiller, US stock market data; data to 31 December 2025"
SOURCE_WORLD = "World Bank Commodity Price Data (The Pink Sheet); Robert Shiller, US stock market data; daily index closes via FinancialModelingPrep; data to 31 December 2025"
START, END = "1971-09", "2025-12"
DECADES = [("1971-09", "1979-12", "1970s"), ("1980-01", "1989-12", "1980s"), ("1990-01", "1999-12", "1990s"), ("2000-01", "2009-12", "2000s"), ("2010-01", "2019-12", "2010s"), ("2020-01", "2025-12", "2020 to 2025")]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def load():
    from financetoolkit import Economics, Toolkit

    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    gold = {"USD": economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)}
    for currency in ["GBP", "EUR", "JPY"]:
        gold[currency] = economics.get_commodity_prices(commodity="Gold", currency=currency)["Gold"].astype(float)
    shiller = economics.get_shiller_stock_market_data().astype(float)
    toolkit = Toolkit(
        ["^FTSE", "^GDAXI", "^N225"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="1975-01-01",
        end_date="2025-12-31",
        benchmark_ticker=None,
        progress_bar=False,
    )
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    monthly = close.sort_index().resample("ME").mean()
    monthly.index = monthly.index.to_period("M")
    return gold, shiller.loc[:END], monthly.loc[:END]


def us_returns(gold, shiller):
    price, dividend = shiller["Price"], shiller["Dividend"]
    spx = (price + dividend / 12) / price.shift(1) - 1
    return pd.DataFrame({"spx": spx, "gold": gold["USD"].pct_change()}).loc[START:END].dropna()


def chance_range(df, window=60):
    """Five-year correlations when gold is shifted in a circle against the S&P 500 by 60 months or more."""
    values, ranges = [], []
    gold = df["gold"].values
    for shift in range(window, len(df) - window):
        shifted = pd.Series(np.roll(gold, shift), index=df.index)
        rolling = df["spx"].rolling(window).corr(shifted).dropna()
        ranges.append(rolling.max() - rolling.min())
        values.extend(rolling.values)
    return np.percentile(values, [2.5, 97.5]), np.array(ranges)


def main():
    gold, shiller, monthly = load()
    df = us_returns(gold, shiller)
    labels = [str(p) for p in df.index]
    charts = {}

    # 1. correlation by decade and over the whole period
    decade = [df.loc[a:b].corr().iloc[0, 1] for a, b, _ in DECADES]
    full = df.corr().iloc[0, 1]
    charts["gsk-decades"] = {
        "type": "bar",
        "title": "Correlation of monthly gold and S&P 500 returns, by decade",
        "subtitle": "Gold in US dollars, S&P 500 with dividends, September 1971 to December 2025",
        "source": SOURCE_US,
        "format": "ratio",
        "x": [name for _, _, name in DECADES] + ["Whole period"],
        "series": [{"name": "Correlation", "data": [r(x, 2) for x in decade + [full]]}],
        "note": [
            "A correlation of 1 means the two always moved in the same direction by the same relative amount, -1 that they always moved in opposite directions, and 0 that the direction of one said nothing about the other.",
            "Both series are monthly averages (the World Bank's gold price and Shiller's S&P 500 price), so a month's return is the change from one month's average to the next. From October 2006, month-end closes of gold futures and the S&P 500 give a correlation of 0.08, against -0.02 for the averages over the same months. Yearly returns give -0.17 over the whole period.",
            "The 1970s start in September 1971, the month after the United States stopped exchanging dollars for gold, and the last bar covers six years.",
        ],
    }

    # 2. five-year rolling correlation
    rolling = df["spx"].rolling(60).corr(df["gold"])
    (low, high), ranges = chance_range(df)
    observed_range = rolling.max() - rolling.min()
    outside = ((rolling < low) | (rolling > high)).mean()
    charts["gsk-rolling"] = {
        "type": "line",
        "title": "Five-year correlation of monthly gold and S&P 500 returns",
        "subtitle": "Previous 60 months, gold in US dollars, S&P 500 with dividends, 1976 to 2025",
        "source": SOURCE_US,
        "format": "ratio",
        "x": labels[59:],
        "series": [{"name": "Five-year correlation", "data": [r(x, 3) for x in rolling.iloc[59:]]}],
        "markers": [{"x": "1985-01", "label": "Early 1980s"}, {"x": "1993-08", "label": "Early 1990s"}],
        "note": [
            f"If gold and the S&P 500 had nothing to do with each other, a single five-year correlation would still land between {low:.2f} and {high:.2f} in 95% of cases. I got that range by shifting the gold series in a circle against the S&P 500 by five years or more, which keeps the patterns of each series but breaks the link between them.",
            f"The observed correlation went from {rolling.min():.2f} (the five years to {rolling.idxmin().strftime('%B %Y')}) to {rolling.max():.2f} (the five years to {rolling.idxmax().strftime('%B %Y')}), a range of {observed_range:.2f}. Only {np.mean(ranges >= observed_range):.1%} of the shifted series gave a range as wide, and the observed value lay outside the chance range in {outside:.0%} of the months.",
        ],
    }

    # 3. rolling ten-year returns
    logs = np.log1p(df)
    ten = np.expm1(logs.rolling(120).sum() / 10)
    charts["gsk-turns"] = {
        "type": "line",
        "title": "Ten-year return of gold and the S&P 500",
        "subtitle": "Annualised over the previous 120 months, US dollars, before inflation, 1981 to 2025",
        "source": SOURCE_US,
        "format": "percent",
        "x": labels[119:],
        "series": [
            {"name": "S&P 500", "data": [r(x) for x in ten["spx"].iloc[119:]]},
            {"name": "Gold", "data": [r(x) for x in ten["gold"].iloc[119:]]},
        ],
        "note": [
            f"The ten-year returns of the two moved in opposite directions: their correlation over all overlapping windows is {ten.corr().iloc[0, 1]:.2f}. The windows overlap, so the whole period holds only about five independent ten-year spans and this figure is far less certain than it looks.",
            "Gold earned more than the S&P 500 over the ten years ending between August 1981 and January 1984 and over those ending between July 2007 and November 2016, with a few months' exceptions. Over the ten years to December 2025 the two earned about the same, close to 15% a year.",
        ],
    }

    # 4. risk of shares with a tenth in gold, five-year windows
    w = 0.9
    mix = w * df["spx"] + (1 - w) * df["gold"]
    vol_spx = df["spx"].rolling(60).std()
    vol_mix = mix.rolling(60).std()
    change = vol_mix / vol_spx - 1
    corr_s, vol_g_s = df.corr().iloc[0, 1], df["gold"].std()
    var = (w * df["spx"].std()) ** 2 + ((1 - w) * vol_g_s) ** 2 + 2 * w * (1 - w) * corr_s * df["spx"].std() * vol_g_s
    gold_own = ((1 - w) * vol_g_s) ** 2 / var
    worst = change.idxmax()
    x = df.loc[:worst].iloc[-60:]
    s, g, c = x["spx"].std(), x["gold"].std(), x.corr().iloc[0, 1]
    no_corr = np.sqrt((w * s) ** 2 + ((1 - w) * g) ** 2) / s - 1
    charts["gsk-risk"] = {
        "type": "line",
        "title": "Change in volatility with a tenth of a share portfolio in gold or in cash",
        "subtitle": "Five-year volatility against the S&P 500 alone, 1976 to 2025",
        "source": SOURCE_US,
        "format": "percent",
        "x": labels[59:],
        "series": [
            {"name": "A tenth in gold", "data": [r(v) for v in change.iloc[59:]]},
            {"name": "A tenth in cash", "data": [r(-0.1)] * len(labels[59:])},
        ],
        "markers": [{"x": "1981-07", "label": "Early 1980s"}],
        "note": [
            f"The mix holds 90% S&P 500 and 10% gold, rebalanced every month. Over the whole period the S&P 500's monthly returns had a volatility of {df['spx'].std() * 12 ** 0.5:.1%} a year and gold's {vol_g_s * 12 ** 0.5:.1%}. With a tenth in gold it was {mix.std() * 12 ** 0.5:.1%}; with a tenth in cash it would have been {w * df['spx'].std() * 12 ** 0.5:.1%}. Gold's own swings made up {gold_own:.1%} of the mixed portfolio's variance.",
            f"Monthly averages smooth both series, so the levels of volatility are understated. The changes against shares alone are less affected, which is why the chart shows those.",
            f"Cash is taken as riskless. In the worst window, the five years to {worst.strftime('%B %Y')}, gold's volatility was {g / s:.1f} times that of the S&P 500 and the correlation {c:.2f}; with the same volatility and no correlation, the tenth in gold would have lowered risk by {-no_corr:.1%}.",
        ],
    }

    # 5. other markets, gold in local currency, common window
    window = ("1996-05", END)
    rows = [
        ("United States", df["spx"], gold["USD"].pct_change()),
        ("United Kingdom", monthly["^FTSE"].pct_change(), gold["GBP"].pct_change()),
        ("Germany", monthly["^GDAXI"].pct_change(), gold["EUR"].pct_change()),
        ("Japan", monthly["^N225"].pct_change(), gold["JPY"].pct_change()),
        ("Japan, gold in dollars", monthly["^N225"].pct_change(), gold["USD"].pct_change()),
    ]
    names, values = [], []
    for name, stocks, metal in rows:
        pair = pd.DataFrame({"s": stocks, "g": metal}).loc[window[0] : window[1]].dropna()
        names.append(name)
        values.append(r(pair.corr().iloc[0, 1], 2))
    charts["gsk-markets"] = {
        "type": "bar",
        "title": "Correlation of monthly gold and stock market returns, by country",
        "subtitle": "Gold in each market's own currency unless stated, May 1996 to December 2025",
        "source": SOURCE_WORLD,
        "format": "ratio",
        "x": names,
        "series": [{"name": "Correlation", "data": values}],
        "note": [
            "Stock markets are the S&P 500 with dividends (United States), the FTSE 100 and the Nikkei 225 (price indices) and the DAX (which includes dividends), each index as the average of its daily closes in the month.",
            "Gold is the World Bank's monthly average price converted into pounds, euros and yen by the Finance Toolkit. The window starts when daily DAX closes start in the data.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")

    after = df.loc["2010-01":].corr().iloc[0, 1]
    print(f"full {full:.3f}, from 1980 {df.loc['1980':].corr().iloc[0, 1]:.3f}, from 2010 {after:.3f}")
    print("decades", [round(x, 2) for x in decade])
    print(f"rolling {rolling.min():.2f} {rolling.idxmin()} {rolling.max():.2f} {rolling.idxmax()}, chance {low:.2f} {high:.2f}, p {np.mean(ranges >= observed_range):.4f}, outside {outside:.2f}")
    print(f"vol spx {df['spx'].std() * 12 ** 0.5:.4f} gold {vol_g_s * 12 ** 0.5:.4f} mix {mix.std() * 12 ** 0.5:.4f}; windows where gold raised risk {(change.dropna() > 0).mean():.3f}, worst {change.max():.3f} {worst}, no-corr {no_corr:.3f}")
    print("markets", dict(zip(names, values)))
    print("ten-year last", ten.iloc[-1].round(3).to_dict())


if __name__ == "__main__":
    main()
