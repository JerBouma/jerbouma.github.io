"""Charts of the article excess-volatility-stock-prices (Tested on data): Shiller's excess volatility test, 1871 to 2025.

Run with the ftenv python; writes only assets/data/article-charts/excess-volatility-stock-prices.json.
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd

from financetoolkit import Economics

OUT = Path(__file__).resolve().parents[2] / "assets/data/article-charts/excess-volatility-stock-prices.json"
SOURCE = "Robert Shiller, US stock market data (S&P Composite); data to 31 December 2025"

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float)

years = shiller.index.year
january = shiller[shiller.index.month == 1]
january.index = january.index.year
december = shiller[shiller.index.month == 12]
december.index = december.index.year

price = january["Real Price"]
dividend = shiller["Real Dividend"].groupby(years).mean()


def ex_post_rational_price(start, end, discount_rates=None, terminal_multiple=1.0, cash=None):
    """Shiller (1981): price and dividends divided by the price's long-run growth trend,
    p* = the present value of the later detrended dividends, discounted at the average dividend
    over the average price, with the average detrended price as the value at the end."""
    p = price.loc[start:end]
    d = (dividend if cash is None else cash).loc[start:end]
    t = np.arange(len(p))
    trend = np.exp(np.polyfit(t, np.log(p.values), 1)[0]) ** t
    p_detrended = p.values / trend
    d_detrended = d.values / trend
    rate = d_detrended.mean() / p_detrended.mean()
    p_star = np.empty(len(p))
    value = p_detrended.mean() * terminal_multiple
    for i in range(len(p) - 1, -1, -1):
        r = rate if discount_rates is None else discount_rates[i] - discount_rates.mean() + rate
        value = (value + d_detrended[i]) / (1 + r)
        p_star[i] = value
    scale = 100 / p_detrended.mean()
    return pd.DataFrame({"Price": p_detrended * scale, "p*": p_star * scale}, index=p.index), rate


def swing_ratio(frame):
    return frame["Price"].std() / frame["p*"].std()


def r(values, digits=1):
    return [None if pd.isna(v) else round(float(v), digits) for v in values]


charts = {}

# 1. price against p*, in Shiller's years and to 2025
paper, rate_paper = ex_post_rational_price(1871, 1979)
full, rate_full = ex_post_rational_price(1871, 2025)
print("swings 1871-1979:", round(swing_ratio(paper), 2), "discount rate", round(rate_paper, 4))
print("swings 1871-2025:", round(swing_ratio(full), 2), "discount rate", round(rate_full, 4))
real_pstar = paper["p*"] / 100 * (price.loc[1871:1979] / (paper["Price"] / 100))
print("1929 to 1932, real price:", round(price[1932] / price[1929] - 1, 3), "p* in real terms:", round(real_pstar[1932] / real_pstar[1929] - 1, 3))
print("1906 to 1921, real price:", round(price[1921] / price[1906] - 1, 3), "p* in real terms:", round(real_pstar[1921] / real_pstar[1906] - 1, 3))

charts["exv-pstar"] = {
    "type": "tabs",
    "title": "US share prices and the value of the dividends that followed",
    "tabs": [
        {
            "label": "1871 to 1979",
            "type": "line",
            "title": "US share prices and the value of the dividends that followed",
            "subtitle": "against the long-run trend of the price, average price = 100, 1871 to 1979",
            "x": [str(y) for y in paper.index],
            "series": [
                {"name": "Price", "data": r(paper["Price"])},
                {"name": "Value of later dividends (p*)", "data": r(paper["p*"])},
            ],
            "format": "number",
            "markers": [{"x": "1929", "label": "1929 crash"}],
            "source": SOURCE,
        },
        {
            "label": "1871 to 2025",
            "type": "line",
            "title": "US share prices and the value of the dividends that followed",
            "subtitle": "against the long-run trend of the price, average price = 100, 1871 to 2025",
            "x": [str(y) for y in full.index],
            "series": [
                {"name": "Price", "data": r(full["Price"])},
                {"name": "Value of later dividends (p*)", "data": r(full["p*"])},
            ],
            "format": "number",
            "markers": [{"x": "1929", "label": "1929 crash"}],
            "source": SOURCE,
        },
    ],
    "source": SOURCE,
    "note": [
        "The price is the real S&P Composite price in January. p* is the value in each January of the dividends the S&P Composite actually paid in the years after it, discounted at one constant rate. As in Shiller (1981), price and dividends are first divided by the long-run growth trend of the price, the discount rate is the average dividend over the average price (4.6% a year on top of that trend from 1871 to 1979, 3.8% from 1871 to 2025), and the dividends after the last year are valued at the average detrended price.",
        "Shiller deflated with wholesale prices and found price swings 5.6 times those of p* for 1871 to 1979; with consumer prices, as in his current data, the same method gives 3.8. From about 2000 on, half or more of p* is the value assumed for the dividends after 2025, so its last decades say little.",
        "January figures miss both the 1929 peak and the 1932 low.",
    ],
}

# 2. price swings against dividend swings, by horizon
log_price = np.log(december["Real Price"])
log_dividend = np.log(december["Real Dividend"])
periods = {"1871 to 1979": (1871, 1979), "1980 to 2025": (1980, 2025)}
swings = {name: [] for name in periods}
for horizon in (1, 5, 10):
    price_change = log_price.diff(horizon)
    dividend_change = log_dividend.diff(horizon)
    for name, (start, end) in periods.items():
        first = max(start, 1871 + horizon)
        ratio = price_change.loc[first:end].std() / dividend_change.loc[first:end].std()
        swings[name].append(round(float(ratio), 2))
        print("horizon", horizon, name, round(ratio, 2), "price", round(price_change.loc[first:end].std(), 3), "dividend", round(dividend_change.loc[first:end].std(), 3))
full_ratio = [round(float(log_price.diff(h).loc[1871 + h:].std() / log_dividend.diff(h).loc[1871 + h:].std()), 2) for h in (1, 5, 10)]
print("full period:", full_ratio)

charts["exv-swings"] = {
    "type": "bar",
    "title": "How much more US share prices moved than dividends",
    "subtitle": "price swings divided by dividend swings, after inflation, 1871 to 2025",
    "x": ["One year", "Five years", "Ten years"],
    "series": [{"name": name, "data": data} for name, data in swings.items()],
    "format": "multiple",
    "source": SOURCE,
    "note": [
        "Each bar is the standard deviation of the change in the logarithm of the real price, December to December, divided by that of the real twelve-month dividend, over one, five and ten years. A value of 1 means prices moved as much as dividends, which is what a constant required return and dividends that wander without returning to a trend would give: the price then stays a fixed multiple of the dividend. Changes are in logarithms of the real price and the real dividend (twelve-month dividends) in December, with overlapping five- and ten-year windows.",
        "Over 1871 to 2025 as a whole the ratio is {} over one year, {} over five and {} over ten.".format(*full_ratio),
    ],
}

# 3. the price-to-dividend ratio
price_dividend = december["Real Price"] / december["Real Dividend"]
print("price/dividend before 1980: min", round(price_dividend.loc[:1979].min(), 1), price_dividend.loc[:1979].idxmin(), "max", round(price_dividend.loc[:1979].max(), 1), price_dividend.loc[:1979].idxmax(), "median", round(price_dividend.loc[:1979].median(), 1))
print("price/dividend 1980-2025 median", round(price_dividend.loc[1980:].median(), 1), "1999", round(price_dividend[1999], 1), "2025", round(price_dividend[2025], 1))

charts["exv-ratio"] = {
    "type": "line",
    "title": "Price-to-dividend ratio of US shares",
    "subtitle": "December price over twelve-month dividends, 1871 to 2025",
    "x": [str(y) for y in price_dividend.index],
    "series": [{"name": "Price-to-dividend ratio", "data": r(price_dividend)}],
    "format": "number",
    "area": True,
    "markers": [{"x": "1929", "label": "1929 crash"}, {"x": "1980", "label": "Buybacks grow"}],
    "source": SOURCE,
    "note": [
        "With a constant required return and dividends that wander without a trend, this ratio would stay flat. From the 1980s US companies paid out more and more through share buybacks, which do not count as dividends, so part of the rise since then is a change in how cash reaches shareholders.",
    ],
}

# 4. discount rates that follow interest rates
long_rate = january["Long Interest Rate"]
prices_index = january["Consumer Price Index"]
inflation = (prices_index / prices_index.shift(10)) ** 0.1 - 1
real_rate = (long_rate - inflation).loc[1881:1979].values
constant, _ = ex_post_rational_price(1881, 1979)
varying, _ = ex_post_rational_price(1881, 1979, discount_rates=real_rate)
print("1881-1979 constant rate: swings", round(swing_ratio(constant), 2), "corr", round(constant["Price"].corr(constant["p*"]), 2))
print("1881-1979 interest rates: swings", round(swing_ratio(varying), 2), "corr", round(varying["Price"].corr(varying["p*"]), 2))
print("1929-1932 p* with interest rates:", round(varying.loc[1932, "p*"] / varying.loc[1929, "p*"] - 1, 3))

charts["exv-rates"] = {
    "type": "line",
    "title": "US share prices and the value of later dividends at changing interest rates",
    "subtitle": "against the long-run trend of the price, average price = 100, 1881 to 1979",
    "x": [str(y) for y in varying.index],
    "series": [
        {"name": "Price", "data": r(varying["Price"])},
        {"name": "p*, constant rate", "data": r(constant["p*"])},
        {"name": "p*, interest rates", "data": r(varying["p*"])},
    ],
    "format": "number",
    "directLabels": False,
    "markers": [{"x": "1929", "label": "1929 crash"}],
    "source": SOURCE,
    "note": [
        "p* at interest rates discounts with the real long-term interest rate plus a constant premium. The real long-term interest rate is Shiller's long-term government bond yield in January minus the average consumer price inflation of the ten years before, a rough stand-in for the inflation investors expected. A constant premium brings its average to the constant rate, so both versions of p* discount at the same rate on average. The data starts in 1881 because the inflation average needs ten years.",
        "Over 1881 to 1979 the price swung {:.1f} times as much as p* at a constant rate and {:.1f} times as much as p* at interest rates. The correlation of the price with p* fell from {:.2f} to {:.2f}.".format(swing_ratio(constant), swing_ratio(varying), constant["Price"].corr(constant["p*"]), varying["Price"].corr(varying["p*"])),
    ],
}

# 5. random histories: rational prices put through the same test
growth = np.log(dividend).diff().loc[1872:1979]
rng = np.random.default_rng(1981)
ratios = []
for _ in range(5000):
    d = np.exp(np.concatenate([[0], np.cumsum(rng.normal(growth.mean(), growth.std(), 108))]))
    p = d / 0.045  # a rational price: a fixed multiple of a dividend that follows a random walk
    t = np.arange(109)
    trend = np.exp(np.polyfit(t, np.log(p), 1)[0]) ** t
    p_detrended, d_detrended = p / trend, d / trend
    rate = d_detrended.mean() / p_detrended.mean()
    p_star = np.empty(109)
    value = p_detrended.mean()
    for i in range(108, -1, -1):
        value = (value + d_detrended[i]) / (1 + rate)
        p_star[i] = value
    ratios.append(p_detrended.std() / p_star.std())
ratios = np.array(ratios)
actual = swing_ratio(paper)
print("random histories: median", round(np.median(ratios), 2), "share at or above actual", round((ratios >= actual).mean(), 3), "share above 1", round((ratios > 1).mean(), 3))
for multiple in (0.5, 2.0):
    alt, _ = ex_post_rational_price(1871, 1979, terminal_multiple=multiple)
    print("terminal x", multiple, round(swing_ratio(alt), 2))
payout = (dividend / shiller["Real Earnings"].groupby(years).mean()).loc[1871:1979].mean()
earnings_based, _ = ex_post_rational_price(1871, 1979, cash=shiller["Real Earnings"].groupby(years).mean() * payout)
print("earnings-based p*:", round(swing_ratio(earnings_based), 2), "payout", round(payout, 2))

# the same test when dividends return to their trend (persistence 0.9 a year) and the price is
# the present value of the dividends investors then expect
rng_trend = np.random.default_rng(1979)
rate_trend = 0.0462 + growth.mean()  # Shiller's discount rate for 1871 to 1979 plus trend growth
horizon = np.arange(400)
trend_ratios = []
for _ in range(1000):
    shocks = rng_trend.normal(0, growth.std(), 109)
    gap = np.zeros(109)
    for i in range(1, 109):
        gap[i] = 0.9 * gap[i - 1] + shocks[i]
    d = np.exp(growth.mean() * np.arange(109) + gap)
    p = np.array([np.sum((1 + rate_trend) ** -(horizon + 1) * np.exp(growth.mean() * (i + horizon) + 0.9 ** horizon * gap[i])) for i in range(109)])
    t = np.arange(109)
    trend = np.exp(np.polyfit(t, np.log(p), 1)[0]) ** t
    p_detrended, d_detrended = p / trend, d / trend
    rate = d_detrended.mean() / p_detrended.mean()
    p_star = np.empty(109)
    value = p_detrended.mean()
    for i in range(108, -1, -1):
        value = (value + d_detrended[i]) / (1 + rate)
        p_star[i] = value
    trend_ratios.append(p_detrended.std() / p_star.std())
trend_ratios = np.array(trend_ratios)
print("dividends around a trend: median", round(np.median(trend_ratios), 2), "95th percentile", round(np.percentile(trend_ratios, 95), 2), "max", round(trend_ratios.max(), 2), "share above 1", round((trend_ratios > 1).mean(), 2))

edges = [0, 1, 2, 3, 4, 5, np.inf]
labels = ["Below 1", "1 to 2", "2 to 3", "3 to 4", "4 to 5", "5 or more"]
shares = [float(((ratios >= low) & (ratios < high)).mean()) for low, high in zip(edges[:-1], edges[1:])]
print("shares", [round(x, 3) for x in shares])
charts["exv-random"] = {
    "type": "bar",
    "cards": False,
    "title": "Shiller's test on random histories with rational prices",
    "subtitle": "share of 5,000 histories of 109 years, by price swings divided by p* swings",
    "x": labels,
    "series": [{"name": "Share of random histories", "data": [round(x, 3) for x in shares]}],
    "format": "percent",
    "markers": [{"x": "3 to 4", "label": "US, 1871 to 1979"}],
    "source": "Simulation calibrated to Robert Shiller, US stock market data, 1871 to 1979",
    "note": [
        "Each history draws 109 years of yearly real dividend growth with the average ({:.1%}) and volatility ({:.1%}) of the S&P Composite from 1872 to 1979. The price is always the dividend divided by 4.5%, which is what a constant required return gives when dividends follow a random walk, so it never moves more than the news justifies. Each history then goes through the same detrending and p* calculation as the real data.".format(growth.mean(), growth.std()),
        "All {:,} histories came out above 1, the bound Shiller tested, and {:.1%} of them reached the US value of {:.1f}.".format(len(ratios), (ratios >= actual).mean(), actual) if (ratios > 1).all() else "{:.0%} of the histories came out above 1, the bound Shiller tested, and {:.1%} reached the US value of {:.1f}.".format((ratios > 1).mean(), (ratios >= actual).mean(), actual),
        "When dividends instead return to their trend (each year 90% of the gap to the trend is still there) and the price is the value of the dividends investors then expect, the same test gives a median of {:.1f}, and the highest of 1,000 histories reached {:.1f}, far below the US value.".format(np.median(trend_ratios), trend_ratios.max()),
    ],
}

OUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
print("wrote", OUT)
