---
title: Options
seo_title: "Black-Scholes and Option Greeks in Python | Finance Toolkit"
seo_title_suffix: false
excerpt: The Options module is meant to calculate important options metrics such as the First, Second and Third Order Greeks, the Black Scholes Model and the Option Chains as well as Implied Volatilities, Breeden Litzenberger and more.
description: "Price options with Black-Scholes and the binomial model, calculate every Greek and implied volatility and read option chains in Python with the Finance Toolkit."
author_profile: false
permalink: /projects/financetoolkit/docs/options
classes: wide-sidebar
layout: single
redirect_from:
    - /options
    - /projects/financetoolkit/options-notebook
    - /projects/financetoolkit/options-module
sidebar:
    nav: "financetoolkit-docs-options"
---

The Options module prices options and shows how their value reacts to the stock price, volatility, time and interest rates. It includes the [Black-Scholes model](/projects/financetoolkit/docs/options/black-scholes-model), [the Greeks](/projects/financetoolkit/docs/options/the-greeks) up to the third order, [implied volatility](/projects/financetoolkit/docs/options/implied-volatility), option chains, binomial trees and the Breeden-Litzenberger distribution.

{% include ft-docs-start.html %}

{% include financetoolkit-getting-started/options.md %}

## get_option_chains
Get the Option Chains: the available options of each ticker as reported by Yahoo Finance, with their prices, volume, open interest and implied volatility.

An option chain is the list of all option contracts listed on an underlying, the calls and the puts, by expiration date and strike price. For each contract it shows the last traded price, the bid and the ask, the change on the day, the volume and open interest, the implied volatility and whether the option is in the money. The chains come from Yahoo Finance.

The chain shows where the market prices an underlying's options: the bid-ask spread and the open interest say how liquid a contract is, and the implied volatilities across strikes and expirations form the volatility smile and term structure that option models are calibrated to.

Every ticker has its own expiration dates: one lists weekly options, another only monthly ones. When Yahoo Finance has no options for a ticker, the theoretical prices of the Black-Scholes model and the Greeks give an understanding of what its options would be worth over time.

**Also known as:** options chain.

**References:**

- source | Yahoo Finance, [option chains](https://finance.yahoo.com/quote/AAPL/options/){:target="_blank"} (options)

**Args:**

- <u>expiration_date (str &#124; None, optional):</u> The expiration date to use. Defaults to None which means each
ticker uses its own nearest expiration date.
- <u>put_option (bool, optional):</u> Whether to show the put options instead of the call options.
Defaults to False.
- <u>show_expiration_dates (bool, optional):</u> Whether to return the available expiration dates instead of
the option chains: a list for a single ticker and a list per ticker (a dictionary) for several.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>strike_price_range (float &#124; None, optional):</u> Only the strikes within this fraction of the
current stock price, e.g. 0.05 for strikes within 5% of it. Defaults to None, which
keeps every strike.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the option chains with the tickers and strike prices as the index
and the contract details (Expiration Date, Contract Symbol, Last Trade Date, Last
Price, Bid, Ask, Change, Percent Change (a decimal), Volume, Open Interest, Implied
Volatility, In The Money and Currency) as the columns. When every ticker shares
the expiration date, it is also stored as the DataFrame's name. If
show_expiration_dates is True, it returns the expiration dates instead.

**Notes:**

- The columns are the Expiration Date, Contract Symbol, Last Trade Date, Last Price, Bid, Ask, Change,
Percent Change, Volume, Open Interest, Implied Volatility, In The Money and Currency.
- Without an expiration date each ticker shows its nearest expiry; with one, a ticker that has no options
expiring on that date is left out with a warning that lists its own expiration dates.
- Related measures: `get_black_scholes_model`, `collect_all_greeks`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY")

option_chains = toolkit.options.get_option_chains(strike_price_range=0.05)

option_chains.loc["MSFT", ["Bid", "Ask"]]
```

Which returns:

|   Strike Price |   Bid |   Ask |
|---------------:|------:|------:|
|          502.5 | 16.6  | 18.75 |
|          507.5 | 13.25 | 14.4  |
|          512.5 |  9.7  | 10.55 |
|          517.5 |  6.8  |  7.35 |
|          522.5 |  4.25 |  4.8  |
|          527.5 |  2.6  |  2.88 |
|          532.5 |  1.45 |  1.6  |
|          537.5 |  0.71 |  0.98 |
|          542.5 |  0.34 |  0.4  |

---

## collect_all_greeks
Calculate all Greeks of an option based on the Black Scholes Model: how the option value responds to the price of the underlying asset, the strike price, the volatility, time, the risk free rate and the dividend yield.

The Greeks are the sensitivities of an option's value to the inputs of its pricing model, most of them named after Greek letters. Traders use them to measure and hedge the risks of an option position: how much it gains or loses when the stock moves, when volatility changes, as time passes or when rates and dividends change. Here they follow from the Black-Scholes model for European-style options, with a continuously compounded risk free rate and dividend yield.

The first order Greeks measure how the option value responds to a small change in one input:

- Delta: the rate of change of the theoretical option value with respect to the underlying asset's price.
- Dual Delta: the first derivative of the option price with respect to the strike price. Up to the discount factor and a sign it is the risk-neutral probability of the option finishing in the money, negative for a call and positive for a put.
- Vega: the sensitivity to volatility, the derivative of the option value with respect to the volatility of the underlying asset.
- Theta: the sensitivity of the value of the option to the passage of time, the "time decay."
- Rho: the sensitivity to the interest rate, the derivative of the option value with respect to the risk-free interest rate (for the relevant outstanding term).
- Epsilon: the change in option value per unit (1.00) change in the dividend yield, the derivative of the value with respect to the dividend yield, a measure of the dividend risk.
- Lambda: the percentage change in option value per percentage change in the underlying price, a measure of leverage, sometimes called gearing. This greek is also sometimes called Omega or Elasticity.

The second order Greeks measure how the first order Greeks themselves change:

- Gamma: the rate of change in the delta with respect to changes in the underlying price, the second derivative of the value function with respect to the underlying price.
- Dual Gamma: the second derivative of the option value with respect to the strike price rather than the underlying price. It is the discounted risk-neutral probability density of the underlying at expiration.
- Vanna: also referred to as DvegaDspot and DdeltaDvol, a second-order derivative of the option value, once to the underlying spot price and once to volatility.
- Charm: also referred to as delta decay, the instantaneous rate of change of delta over the passage of time.
- Vomma: also referred to as volga, vega convexity, or DvegaDvol, the second-order sensitivity to volatility: the second derivative of the option value with respect to the volatility, or, stated another way, the rate of change to vega as volatility changes.
- Veta: also referred to as DvegaDtime, the rate of change in the vega with respect to the passage of time, the second derivative of the value function once to volatility and once to time.
- Vera: also referred to as rhova, the rate of change in rho with respect to volatility, the second derivative of the value function once to volatility and once to interest rate.
- Partial Derivative: the second derivative of the option price with respect to the strike price, the rate at which the dual delta changes with the strike.

The third order Greeks measure how the second order Greeks change in turn:

- Speed: the rate of change in Gamma with respect to changes in the underlying price.
- Zomma: the rate of change of gamma with respect to changes in volatility.
- Color: also referred to as gamma decay or DgammaDtime, the rate of change of gamma over the passage of time.
- Ultima: the sensitivity of the option vomma with respect to change in volatility.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>put_option (bool, optional):</u> Whether to calculate the put option delta. Defaults to False which means
it will calculate the call option delta.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the greeks values containing the tickers and strike prices as the index and the
time to expiration and greeks as the columns.

**Notes:**

- By default the stock price (the traded close), risk free rate, dividend yield and volatility of the most
recent date are used; changing the start date prices the option as of that date instead. The volatility is
the annualized standard deviation of the daily returns over the year before that date (252 returns, or 365
for a ticker that trades every day) and the dividend yield the dividends of the 365 days up to that date
relative to its close, so an earlier start date only uses what was known on that date.
- The exception is a date in the first year of the price history: without a full year before it, the
volatility is taken over the returns there are (from 21 on) and the dividend yield is that of the first
date that has one or, when no date has a full year before it, that of the latest calendar year in the
data. A warning then names the inputs used; set the Toolkit's `start_date` a year or more before the
pricing date to avoid this.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["TSLA", "MU"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

all_greeks = toolkit.options.collect_all_greeks(start_date='2024-01-03')

all_greeks.loc['TSLA', '2024-01-04']
```

Which returns:

|   Strike Price |   Delta |   Dual Delta |   Vega |   Theta |    Rho |   Epsilon |   Lambda |   Gamma |   Dual Gamma |   Vanna |    Charm |   Vomma |    Vera |    Veta |     PD |   Speed |   Zomma |   Color |   Ultima |
|---------------:|--------:|-------------:|-------:|--------:|-------:|----------:|---------:|--------:|-------------:|--------:|---------:|--------:|--------:|--------:|-------:|--------:|--------:|--------:|---------:|
|            180 |  1      |      -0.9999 | 0      | -0.0191 | 0.4931 |   -0.6533 |   4.0782 |  0      |       0      |  0      |   0      |  0      |  0      |  0      | 0      |  0      |  0      |  0      |   0      |
|            185 |  1      |      -0.9999 | 0      | -0.0196 | 0.5068 |   -0.6533 |   4.4595 |  0      |       0      |  0      |   0      |  0      |  0      |  0      | 0      |  0      |  0      |  0      |   0      |
|            190 |  1      |      -0.9999 | 0      | -0.0201 | 0.5205 |   -0.6533 |   4.9195 |  0      |       0      |  0      |   0      |  0      |  0      |  0      | 0      |  0      |  0      |  0      |   0      |
|            195 |  1      |      -0.9999 | 0      | -0.0207 | 0.5342 |   -0.6533 |   5.4853 |  0      |       0      |  0      |   0      |  0      |  0      |  0      | 0      |  0      |  0      |  0      |   0      |
|            200 |  1      |      -0.9999 | 0      | -0.0212 | 0.5479 |   -0.6533 |   6.1981 |  0      |       0      |  0      |   0      |  0      |  0      |  0      | 0      |  0      |  0      |  0      |   0.0001 |
|            205 |  1      |      -0.9999 | 0      | -0.0217 | 0.5616 |   -0.6533 |   7.1239 |  0      |       0      |  0      |   0.0002 |  0.0001 |  0      |  0      | 0      |  0      |  0      | -0.0002 |   0.0071 |
|            210 |  1      |      -0.9999 | 0      | -0.0223 | 0.5753 |   -0.6533 |   8.3748 |  0      |       0      | -0.0001 |   0.0124 |  0.0071 | -0.0001 |  0      | 0      |  0      |  0.0001 | -0.0079 |   0.2259 |
|            215 |  0.9999 |      -0.9998 | 0.0001 | -0.0243 | 0.5889 |   -0.6532 |  10.1573 |  0.0001 |       0.0001 | -0.0031 |   0.3046 |  0.1422 | -0.002  | -0.0004 | 0.0001 |  0      |  0.0016 | -0.1539 |   2.7473 |
|            220 |  0.9979 |      -0.9976 | 0.0008 | -0.0454 | 0.6013 |   -0.6519 |  12.8781 |  0.001  |       0.0011 | -0.0345 |   3.3878 |  1.2328 | -0.0227 | -0.0037 | 0.0011 | -0.0004 |  0.0129 | -1.2629 |  11.7206 |
|            225 |  0.9808 |      -0.9794 | 0.0058 | -0.1807 | 0.6037 |   -0.6408 |  17.2971 |  0.0069 |       0.0078 | -0.1766 |  17.3413 |  4.5652 | -0.1169 | -0.0152 | 0.0078 | -0.0022 |  0.0414 | -4.0651 |  10.4164 |
|            230 |  0.9022 |      -0.8971 | 0.0216 | -0.6039 | 0.5653 |   -0.5894 |  24.4771 |  0.0256 |       0.0275 | -0.4047 |  39.6564 |  6.5366 | -0.2703 | -0.0283 | 0.0275 | -0.005  |  0.0303 | -2.9376 | -16.4877 |
|            235 |  0.7031 |      -0.6932 | 0.0432 | -1.1837 | 0.4463 |   -0.4593 |  35.2284 |  0.0513 |       0.0528 | -0.3236 |  31.4261 |  2.1544 | -0.2232 | -0.0273 | 0.0528 | -0.0043 | -0.0694 |  6.8815 | -10.9032 |
|            240 |  0.4163 |      -0.4053 | 0.0487 | -1.3253 | 0.2665 |   -0.272  |  49.5403 |  0.0579 |       0.0571 |  0.173  | -17.591  |  0.4563 |  0.0997 | -0.0256 | 0.0571 |  0.0016 | -0.1017 | 10.0103 |  -2.5052 |
|            245 |  0.1734 |      -0.1663 | 0.032  | -0.8683 | 0.1116 |   -0.1133 |  66.7064 |  0.038  |       0.036  |  0.4598 | -45.6743 |  5.398  |  0.2916 | -0.0307 | 0.036  |  0.0051 | -0.0062 |  0.5661 | -20.8824 |
|            250 |  0.0489 |      -0.0461 | 0.0127 | -0.343  | 0.0316 |   -0.032  |  85.8355 |  0.015  |       0.0137 |  0.316  | -31.2885 |  6.5283 |  0.203  | -0.024  | 0.0137 |  0.0036 |  0.0497 | -4.9376 |  -2.5834 |
|            255 |  0.0092 |      -0.0086 | 0.0031 | -0.0841 | 0.006  |   -0.006  | 106.18   |  0.0037 |       0.0032 |  0.1098 | -10.8605 |  3.2292 |  0.0709 | -0.0103 | 0.0032 |  0.0013 |  0.0315 | -3.1214 |  15.6375 |
|            260 |  0.0012 |      -0.0011 | 0.0005 | -0.0132 | 0.0008 |   -0.0008 | 127.21   |  0.0006 |       0.0005 |  0.0222 |  -2.1897 |  0.8415 |  0.0143 | -0.0025 | 0.0005 |  0.0003 |  0.0089 | -0.8827 |   9.8817 |
|            265 |  0.0001 |      -0.0001 | 0      | -0.0014 | 0.0001 |   -0.0001 | 148.577  |  0.0001 |       0      |  0.0028 |  -0.2738 |  0.1286 |  0.0018 | -0.0004 | 0      |  0      |  0.0014 | -0.1401 |   2.5989 |
|            270 |  0      |       0      | 0      | -0.0001 | 0      |    0      | 170.056  |  0      |       0      |  0.0002 |  -0.0222 |  0.0123 |  0.0001 |  0      | 0      |  0      |  0.0001 | -0.0137 |   0.37   |
|            275 |  0      |       0      | 0      |  0      | 0      |    0      | 191.505  |  0      |       0      |  0      |  -0.0012 |  0.0008 |  0      |  0      | 0      |  0      |  0      | -0.0009 |   0.0317 |
|            280 |  0      |       0      | 0      |  0      | 0      |    0      | 212.831  |  0      |       0      |  0      |   0      |  0      |  0      |  0      | 0      |  0      |  0      |  0      |   0.0017 |
|            285 |  0      |       0      | 0      |  0      | 0      |    0      | 233.975  |  0      |       0      |  0      |   0      |  0      |  0      |  0      | 0      |  0      |  0      |  0      |   0.0001 |
|            290 |  0      |       0      | 0      |  0      | 0      |    0      | 254.901  |  0      |       0      |  0      |   0      |  0      |  0      |  0      | 0      |  0      |  0      |  0      |   0      |
|            295 |  0      |       0      | 0      |  0      | 0      |    0      | 275.584  |  0      |       0      |  0      |   0      |  0      |  0      |  0      | 0      |  0      |  0      |  0      |   0      |

---

## collect_first_order_greeks
Calculate the first order Greeks of an option based on the Black Scholes Model: how the option value responds to the price of the underlying asset, the strike price, the volatility, time, the risk free rate and the dividend yield.

The Greeks are the sensitivities of an option's value to the inputs of its pricing model, most of them named after Greek letters. Traders use them to measure and hedge the risks of an option position: how much it gains or loses when the stock moves, when volatility changes, as time passes or when rates and dividends change. Here they follow from the Black-Scholes model for European-style options, with a continuously compounded risk free rate and dividend yield.

The first order Greeks measure how the option value responds to a small change in one input:

- Delta: the rate of change of the theoretical option value with respect to the underlying asset's price.
- Dual Delta: the first derivative of the option price with respect to the strike price. Up to the discount factor and a sign it is the risk-neutral probability of the option finishing in the money, negative for a call and positive for a put.
- Vega: the sensitivity to volatility, the derivative of the option value with respect to the volatility of the underlying asset.
- Theta: the sensitivity of the value of the option to the passage of time, the "time decay."
- Rho: the sensitivity to the interest rate, the derivative of the option value with respect to the risk-free interest rate (for the relevant outstanding term).
- Epsilon: the change in option value per unit (1.00) change in the dividend yield, the derivative of the value with respect to the dividend yield, a measure of the dividend risk.
- Lambda: the percentage change in option value per percentage change in the underlying price, a measure of leverage, sometimes called gearing. This greek is also sometimes called Omega or Elasticity.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>put_option (bool, optional):</u> Whether to calculate the put option delta. Defaults to False which means
it will calculate the call option delta.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the first order greek values containing the tickers and strike prices as the index
and the time to expiration and greeks as the columns.

**Notes:**

- By default the stock price (the traded close), risk free rate, dividend yield and volatility of the most
recent date are used; changing the start date prices the option as of that date instead. The volatility is
the annualized standard deviation of the daily returns over the year before that date (252 returns, or 365
for a ticker that trades every day) and the dividend yield the dividends of the 365 days up to that date
relative to its close, so an earlier start date only uses what was known on that date.
- The exception is a date in the first year of the price history: without a full year before it, the
volatility is taken over the returns there are (from 21 on) and the dividend yield is that of the first
date that has one or, when no date has a full year before it, that of the latest calendar year in the
data. A warning then names the inputs used; set the Toolkit's `start_date` a year or more before the
pricing date to avoid this.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "ASML"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.options.collect_first_order_greeks().loc["AAPL"]
```

Which returns:

|   Strike Price |   (Period('2026-01-01', 'D'), 'Delta') |   (Period('2026-01-01', 'D'), 'Dual Delta') |   (Period('2026-01-01', 'D'), 'Vega') |   (Period('2026-01-01', 'D'), 'Theta') |   (Period('2026-01-01', 'D'), 'Rho') |   (Period('2026-01-01', 'D'), 'Epsilon') |   (Period('2026-01-01', 'D'), 'Lambda') |   (Period('2026-01-02', 'D'), 'Delta') |   (Period('2026-01-02', 'D'), 'Dual Delta') |   (Period('2026-01-02', 'D'), 'Vega') |   (Period('2026-01-02', 'D'), 'Theta') |   (Period('2026-01-02', 'D'), 'Rho') |   (Period('2026-01-02', 'D'), 'Epsilon') |   (Period('2026-01-02', 'D'), 'Lambda') |   (Period('2026-01-03', 'D'), 'Delta') |   (Period('2026-01-03', 'D'), 'Dual Delta') |   (Period('2026-01-03', 'D'), 'Vega') |   (Period('2026-01-03', 'D'), 'Theta') |   (Period('2026-01-03', 'D'), 'Rho') |   (Period('2026-01-03', 'D'), 'Epsilon') |   (Period('2026-01-03', 'D'), 'Lambda') |   (Period('2026-01-04', 'D'), 'Delta') |   (Period('2026-01-04', 'D'), 'Dual Delta') |   (Period('2026-01-04', 'D'), 'Vega') |   (Period('2026-01-04', 'D'), 'Theta') |   (Period('2026-01-04', 'D'), 'Rho') |   (Period('2026-01-04', 'D'), 'Epsilon') |   (Period('2026-01-04', 'D'), 'Lambda') |   (Period('2026-01-05', 'D'), 'Delta') |   (Period('2026-01-05', 'D'), 'Dual Delta') |   (Period('2026-01-05', 'D'), 'Vega') |   (Period('2026-01-05', 'D'), 'Theta') |   (Period('2026-01-05', 'D'), 'Rho') |   (Period('2026-01-05', 'D'), 'Epsilon') |   (Period('2026-01-05', 'D'), 'Lambda') |   (Period('2026-01-06', 'D'), 'Delta') |   (Period('2026-01-06', 'D'), 'Dual Delta') |   (Period('2026-01-06', 'D'), 'Vega') |   (Period('2026-01-06', 'D'), 'Theta') |   (Period('2026-01-06', 'D'), 'Rho') |   (Period('2026-01-06', 'D'), 'Epsilon') |   (Period('2026-01-06', 'D'), 'Lambda') |   (Period('2026-01-07', 'D'), 'Delta') |   (Period('2026-01-07', 'D'), 'Dual Delta') |   (Period('2026-01-07', 'D'), 'Vega') |   (Period('2026-01-07', 'D'), 'Theta') |   (Period('2026-01-07', 'D'), 'Rho') |   (Period('2026-01-07', 'D'), 'Epsilon') |   (Period('2026-01-07', 'D'), 'Lambda') |   (Period('2026-01-08', 'D'), 'Delta') |   (Period('2026-01-08', 'D'), 'Dual Delta') |   (Period('2026-01-08', 'D'), 'Vega') |   (Period('2026-01-08', 'D'), 'Theta') |   (Period('2026-01-08', 'D'), 'Rho') |   (Period('2026-01-08', 'D'), 'Epsilon') |   (Period('2026-01-08', 'D'), 'Lambda') |   (Period('2026-01-09', 'D'), 'Delta') |   (Period('2026-01-09', 'D'), 'Dual Delta') |   (Period('2026-01-09', 'D'), 'Vega') |   (Period('2026-01-09', 'D'), 'Theta') |   (Period('2026-01-09', 'D'), 'Rho') |   (Period('2026-01-09', 'D'), 'Epsilon') |   (Period('2026-01-09', 'D'), 'Lambda') |   (Period('2026-01-10', 'D'), 'Delta') |   (Period('2026-01-10', 'D'), 'Dual Delta') |   (Period('2026-01-10', 'D'), 'Vega') |   (Period('2026-01-10', 'D'), 'Theta') |   (Period('2026-01-10', 'D'), 'Rho') |   (Period('2026-01-10', 'D'), 'Epsilon') |   (Period('2026-01-10', 'D'), 'Lambda') |   (Period('2026-01-11', 'D'), 'Delta') |   (Period('2026-01-11', 'D'), 'Dual Delta') |   (Period('2026-01-11', 'D'), 'Vega') |   (Period('2026-01-11', 'D'), 'Theta') |   (Period('2026-01-11', 'D'), 'Rho') |   (Period('2026-01-11', 'D'), 'Epsilon') |   (Period('2026-01-11', 'D'), 'Lambda') |   (Period('2026-01-12', 'D'), 'Delta') |   (Period('2026-01-12', 'D'), 'Dual Delta') |   (Period('2026-01-12', 'D'), 'Vega') |   (Period('2026-01-12', 'D'), 'Theta') |   (Period('2026-01-12', 'D'), 'Rho') |   (Period('2026-01-12', 'D'), 'Epsilon') |   (Period('2026-01-12', 'D'), 'Lambda') |   (Period('2026-01-13', 'D'), 'Delta') |   (Period('2026-01-13', 'D'), 'Dual Delta') |   (Period('2026-01-13', 'D'), 'Vega') |   (Period('2026-01-13', 'D'), 'Theta') |   (Period('2026-01-13', 'D'), 'Rho') |   (Period('2026-01-13', 'D'), 'Epsilon') |   (Period('2026-01-13', 'D'), 'Lambda') |   (Period('2026-01-14', 'D'), 'Delta') |   (Period('2026-01-14', 'D'), 'Dual Delta') |   (Period('2026-01-14', 'D'), 'Vega') |   (Period('2026-01-14', 'D'), 'Theta') |   (Period('2026-01-14', 'D'), 'Rho') |   (Period('2026-01-14', 'D'), 'Epsilon') |   (Period('2026-01-14', 'D'), 'Lambda') |   (Period('2026-01-15', 'D'), 'Delta') |   (Period('2026-01-15', 'D'), 'Dual Delta') |   (Period('2026-01-15', 'D'), 'Vega') |   (Period('2026-01-15', 'D'), 'Theta') |   (Period('2026-01-15', 'D'), 'Rho') |   (Period('2026-01-15', 'D'), 'Epsilon') |   (Period('2026-01-15', 'D'), 'Lambda') |   (Period('2026-01-16', 'D'), 'Delta') |   (Period('2026-01-16', 'D'), 'Dual Delta') |   (Period('2026-01-16', 'D'), 'Vega') |   (Period('2026-01-16', 'D'), 'Theta') |   (Period('2026-01-16', 'D'), 'Rho') |   (Period('2026-01-16', 'D'), 'Epsilon') |   (Period('2026-01-16', 'D'), 'Lambda') |   (Period('2026-01-17', 'D'), 'Delta') |   (Period('2026-01-17', 'D'), 'Dual Delta') |   (Period('2026-01-17', 'D'), 'Vega') |   (Period('2026-01-17', 'D'), 'Theta') |   (Period('2026-01-17', 'D'), 'Rho') |   (Period('2026-01-17', 'D'), 'Epsilon') |   (Period('2026-01-17', 'D'), 'Lambda') |   (Period('2026-01-18', 'D'), 'Delta') |   (Period('2026-01-18', 'D'), 'Dual Delta') |   (Period('2026-01-18', 'D'), 'Vega') |   (Period('2026-01-18', 'D'), 'Theta') |   (Period('2026-01-18', 'D'), 'Rho') |   (Period('2026-01-18', 'D'), 'Epsilon') |   (Period('2026-01-18', 'D'), 'Lambda') |   (Period('2026-01-19', 'D'), 'Delta') |   (Period('2026-01-19', 'D'), 'Dual Delta') |   (Period('2026-01-19', 'D'), 'Vega') |   (Period('2026-01-19', 'D'), 'Theta') |   (Period('2026-01-19', 'D'), 'Rho') |   (Period('2026-01-19', 'D'), 'Epsilon') |   (Period('2026-01-19', 'D'), 'Lambda') |   (Period('2026-01-20', 'D'), 'Delta') |   (Period('2026-01-20', 'D'), 'Dual Delta') |   (Period('2026-01-20', 'D'), 'Vega') |   (Period('2026-01-20', 'D'), 'Theta') |   (Period('2026-01-20', 'D'), 'Rho') |   (Period('2026-01-20', 'D'), 'Epsilon') |   (Period('2026-01-20', 'D'), 'Lambda') |   (Period('2026-01-21', 'D'), 'Delta') |   (Period('2026-01-21', 'D'), 'Dual Delta') |   (Period('2026-01-21', 'D'), 'Vega') |   (Period('2026-01-21', 'D'), 'Theta') |   (Period('2026-01-21', 'D'), 'Rho') |   (Period('2026-01-21', 'D'), 'Epsilon') |   (Period('2026-01-21', 'D'), 'Lambda') |   (Period('2026-01-22', 'D'), 'Delta') |   (Period('2026-01-22', 'D'), 'Dual Delta') |   (Period('2026-01-22', 'D'), 'Vega') |   (Period('2026-01-22', 'D'), 'Theta') |   (Period('2026-01-22', 'D'), 'Rho') |   (Period('2026-01-22', 'D'), 'Epsilon') |   (Period('2026-01-22', 'D'), 'Lambda') |   (Period('2026-01-23', 'D'), 'Delta') |   (Period('2026-01-23', 'D'), 'Dual Delta') |   (Period('2026-01-23', 'D'), 'Vega') |   (Period('2026-01-23', 'D'), 'Theta') |   (Period('2026-01-23', 'D'), 'Rho') |   (Period('2026-01-23', 'D'), 'Epsilon') |   (Period('2026-01-23', 'D'), 'Lambda') |   (Period('2026-01-24', 'D'), 'Delta') |   (Period('2026-01-24', 'D'), 'Dual Delta') |   (Period('2026-01-24', 'D'), 'Vega') |   (Period('2026-01-24', 'D'), 'Theta') |   (Period('2026-01-24', 'D'), 'Rho') |   (Period('2026-01-24', 'D'), 'Epsilon') |   (Period('2026-01-24', 'D'), 'Lambda') |   (Period('2026-01-25', 'D'), 'Delta') |   (Period('2026-01-25', 'D'), 'Dual Delta') |   (Period('2026-01-25', 'D'), 'Vega') |   (Period('2026-01-25', 'D'), 'Theta') |   (Period('2026-01-25', 'D'), 'Rho') |   (Period('2026-01-25', 'D'), 'Epsilon') |   (Period('2026-01-25', 'D'), 'Lambda') |   (Period('2026-01-26', 'D'), 'Delta') |   (Period('2026-01-26', 'D'), 'Dual Delta') |   (Period('2026-01-26', 'D'), 'Vega') |   (Period('2026-01-26', 'D'), 'Theta') |   (Period('2026-01-26', 'D'), 'Rho') |   (Period('2026-01-26', 'D'), 'Epsilon') |   (Period('2026-01-26', 'D'), 'Lambda') |   (Period('2026-01-27', 'D'), 'Delta') |   (Period('2026-01-27', 'D'), 'Dual Delta') |   (Period('2026-01-27', 'D'), 'Vega') |   (Period('2026-01-27', 'D'), 'Theta') |   (Period('2026-01-27', 'D'), 'Rho') |   (Period('2026-01-27', 'D'), 'Epsilon') |   (Period('2026-01-27', 'D'), 'Lambda') |   (Period('2026-01-28', 'D'), 'Delta') |   (Period('2026-01-28', 'D'), 'Dual Delta') |   (Period('2026-01-28', 'D'), 'Vega') |   (Period('2026-01-28', 'D'), 'Theta') |   (Period('2026-01-28', 'D'), 'Rho') |   (Period('2026-01-28', 'D'), 'Epsilon') |   (Period('2026-01-28', 'D'), 'Lambda') |   (Period('2026-01-29', 'D'), 'Delta') |   (Period('2026-01-29', 'D'), 'Dual Delta') |   (Period('2026-01-29', 'D'), 'Vega') |   (Period('2026-01-29', 'D'), 'Theta') |   (Period('2026-01-29', 'D'), 'Rho') |   (Period('2026-01-29', 'D'), 'Epsilon') |   (Period('2026-01-29', 'D'), 'Lambda') |
|---------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|---------------------------------------:|--------------------------------------------:|--------------------------------------:|---------------------------------------:|-------------------------------------:|-----------------------------------------:|----------------------------------------:|
|            290 |                                 0.0001 |                                     -0.0001 |                                     0 |                                -0.0007 |                               0.0001 |                                  -0.0001 |                                 250.96  |                                 0.0038 |                                     -0.0035 |                                0.0023 |                                -0.0185 |                               0.0056 |                                  -0.0056 |                                 136.168 |                                 0.0149 |                                     -0.0138 |                                0.0093 |                                -0.0506 |                               0.033  |                                  -0.0333 |                                 96.9339 |                                 0.0304 |                                     -0.0282 |                                0.0196 |                                -0.0803 |                               0.0895 |                                  -0.0907 |                                 76.8328 |                                 0.0475 |                                     -0.0438 |                                0.0315 |                                -0.1034 |                               0.174  |                                  -0.1768 |                                 64.4894 |                                 0.0644 |                                     -0.0593 |                                0.0439 |                                -0.1204 |                               0.2829 |                                  -0.288  |                                 56.0783 |                                 0.0807 |                                     -0.0741 |                                0.0563 |                                -0.1327 |                               0.4123 |                                  -0.4208 |                                 49.9447 |                                 0.096  |                                     -0.088  |                                0.0685 |                                -0.1415 |                               0.5593 |                                  -0.5719 |                                 45.2537 |                                 0.1102 |                                     -0.1008 |                                0.0804 |                                -0.1478 |                               0.7211 |                                  -0.7389 |                                 41.5368 |                                 0.1235 |                                     -0.1127 |                                0.0918 |                                -0.1522 |                               0.8957 |                                  -0.9195 |                                 38.5103 |                                 0.1357 |                                     -0.1237 |                                0.1029 |                                -0.1552 |                               1.0813 |                                  -1.1122 |                                 35.9922 |                                 0.1472 |                                     -0.1339 |                                0.1135 |                                -0.1573 |                               1.2766 |                                  -1.3154 |                                 33.8598 |                                 0.1578 |                                     -0.1433 |                                0.1237 |                                -0.1585 |                               1.4804 |                                  -1.5281 |                                 32.0276 |                                 0.1677 |                                     -0.1521 |                                0.1336 |                                -0.1592 |                               1.6917 |                                  -1.7492 |                                 30.4338 |                                 0.177  |                                     -0.1602 |                                0.1431 |                                -0.1594 |                               1.9098 |                                  -1.978  |                                 29.0328 |                                 0.1858 |                                     -0.1679 |                                0.1523 |                                -0.1593 |                               2.134  |                                  -2.2136 |                                 27.7901 |                                 0.1939 |                                     -0.175  |                                0.1612 |                                -0.1589 |                               2.3636 |                                  -2.4557 |                                 26.6792 |                                 0.2017 |                                     -0.1817 |                                0.1698 |                                -0.1583 |                               2.5982 |                                  -2.7035 |                                 25.679  |                                 0.2089 |                                     -0.188  |                                0.1782 |                                -0.1576 |                               2.8374 |                                  -2.9568 |                                 24.7732 |                                 0.2158 |                                     -0.1939 |                                0.1863 |                                -0.1568 |                               3.0808 |                                  -3.215  |                                 23.9482 |                                 0.2224 |                                     -0.1995 |                                0.1942 |                                -0.1558 |                               3.3279 |                                  -3.4779 |                                 23.1931 |                                 0.2286 |                                     -0.2047 |                                0.2019 |                                -0.1548 |                               3.5787 |                                  -3.7451 |                                 22.499  |                                 0.2345 |                                     -0.2097 |                                0.2094 |                                -0.1538 |                               3.8327 |                                  -4.0164 |                                 21.8583 |                                 0.2401 |                                     -0.2145 |                                0.2167 |                                -0.1527 |                               4.0897 |                                  -4.2916 |                                 21.2648 |                                 0.2454 |                                     -0.219  |                                0.2239 |                                -0.1516 |                               4.3497 |                                  -4.5703 |                                 20.7132 |                                 0.2506 |                                     -0.2233 |                                0.2308 |                                -0.1505 |                               4.6122 |                                  -4.8524 |                                 20.1989 |                                 0.2555 |                                     -0.2274 |                                0.2376 |                                -0.1494 |                               4.8773 |                                  -5.1378 |                                 19.7181 |                                 0.2602 |                                     -0.2313 |                                0.2443 |                                -0.1483 |                               5.1447 |                                  -5.4263 |                                 19.2673 |                                 0.2647 |                                     -0.235  |                                0.2508 |                                -0.1471 |                               5.4142 |                                  -5.7177 |                                 18.8438 |
|            295 |                                 0      |                                      0      |                                     0 |                                 0      |                               0      |                                   0      |                                 305.85  |                                 0.0004 |                                     -0.0003 |                                0.0003 |                                -0.0021 |                               0.0005 |                                  -0.0005 |                                 162.339 |                                 0.0029 |                                     -0.0027 |                                0.0022 |                                -0.0121 |                               0.0065 |                                  -0.0066 |                                113.802  |                                 0.0087 |                                     -0.0079 |                                0.0067 |                                -0.0275 |                               0.0256 |                                  -0.0259 |                                 89.1597 |                                 0.017  |                                     -0.0154 |                                0.0134 |                                -0.0439 |                               0.0624 |                                  -0.0633 |                                 74.1468 |                                 0.0268 |                                     -0.0243 |                                0.0216 |                                -0.0591 |                               0.118  |                                  -0.1199 |                                 63.9872 |                                 0.0374 |                                     -0.0339 |                                0.0307 |                                -0.0722 |                               0.1918 |                                  -0.1952 |                                 56.624  |                                 0.0484 |                                     -0.0437 |                                0.0404 |                                -0.0832 |                               0.2825 |                                  -0.2882 |                                 51.0232 |                                 0.0592 |                                     -0.0534 |                                0.0504 |                                -0.0923 |                               0.3886 |                                  -0.3972 |                                 46.6075 |                                 0.0699 |                                     -0.0629 |                                0.0604 |                                -0.0997 |                               0.5086 |                                  -0.5207 |                                 43.0281 |                                 0.0803 |                                     -0.0721 |                                0.0703 |                                -0.1058 |                               0.6411 |                                  -0.6576 |                                 40.0622 |                                 0.0902 |                                     -0.0809 |                                0.0802 |                                -0.1108 |                               0.7849 |                                  -0.8064 |                                 37.5601 |                                 0.0998 |                                     -0.0893 |                                0.0899 |                                -0.1148 |                               0.9388 |                                  -0.9661 |                                 35.4176 |                                 0.1089 |                                     -0.0974 |                                0.0994 |                                -0.118  |                               1.1019 |                                  -1.1357 |                                 33.56   |                                 0.1177 |                                     -0.105  |                                0.1087 |                                -0.1206 |                               1.2733 |                                  -1.3145 |                                 31.9321 |                                 0.126  |                                     -0.1123 |                                0.1178 |                                -0.1227 |                               1.4524 |                                  -1.5016 |                                 30.4922 |                                 0.134  |                                     -0.1192 |                                0.1267 |                                -0.1244 |                               1.6384 |                                  -1.6964 |                                 29.2084 |                                 0.1416 |                                     -0.1258 |                                0.1354 |                                -0.1257 |                               1.8307 |                                  -1.8984 |                                 28.0555 |                                 0.1489 |                                     -0.1321 |                                0.1439 |                                -0.1267 |                               2.029  |                                  -2.107  |                                 27.0137 |                                 0.1559 |                                     -0.1381 |                                0.1522 |                                -0.1275 |                               2.2327 |                                  -2.3218 |                                 26.067  |                                 0.1625 |                                     -0.1438 |                                0.1603 |                                -0.1281 |                               2.4414 |                                  -2.5423 |                                 25.2024 |                                 0.1689 |                                     -0.1493 |                                0.1682 |                                -0.1284 |                               2.6548 |                                  -2.7682 |                                 24.4092 |                                 0.1751 |                                     -0.1545 |                                0.176  |                                -0.1287 |                               2.8726 |                                  -2.9992 |                                 23.6785 |                                 0.181  |                                     -0.1595 |                                0.1835 |                                -0.1288 |                               3.0944 |                                  -3.235  |                                 23.0028 |                                 0.1866 |                                     -0.1643 |                                0.1909 |                                -0.1287 |                               3.32   |                                  -3.4753 |                                 22.3759 |                                 0.1921 |                                     -0.1689 |                                0.1982 |                                -0.1286 |                               3.5492 |                                  -3.7199 |                                 21.7924 |                                 0.1973 |                                     -0.1733 |                                0.2053 |                                -0.1285 |                               3.7817 |                                  -3.9685 |                                 21.2477 |                                 0.2024 |                                     -0.1775 |                                0.2123 |                                -0.1282 |                               4.0173 |                                  -4.2209 |                                 20.7378 |                                 0.2073 |                                     -0.1816 |                                0.2191 |                                -0.1279 |                               4.256  |                                  -4.477  |                                 20.2595 |
|            300 |                                 0      |                                      0      |                                     0 |                                 0      |                               0      |                                   0      |                                 361.004 |                                 0      |                                      0      |                                0      |                                -0.0002 |                               0      |                                   0      |                                 188.866 |                                 0.0004 |                                     -0.0004 |                                0.0004 |                                -0.0021 |                               0.001  |                                  -0.001  |                                130.973  |                                 0.002  |                                     -0.0018 |                                0.0018 |                                -0.0075 |                               0.006  |                                  -0.0061 |                                101.738  |                                 0.0052 |                                     -0.0046 |                                0.0048 |                                -0.0155 |                               0.0191 |                                  -0.0193 |                                 84.0149 |                                 0.0098 |                                     -0.0088 |                                0.0091 |                                -0.0249 |                               0.0432 |                                  -0.0438 |                                 72.0749 |                                 0.0156 |                                     -0.0139 |                                0.0147 |                                -0.0345 |                               0.0799 |                                  -0.0811 |                                 63.457  |                                 0.0222 |                                     -0.0197 |                                0.0213 |                                -0.0437 |                               0.1297 |                                  -0.132  |                                 56.9267 |                                 0.0293 |                                     -0.026  |                                0.0285 |                                -0.0521 |                               0.1926 |                                  -0.1964 |                                 51.7959 |                                 0.0368 |                                     -0.0326 |                                0.0362 |                                -0.0597 |                               0.268  |                                  -0.2738 |                                 47.6504 |                                 0.0444 |                                     -0.0393 |                                0.0442 |                                -0.0664 |                               0.3554 |                                  -0.3636 |                                 44.2256 |                                 0.052  |                                     -0.046  |                                0.0525 |                                -0.0723 |                               0.4539 |                                  -0.4652 |                                 41.3445 |                                 0.0597 |                                     -0.0527 |                                0.0609 |                                -0.0775 |                               0.5629 |                                  -0.5778 |                                 38.8839 |                                 0.0672 |                                     -0.0592 |                                0.0693 |                                -0.082  |                               0.6816 |                                  -0.7007 |                                 36.7558 |                                 0.0746 |                                     -0.0656 |                                0.0777 |                                -0.086  |                               0.8093 |                                  -0.8332 |                                 34.895  |                                 0.0818 |                                     -0.0719 |                                0.086  |                                -0.0894 |                               0.9455 |                                  -0.9748 |                                 33.2528 |                                 0.0888 |                                     -0.078  |                                0.0944 |                                -0.0924 |                               1.0894 |                                  -1.1248 |                                 31.7915 |                                 0.0957 |                                     -0.0839 |                                0.1026 |                                -0.0949 |                               1.2406 |                                  -1.2827 |                                 30.4819 |                                 0.1023 |                                     -0.0896 |                                0.1107 |                                -0.0972 |                               1.3986 |                                  -1.448  |                                 29.3006 |                                 0.1088 |                                     -0.0951 |                                0.1187 |                                -0.0991 |                               1.563  |                                  -1.6204 |                                 28.2291 |                                 0.115  |                                     -0.1004 |                                0.1266 |                                -0.1008 |                               1.7332 |                                  -1.7992 |                                 27.2521 |                                 0.1211 |                                     -0.1056 |                                0.1344 |                                -0.1022 |                               1.909  |                                  -1.9843 |                                 26.3573 |                                 0.127  |                                     -0.1106 |                                0.142  |                                -0.1035 |                               2.0901 |                                  -2.1753 |                                 25.5342 |                                 0.1327 |                                     -0.1154 |                                0.1496 |                                -0.1045 |                               2.276  |                                  -2.3717 |                                 24.7742 |                                 0.1382 |                                     -0.12   |                                0.157  |                                -0.1054 |                               2.4665 |                                  -2.5734 |                                 24.07   |                                 0.1436 |                                     -0.1245 |                                0.1643 |                                -0.1062 |                               2.6614 |                                  -2.7801 |                                 23.4155 |                                 0.1488 |                                     -0.1289 |                                0.1714 |                                -0.1069 |                               2.8604 |                                  -2.9916 |                                 22.8053 |                                 0.1538 |                                     -0.1331 |                                0.1785 |                                -0.1074 |                               3.0633 |                                  -3.2075 |                                 22.2349 |                                 0.1587 |                                     -0.1372 |                                0.1854 |                                -0.1078 |                               3.2698 |                                  -3.4278 |                                 21.7004 |
|            305 |                                 0      |                                      0      |                                     0 |                                 0      |                               0      |                                   0      |                                 416.007 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                 215.505 |                                 0.0001 |                                      0      |                                0.0001 |                                -0.0003 |                               0.0001 |                                  -0.0001 |                                148.289  |                                 0.0004 |                                     -0.0003 |                                0.0004 |                                -0.0016 |                               0.0012 |                                  -0.0012 |                                114.455  |                                 0.0014 |                                     -0.0012 |                                0.0014 |                                -0.0046 |                               0.005  |                                  -0.005  |                                 94.0084 |                                 0.0032 |                                     -0.0028 |                                0.0033 |                                -0.0091 |                               0.0139 |                                  -0.0141 |                                 80.2749 |                                 0.0058 |                                     -0.0051 |                                0.0062 |                                -0.0146 |                               0.0299 |                                  -0.0303 |                                 70.3903 |                                 0.0092 |                                     -0.0081 |                                0.01   |                                -0.0206 |                               0.0542 |                                  -0.0551 |                                 62.92   |                                 0.0133 |                                     -0.0117 |                                0.0146 |                                -0.0267 |                               0.0879 |                                  -0.0895 |                                 57.0652 |                                 0.018  |                                     -0.0157 |                                0.0199 |                                -0.0327 |                               0.1313 |                                  -0.1338 |                                 52.3459 |                                 0.023  |                                     -0.0201 |                                0.0257 |                                -0.0385 |                               0.1844 |                                  -0.1883 |                                 48.4555 |                                 0.0283 |                                     -0.0247 |                                0.0319 |                                -0.0439 |                               0.2473 |                                  -0.2529 |                                 45.1895 |                                 0.0338 |                                     -0.0294 |                                0.0385 |                                -0.0489 |                               0.3195 |                                  -0.3273 |                                 42.4058 |                                 0.0394 |                                     -0.0343 |                                0.0453 |                                -0.0536 |                               0.4009 |                                  -0.4112 |                                 40.0026 |                                 0.0451 |                                     -0.0392 |                                0.0524 |                                -0.0578 |                               0.4909 |                                  -0.5042 |                                 37.9051 |                                 0.0509 |                                     -0.0441 |                                0.0595 |                                -0.0617 |                               0.5893 |                                  -0.6061 |                                 36.0571 |                                 0.0566 |                                     -0.049  |                                0.0667 |                                -0.0652 |                               0.6955 |                                  -0.7163 |                                 34.4153 |                                 0.0622 |                                     -0.0538 |                                0.074  |                                -0.0683 |                               0.8092 |                                  -0.8345 |                                 32.9461 |                                 0.0679 |                                     -0.0586 |                                0.0813 |                                -0.0712 |                               0.93   |                                  -0.9604 |                                 31.6229 |                                 0.0734 |                                     -0.0633 |                                0.0886 |                                -0.0738 |                               1.0576 |                                  -1.0935 |                                 30.4243 |                                 0.0789 |                                     -0.0679 |                                0.0959 |                                -0.0761 |                               1.1915 |                                  -1.2336 |                                 29.3329 |                                 0.0842 |                                     -0.0724 |                                0.1031 |                                -0.0783 |                               1.3315 |                                  -1.3802 |                                 28.3346 |                                 0.0895 |                                     -0.0769 |                                0.1103 |                                -0.0802 |                               1.4772 |                                  -1.5331 |                                 27.4174 |                                 0.0947 |                                     -0.0812 |                                0.1175 |                                -0.0819 |                               1.6283 |                                  -1.692  |                                 26.5716 |                                 0.0997 |                                     -0.0854 |                                0.1246 |                                -0.0834 |                               1.7846 |                                  -1.8566 |                                 25.7888 |                                 0.1047 |                                     -0.0896 |                                0.1316 |                                -0.0848 |                               1.9458 |                                  -2.0267 |                                 25.0619 |                                 0.1095 |                                     -0.0936 |                                0.1386 |                                -0.0861 |                               2.1117 |                                  -2.202  |                                 24.3851 |                                 0.1142 |                                     -0.0975 |                                0.1454 |                                -0.0872 |                               2.282  |                                  -2.3823 |                                 23.753  |                                 0.1189 |                                     -0.1014 |                                0.1522 |                                -0.0883 |                               2.4565 |                                  -2.5674 |                                 23.1612 |
|            310 |                                 0      |                                      0      |                                     0 |                                 0      |                               0      |                                   0      |                                 470.625 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                 242.104 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                165.639  |                                 0.0001 |                                     -0.0001 |                                0.0001 |                                -0.0003 |                               0.0002 |                                  -0.0002 |                                127.229  |                                 0.0003 |                                     -0.0003 |                                0.0004 |                                -0.0012 |                               0.0011 |                                  -0.0011 |                                104.064  |                                 0.0009 |                                     -0.0008 |                                0.0011 |                                -0.0029 |                               0.004  |                                  -0.004  |                                 88.5364 |                                 0.002  |                                     -0.0017 |                                0.0023 |                                -0.0055 |                               0.01   |                                  -0.0102 |                                 77.3824 |                                 0.0035 |                                     -0.003  |                                0.0043 |                                -0.0087 |                               0.0207 |                                  -0.021  |                                 68.9684 |                                 0.0056 |                                     -0.0048 |                                0.0068 |                                -0.0125 |                               0.037  |                                  -0.0377 |                                 62.3859 |                                 0.0082 |                                     -0.0071 |                                0.0101 |                                -0.0165 |                               0.0599 |                                  -0.0609 |                                 57.089  |                                 0.0112 |                                     -0.0096 |                                0.0139 |                                -0.0207 |                               0.0898 |                                  -0.0915 |                                 52.7297 |                                 0.0145 |                                     -0.0125 |                                0.0181 |                                -0.0249 |                               0.1271 |                                  -0.1297 |                                 49.0758 |                                 0.0182 |                                     -0.0156 |                                0.0229 |                                -0.029  |                               0.172  |                                  -0.1758 |                                 45.9661 |                                 0.022  |                                     -0.0189 |                                0.028  |                                -0.033  |                               0.2245 |                                  -0.2298 |                                 43.2852 |                                 0.0261 |                                     -0.0223 |                                0.0334 |                                -0.0368 |                               0.2845 |                                  -0.2916 |                                 40.9486 |                                 0.0303 |                                     -0.0259 |                                0.0391 |                                -0.0404 |                               0.352  |                                  -0.3613 |                                 38.8926 |                                 0.0346 |                                     -0.0296 |                                0.0449 |                                -0.0438 |                               0.4267 |                                  -0.4386 |                                 37.0683 |                                 0.039  |                                     -0.0333 |                                0.051  |                                -0.047  |                               0.5085 |                                  -0.5233 |                                 35.4378 |                                 0.0435 |                                     -0.037  |                                0.0572 |                                -0.05   |                               0.5971 |                                  -0.6152 |                                 33.971  |                                 0.0479 |                                     -0.0408 |                                0.0635 |                                -0.0527 |                               0.6923 |                                  -0.7142 |                                 32.6438 |                                 0.0524 |                                     -0.0445 |                                0.0698 |                                -0.0553 |                               0.7938 |                                  -0.8199 |                                 31.4367 |                                 0.0569 |                                     -0.0482 |                                0.0762 |                                -0.0577 |                               0.9014 |                                  -0.9321 |                                 30.3336 |                                 0.0613 |                                     -0.052  |                                0.0827 |                                -0.0599 |                               1.0149 |                                  -1.0507 |                                 29.3212 |                                 0.0657 |                                     -0.0556 |                                0.0892 |                                -0.062  |                               1.1339 |                                  -1.1753 |                                 28.3884 |                                 0.0701 |                                     -0.0593 |                                0.0957 |                                -0.0639 |                               1.2583 |                                  -1.3058 |                                 27.526  |                                 0.0745 |                                     -0.0629 |                                0.1021 |                                -0.0657 |                               1.3879 |                                  -1.4419 |                                 26.726  |                                 0.0787 |                                     -0.0664 |                                0.1086 |                                -0.0673 |                               1.5225 |                                  -1.5834 |                                 25.9816 |                                 0.083  |                                     -0.0699 |                                0.115  |                                -0.0688 |                               1.6618 |                                  -1.7302 |                                 25.287  |                                 0.0871 |                                     -0.0733 |                                0.1215 |                                -0.0702 |                               1.8057 |                                  -1.8821 |                                 24.6373 |
|            315 |                                 0      |                                      0      |                                     0 |                                 0      |                               0      |                                   0      |                                 524.724 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                 268.562 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                182.949  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                140.001  |                                 0.0001 |                                     -0.0001 |                                0.0001 |                                -0.0003 |                               0.0002 |                                  -0.0002 |                                114.135  |                                 0.0002 |                                     -0.0002 |                                0.0003 |                                -0.0008 |                               0.001  |                                  -0.001  |                                 96.8211 |                                 0.0006 |                                     -0.0005 |                                0.0008 |                                -0.0018 |                               0.0031 |                                  -0.0031 |                                 84.4009 |                                 0.0012 |                                     -0.001  |                                0.0016 |                                -0.0034 |                               0.0072 |                                  -0.0073 |                                 75.0445 |                                 0.0022 |                                     -0.0019 |                                0.0029 |                                -0.0053 |                               0.0145 |                                  -0.0147 |                                 67.7343 |                                 0.0035 |                                     -0.003  |                                0.0047 |                                -0.0077 |                               0.0255 |                                  -0.0259 |                                 61.8593 |                                 0.0051 |                                     -0.0043 |                                0.0069 |                                -0.0104 |                               0.0411 |                                  -0.0418 |                                 57.0302 |                                 0.007  |                                     -0.006  |                                0.0097 |                                -0.0132 |                               0.0617 |                                  -0.0629 |                                 52.9872 |                                 0.0093 |                                     -0.0078 |                                0.0128 |                                -0.0162 |                               0.0879 |                                  -0.0897 |                                 49.5503 |                                 0.0117 |                                     -0.0099 |                                0.0163 |                                -0.0192 |                               0.1198 |                                  -0.1225 |                                 46.5907 |                                 0.0144 |                                     -0.0122 |                                0.0202 |                                -0.0222 |                               0.1578 |                                  -0.1614 |                                 44.0139 |                                 0.0173 |                                     -0.0146 |                                0.0244 |                                -0.0252 |                               0.2018 |                                  -0.2067 |                                 41.7487 |                                 0.0204 |                                     -0.0172 |                                0.0289 |                                -0.0281 |                               0.252  |                                  -0.2585 |                                 39.741  |                                 0.0236 |                                     -0.0198 |                                0.0336 |                                -0.0309 |                               0.3082 |                                  -0.3166 |                                 37.9482 |                                 0.0269 |                                     -0.0226 |                                0.0386 |                                -0.0336 |                               0.3706 |                                  -0.3811 |                                 36.3369 |                                 0.0303 |                                     -0.0254 |                                0.0437 |                                -0.0362 |                               0.4389 |                                  -0.4518 |                                 34.8802 |                                 0.0338 |                                     -0.0283 |                                0.049  |                                -0.0387 |                               0.513  |                                  -0.5288 |                                 33.5565 |                                 0.0373 |                                     -0.0312 |                                0.0544 |                                -0.0411 |                               0.5929 |                                  -0.6118 |                                 32.3479 |                                 0.0409 |                                     -0.0342 |                                0.0599 |                                -0.0433 |                               0.6783 |                                  -0.7007 |                                 31.2395 |                                 0.0445 |                                     -0.0371 |                                0.0655 |                                -0.0454 |                               0.7692 |                                  -0.7955 |                                 30.2192 |                                 0.0481 |                                     -0.0401 |                                0.0712 |                                -0.0474 |                               0.8653 |                                  -0.8959 |                                 29.2765 |                                 0.0517 |                                     -0.0431 |                                0.0769 |                                -0.0493 |                               0.9665 |                                  -1.0018 |                                 28.4026 |                                 0.0553 |                                     -0.046  |                                0.0827 |                                -0.0511 |                               1.0727 |                                  -1.1131 |                                 27.5901 |                                 0.059  |                                     -0.049  |                                0.0885 |                                -0.0528 |                               1.1837 |                                  -1.2296 |                                 26.8326 |                                 0.0626 |                                     -0.0519 |                                0.0943 |                                -0.0544 |                               1.2994 |                                  -1.3511 |                                 26.1244 |
|            320 |                                 0      |                                      0      |                                     0 |                                 0      |                               0      |                                   0      |                                 578.226 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                 294.817 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                200.169  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                152.73   |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                124.187  |                                 0.0001 |                                      0      |                                0.0001 |                                -0.0002 |                               0.0002 |                                  -0.0002 |                                105.1    |                                 0.0002 |                                     -0.0001 |                                0.0002 |                                -0.0006 |                               0.0008 |                                  -0.0009 |                                 91.4214 |                                 0.0004 |                                     -0.0003 |                                0.0006 |                                -0.0012 |                               0.0023 |                                  -0.0024 |                                 81.1271 |                                 0.0008 |                                     -0.0007 |                                0.0012 |                                -0.0021 |                               0.0052 |                                  -0.0053 |                                 73.0919 |                                 0.0014 |                                     -0.0012 |                                0.002  |                                -0.0033 |                               0.0102 |                                  -0.0103 |                                 66.6404 |                                 0.0022 |                                     -0.0018 |                                0.0033 |                                -0.0049 |                               0.0177 |                                  -0.018  |                                 61.3423 |                                 0.0032 |                                     -0.0027 |                                0.0048 |                                -0.0066 |                               0.0284 |                                  -0.0289 |                                 56.9107 |                                 0.0045 |                                     -0.0037 |                                0.0067 |                                -0.0085 |                               0.0427 |                                  -0.0435 |                                 53.1468 |                                 0.006  |                                     -0.005  |                                0.009  |                                -0.0106 |                               0.0611 |                                  -0.0623 |                                 49.9084 |                                 0.0077 |                                     -0.0064 |                                0.0116 |                                -0.0128 |                               0.0838 |                                  -0.0856 |                                 47.0912 |                                 0.0095 |                                     -0.0079 |                                0.0146 |                                -0.015  |                               0.1112 |                                  -0.1137 |                                 44.6167 |                                 0.0116 |                                     -0.0096 |                                0.0178 |                                -0.0173 |                               0.1433 |                                  -0.1468 |                                 42.4251 |                                 0.0138 |                                     -0.0114 |                                0.0213 |                                -0.0195 |                               0.1804 |                                  -0.185  |                                 40.4697 |                                 0.0161 |                                     -0.0134 |                                0.025  |                                -0.0218 |                               0.2225 |                                  -0.2284 |                                 38.7135 |                                 0.0186 |                                     -0.0154 |                                0.029  |                                -0.024  |                               0.2697 |                                  -0.2771 |                                 37.1271 |                                 0.0212 |                                     -0.0175 |                                0.0331 |                                -0.0261 |                               0.3219 |                                  -0.3312 |                                 35.6864 |                                 0.0238 |                                     -0.0197 |                                0.0375 |                                -0.0283 |                               0.3792 |                                  -0.3905 |                                 34.3718 |                                 0.0266 |                                     -0.0219 |                                0.042  |                                -0.0303 |                               0.4414 |                                  -0.4552 |                                 33.1672 |                                 0.0294 |                                     -0.0242 |                                0.0466 |                                -0.0323 |                               0.5087 |                                  -0.525  |                                 32.0589 |                                 0.0322 |                                     -0.0265 |                                0.0514 |                                -0.0342 |                               0.5807 |                                  -0.6001 |                                 31.0356 |                                 0.0351 |                                     -0.0288 |                                0.0562 |                                -0.036  |                               0.6576 |                                  -0.6802 |                                 30.0876 |                                 0.0381 |                                     -0.0312 |                                0.0612 |                                -0.0378 |                               0.7392 |                                  -0.7654 |                                 29.2067 |                                 0.041  |                                     -0.0336 |                                0.0662 |                                -0.0394 |                               0.8253 |                                  -0.8555 |                                 28.3859 |                                 0.044  |                                     -0.036  |                                0.0713 |                                -0.041  |                               0.916  |                                  -0.9504 |                                 27.619  |
|            325 |                                 0      |                                      0      |                                     0 |                                 0      |                               0      |                                   0      |                                 631.087 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                 320.826 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                217.263  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                165.387  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                134.196  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                113.352  |                                 0      |                                      0      |                                0.0001 |                                -0.0002 |                               0.0002 |                                  -0.0002 |                                 98.425  |                                 0.0001 |                                     -0.0001 |                                0.0002 |                                -0.0004 |                               0.0007 |                                  -0.0007 |                                 87.1996 |                                 0.0003 |                                     -0.0002 |                                0.0004 |                                -0.0008 |                               0.0018 |                                  -0.0018 |                                 78.4441 |                                 0.0005 |                                     -0.0004 |                                0.0008 |                                -0.0014 |                               0.0038 |                                  -0.0038 |                                 71.4193 |                                 0.0009 |                                     -0.0007 |                                0.0014 |                                -0.0021 |                               0.0072 |                                  -0.0073 |                                 65.6545 |                                 0.0014 |                                     -0.0012 |                                0.0023 |                                -0.0031 |                               0.0124 |                                  -0.0126 |                                 60.8359 |                                 0.0021 |                                     -0.0017 |                                0.0034 |                                -0.0043 |                               0.0198 |                                  -0.0201 |                                 56.7461 |                                 0.0029 |                                     -0.0024 |                                0.0047 |                                -0.0056 |                               0.0298 |                                  -0.0304 |                                 53.2297 |                                 0.0039 |                                     -0.0032 |                                0.0064 |                                -0.007  |                               0.0427 |                                  -0.0436 |                                 50.1726 |                                 0.0051 |                                     -0.0041 |                                0.0083 |                                -0.0086 |                               0.0589 |                                  -0.0602 |                                 47.4892 |                                 0.0064 |                                     -0.0052 |                                0.0105 |                                -0.0102 |                               0.0786 |                                  -0.0804 |                                 45.1141 |                                 0.0078 |                                     -0.0064 |                                0.0129 |                                -0.0119 |                               0.1021 |                                  -0.1045 |                                 42.9961 |                                 0.0094 |                                     -0.0077 |                                0.0156 |                                -0.0136 |                               0.1294 |                                  -0.1327 |                                 41.0952 |                                 0.0111 |                                     -0.009  |                                0.0185 |                                -0.0153 |                               0.1608 |                                  -0.165  |                                 39.379  |                                 0.0129 |                                     -0.0105 |                                0.0217 |                                -0.0171 |                               0.1963 |                                  -0.2016 |                                 37.8213 |                                 0.0148 |                                     -0.012  |                                0.025  |                                -0.0188 |                               0.236  |                                  -0.2427 |                                 36.4008 |                                 0.0168 |                                     -0.0137 |                                0.0285 |                                -0.0205 |                               0.28   |                                  -0.2882 |                                 35.0998 |                                 0.0189 |                                     -0.0154 |                                0.0322 |                                -0.0223 |                               0.3282 |                                  -0.3382 |                                 33.9035 |                                 0.0211 |                                     -0.0171 |                                0.036  |                                -0.0239 |                               0.3807 |                                  -0.3927 |                                 32.7995 |                                 0.0233 |                                     -0.0189 |                                0.04   |                                -0.0256 |                               0.4375 |                                  -0.4517 |                                 31.7773 |                                 0.0256 |                                     -0.0207 |                                0.0441 |                                -0.0272 |                               0.4985 |                                  -0.5152 |                                 30.8279 |                                 0.028  |                                     -0.0226 |                                0.0483 |                                -0.0287 |                               0.5637 |                                  -0.5832 |                                 29.9436 |                                 0.0303 |                                     -0.0245 |                                0.0526 |                                -0.0302 |                               0.633  |                                  -0.6555 |                                 29.1178 |
|            330 |                                 0      |                                      0      |                                     0 |                                 0      |                               0      |                                   0      |                                 683.285 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                 346.564 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                234.207  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                177.951  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                144.141  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                121.56   |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                105.397  |                                 0      |                                      0      |                                0.0001 |                                -0.0001 |                               0.0002 |                                  -0.0002 |                                 93.2495 |                                 0.0001 |                                     -0.0001 |                                0.0001 |                                -0.0003 |                               0.0006 |                                  -0.0006 |                                 83.7795 |                                 0.0002 |                                     -0.0001 |                                0.0003 |                                -0.0005 |                               0.0013 |                                  -0.0014 |                                 76.1857 |                                 0.0003 |                                     -0.0003 |                                0.0006 |                                -0.0009 |                               0.0028 |                                  -0.0028 |                                 69.9574 |                                 0.0006 |                                     -0.0005 |                                0.001  |                                -0.0014 |                               0.0051 |                                  -0.0052 |                                 64.7543 |                                 0.0009 |                                     -0.0007 |                                0.0016 |                                -0.002  |                               0.0087 |                                  -0.0089 |                                 60.3405 |                                 0.0014 |                                     -0.0011 |                                0.0024 |                                -0.0028 |                               0.0139 |                                  -0.0142 |                                 56.5474 |                                 0.0019 |                                     -0.0015 |                                0.0034 |                                -0.0037 |                               0.0209 |                                  -0.0213 |                                 53.2516 |                                 0.0026 |                                     -0.0021 |                                0.0045 |                                -0.0047 |                               0.0301 |                                  -0.0307 |                                 50.3602 |                                 0.0034 |                                     -0.0027 |                                0.0059 |                                -0.0058 |                               0.0417 |                                  -0.0426 |                                 47.8021 |                                 0.0043 |                                     -0.0034 |                                0.0076 |                                -0.0069 |                               0.0559 |                                  -0.0572 |                                 45.5223 |                                 0.0053 |                                     -0.0042 |                                0.0094 |                                -0.0082 |                               0.073  |                                  -0.0747 |                                 43.477  |                                 0.0064 |                                     -0.0052 |                                0.0115 |                                -0.0095 |                               0.0931 |                                  -0.0954 |                                 41.6313 |                                 0.0076 |                                     -0.0061 |                                0.0137 |                                -0.0108 |                               0.1165 |                                  -0.1195 |                                 39.957  |                                 0.009  |                                     -0.0072 |                                0.0162 |                                -0.0122 |                               0.1431 |                                  -0.147  |                                 38.4308 |                                 0.0104 |                                     -0.0083 |                                0.0188 |                                -0.0135 |                               0.1732 |                                  -0.178  |                                 37.0335 |                                 0.0119 |                                     -0.0095 |                                0.0216 |                                -0.0149 |                               0.2068 |                                  -0.2128 |                                 35.7493 |                                 0.0135 |                                     -0.0108 |                                0.0246 |                                -0.0163 |                               0.244  |                                  -0.2513 |                                 34.5647 |                                 0.0152 |                                     -0.0121 |                                0.0277 |                                -0.0177 |                               0.2848 |                                  -0.2936 |                                 33.4684 |                                 0.0169 |                                     -0.0135 |                                0.031  |                                -0.0191 |                               0.3292 |                                  -0.3397 |                                 32.4505 |                                 0.0187 |                                     -0.0149 |                                0.0344 |                                -0.0204 |                               0.3774 |                                  -0.3897 |                                 31.5029 |                                 0.0205 |                                     -0.0164 |                                0.0379 |                                -0.0218 |                               0.4291 |                                  -0.4436 |                                 30.6183 |
|            335 |                                 0      |                                      0      |                                     0 |                                 0      |                               0      |                                   0      |                                 734.808 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                 372.013 |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                250.985  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                190.406  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                154.011  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                129.713  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                112.328  |                                 0      |                                      0      |                                0      |                                 0      |                               0      |                                   0      |                                 99.2668 |                                 0      |                                      0      |                                0      |                                -0.0001 |                               0.0002 |                                  -0.0002 |                                 89.0894 |                                 0.0001 |                                      0      |                                0.0001 |                                -0.0002 |                               0.0004 |                                  -0.0004 |                                 80.9316 |                                 0.0001 |                                     -0.0001 |                                0.0002 |                                -0.0003 |                               0.001  |                                  -0.001  |                                 74.2438 |                                 0.0002 |                                     -0.0002 |                                0.0004 |                                -0.0006 |                               0.002  |                                  -0.0021 |                                 68.6591 |                                 0.0004 |                                     -0.0003 |                                0.0007 |                                -0.0009 |                               0.0037 |                                  -0.0038 |                                 63.9236 |                                 0.0006 |                                     -0.0005 |                                0.0011 |                                -0.0013 |                               0.0062 |                                  -0.0063 |                                 59.8559 |                                 0.0009 |                                     -0.0007 |                                0.0017 |                                -0.0018 |                               0.0099 |                                  -0.0101 |                                 56.3229 |                                 0.0013 |                                     -0.001  |                                0.0024 |                                -0.0024 |                               0.0148 |                                  -0.0151 |                                 53.2246 |                                 0.0017 |                                     -0.0014 |                                0.0032 |                                -0.0031 |                               0.0214 |                                  -0.0218 |                                 50.4847 |                                 0.0023 |                                     -0.0018 |                                0.0043 |                                -0.0039 |                               0.0297 |                                  -0.0303 |                                 48.0438 |                                 0.0029 |                                     -0.0023 |                                0.0055 |                                -0.0048 |                               0.04   |                                  -0.0409 |                                 45.8549 |                                 0.0036 |                                     -0.0029 |                                0.0069 |                                -0.0057 |                               0.0525 |                                  -0.0537 |                                 43.8804 |                                 0.0044 |                                     -0.0035 |                                0.0084 |                                -0.0066 |                               0.0673 |                                  -0.0689 |                                 42.0898 |                                 0.0053 |                                     -0.0042 |                                0.0102 |                                -0.0076 |                               0.0846 |                                  -0.0868 |                                 40.4583 |                                 0.0063 |                                     -0.005  |                                0.0121 |                                -0.0087 |                               0.1046 |                                  -0.1074 |                                 38.9653 |                                 0.0073 |                                     -0.0058 |                                0.0141 |                                -0.0097 |                               0.1274 |                                  -0.1309 |                                 37.5935 |                                 0.0084 |                                     -0.0067 |                                0.0164 |                                -0.0108 |                               0.153  |                                  -0.1573 |                                 36.3286 |                                 0.0096 |                                     -0.0076 |                                0.0187 |                                -0.0119 |                               0.1816 |                                  -0.1869 |                                 35.1582 |                                 0.0109 |                                     -0.0086 |                                0.0213 |                                -0.0131 |                               0.2131 |                                  -0.2196 |                                 34.0721 |                                 0.0123 |                                     -0.0096 |                                0.0239 |                                -0.0142 |                               0.2478 |                                  -0.2555 |                                 33.0613 |                                 0.0136 |                                     -0.0107 |                                0.0267 |                                -0.0153 |                               0.2856 |                                  -0.2948 |                                 32.118  |

---

## get_delta
Calculate the delta of an option based on the Black Scholes Model: how much the option value changes for a 1.00 change in the price of the underlying asset.

The delta is the rate of change of an option's value with respect to the price of the underlying asset. It is a theoretical value of the Black-Scholes model for European-style options, which assumes among others a constant volatility and risk free rate; the actual delta can differ from it.

The formula for the delta in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
\text{Call Option Delta} = \exp\left(-q \cdot t\right) \cdot N(d_{1})
$$

$$
\text{Put Option Delta} = -\exp\left(-q \cdot t\right) \cdot N(-d_{1})
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and N the cumulative standard normal distribution.

The Delta can be interpreted as follows:

- For call options, Delta is positive, indicating that the option price tends to move in the same direction as the underlying asset's price.
- For put options, Delta is negative, indicating that the option price tends to move in the opposite direction to the underlying asset's price.

Note that the delta of a call option is always between 0 and $$e^{-q \cdot t}$$, while the delta of a put option is always between $$-e^{-q \cdot t}$$ and 0. Without a dividend yield those bounds collapse to the familiar 0 to 1 and -1 to 0.

Delta is read as the hedge ratio: a call with a delta of 0.6 moves about $0.60 for a $1 move in the stock, so a market maker that is short calls on 100 shares buys 60 shares to stay neutral. It is often used as a quick gauge of how far in or out of the money an option is (traders talk of "25-delta" puts), and loosely as the chance of finishing in the money, although that (risk-neutral) probability is N(d2), which the dual delta gives up to discounting and sign. Delta changes with the stock price and with time (see gamma and charm), so a delta hedge has to be rebalanced.

**Also known as:** hedge ratio.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>put_option (bool, optional):</u> Whether to calculate the put option delta. Defaults to False which means
it will calculate the call option delta.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the delta values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AMZN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_delta(
    strike_price_range=0.15, strike_step_size=5, expiration_time_range=91
).loc["AMZN", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            195 |       0.9632 |       0.9073 |       0.8707 |
|            200 |       0.9374 |       0.8735 |       0.8369 |
|            205 |       0.9003 |       0.8331 |       0.7989 |
|            210 |       0.8508 |       0.7865 |       0.7571 |
|            215 |       0.7886 |       0.7344 |       0.7121 |
|            220 |       0.7154 |       0.6778 |       0.6647 |
|            225 |       0.6338 |       0.6183 |       0.6156 |
|            230 |       0.5476 |       0.5572 |       0.5658 |
|            235 |       0.461  |       0.496  |       0.516  |
|            240 |       0.378  |       0.4362 |       0.467  |
|            245 |       0.3018 |       0.379  |       0.4195 |
|            250 |       0.2346 |       0.3254 |       0.374  |
|            255 |       0.1778 |       0.2762 |       0.3311 |
|            260 |       0.1313 |       0.2318 |       0.2911 |

---

## get_dual_delta
Calculate the dual delta of an option based on the Black Scholes Model: how much the option value changes for a 1.00 change in the strike price.

The dual delta is the first derivative of an option's value with respect to the strike price rather than to the price of the underlying asset.

The formula for the dual delta in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Call Dual Delta} = -\exp\left(-r \cdot t\right) \cdot N(d_{2})
$$

$$
\text{Put Dual Delta} = \exp\left(-r \cdot t\right) \cdot N(-d_{2})
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and N the cumulative standard normal distribution.

Up to the discount factor and a sign the Dual Delta is the risk-neutral probability that the option finishes in the money: a call Dual Delta of -0.5 corresponds to a roughly 50% chance of finishing in the money. It is negative for a call, since raising the strike lowers the call's value, and positive for a put.

**Also known as:** strike delta.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>put_option (bool, optional):</u> Whether to calculate the put option dual delta. Defaults to False which means
it will calculate the call option dual delta.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the dual delta values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JPM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_dual_delta(
    strike_price_range=0.15, strike_step_size=5, expiration_time_range=91
).loc["JPM", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            275 |      -0.9832 |      -0.9341 |      -0.8885 |
|            280 |      -0.9717 |      -0.91   |      -0.8603 |
|            285 |      -0.9533 |      -0.8798 |      -0.8278 |
|            290 |      -0.9258 |      -0.8433 |      -0.791  |
|            295 |      -0.8873 |      -0.8005 |      -0.7504 |
|            300 |      -0.8368 |      -0.7518 |      -0.7065 |
|            305 |      -0.7742 |      -0.6982 |      -0.6598 |
|            310 |      -0.7008 |      -0.6406 |      -0.6113 |
|            315 |      -0.6194 |      -0.5805 |      -0.5616 |
|            320 |      -0.5336 |      -0.5193 |      -0.5116 |
|            325 |      -0.4474 |      -0.4585 |      -0.4621 |
|            330 |      -0.3649 |      -0.3995 |      -0.4139 |
|            335 |      -0.2892 |      -0.3435 |      -0.3676 |
|            340 |      -0.2228 |      -0.2915 |      -0.3237 |
|            345 |      -0.1667 |      -0.2441 |      -0.2827 |
|            350 |      -0.1213 |      -0.2018 |      -0.2449 |
|            355 |      -0.0858 |      -0.1647 |      -0.2105 |
|            360 |      -0.0591 |      -0.1327 |      -0.1795 |
|            365 |      -0.0396 |      -0.1057 |      -0.1518 |

---

## get_vega
Calculate the vega of an option based on the Black Scholes Model: how much the option value changes for a one percentage point change in the volatility of the underlying asset.

The vega is the rate of change of an option's value with respect to the volatility of the underlying asset.

The formula for the vega in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
\text{Vega} = \frac{S \cdot \exp\left(-q \cdot t\right) \cdot \phi(d_{1}) \cdot \sqrt{t}}{100}
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and $$\phi$$ is the standard normal probability density.

The vega of a call and a put with the same strike and expiration are equal, and never negative: a higher volatility widens the range of prices the stock can reach by expiration, which raises the value of both. A short option position therefore has a negative vega.

Vega is quoted per volatility point: a vega of 0.25 means the option gains about $0.25 when volatility rises from 20% to 21%. It is largest for at-the-money options and grows with the square root of the time to expiry, so a long-dated option is more sensitive to volatility than a short-dated one.

**Also known as:** $$kappa$$.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the vega values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- The division by 100 expresses Vega per 1 percentage point change in volatility, the usual market quote. The
higher order volatility Greeks (Vanna, Vomma, Zomma, Vera, Ultima) are reported unscaled, per 1.00 of
volatility; only Vega and Veta carry this factor.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NFLX"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_vega(
    strike_price_range=0.15, strike_step_size=2, expiration_time_range=91
).loc["NFLX", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|             80 |       0.0248 |       0.0678 |       0.1032 |
|             82 |       0.037  |       0.0837 |       0.1196 |
|             84 |       0.0515 |       0.0998 |       0.1354 |
|             86 |       0.067  |       0.1149 |       0.1498 |
|             88 |       0.0819 |       0.1283 |       0.1623 |
|             90 |       0.0945 |       0.1392 |       0.1723 |
|             92 |       0.1032 |       0.1468 |       0.1797 |
|             94 |       0.1071 |       0.1509 |       0.1842 |
|             96 |       0.1059 |       0.1514 |       0.1857 |
|             98 |       0.1001 |       0.1486 |       0.1845 |
|            100 |       0.0908 |       0.1427 |       0.1806 |
|            102 |       0.0791 |       0.1343 |       0.1744 |
|            104 |       0.0664 |       0.1241 |       0.1664 |
|            106 |       0.0538 |       0.1126 |       0.1568 |

---

## get_theta
Calculate the theta of an option based on the Black Scholes Model: how much the option value changes as time passes, its time decay.

The theta is the rate of change of an option's value as time passes, its time decay.

The formula for the theta in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Call Theta} = \frac{-\frac{\exp\left(-q \cdot t\right) \cdot (S \cdot \phi(d_{1}) \cdot \sigma)}{2 \cdot \sqrt{t}} - r \cdot K \cdot \exp\left(-r \cdot t\right) \cdot N(d_{2}) + q \cdot S \cdot \exp\left(-q \cdot t\right) \cdot N(d_{1})}{365}
$$

$$
\text{Put Theta} = \frac{-\frac{\exp\left(-q \cdot t\right) \cdot (S \cdot \phi(d_{1}) \cdot \sigma)}{2 \cdot \sqrt{t}} + r \cdot K \cdot \exp\left(-r \cdot t\right) \cdot N(-d_{2}) - q \cdot S \cdot \exp\left(-q \cdot t\right) \cdot N(-d_{1})}{365}
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years, $$\phi$$ is the standard normal probability density and N the cumulative standard normal distribution.

The Theta can be interpreted as follows:

- If Theta is negative, the option loses value with each day that passes, all else equal. This is the normal case for a long option, whose time value erodes towards expiration.
- If Theta is positive, the option gains value with each day that passes. This happens for instance on a deep in-the-money European put, where the discounting of the strike dominates.

Theta is the cost of holding an option for one more calendar day, all else equal, and is the other side of gamma: a long at-the-money option close to expiry has the most gamma and pays for it with the most negative theta. Because it is per calendar day, a weekend counts as two days of decay; desks that use a trading-day convention divide the yearly figure by 252 instead, which gives a larger daily number.

**Also known as:** time decay.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>put_option (bool, optional):</u> Whether to calculate the put option theta. Defaults to False which means
it will calculate the call option theta.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the theta values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- Theta is the derivative with respect to calendar time elapsed, not with respect to the remaining time to
maturity, and the division by 365 expresses it per calendar day rather than per year. Charm, Veta and Color
measure the same passage of time in the same direction.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AVGO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_theta(
    strike_price_range=0.15, strike_step_size=10
).loc["AVGO", ["2026-01-07", "2026-01-14", "2026-01-28"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-28 |
|---------------:|-------------:|-------------:|-------------:|
|            290 |      -0.0622 |      -0.1333 |      -0.18   |
|            300 |      -0.1273 |      -0.2073 |      -0.2285 |
|            310 |      -0.2475 |      -0.2972 |      -0.2762 |
|            320 |      -0.4168 |      -0.3897 |      -0.3185 |
|            330 |      -0.5935 |      -0.4679 |      -0.3511 |
|            340 |      -0.7151 |      -0.5166 |      -0.3711 |
|            350 |      -0.7359 |      -0.5271 |      -0.3771 |
|            360 |      -0.6538 |      -0.5    |      -0.3696 |
|            370 |      -0.5072 |      -0.4432 |      -0.3502 |
|            380 |      -0.347  |      -0.3691 |      -0.3217 |
|            390 |      -0.2115 |      -0.2901 |      -0.2871 |

---

## get_rho
Calculate the rho of an option based on the Black Scholes Model: how much the option value changes for a 1.00 change in the risk free rate.

The rho is the rate of change of an option's value with respect to the risk free interest rate.

The formula for the rho in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Call Rho} = K \cdot t \cdot \exp\left(-r \cdot t\right) \cdot N(d_{2})
$$

$$
\text{Put Rho} = -K \cdot t \cdot \exp\left(-r \cdot t\right) \cdot N(-d_{2})
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and N the cumulative standard normal distribution.

A call has a positive rho and a put a negative one: a higher rate lowers the present value of the strike, which the holder of a call pays at expiration and the holder of a put receives. Rho is per 1.00 change in the rate, so divide it by 100 for a one percentage point move. It grows with the time to expiration, so it matters most for long-dated options.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>put_option (bool, optional):</u> Whether to calculate the put option rho. Defaults to False which means
it will calculate the call option rho.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the rho values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- Rho is reported unscaled, as the amount of money per share of the underlying that the value of the option
gains or loses per 1.00 change in the risk-free rate. Divide by 100 for the more commonly quoted move per
1.0% per annum (100 basis points). Epsilon and Vera follow the same unscaled convention, while Vega and Veta
are already divided by 100.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["PG"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_rho(
    strike_price_range=0.15, strike_step_size=5, expiration_time_range=181
).loc["PG", ["2026-01-30", "2026-03-31", "2026-06-29"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-31 |   2026-06-29 |
|---------------:|-------------:|-------------:|-------------:|
|            120 |       9.8242 |      28.3968 |      52.5187 |
|            125 |      10.1774 |      28.2215 |      50.9318 |
|            130 |      10.2553 |      26.8656 |      47.8678 |
|            135 |       9.5388 |      24.1422 |      43.4471 |
|            140 |       7.6094 |      20.2487 |      38.0035 |
|            145 |       4.885  |      15.739  |      32.0077 |
|            150 |       2.4331 |      11.3016 |      25.96   |
|            155 |       0.9288 |       7.4961 |      20.293  |
|            160 |       0.2726 |       4.6014 |      15.3096 |

---

## get_epsilon
Calculate the $$\epsilon$$ of an option based on the Black Scholes Model: how much the option value changes for a 1.00 change in the dividend yield.

The epsilon is the rate of change of an option's value with respect to the dividend yield of the underlying asset, a measure of the dividend risk.

The formula for the $$\epsilon$$ in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
\text{Call Epsilon} = -S \cdot t \cdot \exp\left(-q \cdot t\right) \cdot N(d_{1})
$$

$$
\text{Put Epsilon} = S \cdot t \cdot \exp\left(-q \cdot t\right) \cdot N(-d_{1})
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and N the cumulative standard normal distribution.

A call has a negative $$\epsilon$$ and a put a positive one: a higher dividend yield lowers the expected price of the stock at expiration, as the dividends leave the stock, which hurts the call and helps the put. Epsilon is per 1.00 change in the yield, so divide it by 100 for a one percentage point move, and it grows with the time to expiration.

**Also known as:** $$psi$$, dividend rho.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>put_option (bool, optional):</u> Whether to calculate the put option epsilon. Defaults to False which means
it will calculate the call option epsilon.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the epsilon values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- Epsilon is reported unscaled, per 1.00 change in the dividend yield, matching Rho and Vera.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_epsilon(
    strike_price_range=0.15, strike_step_size=2, expiration_time_range=181
).loc["KO", ["2026-01-30", "2026-03-31", "2026-06-29"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-31 |   2026-06-29 |
|---------------:|-------------:|-------------:|-------------:|
|             60 |      -5.7266 |     -16.5449 |     -30.9929 |
|             62 |      -5.6895 |     -15.8742 |     -29.2736 |
|             64 |      -5.5271 |     -14.7661 |     -27.0636 |
|             66 |      -5.0612 |     -13.1819 |     -24.4224 |
|             68 |      -4.153  |     -11.1972 |     -21.4687 |
|             70 |      -2.9116 |      -8.9943 |     -18.3604 |
|             72 |      -1.6884 |      -6.8063 |     -15.2669 |
|             74 |      -0.7967 |      -4.8441 |     -12.3419 |
|             76 |      -0.3046 |      -3.2422 |      -9.7037 |
|             78 |      -0.0947 |      -2.043  |      -7.425  |

---

## get_lambda
Calculate the $$\lambda$$ of an option based on the Black Scholes Model: the percentage change in the option value per percentage change in the price of the underlying asset, the leverage the option gives.

The lambda, or elasticity, is the percentage change in an option's value for a 1% change in the price of the underlying asset, i.e. the leverage the option gives.

The formula for the $$\lambda$$ in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Call Option Price} = S \cdot \exp\left(-q \cdot t\right) \cdot N(d_{1}) - K \cdot \exp\left(-r \cdot t\right) \cdot N(d_{2})
$$

$$
\text{Put Option Price} = K \cdot \exp\left(-r \cdot t\right) \cdot N(-d_{2}) - S \cdot \exp\left(-q \cdot t\right) \cdot N(-d_{1})
$$

$$
\text{Call Lambda} = \frac{\exp\left(-q \cdot t\right) \cdot N(d_{1}) \cdot S}{\text{Call Option Price}}
$$

$$
\text{Put Lambda} = -\frac{\exp\left(-q \cdot t\right) \cdot N(-d_{1}) \cdot S}{\text{Put Option Price}}
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and N the cumulative standard normal distribution. Each lambda is the delta of the option, $$\exp\left(-q \cdot t\right) \cdot N(d_{1})$$ for a call and $$-\exp\left(-q \cdot t\right) \cdot N(-d_{1})$$ for a put, times the stock price over the option price.

The lambda of a call is always above 1 and grows the further the call is out of the money: a call with a $$\lambda$$ of 8 gains about 8% for a 1% rise in the stock. The lambda of a put is negative, and for an out-of-the-money put often far below -1. This leverage on a small premium is why an option moves so much more, in percentage terms, than its underlying.

**Also known as:** omega, option elasticity.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>put_option (bool, optional):</u> Whether to calculate the put option lambda. Defaults to False which means
it will calculate the call option lambda.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the lambda values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["V"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_lambda(
    strike_price_range=0.1, strike_step_size=5, expiration_time_range=91
).loc["V", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            315 |       9.0902 |       8.0791 |       7.3278 |
|            320 |      10.1194 |       8.7387 |       7.8119 |
|            325 |      11.2886 |       9.4486 |       8.322  |
|            330 |      12.601  |      10.2075 |       8.857  |
|            335 |      14.0561 |      11.0131 |       9.4157 |
|            340 |      15.6492 |      11.8631 |       9.9965 |
|            345 |      17.3729 |      12.7543 |      10.5978 |
|            350 |      19.2169 |      13.6837 |      11.2182 |
|            355 |      21.1699 |      14.6477 |      11.8559 |
|            360 |      23.2196 |      15.6431 |      12.5094 |
|            365 |      25.3536 |      16.6664 |      13.177  |
|            370 |      27.5599 |      17.7143 |      13.8571 |
|            375 |      29.8274 |      18.7837 |      14.5484 |
|            380 |      32.1457 |      19.8717 |      15.2494 |

---

## collect_second_order_greeks
Calculate the second order Greeks of an option based on the Black Scholes Model: how the first order Greeks themselves respond to the price of the underlying asset, the strike price, the volatility and time.

The Greeks are the sensitivities of an option's value to the inputs of its pricing model, most of them named after Greek letters. Traders use them to measure and hedge the risks of an option position: how much it gains or loses when the stock moves, when volatility changes, as time passes or when rates and dividends change. Here they follow from the Black-Scholes model for European-style options, with a continuously compounded risk free rate and dividend yield.

The second order Greeks measure how the first order Greeks themselves change with the price of the underlying asset, the strike price, the volatility and time:

- Gamma: the rate of change in the delta with respect to changes in the underlying price, the second derivative of the value function with respect to the underlying price.
- Dual Gamma: the second derivative of the option value with respect to the strike price rather than the underlying price. It is the discounted risk-neutral probability density of the underlying at expiration.
- Vanna: also referred to as DvegaDspot and DdeltaDvol, a second-order derivative of the option value, once to the underlying spot price and once to volatility.
- Charm: also referred to as delta decay, the instantaneous rate of change of delta over the passage of time.
- Vomma: also referred to as volga, vega convexity, or DvegaDvol, the second-order sensitivity to volatility: the second derivative of the option value with respect to the volatility, or, stated another way, the rate of change to vega as volatility changes.
- Veta: also referred to as DvegaDtime, the rate of change in the vega with respect to the passage of time, the second derivative of the value function once to volatility and once to time.
- Vera: also referred to as rhova, the rate of change in rho with respect to volatility, the second derivative of the value function once to volatility and once to interest rate.
- Partial Derivative: the second derivative of the option price with respect to the strike price, the rate at which the dual delta changes with the strike.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>put_option (bool, optional):</u> Whether to calculate the put option delta. Defaults to False which means
it will calculate the call option delta.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the second order greeks values containing the tickers and strike prices as the index and the
time to expiration and greeks as the columns.

**Notes:**

- By default the stock price (the traded close), risk free rate, dividend yield and volatility of the most
recent date are used; changing the start date prices the option as of that date instead. The volatility is
the annualized standard deviation of the daily returns over the year before that date (252 returns, or 365
for a ticker that trades every day) and the dividend yield the dividends of the 365 days up to that date
relative to its close, so an earlier start date only uses what was known on that date.
- The exception is a date in the first year of the price history: without a full year before it, the
volatility is taken over the returns there are (from 21 on) and the dividend yield is that of the first
date that has one or, when no date has a full year before it, that of the latest calendar year in the
data. A warning then names the inputs used; set the Toolkit's `start_date` a year or more before the
pricing date to avoid this.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.options.collect_second_order_greeks().loc["AAPL"]
```

Which returns:

|   Strike Price |   (Period('2026-01-01', 'D'), 'Gamma') |   (Period('2026-01-01', 'D'), 'Dual Gamma') |   (Period('2026-01-01', 'D'), 'Vanna') |   (Period('2026-01-01', 'D'), 'Charm') |   (Period('2026-01-01', 'D'), 'Vomma') |   (Period('2026-01-01', 'D'), 'Vera') |   (Period('2026-01-01', 'D'), 'Veta') |   (Period('2026-01-01', 'D'), 'PD') |   (Period('2026-01-02', 'D'), 'Gamma') |   (Period('2026-01-02', 'D'), 'Dual Gamma') |   (Period('2026-01-02', 'D'), 'Vanna') |   (Period('2026-01-02', 'D'), 'Charm') |   (Period('2026-01-02', 'D'), 'Vomma') |   (Period('2026-01-02', 'D'), 'Vera') |   (Period('2026-01-02', 'D'), 'Veta') |   (Period('2026-01-02', 'D'), 'PD') |   (Period('2026-01-03', 'D'), 'Gamma') |   (Period('2026-01-03', 'D'), 'Dual Gamma') |   (Period('2026-01-03', 'D'), 'Vanna') |   (Period('2026-01-03', 'D'), 'Charm') |   (Period('2026-01-03', 'D'), 'Vomma') |   (Period('2026-01-03', 'D'), 'Vera') |   (Period('2026-01-03', 'D'), 'Veta') |   (Period('2026-01-03', 'D'), 'PD') |   (Period('2026-01-04', 'D'), 'Gamma') |   (Period('2026-01-04', 'D'), 'Dual Gamma') |   (Period('2026-01-04', 'D'), 'Vanna') |   (Period('2026-01-04', 'D'), 'Charm') |   (Period('2026-01-04', 'D'), 'Vomma') |   (Period('2026-01-04', 'D'), 'Vera') |   (Period('2026-01-04', 'D'), 'Veta') |   (Period('2026-01-04', 'D'), 'PD') |   (Period('2026-01-05', 'D'), 'Gamma') |   (Period('2026-01-05', 'D'), 'Dual Gamma') |   (Period('2026-01-05', 'D'), 'Vanna') |   (Period('2026-01-05', 'D'), 'Charm') |   (Period('2026-01-05', 'D'), 'Vomma') |   (Period('2026-01-05', 'D'), 'Vera') |   (Period('2026-01-05', 'D'), 'Veta') |   (Period('2026-01-05', 'D'), 'PD') |   (Period('2026-01-06', 'D'), 'Gamma') |   (Period('2026-01-06', 'D'), 'Dual Gamma') |   (Period('2026-01-06', 'D'), 'Vanna') |   (Period('2026-01-06', 'D'), 'Charm') |   (Period('2026-01-06', 'D'), 'Vomma') |   (Period('2026-01-06', 'D'), 'Vera') |   (Period('2026-01-06', 'D'), 'Veta') |   (Period('2026-01-06', 'D'), 'PD') |   (Period('2026-01-07', 'D'), 'Gamma') |   (Period('2026-01-07', 'D'), 'Dual Gamma') |   (Period('2026-01-07', 'D'), 'Vanna') |   (Period('2026-01-07', 'D'), 'Charm') |   (Period('2026-01-07', 'D'), 'Vomma') |   (Period('2026-01-07', 'D'), 'Vera') |   (Period('2026-01-07', 'D'), 'Veta') |   (Period('2026-01-07', 'D'), 'PD') |   (Period('2026-01-08', 'D'), 'Gamma') |   (Period('2026-01-08', 'D'), 'Dual Gamma') |   (Period('2026-01-08', 'D'), 'Vanna') |   (Period('2026-01-08', 'D'), 'Charm') |   (Period('2026-01-08', 'D'), 'Vomma') |   (Period('2026-01-08', 'D'), 'Vera') |   (Period('2026-01-08', 'D'), 'Veta') |   (Period('2026-01-08', 'D'), 'PD') |   (Period('2026-01-09', 'D'), 'Gamma') |   (Period('2026-01-09', 'D'), 'Dual Gamma') |   (Period('2026-01-09', 'D'), 'Vanna') |   (Period('2026-01-09', 'D'), 'Charm') |   (Period('2026-01-09', 'D'), 'Vomma') |   (Period('2026-01-09', 'D'), 'Vera') |   (Period('2026-01-09', 'D'), 'Veta') |   (Period('2026-01-09', 'D'), 'PD') |   (Period('2026-01-10', 'D'), 'Gamma') |   (Period('2026-01-10', 'D'), 'Dual Gamma') |   (Period('2026-01-10', 'D'), 'Vanna') |   (Period('2026-01-10', 'D'), 'Charm') |   (Period('2026-01-10', 'D'), 'Vomma') |   (Period('2026-01-10', 'D'), 'Vera') |   (Period('2026-01-10', 'D'), 'Veta') |   (Period('2026-01-10', 'D'), 'PD') |   (Period('2026-01-11', 'D'), 'Gamma') |   (Period('2026-01-11', 'D'), 'Dual Gamma') |   (Period('2026-01-11', 'D'), 'Vanna') |   (Period('2026-01-11', 'D'), 'Charm') |   (Period('2026-01-11', 'D'), 'Vomma') |   (Period('2026-01-11', 'D'), 'Vera') |   (Period('2026-01-11', 'D'), 'Veta') |   (Period('2026-01-11', 'D'), 'PD') |   (Period('2026-01-12', 'D'), 'Gamma') |   (Period('2026-01-12', 'D'), 'Dual Gamma') |   (Period('2026-01-12', 'D'), 'Vanna') |   (Period('2026-01-12', 'D'), 'Charm') |   (Period('2026-01-12', 'D'), 'Vomma') |   (Period('2026-01-12', 'D'), 'Vera') |   (Period('2026-01-12', 'D'), 'Veta') |   (Period('2026-01-12', 'D'), 'PD') |   (Period('2026-01-13', 'D'), 'Gamma') |   (Period('2026-01-13', 'D'), 'Dual Gamma') |   (Period('2026-01-13', 'D'), 'Vanna') |   (Period('2026-01-13', 'D'), 'Charm') |   (Period('2026-01-13', 'D'), 'Vomma') |   (Period('2026-01-13', 'D'), 'Vera') |   (Period('2026-01-13', 'D'), 'Veta') |   (Period('2026-01-13', 'D'), 'PD') |   (Period('2026-01-14', 'D'), 'Gamma') |   (Period('2026-01-14', 'D'), 'Dual Gamma') |   (Period('2026-01-14', 'D'), 'Vanna') |   (Period('2026-01-14', 'D'), 'Charm') |   (Period('2026-01-14', 'D'), 'Vomma') |   (Period('2026-01-14', 'D'), 'Vera') |   (Period('2026-01-14', 'D'), 'Veta') |   (Period('2026-01-14', 'D'), 'PD') |   (Period('2026-01-15', 'D'), 'Gamma') |   (Period('2026-01-15', 'D'), 'Dual Gamma') |   (Period('2026-01-15', 'D'), 'Vanna') |   (Period('2026-01-15', 'D'), 'Charm') |   (Period('2026-01-15', 'D'), 'Vomma') |   (Period('2026-01-15', 'D'), 'Vera') |   (Period('2026-01-15', 'D'), 'Veta') |   (Period('2026-01-15', 'D'), 'PD') |   (Period('2026-01-16', 'D'), 'Gamma') |   (Period('2026-01-16', 'D'), 'Dual Gamma') |   (Period('2026-01-16', 'D'), 'Vanna') |   (Period('2026-01-16', 'D'), 'Charm') |   (Period('2026-01-16', 'D'), 'Vomma') |   (Period('2026-01-16', 'D'), 'Vera') |   (Period('2026-01-16', 'D'), 'Veta') |   (Period('2026-01-16', 'D'), 'PD') |   (Period('2026-01-17', 'D'), 'Gamma') |   (Period('2026-01-17', 'D'), 'Dual Gamma') |   (Period('2026-01-17', 'D'), 'Vanna') |   (Period('2026-01-17', 'D'), 'Charm') |   (Period('2026-01-17', 'D'), 'Vomma') |   (Period('2026-01-17', 'D'), 'Vera') |   (Period('2026-01-17', 'D'), 'Veta') |   (Period('2026-01-17', 'D'), 'PD') |   (Period('2026-01-18', 'D'), 'Gamma') |   (Period('2026-01-18', 'D'), 'Dual Gamma') |   (Period('2026-01-18', 'D'), 'Vanna') |   (Period('2026-01-18', 'D'), 'Charm') |   (Period('2026-01-18', 'D'), 'Vomma') |   (Period('2026-01-18', 'D'), 'Vera') |   (Period('2026-01-18', 'D'), 'Veta') |   (Period('2026-01-18', 'D'), 'PD') |   (Period('2026-01-19', 'D'), 'Gamma') |   (Period('2026-01-19', 'D'), 'Dual Gamma') |   (Period('2026-01-19', 'D'), 'Vanna') |   (Period('2026-01-19', 'D'), 'Charm') |   (Period('2026-01-19', 'D'), 'Vomma') |   (Period('2026-01-19', 'D'), 'Vera') |   (Period('2026-01-19', 'D'), 'Veta') |   (Period('2026-01-19', 'D'), 'PD') |   (Period('2026-01-20', 'D'), 'Gamma') |   (Period('2026-01-20', 'D'), 'Dual Gamma') |   (Period('2026-01-20', 'D'), 'Vanna') |   (Period('2026-01-20', 'D'), 'Charm') |   (Period('2026-01-20', 'D'), 'Vomma') |   (Period('2026-01-20', 'D'), 'Vera') |   (Period('2026-01-20', 'D'), 'Veta') |   (Period('2026-01-20', 'D'), 'PD') |   (Period('2026-01-21', 'D'), 'Gamma') |   (Period('2026-01-21', 'D'), 'Dual Gamma') |   (Period('2026-01-21', 'D'), 'Vanna') |   (Period('2026-01-21', 'D'), 'Charm') |   (Period('2026-01-21', 'D'), 'Vomma') |   (Period('2026-01-21', 'D'), 'Vera') |   (Period('2026-01-21', 'D'), 'Veta') |   (Period('2026-01-21', 'D'), 'PD') |   (Period('2026-01-22', 'D'), 'Gamma') |   (Period('2026-01-22', 'D'), 'Dual Gamma') |   (Period('2026-01-22', 'D'), 'Vanna') |   (Period('2026-01-22', 'D'), 'Charm') |   (Period('2026-01-22', 'D'), 'Vomma') |   (Period('2026-01-22', 'D'), 'Vera') |   (Period('2026-01-22', 'D'), 'Veta') |   (Period('2026-01-22', 'D'), 'PD') |   (Period('2026-01-23', 'D'), 'Gamma') |   (Period('2026-01-23', 'D'), 'Dual Gamma') |   (Period('2026-01-23', 'D'), 'Vanna') |   (Period('2026-01-23', 'D'), 'Charm') |   (Period('2026-01-23', 'D'), 'Vomma') |   (Period('2026-01-23', 'D'), 'Vera') |   (Period('2026-01-23', 'D'), 'Veta') |   (Period('2026-01-23', 'D'), 'PD') |   (Period('2026-01-24', 'D'), 'Gamma') |   (Period('2026-01-24', 'D'), 'Dual Gamma') |   (Period('2026-01-24', 'D'), 'Vanna') |   (Period('2026-01-24', 'D'), 'Charm') |   (Period('2026-01-24', 'D'), 'Vomma') |   (Period('2026-01-24', 'D'), 'Vera') |   (Period('2026-01-24', 'D'), 'Veta') |   (Period('2026-01-24', 'D'), 'PD') |   (Period('2026-01-25', 'D'), 'Gamma') |   (Period('2026-01-25', 'D'), 'Dual Gamma') |   (Period('2026-01-25', 'D'), 'Vanna') |   (Period('2026-01-25', 'D'), 'Charm') |   (Period('2026-01-25', 'D'), 'Vomma') |   (Period('2026-01-25', 'D'), 'Vera') |   (Period('2026-01-25', 'D'), 'Veta') |   (Period('2026-01-25', 'D'), 'PD') |   (Period('2026-01-26', 'D'), 'Gamma') |   (Period('2026-01-26', 'D'), 'Dual Gamma') |   (Period('2026-01-26', 'D'), 'Vanna') |   (Period('2026-01-26', 'D'), 'Charm') |   (Period('2026-01-26', 'D'), 'Vomma') |   (Period('2026-01-26', 'D'), 'Vera') |   (Period('2026-01-26', 'D'), 'Veta') |   (Period('2026-01-26', 'D'), 'PD') |   (Period('2026-01-27', 'D'), 'Gamma') |   (Period('2026-01-27', 'D'), 'Dual Gamma') |   (Period('2026-01-27', 'D'), 'Vanna') |   (Period('2026-01-27', 'D'), 'Charm') |   (Period('2026-01-27', 'D'), 'Vomma') |   (Period('2026-01-27', 'D'), 'Vera') |   (Period('2026-01-27', 'D'), 'Veta') |   (Period('2026-01-27', 'D'), 'PD') |   (Period('2026-01-28', 'D'), 'Gamma') |   (Period('2026-01-28', 'D'), 'Dual Gamma') |   (Period('2026-01-28', 'D'), 'Vanna') |   (Period('2026-01-28', 'D'), 'Charm') |   (Period('2026-01-28', 'D'), 'Vomma') |   (Period('2026-01-28', 'D'), 'Vera') |   (Period('2026-01-28', 'D'), 'Veta') |   (Period('2026-01-28', 'D'), 'PD') |   (Period('2026-01-29', 'D'), 'Gamma') |   (Period('2026-01-29', 'D'), 'Dual Gamma') |   (Period('2026-01-29', 'D'), 'Vanna') |   (Period('2026-01-29', 'D'), 'Charm') |   (Period('2026-01-29', 'D'), 'Vomma') |   (Period('2026-01-29', 'D'), 'Vera') |   (Period('2026-01-29', 'D'), 'Veta') |   (Period('2026-01-29', 'D'), 'PD') |
|---------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|---------------------------------------:|--------------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|--------------------------------------:|--------------------------------------:|------------------------------------:|
|            290 |                                 0.0001 |                                      0.0001 |                                 0.0035 |                                -0.2099 |                                 0.1908 |                                0.0026 |                               -0.0003 |                              0.0001 |                                 0.0017 |                                      0.0015 |                                 0.0936 |                                -2.7872 |                                 5.0326 |                                0.1382 |                               -0.0047 |                              0.0015 |                                 0.0047 |                                      0.0041 |                                 0.2558 |                                -5.0935 |                                13.6993 |                                0.564  |                               -0.009  |                              0.0041 |                                 0.0075 |                                      0.0066 |                                 0.4054 |                                -6.0728 |                                21.626  |                                1.1864 |                               -0.0113 |                              0.0066 |                                 0.0096 |                                      0.0084 |                                 0.5212 |                                -6.265  |                                27.6937 |                                1.8979 |                               -0.0123 |                              0.0084 |                                 0.0111 |                                      0.0098 |                                 0.6061 |                                -6.0897 |                                32.0779 |                                2.6364 |                               -0.0125 |                              0.0098 |                                 0.0123 |                                      0.0108 |                                 0.6671 |                                -5.763  |                                35.1702 |                                3.3701 |                               -0.0123 |                              0.0108 |                                 0.0131 |                                      0.0115 |                                 0.7106 |                                -5.3877 |                                37.3152 |                                4.0839 |                               -0.012  |                              0.0115 |                                 0.0136 |                                      0.012  |                                 0.7413 |                                -5.0109 |                                38.7726 |                                4.7708 |                               -0.0116 |                              0.012  |                                 0.014  |                                      0.0123 |                                 0.7626 |                                -4.6535 |                                39.7296 |                                5.4282 |                               -0.0112 |                              0.0123 |                                 0.0142 |                                      0.0125 |                                 0.777  |                                -4.3235 |                                40.3201 |                                6.0559 |                               -0.0108 |                              0.0125 |                                 0.0144 |                                      0.0127 |                                 0.7863 |                                -4.0227 |                                40.6404 |                                6.6547 |                               -0.0104 |                              0.0127 |                                 0.0145 |                                      0.0127 |                                 0.7918 |                                -3.7503 |                                40.7599 |                                7.2258 |                               -0.01   |                              0.0127 |                                 0.0145 |                                      0.0128 |                                 0.7944 |                                -3.5042 |                                40.7294 |                                7.7709 |                               -0.0097 |                              0.0128 |                                 0.0145 |                                      0.0128 |                                 0.7948 |                                -3.282  |                                40.5865 |                                8.2914 |                               -0.0094 |                              0.0128 |                                 0.0145 |                                      0.0127 |                                 0.7935 |                                -3.0811 |                                40.3592 |                                8.7891 |                               -0.0091 |                              0.0127 |                                 0.0144 |                                      0.0127 |                                 0.791  |                                -2.8992 |                                40.0686 |                                9.2652 |                               -0.0088 |                              0.0127 |                                 0.0144 |                                      0.0126 |                                 0.7876 |                                -2.7341 |                                39.7306 |                                9.7213 |                               -0.0085 |                              0.0126 |                                 0.0143 |                                      0.0126 |                                 0.7834 |                                -2.5839 |                                39.3575 |                               10.1586 |                               -0.0082 |                              0.0126 |                                 0.0142 |                                      0.0125 |                                 0.7787 |                                -2.447  |                                38.9587 |                               10.5782 |                               -0.008  |                              0.0125 |                                 0.0141 |                                      0.0124 |                                 0.7735 |                                -2.3217 |                                38.5415 |                               10.9812 |                               -0.0078 |                              0.0124 |                                 0.014  |                                      0.0123 |                                 0.7681 |                                -2.2069 |                                38.1117 |                               11.3686 |                               -0.0076 |                              0.0123 |                                 0.0139 |                                      0.0122 |                                 0.7624 |                                -2.1014 |                                37.6735 |                               11.7412 |                               -0.0074 |                              0.0122 |                                 0.0138 |                                      0.0121 |                                 0.7566 |                                -2.0042 |                                37.2305 |                               12.1    |                               -0.0072 |                              0.0121 |                                 0.0136 |                                      0.012  |                                 0.7507 |                                -1.9144 |                                36.7854 |                               12.4456 |                               -0.007  |                              0.012  |                                 0.0135 |                                      0.0119 |                                 0.7448 |                                -1.8314 |                                36.3403 |                               12.7787 |                               -0.0069 |                              0.0119 |                                 0.0134 |                                      0.0118 |                                 0.7388 |                                -1.7543 |                                35.8969 |                               13.1    |                               -0.0067 |                              0.0118 |                                 0.0133 |                                      0.0117 |                                 0.7329 |                                -1.6827 |                                35.4564 |                               13.41   |                               -0.0066 |                              0.0117 |                                 0.0132 |                                      0.0116 |                                 0.727  |                                -1.6161 |                                35.0199 |                               13.7093 |                               -0.0065 |                              0.0116 |
|            295 |                                 0      |                                      0      |                                 0.0001 |                                -0.0035 |                                 0.004  |                                0      |                                0      |                              0      |                                 0.0002 |                                      0.0002 |                                 0.0137 |                                -0.4073 |                                 0.9328 |                                0.0203 |                               -0.0008 |                              0.0002 |                                 0.0011 |                                      0.001  |                                 0.0772 |                                -1.5337 |                                 5.2396 |                                0.1707 |                               -0.0032 |                              0.001  |                                 0.0026 |                                      0.0022 |                                 0.1756 |                                -2.6237 |                                11.8853 |                                0.5159 |                               -0.0057 |                              0.0022 |                                 0.0041 |                                      0.0035 |                                 0.2805 |                                -3.3605 |                                18.9235 |                                1.0262 |                               -0.0076 |                              0.0035 |                                 0.0055 |                                      0.0047 |                                 0.3769 |                                -3.7722 |                                25.3505 |                                1.6488 |                               -0.0088 |                              0.0047 |                                 0.0067 |                                      0.0057 |                                 0.46   |                                -3.9557 |                                30.8431 |                                2.3392 |                               -0.0095 |                              0.0057 |                                 0.0077 |                                      0.0065 |                                 0.5294 |                                -3.9932 |                                35.3875 |                                3.0657 |                               -0.0098 |                              0.0065 |                                 0.0085 |                                      0.0072 |                                 0.5865 |                                -3.9419 |                                39.083  |                                3.8072 |                               -0.01   |                              0.0072 |                                 0.0092 |                                      0.0078 |                                 0.6331 |                                -3.8388 |                                42.0574 |                                4.5498 |                               -0.01   |                              0.0078 |                                 0.0097 |                                      0.0083 |                                 0.6709 |                                -3.7074 |                                44.4333 |                                5.2849 |                               -0.0099 |                              0.0083 |                                 0.0102 |                                      0.0086 |                                 0.7016 |                                -3.5622 |                                46.3178 |                                6.0068 |                               -0.0098 |                              0.0086 |                                 0.0105 |                                      0.0089 |                                 0.7263 |                                -3.4122 |                                47.8004 |                                6.7123 |                               -0.0096 |                              0.0089 |                                 0.0108 |                                      0.0092 |                                 0.7462 |                                -3.2629 |                                48.9544 |                                7.3994 |                               -0.0094 |                              0.0092 |                                 0.011  |                                      0.0094 |                                 0.7621 |                                -3.1176 |                                49.8392 |                                8.0671 |                               -0.0092 |                              0.0094 |                                 0.0112 |                                      0.0095 |                                 0.7747 |                                -2.9781 |                                50.5031 |                                8.7152 |                               -0.009  |                              0.0095 |                                 0.0114 |                                      0.0096 |                                 0.7845 |                                -2.8454 |                                50.9852 |                                9.3436 |                               -0.0088 |                              0.0096 |                                 0.0115 |                                      0.0097 |                                 0.7922 |                                -2.7198 |                                51.3171 |                                9.9526 |                               -0.0086 |                              0.0097 |                                 0.0115 |                                      0.0098 |                                 0.7979 |                                -2.6014 |                                51.5248 |                               10.5427 |                               -0.0084 |                              0.0098 |                                 0.0116 |                                      0.0098 |                                 0.8021 |                                -2.4901 |                                51.6294 |                               11.1145 |                               -0.0082 |                              0.0098 |                                 0.0116 |                                      0.0099 |                                 0.805  |                                -2.3855 |                                51.6482 |                               11.6686 |                               -0.008  |                              0.0099 |                                 0.0116 |                                      0.0099 |                                 0.8068 |                                -2.2874 |                                51.5956 |                               12.2057 |                               -0.0078 |                              0.0099 |                                 0.0117 |                                      0.0099 |                                 0.8076 |                                -2.1953 |                                51.4835 |                               12.7263 |                               -0.0077 |                              0.0099 |                                 0.0116 |                                      0.0099 |                                 0.8077 |                                -2.1089 |                                51.3216 |                               13.2312 |                               -0.0075 |                              0.0099 |                                 0.0116 |                                      0.0099 |                                 0.8071 |                                -2.0277 |                                51.1182 |                               13.721  |                               -0.0073 |                              0.0099 |                                 0.0116 |                                      0.0099 |                                 0.806  |                                -1.9514 |                                50.8802 |                               14.1963 |                               -0.0072 |                              0.0099 |                                 0.0116 |                                      0.0098 |                                 0.8044 |                                -1.8797 |                                50.6134 |                               14.6577 |                               -0.007  |                              0.0098 |                                 0.0115 |                                      0.0098 |                                 0.8024 |                                -1.8122 |                                50.3227 |                               15.1056 |                               -0.0069 |                              0.0098 |                                 0.0115 |                                      0.0098 |                                 0.8001 |                                -1.7486 |                                50.0121 |                               15.5408 |                               -0.0068 |                              0.0098 |
|            300 |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0.0012 |                                -0.0359 |                                 0.0993 |                                0.0018 |                               -0.0001 |                              0      |                                 0.0002 |                                      0.0002 |                                 0.0164 |                                -0.3246 |                                 1.3409 |                                0.0362 |                               -0.0008 |                              0.0002 |                                 0.0007 |                                      0.0006 |                                 0.0577 |                                -0.8602 |                                 4.7163 |                                0.1698 |                               -0.0022 |                              0.0006 |                                 0.0014 |                                      0.0012 |                                 0.1198 |                                -1.4324 |                                 9.7716 |                                0.4397 |                               -0.0037 |                              0.0012 |                                 0.0023 |                                      0.0019 |                                 0.1918 |                                -1.915  |                                15.6051 |                                0.8422 |                               -0.005  |                              0.0019 |                                 0.0032 |                                      0.0026 |                                 0.2653 |                                -2.2748 |                                21.5282 |                                1.355  |                               -0.0061 |                              0.0026 |                                 0.004  |                                      0.0033 |                                 0.3354 |                                -2.5212 |                                27.1441 |                                1.9517 |                               -0.0069 |                              0.0033 |                                 0.0048 |                                      0.004  |                                 0.3996 |                                -2.6761 |                                32.2648 |                                2.6087 |                               -0.0075 |                              0.004  |                                 0.0055 |                                      0.0045 |                                 0.4573 |                                -2.7616 |                                36.8261 |                                3.307  |                               -0.0079 |                              0.0045 |                                 0.0061 |                                      0.005  |                                 0.5083 |                                -2.7963 |                                40.8303 |                                4.0315 |                               -0.0082 |                              0.005  |                                 0.0067 |                                      0.0055 |                                 0.5531 |                                -2.7946 |                                44.3123 |                                4.771  |                               -0.0083 |                              0.0055 |                                 0.0071 |                                      0.0059 |                                 0.5922 |                                -2.7674 |                                47.3205 |                                5.5172 |                               -0.0084 |                              0.0059 |                                 0.0075 |                                      0.0062 |                                 0.6262 |                                -2.7226 |                                49.9069 |                                6.2637 |                               -0.0084 |                              0.0062 |                                 0.0079 |                                      0.0065 |                                 0.6557 |                                -2.6661 |                                52.122  |                                7.0061 |                               -0.0084 |                              0.0065 |                                 0.0082 |                                      0.0067 |                                 0.6812 |                                -2.602  |                                54.012  |                                7.7409 |                               -0.0083 |                              0.0067 |                                 0.0085 |                                      0.0069 |                                 0.7033 |                                -2.5334 |                                55.6186 |                                8.4658 |                               -0.0083 |                              0.0069 |                                 0.0087 |                                      0.0071 |                                 0.7224 |                                -2.4624 |                                56.9785 |                                9.1791 |                               -0.0082 |                              0.0071 |                                 0.0089 |                                      0.0073 |                                 0.7388 |                                -2.3906 |                                58.1238 |                                9.8797 |                               -0.0081 |                              0.0073 |                                 0.009  |                                      0.0074 |                                 0.753  |                                -2.3191 |                                59.0822 |                               10.5667 |                               -0.008  |                              0.0074 |                                 0.0092 |                                      0.0075 |                                 0.7652 |                                -2.2487 |                                59.8779 |                               11.2398 |                               -0.0078 |                              0.0075 |                                 0.0093 |                                      0.0076 |                                 0.7756 |                                -2.1799 |                                60.5317 |                               11.8986 |                               -0.0077 |                              0.0076 |                                 0.0094 |                                      0.0077 |                                 0.7844 |                                -2.113  |                                61.0616 |                               12.5431 |                               -0.0076 |                              0.0077 |                                 0.0095 |                                      0.0078 |                                 0.7919 |                                -2.0483 |                                61.4832 |                               13.1733 |                               -0.0075 |                              0.0078 |                                 0.0096 |                                      0.0079 |                                 0.7983 |                                -1.9859 |                                61.81   |                               13.7894 |                               -0.0074 |                              0.0079 |                                 0.0096 |                                      0.0079 |                                 0.8036 |                                -1.9259 |                                62.0536 |                               14.3915 |                               -0.0072 |                              0.0079 |                                 0.0097 |                                      0.0079 |                                 0.8079 |                                -1.8682 |                                62.2244 |                               14.9799 |                               -0.0071 |                              0.0079 |                                 0.0097 |                                      0.008  |                                 0.8115 |                                -1.8129 |                                62.331  |                               15.5548 |                               -0.007  |                              0.008  |                                 0.0097 |                                      0.008  |                                 0.8144 |                                -1.7599 |                                62.3813 |                               16.1166 |                               -0.0069 |                              0.008  |
|            305 |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0.0001 |                                -0.002  |                                 0.0064 |                                0.0001 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0025 |                                -0.0498 |                                 0.2407 |                                0.0056 |                               -0.0001 |                              0      |                                 0.0002 |                                      0.0001 |                                 0.0148 |                                -0.2199 |                                 1.4114 |                                0.0435 |                               -0.0006 |                              0.0001 |                                 0.0004 |                                      0.0003 |                                 0.0416 |                                -0.4972 |                                 3.974  |                                0.1532 |                               -0.0014 |                              0.0003 |                                 0.0008 |                                      0.0007 |                                 0.0818 |                                -0.8151 |                                 7.7871 |                                0.36   |                               -0.0024 |                              0.0007 |                                 0.0014 |                                      0.0011 |                                 0.1309 |                                -1.1199 |                                12.4342 |                                0.6704 |                               -0.0034 |                              0.0011 |                                 0.0019 |                                      0.0015 |                                 0.1846 |                                -1.3843 |                                17.4963 |                                1.0777 |                               -0.0042 |                              0.0015 |                                 0.0025 |                                      0.002  |                                 0.2395 |                                -1.5993 |                                22.6518 |                                1.5691 |                               -0.005  |                              0.002  |                                 0.003  |                                      0.0024 |                                 0.2933 |                                -1.7661 |                                27.6846 |                                2.1301 |                               -0.0056 |                              0.0024 |                                 0.0036 |                                      0.0028 |                                 0.3447 |                                -1.8901 |                                32.4637 |                                2.7466 |                               -0.006  |                              0.0028 |                                 0.0041 |                                      0.0032 |                                 0.3928 |                                -1.978  |                                36.9182 |                                3.4062 |                               -0.0064 |                              0.0032 |                                 0.0045 |                                      0.0036 |                                 0.4374 |                                -2.0366 |                                41.0173 |                                4.0983 |                               -0.0067 |                              0.0036 |                                 0.0049 |                                      0.0039 |                                 0.4783 |                                -2.0716 |                                44.7551 |                                4.814  |                               -0.0069 |                              0.0039 |                                 0.0053 |                                      0.0042 |                                 0.5157 |                                -2.0879 |                                48.1412 |                                5.5461 |                               -0.0071 |                              0.0042 |                                 0.0057 |                                      0.0045 |                                 0.5496 |                                -2.0897 |                                51.1938 |                                6.2887 |                               -0.0072 |                              0.0045 |                                 0.006  |                                      0.0048 |                                 0.5803 |                                -2.0803 |                                53.9356 |                                7.0371 |                               -0.0073 |                              0.0048 |                                 0.0063 |                                      0.005  |                                 0.6081 |                                -2.0622 |                                56.3907 |                                7.7874 |                               -0.0073 |                              0.005  |                                 0.0065 |                                      0.0052 |                                 0.6331 |                                -2.0376 |                                58.5838 |                                8.5366 |                               -0.0073 |                              0.0052 |                                 0.0067 |                                      0.0054 |                                 0.6557 |                                -2.0082 |                                60.5382 |                                9.2824 |                               -0.0073 |                              0.0054 |                                 0.007  |                                      0.0055 |                                 0.6761 |                                -1.9752 |                                62.2762 |                               10.0227 |                               -0.0073 |                              0.0055 |                                 0.0071 |                                      0.0057 |                                 0.6944 |                                -1.9397 |                                63.8185 |                               10.7562 |                               -0.0072 |                              0.0057 |                                 0.0073 |                                      0.0058 |                                 0.7108 |                                -1.9025 |                                65.1838 |                               11.4816 |                               -0.0072 |                              0.0058 |                                 0.0075 |                                      0.0059 |                                 0.7256 |                                -1.8642 |                                66.3893 |                               12.198  |                               -0.0071 |                              0.0059 |                                 0.0076 |                                      0.006  |                                 0.7389 |                                -1.8254 |                                67.4506 |                               12.9047 |                               -0.0071 |                              0.006  |                                 0.0077 |                                      0.0061 |                                 0.7508 |                                -1.7864 |                                68.3816 |                               13.6013 |                               -0.007  |                              0.0061 |                                 0.0078 |                                      0.0062 |                                 0.7614 |                                -1.7476 |                                69.1951 |                               14.2873 |                               -0.0069 |                              0.0062 |                                 0.0079 |                                      0.0063 |                                 0.771  |                                -1.7091 |                                69.9024 |                               14.9626 |                               -0.0068 |                              0.0063 |                                 0.008  |                                      0.0064 |                                 0.7795 |                                -1.6711 |                                70.5137 |                               15.6269 |                               -0.0068 |                              0.0064 |
|            310 |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                -0.0001 |                                 0.0003 |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0.0003 |                                -0.0057 |                                 0.0313 |                                0.0006 |                                0      |                              0      |                                 0      |                                      0      |                                 0.003  |                                -0.0447 |                                 0.328  |                                0.0089 |                               -0.0001 |                              0      |                                 0.0001 |                                      0.0001 |                                 0.012  |                                -0.143  |                                 1.3078 |                                0.0442 |                               -0.0005 |                              0.0001 |                                 0.0003 |                                      0.0002 |                                 0.0297 |                                -0.2955 |                                 3.232  |                                0.1309 |                               -0.001  |                              0.0002 |                                 0.0005 |                                      0.0004 |                                 0.0561 |                                -0.4791 |                                 6.0915 |                                0.2878 |                               -0.0016 |                              0.0004 |                                 0.0008 |                                      0.0006 |                                 0.0895 |                                -0.6703 |                                 9.7071 |                                0.5241 |                               -0.0023 |                              0.0006 |                                 0.0012 |                                      0.0009 |                                 0.1279 |                                -0.8527 |                                13.8449 |                                0.8406 |                               -0.0029 |                              0.0009 |                                 0.0015 |                                      0.0012 |                                 0.1693 |                                -1.017  |                                18.2846 |                                1.2331 |                               -0.0035 |                              0.0012 |                                 0.0019 |                                      0.0015 |                                 0.2119 |                                -1.1592 |                                22.8457 |                                1.6943 |                               -0.0041 |                              0.0015 |                                 0.0023 |                                      0.0018 |                                 0.2545 |                                -1.2784 |                                27.3924 |                                2.2155 |                               -0.0045 |                              0.0018 |                                 0.0027 |                                      0.0021 |                                 0.2963 |                                -1.3759 |                                31.8286 |                                2.7879 |                               -0.0049 |                              0.0021 |                                 0.003  |                                      0.0023 |                                 0.3367 |                                -1.4537 |                                36.0903 |                                3.4033 |                               -0.0053 |                              0.0023 |                                 0.0034 |                                      0.0026 |                                 0.3751 |                                -1.5141 |                                40.1375 |                                4.054  |                               -0.0056 |                              0.0026 |                                 0.0037 |                                      0.0029 |                                 0.4116 |                                -1.5596 |                                43.948  |                                4.7333 |                               -0.0058 |                              0.0029 |                                 0.004  |                                      0.0031 |                                 0.4458 |                                -1.5923 |                                47.5122 |                                5.4353 |                               -0.006  |                              0.0031 |                                 0.0043 |                                      0.0033 |                                 0.4778 |                                -1.6144 |                                50.8291 |                                6.1549 |                               -0.0061 |                              0.0033 |                                 0.0046 |                                      0.0035 |                                 0.5077 |                                -1.6275 |                                53.9036 |                                6.8876 |                               -0.0062 |                              0.0035 |                                 0.0048 |                                      0.0037 |                                 0.5355 |                                -1.6332 |                                56.7445 |                                7.6298 |                               -0.0063 |                              0.0037 |                                 0.0051 |                                      0.0039 |                                 0.5613 |                                -1.6328 |                                59.3628 |                                8.3783 |                               -0.0064 |                              0.0039 |                                 0.0053 |                                      0.0041 |                                 0.5853 |                                -1.6274 |                                61.7707 |                                9.1305 |                               -0.0064 |                              0.0041 |                                 0.0055 |                                      0.0042 |                                 0.6074 |                                -1.6179 |                                63.9811 |                                9.884  |                               -0.0065 |                              0.0042 |                                 0.0057 |                                      0.0044 |                                 0.6279 |                                -1.6051 |                                66.007  |                               10.6369 |                               -0.0065 |                              0.0044 |                                 0.0058 |                                      0.0045 |                                 0.6468 |                                -1.5896 |                                67.8609 |                               11.3878 |                               -0.0065 |                              0.0045 |                                 0.006  |                                      0.0046 |                                 0.6642 |                                -1.572  |                                69.5551 |                               12.1351 |                               -0.0065 |                              0.0046 |                                 0.0061 |                                      0.0047 |                                 0.6803 |                                -1.5528 |                                71.1012 |                               12.878  |                               -0.0065 |                              0.0047 |                                 0.0063 |                                      0.0048 |                                 0.6952 |                                -1.5323 |                                72.5101 |                               13.6153 |                               -0.0064 |                              0.0048 |                                 0.0064 |                                      0.0049 |                                 0.7089 |                                -1.5108 |                                73.7921 |                               14.3464 |                               -0.0064 |                              0.0049 |
|            315 |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                -0.0005 |                                 0.003  |                                0.0001 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0005 |                                -0.0073 |                                 0.0605 |                                0.0015 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0029 |                                -0.0346 |                                 0.3552 |                                0.0107 |                               -0.0001 |                              0      |                                 0.0001 |                                      0.0001 |                                 0.0093 |                                -0.0924 |                                 1.1365 |                                0.0411 |                               -0.0003 |                              0.0001 |                                 0.0002 |                                      0.0001 |                                 0.0211 |                                -0.1801 |                                 2.5758 |                                0.1085 |                               -0.0007 |                              0.0001 |                                 0.0003 |                                      0.0002 |                                 0.0387 |                                -0.2893 |                                 4.7138 |                                0.2269 |                               -0.0011 |                              0.0002 |                                 0.0005 |                                      0.0004 |                                 0.0616 |                                -0.4097 |                                 7.4875 |                                0.4054 |                               -0.0015 |                              0.0004 |                                 0.0007 |                                      0.0005 |                                 0.0888 |                                -0.5324 |                                10.7784 |                                0.6482 |                               -0.002  |                              0.0005 |                                 0.001  |                                      0.0007 |                                 0.1192 |                                -0.6509 |                                14.4513 |                                0.9557 |                               -0.0025 |                              0.0007 |                                 0.0012 |                                      0.0009 |                                 0.1518 |                                -0.7611 |                                18.3769 |                                1.3254 |                               -0.0029 |                              0.0009 |                                 0.0015 |                                      0.0011 |                                 0.1858 |                                -0.8606 |                                22.4432 |                                1.7531 |                               -0.0033 |                              0.0011 |                                 0.0018 |                                      0.0013 |                                 0.2202 |                                -0.9486 |                                26.5585 |                                2.2334 |                               -0.0037 |                              0.0013 |                                 0.0021 |                                      0.0015 |                                 0.2546 |                                -1.0249 |                                30.6512 |                                2.761  |                               -0.0041 |                              0.0015 |                                 0.0023 |                                      0.0017 |                                 0.2884 |                                -1.0901 |                                34.6673 |                                3.33   |                               -0.0044 |                              0.0017 |                                 0.0026 |                                      0.0019 |                                 0.3214 |                                -1.1449 |                                38.5676 |                                3.9351 |                               -0.0046 |                              0.0019 |                                 0.0028 |                                      0.0021 |                                 0.3533 |                                -1.1902 |                                42.3247 |                                4.5711 |                               -0.0048 |                              0.0021 |                                 0.0031 |                                      0.0023 |                                 0.384  |                                -1.2271 |                                45.9206 |                                5.2335 |                               -0.005  |                              0.0023 |                                 0.0033 |                                      0.0025 |                                 0.4134 |                                -1.2565 |                                49.3445 |                                5.9181 |                               -0.0052 |                              0.0025 |                                 0.0036 |                                      0.0026 |                                 0.4413 |                                -1.2794 |                                52.5912 |                                6.621  |                               -0.0053 |                              0.0026 |                                 0.0038 |                                      0.0028 |                                 0.4679 |                                -1.2964 |                                55.6592 |                                7.3389 |                               -0.0055 |                              0.0028 |                                 0.004  |                                      0.003  |                                 0.493  |                                -1.3085 |                                58.5505 |                                8.0688 |                               -0.0056 |                              0.003  |                                 0.0042 |                                      0.0031 |                                 0.5168 |                                -1.3162 |                                61.2688 |                                8.808  |                               -0.0056 |                              0.0031 |                                 0.0043 |                                      0.0032 |                                 0.5393 |                                -1.3202 |                                63.8195 |                                9.5543 |                               -0.0057 |                              0.0032 |                                 0.0045 |                                      0.0034 |                                 0.5604 |                                -1.321  |                                66.2088 |                               10.3056 |                               -0.0058 |                              0.0034 |                                 0.0047 |                                      0.0035 |                                 0.5804 |                                -1.319  |                                68.4439 |                               11.0601 |                               -0.0058 |                              0.0035 |                                 0.0048 |                                      0.0036 |                                 0.5991 |                                -1.3147 |                                70.5319 |                               11.8164 |                               -0.0058 |                              0.0036 |                                 0.005  |                                      0.0037 |                                 0.6168 |                                -1.3085 |                                72.4803 |                               12.5729 |                               -0.0058 |                              0.0037 |
|            320 |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0.0002 |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0.0001 |                                -0.001  |                                 0.009  |                                0.0002 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0006 |                                -0.0071 |                                 0.0809 |                                0.0022 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0025 |                                -0.0252 |                                 0.3434 |                                0.0112 |                               -0.0001 |                              0      |                                 0.0001 |                                      0      |                                 0.007  |                                -0.0601 |                                 0.9527 |                                0.0363 |                               -0.0002 |                              0      |                                 0.0001 |                                      0.0001 |                                 0.015  |                                -0.1122 |                                 2.029  |                                0.0883 |                               -0.0005 |                              0.0001 |                                 0.0002 |                                      0.0001 |                                 0.0269 |                                -0.1788 |                                 3.6264 |                                0.1774 |                               -0.0007 |                              0.0001 |                                 0.0003 |                                      0.0002 |                                 0.0426 |                                -0.2553 |                                 5.7373 |                                0.3118 |                               -0.001  |                              0.0002 |                                 0.0005 |                                      0.0003 |                                 0.0618 |                                -0.3371 |                                 8.3104 |                                0.4966 |                               -0.0014 |                              0.0003 |                                 0.0006 |                                      0.0004 |                                 0.084  |                                -0.4202 |                                11.2712 |                                0.7346 |                               -0.0017 |                              0.0004 |                                 0.0008 |                                      0.0006 |                                 0.1085 |                                -0.5016 |                                14.5367 |                                1.0262 |                               -0.0021 |                              0.0006 |                                 0.001  |                                      0.0007 |                                 0.1347 |                                -0.5792 |                                18.0258 |                                1.37   |                               -0.0024 |                              0.0007 |                                 0.0012 |                                      0.0009 |                                 0.1621 |                                -0.6515 |                                21.6646 |                                1.7637 |                               -0.0028 |                              0.0009 |                                 0.0014 |                                      0.001  |                                 0.1903 |                                -0.7178 |                                25.3887 |                                2.2041 |                               -0.0031 |                              0.001  |                                 0.0016 |                                      0.0012 |                                 0.2188 |                                -0.7777 |                                29.1444 |                                2.6876 |                               -0.0034 |                              0.0012 |                                 0.0018 |                                      0.0013 |                                 0.2473 |                                -0.8311 |                                32.8876 |                                3.2104 |                               -0.0036 |                              0.0013 |                                 0.002  |                                      0.0014 |                                 0.2755 |                                -0.8782 |                                36.5834 |                                3.7686 |                               -0.0039 |                              0.0014 |                                 0.0022 |                                      0.0016 |                                 0.3032 |                                -0.9194 |                                40.2047 |                                4.3585 |                               -0.0041 |                              0.0016 |                                 0.0024 |                                      0.0017 |                                 0.3304 |                                -0.9551 |                                43.7309 |                                4.9765 |                               -0.0043 |                              0.0017 |                                 0.0026 |                                      0.0019 |                                 0.3567 |                                -0.9856 |                                47.1469 |                                5.6194 |                               -0.0044 |                              0.0019 |                                 0.0028 |                                      0.002  |                                 0.3822 |                                -1.0115 |                                50.4421 |                                6.2838 |                               -0.0046 |                              0.002  |                                 0.003  |                                      0.0021 |                                 0.4069 |                                -1.033  |                                53.6096 |                                6.967  |                               -0.0047 |                              0.0021 |                                 0.0031 |                                      0.0023 |                                 0.4306 |                                -1.0508 |                                56.6452 |                                7.6663 |                               -0.0048 |                              0.0023 |                                 0.0033 |                                      0.0024 |                                 0.4534 |                                -1.0651 |                                59.547  |                                8.3792 |                               -0.0049 |                              0.0024 |                                 0.0035 |                                      0.0025 |                                 0.4752 |                                -1.0763 |                                62.3151 |                                9.1037 |                               -0.005  |                              0.0025 |                                 0.0036 |                                      0.0026 |                                 0.4961 |                                -1.0847 |                                64.9508 |                                9.8377 |                               -0.0051 |                              0.0026 |                                 0.0037 |                                      0.0027 |                                 0.516  |                                -1.0907 |                                67.4563 |                               10.5794 |                               -0.0051 |                              0.0027 |
|            325 |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                -0.0001 |                                 0.0011 |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0.0001 |                                -0.0013 |                                 0.0156 |                                0.0004 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0006 |                                -0.006  |                                 0.0902 |                                0.0027 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0021 |                                -0.0179 |                                 0.3115 |                                0.0108 |                               -0.0001 |                              0      |                                 0      |                                      0      |                                 0.0053 |                                -0.0394 |                                 0.7819 |                                0.0311 |                               -0.0002 |                              0      |                                 0.0001 |                                      0.0001 |                                 0.0107 |                                -0.0713 |                                 1.588  |                                0.071  |                               -0.0003 |                              0.0001 |                                 0.0001 |                                      0.0001 |                                 0.0188 |                                -0.1128 |                                 2.7829 |                                0.1381 |                               -0.0005 |                              0.0001 |                                 0.0002 |                                      0.0001 |                                 0.0297 |                                -0.1619 |                                 4.383  |                                0.2392 |                               -0.0007 |                              0.0001 |                                 0.0003 |                                      0.0002 |                                 0.0433 |                                -0.2164 |                                 6.3741 |                                0.3795 |                               -0.001  |                              0.0002 |                                 0.0004 |                                      0.0003 |                                 0.0593 |                                -0.274  |                                 8.721  |                                0.5623 |                               -0.0012 |                              0.0003 |                                 0.0005 |                                      0.0004 |                                 0.0775 |                                -0.3327 |                                11.376  |                                0.7898 |                               -0.0015 |                              0.0004 |                                 0.0006 |                                      0.0005 |                                 0.0974 |                                -0.3909 |                                14.286  |                                1.0624 |                               -0.0018 |                              0.0005 |                                 0.0008 |                                      0.0006 |                                 0.1188 |                                -0.4474 |                                17.3977 |                                1.3797 |                               -0.0021 |                              0.0006 |                                 0.0009 |                                      0.0007 |                                 0.1413 |                                -0.5014 |                                20.6603 |                                1.7404 |                               -0.0023 |                              0.0007 |                                 0.0011 |                                      0.0008 |                                 0.1646 |                                -0.5521 |                                24.0279 |                                2.1427 |                               -0.0026 |                              0.0008 |                                 0.0013 |                                      0.0009 |                                 0.1884 |                                -0.5992 |                                27.4597 |                                2.5842 |                               -0.0028 |                              0.0009 |                                 0.0014 |                                      0.001  |                                 0.2124 |                                -0.6426 |                                30.9207 |                                3.0623 |                               -0.003  |                              0.001  |                                 0.0016 |                                      0.0011 |                                 0.2365 |                                -0.6822 |                                34.3811 |                                3.5744 |                               -0.0032 |                              0.0011 |                                 0.0017 |                                      0.0012 |                                 0.2605 |                                -0.7181 |                                37.8164 |                                4.1179 |                               -0.0034 |                              0.0012 |                                 0.0019 |                                      0.0013 |                                 0.2843 |                                -0.7504 |                                41.2064 |                                4.6899 |                               -0.0036 |                              0.0013 |                                 0.002  |                                      0.0014 |                                 0.3077 |                                -0.7791 |                                44.5349 |                                5.2878 |                               -0.0038 |                              0.0014 |                                 0.0022 |                                      0.0015 |                                 0.3306 |                                -0.8047 |                                47.789  |                                5.9093 |                               -0.0039 |                              0.0015 |                                 0.0023 |                                      0.0016 |                                 0.353  |                                -0.8271 |                                50.959  |                                6.5518 |                               -0.004  |                              0.0016 |                                 0.0025 |                                      0.0017 |                                 0.3749 |                                -0.8467 |                                54.0375 |                                7.2132 |                               -0.0042 |                              0.0017 |                                 0.0026 |                                      0.0018 |                                 0.3962 |                                -0.8637 |                                57.0192 |                                7.8912 |                               -0.0043 |                              0.0018 |                                 0.0028 |                                      0.0019 |                                 0.4168 |                                -0.8783 |                                59.9005 |                                8.5841 |                               -0.0044 |                              0.0019 |
|            330 |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0.0001 |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                -0.0002 |                                 0.0026 |                                0.0001 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0001 |                                -0.0013 |                                 0.0208 |                                0.0006 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0006 |                                -0.0048 |                                 0.0908 |                                0.0029 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0017 |                                -0.0126 |                                 0.272  |                                0.01   |                               -0.0001 |                              0      |                                 0      |                                      0      |                                 0.0039 |                                -0.0262 |                                 0.6336 |                                0.0261 |                               -0.0001 |                              0      |                                 0      |                                      0      |                                 0.0077 |                                -0.0462 |                                 1.2392 |                                0.0567 |                               -0.0002 |                              0      |                                 0.0001 |                                      0.0001 |                                 0.0133 |                                -0.0725 |                                 2.1352 |                                0.1074 |                               -0.0003 |                              0.0001 |                                 0.0001 |                                      0.0001 |                                 0.0209 |                                -0.1044 |                                 3.3466 |                                0.1836 |                               -0.0005 |                              0.0001 |                                 0.0002 |                                      0.0001 |                                 0.0305 |                                -0.1408 |                                 4.8784 |                                0.2898 |                               -0.0007 |                              0.0001 |                                 0.0003 |                                      0.0002 |                                 0.0421 |                                -0.1805 |                                 6.7188 |                                0.4298 |                               -0.0009 |                              0.0002 |                                 0.0003 |                                      0.0002 |                                 0.0555 |                                -0.2223 |                                 8.8444 |                                0.6061 |                               -0.0011 |                              0.0002 |                                 0.0004 |                                      0.0003 |                                 0.0705 |                                -0.2651 |                                11.2241 |                                0.8202 |                               -0.0013 |                              0.0003 |                                 0.0005 |                                      0.0004 |                                 0.0869 |                                -0.308  |                                13.8229 |                                1.073  |                               -0.0015 |                              0.0004 |                                 0.0006 |                                      0.0004 |                                 0.1046 |                                -0.3502 |                                16.6046 |                                1.3645 |                               -0.0017 |                              0.0004 |                                 0.0008 |                                      0.0005 |                                 0.1232 |                                -0.3912 |                                19.5338 |                                1.694  |                               -0.0019 |                              0.0005 |                                 0.0009 |                                      0.0006 |                                 0.1425 |                                -0.4305 |                                22.5768 |                                2.0606 |                               -0.0022 |                              0.0006 |                                 0.001  |                                      0.0007 |                                 0.1625 |                                -0.4679 |                                25.7029 |                                2.4626 |                               -0.0024 |                              0.0007 |                                 0.0011 |                                      0.0008 |                                 0.1828 |                                -0.5031 |                                28.8844 |                                2.8986 |                               -0.0025 |                              0.0008 |                                 0.0012 |                                      0.0008 |                                 0.2034 |                                -0.536  |                                32.0968 |                                3.3667 |                               -0.0027 |                              0.0008 |                                 0.0014 |                                      0.0009 |                                 0.2242 |                                -0.5665 |                                35.3188 |                                3.8649 |                               -0.0029 |                              0.0009 |                                 0.0015 |                                      0.001  |                                 0.2449 |                                -0.5947 |                                38.532  |                                4.3913 |                               -0.0031 |                              0.001  |                                 0.0016 |                                      0.0011 |                                 0.2655 |                                -0.6206 |                                41.7208 |                                4.9438 |                               -0.0032 |                              0.0011 |                                 0.0017 |                                      0.0012 |                                 0.2859 |                                -0.6443 |                                44.8721 |                                5.5206 |                               -0.0033 |                              0.0012 |                                 0.0019 |                                      0.0013 |                                 0.3061 |                                -0.6658 |                                47.975  |                                6.1196 |                               -0.0035 |                              0.0013 |                                 0.002  |                                      0.0014 |                                 0.326  |                                -0.6852 |                                51.0208 |                                6.7391 |                               -0.0036 |                              0.0014 |
|            335 |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0      |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                 0      |                                 0.0004 |                                0      |                                0      |                              0      |                                 0      |                                      0      |                                 0      |                                -0.0002 |                                 0.0042 |                                0.0001 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0001 |                                -0.0012 |                                 0.0238 |                                0.0007 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0005 |                                -0.0037 |                                 0.086  |                                0.0029 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0013 |                                -0.0089 |                                 0.2319 |                                0.0089 |                                0      |                              0      |                                 0      |                                      0      |                                 0.0029 |                                -0.0176 |                                 0.5098 |                                0.0216 |                               -0.0001 |                              0      |                                 0      |                                      0      |                                 0.0056 |                                -0.0304 |                                 0.9665 |                                0.0451 |                               -0.0002 |                              0      |                                 0.0001 |                                      0      |                                 0.0095 |                                -0.0474 |                                 1.6406 |                                0.0835 |                               -0.0002 |                              0      |                                 0.0001 |                                      0.0001 |                                 0.0148 |                                -0.0684 |                                 2.5584 |                                0.1411 |                               -0.0004 |                              0.0001 |                                 0.0001 |                                      0.0001 |                                 0.0217 |                                -0.0929 |                                 3.7335 |                                0.2217 |                               -0.0005 |                              0.0001 |                                 0.0002 |                                      0.0001 |                                 0.03   |                                -0.1202 |                                 5.1674 |                                0.3287 |                               -0.0006 |                              0.0001 |                                 0.0002 |                                      0.0001 |                                 0.0399 |                                -0.1498 |                                 6.8519 |                                0.4648 |                               -0.0008 |                              0.0001 |                                 0.0003 |                                      0.0002 |                                 0.0511 |                                -0.1808 |                                 8.7717 |                                0.6321 |                               -0.0009 |                              0.0002 |                                 0.0004 |                                      0.0002 |                                 0.0636 |                                -0.2128 |                                10.9061 |                                0.8319 |                               -0.0011 |                              0.0002 |                                 0.0004 |                                      0.0003 |                                 0.0773 |                                -0.2451 |                                13.2316 |                                1.0652 |                               -0.0013 |                              0.0003 |                                 0.0005 |                                      0.0003 |                                 0.092  |                                -0.2773 |                                15.7231 |                                1.3321 |                               -0.0015 |                              0.0003 |                                 0.0006 |                                      0.0004 |                                 0.1075 |                                -0.309  |                                18.3554 |                                1.6326 |                               -0.0016 |                              0.0004 |                                 0.0007 |                                      0.0005 |                                 0.1237 |                                -0.3398 |                                21.104  |                                1.966  |                               -0.0018 |                              0.0005 |                                 0.0008 |                                      0.0005 |                                 0.1405 |                                -0.3696 |                                23.9454 |                                2.3317 |                               -0.002  |                              0.0005 |                                 0.0009 |                                      0.0006 |                                 0.1578 |                                -0.3982 |                                26.858  |                                2.7284 |                               -0.0022 |                              0.0006 |                                 0.001  |                                      0.0007 |                                 0.1755 |                                -0.4254 |                                29.8219 |                                3.1551 |                               -0.0023 |                              0.0007 |                                 0.0011 |                                      0.0007 |                                 0.1933 |                                -0.4511 |                                32.8191 |                                3.6104 |                               -0.0025 |                              0.0007 |                                 0.0012 |                                      0.0008 |                                 0.2113 |                                -0.4753 |                                35.8336 |                                4.0928 |                               -0.0026 |                              0.0008 |                                 0.0013 |                                      0.0009 |                                 0.2294 |                                -0.498  |                                38.8513 |                                4.6009 |                               -0.0027 |                              0.0009 |                                 0.0014 |                                      0.0009 |                                 0.2475 |                                -0.5192 |                                41.8597 |                                5.1332 |                               -0.0029 |                              0.0009 |

---

## get_gamma
Calculate the gamma of an option based on the Black Scholes Model: how much the delta changes for a 1.00 change in the price of the underlying asset.

The gamma is the rate of change of the delta with respect to the price of the underlying asset, the second derivative of the option value with respect to that price.

The formula for the gamma in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
\Gamma = \frac{\exp\left(-q \cdot t\right) \cdot \phi(d_{1})}{S \cdot \sigma \cdot \sqrt{t}}
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and $$\phi$$ is the standard normal probability density.

The Gamma can be interpreted as follows:

- If Gamma is high, it indicates that the option's Delta is highly sensitive to changes in the underlying asset's price. The option's Delta will change more significantly with small movements in the stock price.
- If Gamma is low, it suggests that the option's Delta is relatively insensitive to changes in the underlying asset's price. The option's Delta changes more gradually with movements in the stock price.

The gamma of a call option and a put option are equal.

Gamma is largest for at-the-money options close to expiry, which is where a delta hedge needs the most frequent rebalancing and where a short option position can lose money fastest on a sharp move. Because it is per $1 move in the underlying, it is not comparable across stocks with different prices; dollar gamma (Gamma x S^2 / 100, the change in the dollar delta for a 1% move) puts it on a scale that can be added up across underlyings.

**Also known as:** option convexity.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the gamma values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["PFE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_gamma(
    strike_price_range=0.2, strike_step_size=1
).loc["PFE", ["2026-01-07", "2026-01-14", "2026-01-28"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-28 |
|---------------:|-------------:|-------------:|-------------:|
|             19 |       0      |       0      |       0.0002 |
|             20 |       0      |       0      |       0.0022 |
|             21 |       0      |       0.0012 |       0.0135 |
|             22 |       0.0012 |       0.0165 |       0.0502 |
|             23 |       0.0395 |       0.0929 |       0.1195 |
|             24 |       0.2623 |       0.24   |       0.1926 |
|             25 |       0.4397 |       0.3115 |       0.22   |
|             26 |       0.2178 |       0.2197 |       0.1852 |
|             27 |       0.0366 |       0.0902 |       0.119  |
|             28 |       0.0023 |       0.0229 |       0.06   |

---

## get_dual_gamma
Calculate the dual gamma of an option based on the Black Scholes Model: how much the dual delta changes for a 1.00 change in the strike price.

The dual gamma is the second derivative of an option's value with respect to the strike price, i.e. the rate of change of the dual delta as the strike price changes. It is the strike-space counterpart of gamma and describes the (discounted) risk-neutral probability density of the underlying finishing at the strike.

The formula for the dual gamma in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Dual Gamma} = \frac{\exp\left(-r \cdot t\right) \cdot \phi(d_{2})}{K \cdot \sigma \cdot \sqrt{t}}
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and $$\phi$$ is the standard normal probability density. Note that Dual Gamma is a second derivative with respect to the strike price, so it is the strike and not the stock price that appears in the denominator.

The dual gamma of a call option and a put option are equal.

The dual gamma is a density per unit of strike, discounted: it is the lognormal density at the strike under the one volatility the option is priced with. Its shape across strikes therefore reflects that volatility and not the market's own distribution. It is largest near the money and for short expiries, so the change across strikes shows where that single-volatility density is concentrated.

**Also known as:** strike gamma.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the dual gamma values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["T"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_dual_gamma(
    strike_price_range=0.2, strike_step_size=1
).loc["T", ["2026-01-07", "2026-01-14", "2026-01-28"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-28 |
|---------------:|-------------:|-------------:|-------------:|
|             19 |       0      |       0      |       0      |
|             20 |       0      |       0      |       0.0007 |
|             21 |       0      |       0.0003 |       0.0081 |
|             22 |       0.0003 |       0.009  |       0.0446 |
|             23 |       0.0255 |       0.0866 |       0.1339 |
|             24 |       0.2943 |       0.2845 |       0.2348 |
|             25 |       0.5059 |       0.3613 |       0.2564 |
|             26 |       0.1614 |       0.198  |       0.1841 |
|             27 |       0.0115 |       0.0514 |       0.0911 |
|             28 |       0.0002 |       0.0069 |       0.0324 |

---

## get_vanna
Calculate the vanna of an option based on the Black Scholes Model: how much the delta changes for a 1.00 change in the volatility, or equally the vega for a 1.00 change in the price of the underlying asset.

The vanna is the rate of change of the vega with respect to the price of the underlying asset, or equally of the delta with respect to the volatility.

The formula for the vanna in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Vanna} = -\exp\left(-q \cdot t\right) \cdot \phi(d_{1}) \cdot \left(\frac{d_{2}}{\sigma}\right)
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and $$\phi$$ is the standard normal probability density.

The vanna is a cross-derivative: it says how the delta moves when the volatility changes, and equally how the vega moves when the stock price changes. It is the same for a call and a put, positive for strikes above the forward price ($$d_{2}$$ below 0) and negative below it. When volatility rises, the delta of an out-of-the-money call therefore rises towards 0.5 and the delta of an out-of-the-money put falls towards -0.5, so a delta hedge set at one volatility is off once the volatility moves.

**Also known as:** DdeltaDvol, DvegaDspot.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the vanna values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["DIS"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_vanna(
    strike_price_range=0.15, strike_step_size=2, expiration_time_range=91
).loc["DIS", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|             96 |      -0.3178 |      -0.595  |      -0.6673 |
|             98 |      -0.4447 |      -0.6644 |      -0.6908 |
|            100 |      -0.5731 |      -0.706  |      -0.6877 |
|            102 |      -0.6795 |      -0.7114 |      -0.6556 |
|            104 |      -0.7374 |      -0.675  |      -0.5939 |
|            106 |      -0.7247 |      -0.5955 |      -0.504  |
|            108 |      -0.6296 |      -0.4753 |      -0.3894 |
|            110 |      -0.4551 |      -0.3213 |      -0.2548 |
|            112 |      -0.2189 |      -0.1429 |      -0.1063 |
|            114 |       0.0498 |       0.048  |       0.0496 |
|            116 |       0.3173 |       0.2394 |       0.2062 |
|            118 |       0.5519 |       0.4197 |       0.3572 |
|            120 |       0.7301 |       0.5791 |       0.497  |
|            122 |       0.8397 |       0.7105 |       0.621  |
|            124 |       0.8799 |       0.8093 |       0.726  |
|            126 |       0.8593 |       0.874  |       0.8097 |
|            128 |       0.7923 |       0.9056 |       0.8714 |

---

## get_charm
Calculate the charm of an option based on the Black Scholes Model: how much the delta changes as time passes, the delta decay.

The charm, or delta decay, is the rate of change of the delta as time passes.

The formula for the charm in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Call Charm} = q \cdot \exp\left(-q \cdot t\right) \cdot N(d_{1}) - \frac{\exp\left(-q \cdot t\right) \cdot \phi(d_{1}) \cdot \left(2 \cdot (r - q) \cdot t - d_{2} \cdot \sigma \cdot \sqrt{t}\right)}{2 \cdot t \cdot \sigma \cdot \sqrt{t}}
$$

$$
\text{Put Charm} = -q \cdot \exp\left(-q \cdot t\right) \cdot N(-d_{1}) - \frac{\exp\left(-q \cdot t\right) \cdot \phi(d_{1}) \cdot \left(2 \cdot (r - q) \cdot t - d_{2} \cdot \sigma \cdot \sqrt{t}\right)}{2 \cdot t \cdot \sigma \cdot \sqrt{t}}
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years, $$\phi$$ is the standard normal probability density and N the cumulative standard normal distribution.

Charm is the drift of the delta from the passing of time alone, per year (divide it by 365 for a day), so it shows how much a delta hedge has to be adjusted over a weekend without the stock moving. As expiration approaches, the delta of an in-the-money option moves towards 1 for a call (-1 for a put) and that of an out-of-the-money option towards 0. Without a dividend yield the charm is therefore roughly positive for an in-the-money call and an out-of-the-money put, and negative for an out-of-the-money call and an in-the-money put.

**Also known as:** delta decay, delta bleed, DdeltaDtime.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>put_option (bool, optional):</u> Whether to calculate the put option charm. Defaults to False which means
it will calculate the call option charm.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the charm values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- Charm is the derivative with respect to calendar time elapsed, in the same direction as Theta, but it is
reported per year rather than per day. Divide by 365 for delta decay per calendar day. Color follows the
same per-year convention.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["HD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_charm(
    strike_price_range=0.15, strike_step_size=5
).loc["HD", ["2026-01-07", "2026-01-14", "2026-01-28"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-28 |
|---------------:|-------------:|-------------:|-------------:|
|            290 |       0.0264 |       0.0405 |       0.1977 |
|            295 |       0.0268 |       0.076  |       0.332  |
|            300 |       0.0307 |       0.1726 |       0.5239 |
|            305 |       0.057  |       0.3914 |       0.7663 |
|            310 |       0.1843 |       0.8006 |       1.0315 |
|            315 |       0.6286 |       1.4229 |       1.2704 |
|            320 |       1.7336 |       2.1641 |       1.4208 |
|            325 |       3.6153 |       2.7782 |       1.4233 |
|            330 |       5.5281 |       2.9352 |       1.2406 |
|            335 |       5.8384 |       2.3897 |       0.8727 |
|            340 |       3.3616 |       1.1521 |       0.3608 |
|            345 |      -1.0896 |      -0.4685 |      -0.2214 |
|            350 |      -5.0641 |      -1.9984 |      -0.7863 |
|            355 |      -6.6128 |      -3.0258 |      -1.2543 |
|            360 |      -5.729  |      -3.3722 |      -1.5714 |
|            365 |      -3.7544 |      -3.1181 |      -1.7176 |
|            370 |      -1.9575 |      -2.5022 |      -1.7048 |
|            375 |      -0.8345 |      -1.7834 |      -1.5678 |
|            380 |      -0.2961 |      -1.1451 |      -1.352  |
|            385 |      -0.0886 |      -0.6688 |      -1.1021 |
|            390 |      -0.0226 |      -0.358  |      -0.8539 |

---

## get_vomma
Calculate the vomma of an option based on the Black Scholes Model: how much the vega changes for a 1.00 change in the volatility, the convexity of the option value in the volatility.

The vomma, or volga, is the rate of change of the vega with respect to the volatility of the underlying asset, the convexity of the option value in the volatility.

The formula for the vomma in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Vomma} = \frac{S \cdot \exp\left(-q \cdot t\right) \cdot \phi(d_{1}) \cdot \sqrt{t} \cdot (d_{1} \cdot d_{2})}{\sigma}
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and $$\phi$$ is the standard normal probability density.

The vomma is the same for a call and a put. It is close to zero at the money and positive for options away from the money, where $$d_{1}$$ and $$d_{2}$$ have the same sign: their vega grows as volatility rises, so a long position in them gains more from a rise in volatility than it loses from an equal fall. It is per 1.00 of volatility, where the vega is per percentage point.

**Also known as:** volga, vega convexity.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the vomma values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["UNH"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_vomma(
    strike_price_range=0.15, strike_step_size=5, expiration_time_range=91
).loc["UNH", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            280 |      51.2097 |      52.1616 |      47.8182 |
|            285 |      47.8381 |      45.2178 |      40.3535 |
|            290 |      42.7853 |      37.8675 |      32.9635 |
|            295 |      36.4289 |      30.4352 |      25.8688 |
|            300 |      29.2674 |      23.2408 |      19.2724 |
|            305 |      21.8715 |      16.5838 |      13.3537 |
|            310 |      14.8278 |      10.7301 |       8.2647 |
|            315 |       8.6846 |       5.9013 |       4.1267 |
|            320 |       3.9039 |       2.2678 |       1.0291 |
|            325 |       0.8251 |      -0.0552 |      -0.9709 |
|            330 |      -0.3565 |      -1.0091 |      -1.8476 |
|            335 |       0.4045 |      -0.5891 |      -1.6048 |
|            340 |       3.0113 |       1.1589 |      -0.2734 |
|            345 |       7.245  |       4.1456 |       2.0917 |
|            350 |      12.7927 |       8.2446 |       5.4153 |
|            355 |      19.2798 |      13.3011 |       9.6054 |
|            360 |      26.3039 |      19.1402 |      14.5571 |
|            365 |      33.4654 |      25.575  |      20.1562 |
|            370 |      40.3941 |      32.4143 |      26.2832 |
|            375 |      46.7696 |      39.4695 |      32.8159 |

---

## get_vera
Calculate the vera of an option based on the Black Scholes Model: how much the rho changes for a 1.00 change in the volatility.

The vera, or rhova, is the rate of change of the rho with respect to the volatility.

The formula for the vera in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Vera} = -K \cdot t \cdot \exp\left(-r \cdot t\right) \cdot \phi(d_{2}) \cdot \left(\frac{d_{1}}{\sigma}\right)
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and $$\phi$$ is the standard normal probability density.

The vera is the same for a call and a put: negative when $$d_{1}$$ is positive, roughly for strikes below the forward price, and positive above it. A negative vera lowers the rho as volatility rises, so the positive rho of a call shrinks while the negative rho of a put grows in size; a positive vera does the opposite. It is per 1.00 of volatility and per 1.00 of the rate, as the rho is.

**Also known as:** rhova, DrhoDvol.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the vera values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- Vera is reported unscaled, per 1.00 of volatility and per 1.00 of the risk free rate, matching Rho.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["LLY"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_vera(
    strike_price_range=0.15, strike_step_size=20, expiration_time_range=181
).loc["LLY", ["2026-01-30", "2026-03-31", "2026-06-29"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-31 |   2026-06-29 |
|---------------:|-------------:|-------------:|-------------:|
|            920 |     -45.0096 |    -157.215  |    -295.291  |
|            940 |     -50.1022 |    -152.342  |    -280.248  |
|            960 |     -52.6538 |    -143.623  |    -261.571  |
|            980 |     -52.0109 |    -131.27   |    -239.609  |
|           1000 |     -47.8614 |    -115.641  |    -214.763  |
|           1020 |     -40.299  |     -97.212  |    -187.471  |
|           1040 |     -29.8143 |     -76.5443 |    -158.19   |
|           1060 |     -17.2215 |     -54.2545 |    -127.386  |
|           1080 |      -3.5354 |     -30.9812 |     -95.5234 |
|           1100 |      10.1711 |      -7.3547 |     -63.0518 |
|           1120 |      22.9037 |      16.0281 |     -30.3999 |
|           1140 |      33.8555 |      38.6251 |       2.0327 |
|           1160 |      42.4735 |      59.9646 |      33.8803 |
|           1180 |      48.481  |      79.6557 |      64.8152 |
|           1200 |      51.8615 |      97.3928 |      94.55   |
|           1220 |      52.8126 |     112.957  |     122.838  |

---

## get_veta
Calculate the veta of an option based on the Black Scholes Model: how much the vega changes as time passes.

The veta is the rate of change of the vega as time passes.

The formula for the veta in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Veta} = \frac{S \cdot \exp\left(-q \cdot t\right) \cdot \phi(d_{1}) \cdot \sqrt{t} \cdot \left(q + \frac{(r - q) \cdot d_{1}}{\sigma \cdot \sqrt{t}} - \frac{1 + d_{1} \cdot d_{2}}{2 \cdot t}\right)}{100 \cdot 365}
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and $$\phi$$ is the standard normal probability density.

The veta is the change in the vega, per percentage point of volatility, for each calendar day that passes, and is the same for a call and a put. It is usually negative: as expiration approaches the vega shrinks, fastest for options near the money. A positive veta, which occurs for long-dated options of a highly volatile stock near the money, means the vega grows as time passes.

**Also known as:** vega decay, DvegaDtime.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the veta values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- This expression equals dVega/dt, the change in Vega as calendar time passes (the negative of the derivative
with respect to the remaining time to maturity t), and is used as is, without a change of sign. Veta thus,
like Theta, Charm and Color, measures the change per unit of time that passes: an option close to the money
loses Vega as expiry approaches, so its Veta is typically negative.
- The mathematical result of veta is divided by 100 times the number of days per year to express it as the
change in Vega (per percentage point of volatility) per calendar day.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AZO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_veta(
    strike_price_range=0.1, strike_step_size=50
).loc["AZO", ["2026-01-07", "2026-01-14", "2026-01-28"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-28 |
|---------------:|-------------:|-------------:|-------------:|
|           3050 |      -0.0051 |      -0.0325 |      -0.0541 |
|           3100 |      -0.0189 |      -0.0561 |      -0.0651 |
|           3150 |      -0.051  |      -0.0816 |      -0.0722 |
|           3200 |      -0.1    |      -0.1011 |      -0.0746 |
|           3250 |      -0.1436 |      -0.1082 |      -0.0728 |
|           3300 |      -0.1551 |      -0.1037 |      -0.0692 |
|           3350 |      -0.1403 |      -0.096  |      -0.0664 |
|           3400 |      -0.1344 |      -0.0946 |      -0.0665 |
|           3450 |      -0.1525 |      -0.1026 |      -0.0701 |
|           3500 |      -0.1688 |      -0.1146 |      -0.0762 |
|           3550 |      -0.154  |      -0.1213 |      -0.0826 |
|           3600 |      -0.1108 |      -0.1163 |      -0.0869 |
|           3650 |      -0.063  |      -0.0994 |      -0.0875 |
|           3700 |      -0.0288 |      -0.0759 |      -0.0835 |

---

## get_partial_derivative
Calculate the partial derivative of an option based on the Black Scholes Model: how fast the dual delta changes with the strike price, the second derivative of the option value with respect to the strike price.

The partial derivative is the dual gamma written out in full: the second derivative of an option's value with respect to the strike price, the rate at which the dual delta changes with the strike, which gives the same values as the dual gamma.

The formula for the partial derivative in the Black-Scholes model is as follows:

$$
\text{Partial Derivative} = \exp\left(-r \cdot t\right) \cdot \left(\frac{1}{K}\right) \cdot \left(\frac{1}{\sqrt{2 \cdot \pi \cdot \sigma^{2} \cdot t}}\right) \cdot \exp\left(-\left(\frac{1}{2 \cdot \sigma^{2} \cdot t}\right) \cdot \left(\ln\left(\frac{K}{S}\right) - \left((r - q) - \left(0.5 \cdot \sigma^{2}\right)\right) \cdot t\right)^{2}\right)
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility and t is the time to expiration in years. This expression is algebraically identical to $$\frac{\exp\left(-r \cdot t\right) \cdot \phi(d_{2})}{K \cdot \sigma \cdot \sqrt{t}}$$, i.e. to the Dual Gamma, since both are the second derivative of the option price with respect to the strike price.

The partial derivative uses a single, flat assumed volatility (the same value at every strike price) rather than the market's actual implied volatility smile. It is therefore not the Breeden-Litzenberger risk-neutral density: with a flat volatility input the second derivative can only ever recover a lognormal density, regardless of what the real market smile looks like, so it does not show the density the market implies. The market-implied (smile-consistent) risk-neutral density applies this same second-derivative relationship to a volatility surface calibrated to real market option prices instead.

**Also known as:** lognormal risk-neutral density.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Breeden, D.T. and Litzenberger, R.H. (1978). "Prices of State-Contingent Claims Implicit in Option Prices." The Journal of Business, 51(4), 621-651.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the partial derivative values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- Related measures: `get_dual_gamma`, `get_risk_neutral_density`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BAC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_partial_derivative(
    strike_price_range=0.2, strike_step_size=1
).loc["BAC", ["2026-01-07", "2026-01-14", "2026-01-28"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-28 |
|---------------:|-------------:|-------------:|-------------:|
|             44 |       0      |       0      |       0.0014 |
|             45 |       0      |       0.0001 |       0.0032 |
|             46 |       0      |       0.0005 |       0.0066 |
|             47 |       0      |       0.0019 |       0.0124 |
|             48 |       0.0003 |       0.0056 |       0.0213 |
|             49 |       0.0017 |       0.014  |       0.0333 |
|             50 |       0.008  |       0.0296 |       0.0478 |
|             51 |       0.0269 |       0.0536 |       0.0635 |
|             52 |       0.0665 |       0.0833 |       0.0783 |
|             53 |       0.1241 |       0.1125 |       0.09   |
|             54 |       0.1768 |       0.1328 |       0.0967 |
|             55 |       0.1955 |       0.1382 |       0.0975 |
|             56 |       0.17   |       0.1275 |       0.0927 |
|             57 |       0.1178 |       0.105  |       0.0832 |
|             58 |       0.0657 |       0.0776 |       0.0708 |
|             59 |       0.0299 |       0.0518 |       0.0573 |
|             60 |       0.0112 |       0.0314 |       0.0441 |
|             61 |       0.0035 |       0.0173 |       0.0325 |
|             62 |       0.0009 |       0.0088 |       0.0229 |
|             63 |       0.0002 |       0.0041 |       0.0155 |
|             64 |       0      |       0.0018 |       0.0101 |
|             65 |       0      |       0.0007 |       0.0063 |

---

## collect_third_order_greeks
Calculate the third order Greeks of an option based on the Black Scholes Model: how the second order Greeks themselves respond to the price of the underlying asset, the volatility and time.

The Greeks are the sensitivities of an option's value to the inputs of its pricing model, most of them named after Greek letters. Traders use them to measure and hedge the risks of an option position: how much it gains or loses when the stock moves, when volatility changes, as time passes or when rates and dividends change. Here they follow from the Black-Scholes model for European-style options, with a continuously compounded risk free rate and dividend yield.

The third order Greeks measure how the second order Greeks change in turn with the price of the underlying asset, the volatility and time:

- Speed: the rate of change in Gamma with respect to changes in the underlying price.
- Zomma: the rate of change of gamma with respect to changes in volatility.
- Color: also referred to as gamma decay or DgammaDtime, the rate of change of gamma over the passage of time.
- Ultima: the sensitivity of the option vomma with respect to change in volatility.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the third order greeks values containing the tickers and strike prices as the index and the
time to expiration and greeks as the columns.

**Notes:**

- By default the stock price (the traded close), risk free rate, dividend yield and volatility of the most
recent date are used; changing the start date prices the option as of that date instead. The volatility is
the annualized standard deviation of the daily returns over the year before that date (252 returns, or 365
for a ticker that trades every day) and the dividend yield the dividends of the 365 days up to that date
relative to its close, so an earlier start date only uses what was known on that date.
- The exception is a date in the first year of the price history: without a full year before it, the
volatility is taken over the returns there are (from 21 on) and the dividend yield is that of the first
date that has one or, when no date has a full year before it, that of the latest calendar year in the
data. A warning then names the inputs used; set the Toolkit's `start_date` a year or more before the
pricing date to avoid this.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["MU", "AMZN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.options.collect_third_order_greeks().loc["MU"]
```

Which returns:

|   Strike Price |   (Period('2026-01-01', 'D'), 'Speed') |   (Period('2026-01-01', 'D'), 'Zomma') |   (Period('2026-01-01', 'D'), 'Color') |   (Period('2026-01-01', 'D'), 'Ultima') |   (Period('2026-01-02', 'D'), 'Speed') |   (Period('2026-01-02', 'D'), 'Zomma') |   (Period('2026-01-02', 'D'), 'Color') |   (Period('2026-01-02', 'D'), 'Ultima') |   (Period('2026-01-03', 'D'), 'Speed') |   (Period('2026-01-03', 'D'), 'Zomma') |   (Period('2026-01-03', 'D'), 'Color') |   (Period('2026-01-03', 'D'), 'Ultima') |   (Period('2026-01-04', 'D'), 'Speed') |   (Period('2026-01-04', 'D'), 'Zomma') |   (Period('2026-01-04', 'D'), 'Color') |   (Period('2026-01-04', 'D'), 'Ultima') |   (Period('2026-01-05', 'D'), 'Speed') |   (Period('2026-01-05', 'D'), 'Zomma') |   (Period('2026-01-05', 'D'), 'Color') |   (Period('2026-01-05', 'D'), 'Ultima') |   (Period('2026-01-06', 'D'), 'Speed') |   (Period('2026-01-06', 'D'), 'Zomma') |   (Period('2026-01-06', 'D'), 'Color') |   (Period('2026-01-06', 'D'), 'Ultima') |   (Period('2026-01-07', 'D'), 'Speed') |   (Period('2026-01-07', 'D'), 'Zomma') |   (Period('2026-01-07', 'D'), 'Color') |   (Period('2026-01-07', 'D'), 'Ultima') |   (Period('2026-01-08', 'D'), 'Speed') |   (Period('2026-01-08', 'D'), 'Zomma') |   (Period('2026-01-08', 'D'), 'Color') |   (Period('2026-01-08', 'D'), 'Ultima') |   (Period('2026-01-09', 'D'), 'Speed') |   (Period('2026-01-09', 'D'), 'Zomma') |   (Period('2026-01-09', 'D'), 'Color') |   (Period('2026-01-09', 'D'), 'Ultima') |   (Period('2026-01-10', 'D'), 'Speed') |   (Period('2026-01-10', 'D'), 'Zomma') |   (Period('2026-01-10', 'D'), 'Color') |   (Period('2026-01-10', 'D'), 'Ultima') |   (Period('2026-01-11', 'D'), 'Speed') |   (Period('2026-01-11', 'D'), 'Zomma') |   (Period('2026-01-11', 'D'), 'Color') |   (Period('2026-01-11', 'D'), 'Ultima') |   (Period('2026-01-12', 'D'), 'Speed') |   (Period('2026-01-12', 'D'), 'Zomma') |   (Period('2026-01-12', 'D'), 'Color') |   (Period('2026-01-12', 'D'), 'Ultima') |   (Period('2026-01-13', 'D'), 'Speed') |   (Period('2026-01-13', 'D'), 'Zomma') |   (Period('2026-01-13', 'D'), 'Color') |   (Period('2026-01-13', 'D'), 'Ultima') |   (Period('2026-01-14', 'D'), 'Speed') |   (Period('2026-01-14', 'D'), 'Zomma') |   (Period('2026-01-14', 'D'), 'Color') |   (Period('2026-01-14', 'D'), 'Ultima') |   (Period('2026-01-15', 'D'), 'Speed') |   (Period('2026-01-15', 'D'), 'Zomma') |   (Period('2026-01-15', 'D'), 'Color') |   (Period('2026-01-15', 'D'), 'Ultima') |   (Period('2026-01-16', 'D'), 'Speed') |   (Period('2026-01-16', 'D'), 'Zomma') |   (Period('2026-01-16', 'D'), 'Color') |   (Period('2026-01-16', 'D'), 'Ultima') |   (Period('2026-01-17', 'D'), 'Speed') |   (Period('2026-01-17', 'D'), 'Zomma') |   (Period('2026-01-17', 'D'), 'Color') |   (Period('2026-01-17', 'D'), 'Ultima') |   (Period('2026-01-18', 'D'), 'Speed') |   (Period('2026-01-18', 'D'), 'Zomma') |   (Period('2026-01-18', 'D'), 'Color') |   (Period('2026-01-18', 'D'), 'Ultima') |   (Period('2026-01-19', 'D'), 'Speed') |   (Period('2026-01-19', 'D'), 'Zomma') |   (Period('2026-01-19', 'D'), 'Color') |   (Period('2026-01-19', 'D'), 'Ultima') |   (Period('2026-01-20', 'D'), 'Speed') |   (Period('2026-01-20', 'D'), 'Zomma') |   (Period('2026-01-20', 'D'), 'Color') |   (Period('2026-01-20', 'D'), 'Ultima') |   (Period('2026-01-21', 'D'), 'Speed') |   (Period('2026-01-21', 'D'), 'Zomma') |   (Period('2026-01-21', 'D'), 'Color') |   (Period('2026-01-21', 'D'), 'Ultima') |   (Period('2026-01-22', 'D'), 'Speed') |   (Period('2026-01-22', 'D'), 'Zomma') |   (Period('2026-01-22', 'D'), 'Color') |   (Period('2026-01-22', 'D'), 'Ultima') |   (Period('2026-01-23', 'D'), 'Speed') |   (Period('2026-01-23', 'D'), 'Zomma') |   (Period('2026-01-23', 'D'), 'Color') |   (Period('2026-01-23', 'D'), 'Ultima') |   (Period('2026-01-24', 'D'), 'Speed') |   (Period('2026-01-24', 'D'), 'Zomma') |   (Period('2026-01-24', 'D'), 'Color') |   (Period('2026-01-24', 'D'), 'Ultima') |   (Period('2026-01-25', 'D'), 'Speed') |   (Period('2026-01-25', 'D'), 'Zomma') |   (Period('2026-01-25', 'D'), 'Color') |   (Period('2026-01-25', 'D'), 'Ultima') |   (Period('2026-01-26', 'D'), 'Speed') |   (Period('2026-01-26', 'D'), 'Zomma') |   (Period('2026-01-26', 'D'), 'Color') |   (Period('2026-01-26', 'D'), 'Ultima') |   (Period('2026-01-27', 'D'), 'Speed') |   (Period('2026-01-27', 'D'), 'Zomma') |   (Period('2026-01-27', 'D'), 'Color') |   (Period('2026-01-27', 'D'), 'Ultima') |   (Period('2026-01-28', 'D'), 'Speed') |   (Period('2026-01-28', 'D'), 'Zomma') |   (Period('2026-01-28', 'D'), 'Color') |   (Period('2026-01-28', 'D'), 'Ultima') |   (Period('2026-01-29', 'D'), 'Speed') |   (Period('2026-01-29', 'D'), 'Zomma') |   (Period('2026-01-29', 'D'), 'Color') |   (Period('2026-01-29', 'D'), 'Ultima') |
|---------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|---------------------------------------:|---------------------------------------:|---------------------------------------:|----------------------------------------:|
|            215 |                                 0      |                                 0      |                                 0      |                                  0      |                                 0      |                                 0      |                                 0      |                                  0.0002 |                                 0      |                                 0      |                                -0.0001 |                                  0.0462 |                                 0      |                                 0      |                                -0.0012 |                                  0.6517 |                                 0      |                                 0.0002 |                                -0.0046 |                                  2.8961 |                                 0      |                                 0.0005 |                                -0.01   |                                  7.3099 |                                 0      |                                 0.001  |                                -0.0163 |                                 13.4344 |                                 0      |                                 0.0016 |                                -0.0224 |                                 20.3143 |                                 0      |                                 0.0022 |                                -0.0277 |                                 27.0161 |                                 0      |                                 0.0028 |                                -0.0318 |                                 32.8626 |                                 0      |                                 0.0034 |                                -0.0346 |                                 37.4632 |                                 0      |                                 0.0039 |                                -0.0364 |                                 40.6573 |                                 0      |                                 0.0043 |                                -0.0373 |                                 42.4422 |                                 0      |                                 0.0047 |                                -0.0374 |                                 42.9098 |                                -0.0001 |                                 0.0049 |                                -0.037  |                                 42.202  |                                -0.0001 |                                 0.0052 |                                -0.0362 |                                 40.4798 |                                -0.0001 |                                 0.0053 |                                -0.0351 |                                 37.9056 |                                -0.0001 |                                 0.0054 |                                -0.0338 |                                 34.6322 |                                -0.0001 |                                 0.0055 |                                -0.0323 |                                 30.7979 |                                -0.0001 |                                 0.0055 |                                -0.0308 |                                 26.5244 |                                -0.0001 |                                 0.0055 |                                -0.0292 |                                 21.9169 |                                -0.0001 |                                 0.0055 |                                -0.0277 |                                 17.0648 |                                -0.0001 |                                 0.0054 |                                -0.0262 |                                 12.0433 |                                -0.0001 |                                 0.0053 |                                -0.0247 |                                  6.9149 |                                -0.0001 |                                 0.0052 |                                -0.0232 |                                  1.7314 |                                -0.0001 |                                 0.0051 |                                -0.0219 |                                 -3.465  |                                -0.0001 |                                 0.005  |                                -0.0205 |                                 -8.6399 |                                -0.0001 |                                 0.0049 |                                -0.0193 |                                -13.7657 |                                -0.0001 |                                 0.0048 |                                -0.0181 |                                -18.8205 |
|            220 |                                 0      |                                 0      |                                 0      |                                  0      |                                 0      |                                 0      |                                 0      |                                  0.0023 |                                 0      |                                 0      |                                -0.0007 |                                  0.2279 |                                 0      |                                 0.0002 |                                -0.0045 |                                  1.9556 |                                 0      |                                 0.0005 |                                -0.0124 |                                  6.4192 |                                 0      |                                 0.0012 |                                -0.0222 |                                 13.1727 |                                 0      |                                 0.0019 |                                -0.0315 |                                 20.7745 |                                 0      |                                 0.0028 |                                -0.0389 |                                 27.857  |                                 0      |                                 0.0035 |                                -0.0442 |                                 33.5461 |                                 0      |                                 0.0042 |                                -0.0473 |                                 37.4484 |                                -0.0001 |                                 0.0048 |                                -0.0488 |                                 39.5045 |                                -0.0001 |                                 0.0052 |                                -0.0489 |                                 39.8469 |                                -0.0001 |                                 0.0056 |                                -0.0481 |                                 38.6988 |                                -0.0001 |                                 0.0058 |                                -0.0465 |                                 36.3117 |                                -0.0001 |                                 0.006  |                                -0.0446 |                                 32.9304 |                                -0.0001 |                                 0.0061 |                                -0.0424 |                                 28.7768 |                                -0.0001 |                                 0.0061 |                                -0.04   |                                 24.0431 |                                -0.0001 |                                 0.0061 |                                -0.0376 |                                 18.8907 |                                -0.0001 |                                 0.006  |                                -0.0352 |                                 13.453  |                                -0.0001 |                                 0.0059 |                                -0.0329 |                                  7.838  |                                -0.0001 |                                 0.0058 |                                -0.0307 |                                  2.1323 |                                -0.0001 |                                 0.0057 |                                -0.0285 |                                 -3.5957 |                                -0.0001 |                                 0.0055 |                                -0.0265 |                                 -9.2924 |                                -0.0001 |                                 0.0053 |                                -0.0246 |                                -14.9166 |                                -0.0001 |                                 0.0052 |                                -0.0228 |                                -20.4368 |                                -0.0001 |                                 0.005  |                                -0.0211 |                                -25.8298 |                                -0.0001 |                                 0.0048 |                                -0.0195 |                                -31.0786 |                                -0.0001 |                                 0.0046 |                                -0.018  |                                -36.1715 |                                -0.0001 |                                 0.0044 |                                -0.0167 |                                -41.1007 |
|            225 |                                 0      |                                 0      |                                 0      |                                  0      |                                 0      |                                 0      |                                -0.0001 |                                  0.0214 |                                 0      |                                 0.0001 |                                -0.0032 |                                  0.8894 |                                 0      |                                 0.0005 |                                -0.014  |                                  4.8702 |                                 0      |                                 0.0013 |                                -0.0293 |                                 12.1181 |                                 0      |                                 0.0023 |                                -0.0439 |                                 20.5173 |                                 0      |                                 0.0034 |                                -0.0548 |                                 27.9778 |                                 0      |                                 0.0044 |                                -0.0615 |                                 33.339  |                                -0.0001 |                                 0.0051 |                                -0.0646 |                                 36.2508 |                                -0.0001 |                                 0.0058 |                                -0.065  |                                 36.839  |                                -0.0001 |                                 0.0062 |                                -0.0636 |                                 35.4428 |                                -0.0001 |                                 0.0065 |                                -0.061  |                                 32.4608 |                                -0.0001 |                                 0.0067 |                                -0.0577 |                                 28.2735 |                                -0.0001 |                                 0.0067 |                                -0.054  |                                 23.212  |                                -0.0001 |                                 0.0067 |                                -0.0502 |                                 17.5493 |                                -0.0001 |                                 0.0066 |                                -0.0464 |                                 11.5032 |                                -0.0001 |                                 0.0065 |                                -0.0427 |                                  5.2435 |                                -0.0001 |                                 0.0063 |                                -0.0392 |                                 -1.1    |                                -0.0001 |                                 0.0061 |                                -0.0359 |                                 -7.43   |                                -0.0001 |                                 0.0059 |                                -0.0328 |                                -13.6744 |                                -0.0001 |                                 0.0057 |                                -0.03   |                                -19.7812 |                                -0.0001 |                                 0.0055 |                                -0.0273 |                                -25.7141 |                                -0.0001 |                                 0.0052 |                                -0.0249 |                                -31.4482 |                                -0.0001 |                                 0.005  |                                -0.0227 |                                -36.9681 |                                -0.0001 |                                 0.0047 |                                -0.0206 |                                -42.2649 |                                -0.0001 |                                 0.0045 |                                -0.0187 |                                -47.3352 |                                -0.0001 |                                 0.0043 |                                -0.017  |                                -52.179  |                                -0.0001 |                                 0.004  |                                -0.0155 |                                -56.7994 |                                -0.0001 |                                 0.0038 |                                -0.014  |                                -61.2015 |
|            230 |                                 0      |                                 0      |                                 0      |                                  0      |                                 0      |                                 0      |                                -0.0009 |                                  0.1466 |                                 0      |                                 0.0003 |                                -0.0126 |                                  2.7617 |                                 0      |                                 0.0013 |                                -0.0367 |                                 10.0594 |                                 0      |                                 0.0027 |                                -0.0608 |                                 19.3768 |                                -0.0001 |                                 0.0041 |                                -0.0774 |                                 27.319  |                                -0.0001 |                                 0.0053 |                                -0.086  |                                 32.2265 |                                -0.0001 |                                 0.0063 |                                -0.0883 |                                 33.8626 |                                -0.0001 |                                 0.0069 |                                -0.0865 |                                 32.6687 |                                -0.0001 |                                 0.0073 |                                -0.0821 |                                 29.2873 |                                -0.0001 |                                 0.0075 |                                -0.0765 |                                 24.3399 |                                -0.0001 |                                 0.0075 |                                -0.0703 |                                 18.3477 |                                -0.0001 |                                 0.0074 |                                -0.064  |                                 11.7171 |                                -0.0001 |                                 0.0073 |                                -0.0579 |                                  4.7523 |                                -0.0001 |                                 0.007  |                                -0.0522 |                                 -2.326  |                                -0.0001 |                                 0.0068 |                                -0.0469 |                                 -9.362  |                                -0.0001 |                                 0.0064 |                                -0.042  |                                -16.2482 |                                -0.0001 |                                 0.0061 |                                -0.0376 |                                -22.9134 |                                -0.0001 |                                 0.0058 |                                -0.0336 |                                -29.3124 |                                -0.0001 |                                 0.0055 |                                -0.03   |                                -35.4191 |                                -0.0001 |                                 0.0051 |                                -0.0267 |                                -41.2206 |                                -0.0001 |                                 0.0048 |                                -0.0238 |                                -46.7137 |                                -0.0001 |                                 0.0045 |                                -0.0212 |                                -51.9017 |                                -0.0001 |                                 0.0042 |                                -0.0188 |                                -56.7925 |                                -0.0001 |                                 0.0039 |                                -0.0167 |                                -61.3966 |                                -0.0001 |                                 0.0036 |                                -0.0148 |                                -65.7265 |                                -0.0001 |                                 0.0033 |                                -0.013  |                                -69.7957 |                                -0.0001 |                                 0.0031 |                                -0.0115 |                                -73.618  |                                -0.0001 |                                 0.0028 |                                -0.0101 |                                -77.2074 |
|            235 |                                 0      |                                 0      |                                 0      |                                  0.0003 |                                 0      |                                 0.0001 |                                -0.006  |                                  0.7369 |                                 0      |                                 0.0011 |                                -0.0402 |                                  6.8209 |                                 0      |                                 0.0029 |                                -0.0824 |                                 17.1105 |                                -0.0001 |                                 0.0049 |                                -0.1103 |                                 25.8464 |                                -0.0001 |                                 0.0064 |                                -0.1216 |                                 30.285  |                                -0.0001 |                                 0.0075 |                                -0.1215 |                                 30.3906 |                                -0.0001 |                                 0.0082 |                                -0.115  |                                 27.1327 |                                -0.0001 |                                 0.0084 |                                -0.1054 |                                 21.593  |                                -0.0001 |                                 0.0084 |                                -0.0947 |                                 14.6651 |                                -0.0001 |                                 0.0083 |                                -0.0841 |                                  7.0056 |                                -0.0001 |                                 0.008  |                                -0.0741 |                                 -0.9318 |                                -0.0001 |                                 0.0076 |                                -0.0649 |                                 -8.8472 |                                -0.0001 |                                 0.0071 |                                -0.0567 |                                -16.55   |                                -0.0001 |                                 0.0067 |                                -0.0494 |                                -23.9252 |                                -0.0001 |                                 0.0062 |                                -0.043  |                                -30.9089 |                                -0.0001 |                                 0.0058 |                                -0.0373 |                                -37.4714 |                                -0.0001 |                                 0.0053 |                                -0.0324 |                                -43.6049 |                                -0.0001 |                                 0.0049 |                                -0.028  |                                -49.3159 |                                -0.0001 |                                 0.0045 |                                -0.0242 |                                -54.6196 |                                -0.0001 |                                 0.0041 |                                -0.0208 |                                -59.5361 |                                -0.0001 |                                 0.0037 |                                -0.0178 |                                -64.0882 |                                -0.0001 |                                 0.0033 |                                -0.0152 |                                -68.2999 |                                -0.0001 |                                 0.003  |                                -0.013  |                                -72.1949 |                                -0.0001 |                                 0.0027 |                                -0.0109 |                                -75.7964 |                                -0.0001 |                                 0.0023 |                                -0.0091 |                                -79.1265 |                                -0.0001 |                                 0.0021 |                                -0.0076 |                                -82.2061 |                                -0.0001 |                                 0.0018 |                                -0.0062 |                                -85.0546 |                                -0.0001 |                                 0.0015 |                                -0.0049 |                                -87.6902 |
|            240 |                                 0      |                                 0      |                                -0.0002 |                                  0.0079 |                                 0      |                                 0.0005 |                                -0.0292 |                                  2.7239 |                                 0      |                                 0.0028 |                                -0.1053 |                                 13.2964 |                                -0.0001 |                                 0.0056 |                                -0.1584 |                                 23.4961 |                                -0.0001 |                                 0.0077 |                                -0.1751 |                                 27.6952 |                                -0.0002 |                                 0.009  |                                -0.1694 |                                 26.08   |                                -0.0002 |                                 0.0095 |                                -0.1535 |                                 20.5215 |                                -0.0002 |                                 0.0096 |                                -0.1344 |                                 12.7461 |                                -0.0002 |                                 0.0093 |                                -0.1155 |                                  3.965  |                                -0.0002 |                                 0.0088 |                                -0.0982 |                                 -5.0605 |                                -0.0002 |                                 0.0082 |                                -0.083  |                                -13.8837 |                                -0.0002 |                                 0.0075 |                                -0.0698 |                                -22.2608 |                                -0.0002 |                                 0.0069 |                                -0.0586 |                                -30.0726 |                                -0.0002 |                                 0.0062 |                                -0.049  |                                -37.275  |                                -0.0002 |                                 0.0056 |                                -0.0409 |                                -43.8674 |                                -0.0002 |                                 0.005  |                                -0.034  |                                -49.8736 |                                -0.0002 |                                 0.0044 |                                -0.0281 |                                -55.3296 |                                -0.0002 |                                 0.0039 |                                -0.0232 |                                -60.2772 |                                -0.0001 |                                 0.0034 |                                -0.0189 |                                -64.7595 |                                -0.0001 |                                 0.0029 |                                -0.0153 |                                -68.8186 |                                -0.0001 |                                 0.0025 |                                -0.0122 |                                -72.4942 |                                -0.0001 |                                 0.0021 |                                -0.0095 |                                -75.8232 |                                -0.0001 |                                 0.0017 |                                -0.0072 |                                -78.8393 |                                -0.0001 |                                 0.0014 |                                -0.0053 |                                -81.5732 |                                -0.0001 |                                 0.0011 |                                -0.0036 |                                -84.0525 |                                -0.0001 |                                 0.0007 |                                -0.0021 |                                -86.3021 |                                -0.0001 |                                 0.0005 |                                -0.0008 |                                -88.3441 |                                -0.0001 |                                 0.0002 |                                 0.0003 |                                -90.1987 |                                -0.0001 |                                 0      |                                 0.0012 |                                -91.8837 |
|            245 |                                 0      |                                 0      |                                -0.0028 |                                  0.107  |                                 0      |                                 0.0019 |                                -0.1076 |                                  7.3596 |                                -0.0001 |                                 0.006  |                                -0.2274 |                                 19.9799 |                                -0.0002 |                                 0.0092 |                                -0.2596 |                                 24.7341 |                                -0.0002 |                                 0.0107 |                                -0.2416 |                                 21.3396 |                                -0.0002 |                                 0.011  |                                -0.2069 |                                 13.2918 |                                -0.0002 |                                 0.0106 |                                -0.1707 |                                  3.3131 |                                -0.0002 |                                 0.0099 |                                -0.1383 |                                 -7.0298 |                                -0.0002 |                                 0.009  |                                -0.111  |                                -16.9456 |                                -0.0002 |                                 0.008  |                                -0.0886 |                                -26.0822 |                                -0.0002 |                                 0.007  |                                -0.0705 |                                -34.3207 |                                -0.0002 |                                 0.0061 |                                -0.0558 |                                -41.6595 |                                -0.0002 |                                 0.0052 |                                -0.0438 |                                -48.1522 |                                -0.0002 |                                 0.0044 |                                -0.0342 |                                -53.875  |                                -0.0002 |                                 0.0037 |                                -0.0263 |                                -58.9102 |                                -0.0002 |                                 0.003  |                                -0.0199 |                                -63.3373 |                                -0.0002 |                                 0.0024 |                                -0.0146 |                                -67.23   |                                -0.0002 |                                 0.0019 |                                -0.0102 |                                -70.654  |                                -0.0002 |                                 0.0014 |                                -0.0067 |                                -73.6678 |                                -0.0002 |                                 0.0009 |                                -0.0037 |                                -76.3224 |                                -0.0001 |                                 0.0005 |                                -0.0012 |                                -78.6621 |                                -0.0001 |                                 0.0001 |                                 0.0008 |                                -80.7256 |                                -0.0001 |                                -0.0002 |                                 0.0025 |                                -82.5462 |                                -0.0001 |                                -0.0006 |                                 0.0039 |                                -84.1532 |                                -0.0001 |                                -0.0008 |                                 0.0051 |                                -85.5716 |                                -0.0001 |                                -0.0011 |                                 0.0061 |                                -86.8235 |                                -0.0001 |                                -0.0014 |                                 0.0069 |                                -87.928  |                                -0.0001 |                                -0.0016 |                                 0.0076 |                                -88.9017 |                                -0.0001 |                                -0.0018 |                                 0.0081 |                                -89.7592 |
|            250 |                                 0      |                                 0.0003 |                                -0.0306 |                                  0.8572 |                                -0.0001 |                                 0.0054 |                                -0.3043 |                                 14.2006 |                                -0.0002 |                                 0.0106 |                                -0.4024 |                                 21.678  |                                -0.0003 |                                 0.0127 |                                -0.3589 |                                 16.771  |                                -0.0003 |                                 0.0126 |                                -0.2843 |                                  6.0745 |                                -0.0003 |                                 0.0115 |                                -0.2159 |                                 -5.9652 |                                -0.0003 |                                 0.0101 |                                -0.1611 |                                -17.4028 |                                -0.0003 |                                 0.0086 |                                -0.1192 |                                -27.5629 |                                -0.0003 |                                 0.0071 |                                -0.0875 |                                -36.3189 |                                -0.0003 |                                 0.0058 |                                -0.0635 |                                -43.7584 |                                -0.0003 |                                 0.0046 |                                -0.0454 |                                -50.0391 |                                -0.0002 |                                 0.0036 |                                -0.0315 |                                -55.3289 |                                -0.0002 |                                 0.0026 |                                -0.0208 |                                -59.7821 |                                -0.0002 |                                 0.0018 |                                -0.0126 |                                -63.5334 |                                -0.0002 |                                 0.0011 |                                -0.0062 |                                -66.6964 |                                -0.0002 |                                 0.0004 |                                -0.0012 |                                -69.366  |                                -0.0002 |                                -0.0001 |                                 0.0027 |                                -71.6207 |                                -0.0002 |                                -0.0006 |                                 0.0058 |                                -73.5258 |                                -0.0002 |                                -0.0011 |                                 0.0082 |                                -75.1352 |                                -0.0002 |                                -0.0015 |                                 0.01   |                                -76.4938 |                                -0.0002 |                                -0.0018 |                                 0.0115 |                                -77.639  |                                -0.0001 |                                -0.0022 |                                 0.0126 |                                -78.6019 |                                -0.0001 |                                -0.0024 |                                 0.0135 |                                -79.4087 |                                -0.0001 |                                -0.0027 |                                 0.0142 |                                -80.0814 |                                -0.0001 |                                -0.0029 |                                 0.0146 |                                -80.6388 |                                -0.0001 |                                -0.0031 |                                 0.015  |                                -81.0966 |                                -0.0001 |                                -0.0033 |                                 0.0152 |                                -81.4682 |                                -0.0001 |                                -0.0035 |                                 0.0154 |                                -81.7651 |                                -0.0001 |                                -0.0036 |                                 0.0154 |                                -81.9973 |
|            255 |                                 0      |                                 0.0019 |                                -0.2109 |                                  4.0061 |                                -0.0003 |                                 0.0115 |                                -0.655  |                                 18.248  |                                -0.0004 |                                 0.0152 |                                -0.5732 |                                 13.2126 |                                -0.0004 |                                 0.0144 |                                -0.4056 |                                 -0.3183 |                                -0.0004 |                                 0.0121 |                                -0.2723 |                                -14.2004 |                                -0.0004 |                                 0.0097 |                                -0.1794 |                                -26.0917 |                                -0.0004 |                                 0.0074 |                                -0.1163 |                                -35.7063 |                                -0.0003 |                                 0.0054 |                                -0.0733 |                                -43.3254 |                                -0.0003 |                                 0.0037 |                                -0.0437 |                                -49.3264 |                                -0.0003 |                                 0.0023 |                                -0.023  |                                -54.0499 |                                -0.0003 |                                 0.0011 |                                -0.0085 |                                -57.7723 |                                -0.0003 |                                 0.0001 |                                 0.0018 |                                -60.7097 |                                -0.0002 |                                -0.0008 |                                 0.0092 |                                -63.029  |                                -0.0002 |                                -0.0015 |                                 0.0144 |                                -64.8587 |                                -0.0002 |                                -0.0021 |                                 0.0182 |                                -66.2982 |                                -0.0002 |                                -0.0026 |                                 0.0208 |                                -67.425  |                                -0.0002 |                                -0.0031 |                                 0.0226 |                                -68.2995 |                                -0.0002 |                                -0.0035 |                                 0.0238 |                                -68.9696 |                                -0.0002 |                                -0.0038 |                                 0.0246 |                                -69.473  |                                -0.0002 |                                -0.0041 |                                 0.025  |                                -69.8402 |                                -0.0002 |                                -0.0044 |                                 0.0252 |                                -70.0954 |                                -0.0001 |                                -0.0046 |                                 0.0252 |                                -70.2585 |                                -0.0001 |                                -0.0048 |                                 0.0251 |                                -70.3456 |                                -0.0001 |                                -0.005  |                                 0.0248 |                                -70.3698 |                                -0.0001 |                                -0.0051 |                                 0.0245 |                                -70.342  |                                -0.0001 |                                -0.0052 |                                 0.0241 |                                -70.2711 |                                -0.0001 |                                -0.0053 |                                 0.0237 |                                -70.1646 |                                -0.0001 |                                -0.0054 |                                 0.0233 |                                -70.0287 |                                -0.0001 |                                -0.0055 |                                 0.0228 |                                -69.8686 |
|            260 |                                -0.0002 |                                 0.008  |                                -0.9052 |                                 10.3989 |                                -0.0006 |                                 0.0185 |                                -1.0466 |                                 11.7618 |                                -0.0006 |                                 0.0166 |                                -0.6246 |                                 -4.8618 |                                -0.0006 |                                 0.0123 |                                -0.3431 |                                -20.4075 |                                -0.0005 |                                 0.0082 |                                -0.1818 |                                -31.9627 |                                -0.0005 |                                 0.005  |                                -0.0893 |                                -40.1559 |                                -0.0004 |                                 0.0024 |                                -0.035  |                                -45.9201 |                                -0.0004 |                                 0.0004 |                                -0.0023 |                                -49.9803 |                                -0.0003 |                                -0.0011 |                                 0.0176 |                                -52.8433 |                                -0.0003 |                                -0.0023 |                                 0.0298 |                                -54.8557 |                                -0.0003 |                                -0.0033 |                                 0.0371 |                                -56.2561 |                                -0.0003 |                                -0.0041 |                                 0.0414 |                                -57.2105 |                                -0.0002 |                                -0.0047 |                                 0.0437 |                                -57.8362 |                                -0.0002 |                                -0.0052 |                                 0.0447 |                                -58.2172 |                                -0.0002 |                                -0.0056 |                                 0.0448 |                                -58.4149 |                                -0.0002 |                                -0.006  |                                 0.0444 |                                -58.4742 |                                -0.0002 |                                -0.0062 |                                 0.0437 |                                -58.4288 |                                -0.0002 |                                -0.0065 |                                 0.0427 |                                -58.3042 |                                -0.0002 |                                -0.0067 |                                 0.0415 |                                -58.1195 |                                -0.0002 |                                -0.0068 |                                 0.0403 |                                -57.8895 |                                -0.0001 |                                -0.0069 |                                 0.0391 |                                -57.6258 |                                -0.0001 |                                -0.007  |                                 0.0378 |                                -57.3371 |                                -0.0001 |                                -0.0071 |                                 0.0366 |                                -57.0304 |                                -0.0001 |                                -0.0072 |                                 0.0354 |                                -56.7112 |                                -0.0001 |                                -0.0072 |                                 0.0342 |                                -56.3837 |                                -0.0001 |                                -0.0073 |                                 0.033  |                                -56.0514 |                                -0.0001 |                                -0.0073 |                                 0.0319 |                                -55.7168 |                                -0.0001 |                                -0.0073 |                                 0.0309 |                                -55.3822 |                                -0.0001 |                                -0.0073 |                                 0.0298 |                                -55.0491 |
|            265 |                                -0.0008 |                                 0.0208 |                                -2.3611 |                                 12.3941 |                                -0.001  |                                 0.0202 |                                -1.1439 |                                 -6.1306 |                                -0.0009 |                                 0.0116 |                                -0.4336 |                                -23.5887 |                                -0.0007 |                                 0.0051 |                                -0.1389 |                                -33.9313 |                                -0.0006 |                                 0.0007 |                                -0.0104 |                                -39.8485 |                                -0.0005 |                                -0.0023 |                                 0.0481 |                                -43.2327 |                                -0.0004 |                                -0.0043 |                                 0.0747 |                                -45.1384 |                                -0.0004 |                                -0.0058 |                                 0.086  |                                -46.1536 |                                -0.0003 |                                -0.0068 |                                 0.0896 |                                -46.6172 |                                -0.0003 |                                -0.0076 |                                 0.0891 |                                -46.732  |                                -0.0003 |                                -0.0081 |                                 0.0867 |                                -46.6233 |                                -0.0002 |                                -0.0085 |                                 0.0832 |                                -46.3707 |                                -0.0002 |                                -0.0088 |                                 0.0794 |                                -46.026  |                                -0.0002 |                                -0.009  |                                 0.0754 |                                -45.6238 |                                -0.0002 |                                -0.0092 |                                 0.0715 |                                -45.187  |                                -0.0002 |                                -0.0093 |                                 0.0677 |                                -44.7316 |                                -0.0002 |                                -0.0093 |                                 0.0642 |                                -44.2683 |                                -0.0002 |                                -0.0094 |                                 0.0608 |                                -43.8046 |                                -0.0001 |                                -0.0094 |                                 0.0577 |                                -43.3456 |                                -0.0001 |                                -0.0094 |                                 0.0548 |                                -42.8947 |                                -0.0001 |                                -0.0094 |                                 0.0521 |                                -42.4543 |                                -0.0001 |                                -0.0093 |                                 0.0496 |                                -42.026  |                                -0.0001 |                                -0.0093 |                                 0.0473 |                                -41.6105 |                                -0.0001 |                                -0.0093 |                                 0.0451 |                                -41.2085 |                                -0.0001 |                                -0.0092 |                                 0.0431 |                                -40.8201 |                                -0.0001 |                                -0.0092 |                                 0.0412 |                                -40.4454 |                                -0.0001 |                                -0.0091 |                                 0.0394 |                                -40.0842 |                                -0.0001 |                                -0.0091 |                                 0.0378 |                                -39.7362 |                                -0.0001 |                                -0.009  |                                 0.0362 |                                -39.4012 |
|            270 |                                -0.0018 |                                 0.0296 |                                -3.3565 |                                 -1.1373 |                                -0.0014 |                                 0.0102 |                                -0.568  |                                -22.8451 |                                -0.001  |                                -0.0007 |                                 0.0379 |                                -31.1609 |                                -0.0007 |                                -0.0062 |                                 0.1856 |                                -34.1545 |                                -0.0006 |                                -0.0092 |                                 0.2156 |                                -35.0519 |                                -0.0005 |                                -0.0108 |                                 0.2108 |                                -35.0499 |                                -0.0004 |                                -0.0118 |                                 0.1959 |                                -34.6438 |                                -0.0003 |                                -0.0123 |                                 0.1789 |                                -34.058  |                                -0.0003 |                                -0.0126 |                                 0.1625 |                                -33.4007 |                                -0.0003 |                                -0.0127 |                                 0.1476 |                                -32.7262 |                                -0.0002 |                                -0.0127 |                                 0.1344 |                                -32.062  |                                -0.0002 |                                -0.0127 |                                 0.1228 |                                -31.4219 |                                -0.0002 |                                -0.0126 |                                 0.1126 |                                -30.8125 |                                -0.0002 |                                -0.0125 |                                 0.1036 |                                -30.2362 |                                -0.0002 |                                -0.0124 |                                 0.0957 |                                -29.6932 |                                -0.0002 |                                -0.0122 |                                 0.0887 |                                -29.1828 |                                -0.0001 |                                -0.0121 |                                 0.0825 |                                -28.7034 |                                -0.0001 |                                -0.0119 |                                 0.077  |                                -28.2532 |                                -0.0001 |                                -0.0118 |                                 0.072  |                                -27.8305 |                                -0.0001 |                                -0.0116 |                                 0.0675 |                                -27.4333 |                                -0.0001 |                                -0.0115 |                                 0.0635 |                                -27.0599 |                                -0.0001 |                                -0.0113 |                                 0.0598 |                                -26.7087 |                                -0.0001 |                                -0.0112 |                                 0.0565 |                                -26.378  |                                -0.0001 |                                -0.0111 |                                 0.0535 |                                -26.0664 |                                -0.0001 |                                -0.0109 |                                 0.0507 |                                -25.7726 |                                -0.0001 |                                -0.0108 |                                 0.0482 |                                -25.4954 |                                -0.0001 |                                -0.0107 |                                 0.0458 |                                -25.2336 |                                -0.0001 |                                -0.0105 |                                 0.0437 |                                -24.9863 |                                -0.0001 |                                -0.0104 |                                 0.0417 |                                -24.7525 |
|            275 |                                -0.0028 |                                 0.0104 |                                -1.1551 |                                -17.2898 |                                -0.0014 |                                -0.0119 |                                 0.6953 |                                -23.4002 |                                -0.0009 |                                -0.0175 |                                 0.6759 |                                -23.3625 |                                -0.0006 |                                -0.0191 |                                 0.5505 |                                -22.3833 |                                -0.0005 |                                -0.0193 |                                 0.4456 |                                -21.3102 |                                -0.0004 |                                -0.0191 |                                 0.3664 |                                -20.3193 |                                -0.0003 |                                -0.0186 |                                 0.3069 |                                -19.4415 |                                -0.0003 |                                -0.0181 |                                 0.2613 |                                -18.6715 |                                -0.0002 |                                -0.0176 |                                 0.2257 |                                -17.9959 |                                -0.0002 |                                -0.0171 |                                 0.1974 |                                -17.4008 |                                -0.0002 |                                -0.0166 |                                 0.1744 |                                -16.8741 |                                -0.0002 |                                -0.0162 |                                 0.1556 |                                -16.4056 |                                -0.0002 |                                -0.0158 |                                 0.1399 |                                -15.9866 |                                -0.0002 |                                -0.0154 |                                 0.1266 |                                -15.6103 |                                -0.0001 |                                -0.015  |                                 0.1153 |                                -15.271  |                                -0.0001 |                                -0.0146 |                                 0.1056 |                                -14.9638 |                                -0.0001 |                                -0.0143 |                                 0.0971 |                                -14.6849 |                                -0.0001 |                                -0.014  |                                 0.0898 |                                -14.4309 |                                -0.0001 |                                -0.0137 |                                 0.0833 |                                -14.1989 |                                -0.0001 |                                -0.0134 |                                 0.0776 |                                -13.9866 |                                -0.0001 |                                -0.0132 |                                 0.0724 |                                -13.792  |                                -0.0001 |                                -0.0129 |                                 0.0679 |                                -13.6133 |                                -0.0001 |                                -0.0127 |                                 0.0638 |                                -13.449  |                                -0.0001 |                                -0.0125 |                                 0.06   |                                -13.2976 |                                -0.0001 |                                -0.0123 |                                 0.0567 |                                -13.1582 |                                -0.0001 |                                -0.0121 |                                 0.0536 |                                -13.0297 |                                -0.0001 |                                -0.0119 |                                 0.0508 |                                -12.9111 |                                -0.0001 |                                -0.0117 |                                 0.0483 |                                -12.8016 |                                -0.0001 |                                -0.0115 |                                 0.0459 |                                -12.7007 |
|            280 |                                -0.0024 |                                -0.0372 |                                 4.2755 |                                -11.6654 |                                -0.001  |                                -0.0362 |                                 2.0747 |                                 -9.6792 |                                -0.0006 |                                -0.0325 |                                 1.2421 |                                 -8.3993 |                                -0.0004 |                                -0.0295 |                                 0.8448 |                                 -7.5475 |                                -0.0003 |                                -0.0271 |                                 0.6212 |                                 -6.9398 |                                -0.0003 |                                -0.0252 |                                 0.4812 |                                 -6.4836 |                                -0.0002 |                                -0.0236 |                                 0.3868 |                                 -6.1286 |                                -0.0002 |                                -0.0223 |                                 0.3197 |                                 -5.845  |                                -0.0002 |                                -0.0212 |                                 0.2699 |                                 -5.6139 |                                -0.0002 |                                -0.0202 |                                 0.2319 |                                 -5.4229 |                                -0.0001 |                                -0.0194 |                                 0.202  |                                 -5.2632 |                                -0.0001 |                                -0.0186 |                                 0.178  |                                 -5.1285 |                                -0.0001 |                                -0.0179 |                                 0.1584 |                                 -5.0143 |                                -0.0001 |                                -0.0173 |                                 0.1422 |                                 -4.9171 |                                -0.0001 |                                -0.0168 |                                 0.1285 |                                 -4.8342 |                                -0.0001 |                                -0.0163 |                                 0.117  |                                 -4.7634 |                                -0.0001 |                                -0.0158 |                                 0.107  |                                 -4.703  |                                -0.0001 |                                -0.0154 |                                 0.0984 |                                 -4.6517 |                                -0.0001 |                                -0.015  |                                 0.0909 |                                 -4.6084 |                                -0.0001 |                                -0.0147 |                                 0.0843 |                                 -4.5721 |                                -0.0001 |                                -0.0143 |                                 0.0785 |                                 -4.5421 |                                -0.0001 |                                -0.014  |                                 0.0733 |                                 -4.5177 |                                -0.0001 |                                -0.0137 |                                 0.0686 |                                 -4.4983 |                                -0.0001 |                                -0.0135 |                                 0.0645 |                                 -4.4834 |                                -0.0001 |                                -0.0132 |                                 0.0607 |                                 -4.4728 |                                -0.0001 |                                -0.013  |                                 0.0573 |                                 -4.4658 |                                -0.0001 |                                -0.0127 |                                 0.0542 |                                 -4.4624 |                                -0.0001 |                                -0.0125 |                                 0.0514 |                                 -4.4622 |                                -0.0001 |                                -0.0123 |                                 0.0488 |                                 -4.4649 |
|            285 |                                -0.0004 |                                -0.068  |                                 7.7675 |                                 -0.1059 |                                -0.0002 |                                -0.0482 |                                 2.7508 |                                 -0.094  |                                -0.0002 |                                -0.0394 |                                 1.4983 |                                 -0.0977 |                                -0.0001 |                                -0.0341 |                                 0.9736 |                                 -0.1072 |                                -0.0001 |                                -0.0305 |                                 0.6969 |                                 -0.1202 |                                -0.0001 |                                -0.0279 |                                 0.5303 |                                 -0.1357 |                                -0.0001 |                                -0.0258 |                                 0.4209 |                                 -0.153  |                                -0.0001 |                                -0.0241 |                                 0.3446 |                                 -0.172  |                                -0.0001 |                                -0.0228 |                                 0.2889 |                                 -0.1924 |                                -0.0001 |                                -0.0216 |                                 0.2467 |                                 -0.2141 |                                -0.0001 |                                -0.0206 |                                 0.2139 |                                 -0.237  |                                -0.0001 |                                -0.0197 |                                 0.1878 |                                 -0.2609 |                                -0.0001 |                                -0.0189 |                                 0.1666 |                                 -0.2859 |                                -0.0001 |                                -0.0182 |                                 0.1491 |                                 -0.3118 |                                -0.0001 |                                -0.0176 |                                 0.1344 |                                 -0.3386 |                                -0.0001 |                                -0.0171 |                                 0.1221 |                                 -0.3663 |                                -0.0001 |                                -0.0166 |                                 0.1115 |                                 -0.3949 |                                -0.0001 |                                -0.0161 |                                 0.1023 |                                 -0.4243 |                                -0.0001 |                                -0.0157 |                                 0.0944 |                                 -0.4544 |                                -0.0001 |                                -0.0153 |                                 0.0874 |                                 -0.4854 |                                -0.0001 |                                -0.0149 |                                 0.0813 |                                 -0.517  |                                -0.0001 |                                -0.0146 |                                 0.0758 |                                 -0.5494 |                                -0.0001 |                                -0.0142 |                                 0.0709 |                                 -0.5824 |                                -0.0001 |                                -0.0139 |                                 0.0665 |                                 -0.6162 |                                 0      |                                -0.0137 |                                 0.0626 |                                 -0.6506 |                                 0      |                                -0.0134 |                                 0.059  |                                 -0.6856 |                                 0      |                                -0.0132 |                                 0.0558 |                                 -0.7213 |                                 0      |                                -0.0129 |                                 0.0529 |                                 -0.7576 |                                 0      |                                -0.0127 |                                 0.0502 |                                 -0.7945 |
|            290 |                                 0.0018 |                                -0.0469 |                                 5.3291 |                                 -8.8672 |                                 0.0006 |                                -0.0407 |                                 2.3116 |                                 -6.8532 |                                 0.0003 |                                -0.0354 |                                 1.3414 |                                 -5.7178 |                                 0.0002 |                                -0.0316 |                                 0.8991 |                                 -4.9793 |                                 0.0001 |                                -0.0288 |                                 0.6554 |                                 -4.452  |                                 0.0001 |                                -0.0266 |                                 0.5049 |                                 -4.0522 |                                 0      |                                -0.0249 |                                 0.4042 |                                 -3.7367 |                                 0      |                                -0.0234 |                                 0.3331 |                                 -3.4801 |                                 0      |                                -0.0222 |                                 0.2806 |                                 -3.2671 |                                 0      |                                -0.0211 |                                 0.2406 |                                 -3.0871 |                                 0      |                                -0.0202 |                                 0.2093 |                                 -2.9332 |                                 0      |                                -0.0194 |                                 0.1842 |                                 -2.8002 |                                 0      |                                -0.0187 |                                 0.1638 |                                 -2.6844 |                                 0      |                                -0.018  |                                 0.1469 |                                 -2.5829 |                                 0      |                                -0.0175 |                                 0.1327 |                                 -2.4936 |                                 0      |                                -0.0169 |                                 0.1206 |                                 -2.4146 |                                 0      |                                -0.0165 |                                 0.1103 |                                 -2.3447 |                                 0      |                                -0.016  |                                 0.1014 |                                 -2.2827 |                                 0      |                                -0.0156 |                                 0.0936 |                                 -2.2277 |                                 0      |                                -0.0152 |                                 0.0868 |                                 -2.1789 |                                 0      |                                -0.0149 |                                 0.0807 |                                 -2.1357 |                                 0      |                                -0.0145 |                                 0.0754 |                                 -2.0974 |                                 0      |                                -0.0142 |                                 0.0706 |                                 -2.0638 |                                 0      |                                -0.0139 |                                 0.0663 |                                 -2.0343 |                                 0      |                                -0.0137 |                                 0.0624 |                                 -2.0086 |                                 0      |                                -0.0134 |                                 0.0589 |                                 -1.9864 |                                 0      |                                -0.0132 |                                 0.0557 |                                 -1.9674 |                                 0      |                                -0.0129 |                                 0.0527 |                                 -1.9514 |                                 0      |                                -0.0127 |                                 0.0501 |                                 -1.9383 |
|            295 |                                 0.0027 |                                 0.0005 |                                -0.0931 |                                -18.806  |                                 0.0012 |                                -0.019  |                                 1.0689 |                                -21.4282 |                                 0.0006 |                                -0.0226 |                                 0.8532 |                                -20.2199 |                                 0.0004 |                                -0.0231 |                                 0.6528 |                                -18.7406 |                                 0.0003 |                                -0.0226 |                                 0.512  |                                -17.4118 |                                 0.0002 |                                -0.0219 |                                 0.4132 |                                -16.2709 |                                 0.0002 |                                -0.0211 |                                 0.3417 |                                -15.2942 |                                 0.0001 |                                -0.0203 |                                 0.2883 |                                -14.4521 |                                 0.0001 |                                -0.0196 |                                 0.2473 |                                -13.7192 |                                 0.0001 |                                -0.019  |                                 0.2151 |                                -13.0753 |                                 0.0001 |                                -0.0184 |                                 0.1893 |                                -12.5048 |                                 0      |                                -0.0178 |                                 0.1682 |                                -11.9953 |                                 0      |                                -0.0173 |                                 0.1508 |                                -11.5373 |                                 0      |                                -0.0168 |                                 0.1361 |                                -11.1231 |                                 0      |                                -0.0163 |                                 0.1237 |                                -10.7465 |                                 0      |                                -0.0159 |                                 0.1131 |                                -10.4025 |                                 0      |                                -0.0155 |                                 0.1039 |                                -10.0869 |                                 0      |                                -0.0152 |                                 0.0959 |                                 -9.7963 |                                 0      |                                -0.0149 |                                 0.0888 |                                 -9.5279 |                                 0      |                                -0.0145 |                                 0.0826 |                                 -9.2793 |                                 0      |                                -0.0142 |                                 0.0771 |                                 -9.0483 |                                 0      |                                -0.014  |                                 0.0721 |                                 -8.8333 |                                 0      |                                -0.0137 |                                 0.0677 |                                 -8.6326 |                                 0      |                                -0.0134 |                                 0.0637 |                                 -8.4451 |                                 0      |                                -0.0132 |                                 0.0601 |                                 -8.2695 |                                 0      |                                -0.013  |                                 0.0568 |                                 -8.1049 |                                 0      |                                -0.0128 |                                 0.0538 |                                 -7.9503 |                                 0      |                                -0.0126 |                                 0.0511 |                                 -7.805  |                                 0      |                                -0.0124 |                                 0.0486 |                                 -7.6682 |
|            300 |                                 0.0022 |                                 0.0289 |                                -3.3231 |                                 -7.8444 |                                 0.0013 |                                 0.0042 |                                -0.2538 |                                -26.4755 |                                 0.0008 |                                -0.0065 |                                 0.2387 |                                -31.5828 |                                 0.0006 |                                -0.0113 |                                 0.3162 |                                -32.6    |                                 0.0004 |                                -0.0136 |                                 0.306  |                                -32.2457 |                                 0.0003 |                                -0.0148 |                                 0.2769 |                                -31.4023 |                                 0.0002 |                                -0.0153 |                                 0.2463 |                                -30.3985 |                                 0.0002 |                                -0.0155 |                                 0.2186 |                                -29.3676 |                                 0.0002 |                                -0.0155 |                                 0.1947 |                                -28.3651 |                                 0.0001 |                                -0.0154 |                                 0.1742 |                                -27.4134 |                                 0.0001 |                                -0.0153 |                                 0.1568 |                                -26.5201 |                                 0.0001 |                                -0.0151 |                                 0.142  |                                -25.6858 |                                 0.0001 |                                -0.0149 |                                 0.1292 |                                -24.908  |                                 0.0001 |                                -0.0146 |                                 0.1182 |                                -24.1829 |                                 0.0001 |                                -0.0144 |                                 0.1086 |                                -23.5064 |                                 0      |                                -0.0142 |                                 0.1002 |                                -22.8744 |                                 0      |                                -0.014  |                                 0.0928 |                                -22.283  |                                 0      |                                -0.0137 |                                 0.0863 |                                -21.7287 |                                 0      |                                -0.0135 |                                 0.0805 |                                -21.2081 |                                 0      |                                -0.0133 |                                 0.0753 |                                -20.7185 |                                 0      |                                -0.0131 |                                 0.0706 |                                -20.2571 |                                 0      |                                -0.0129 |                                 0.0664 |                                -19.8217 |                                 0      |                                -0.0127 |                                 0.0626 |                                -19.4101 |                                 0      |                                -0.0125 |                                 0.0591 |                                -19.0204 |                                 0      |                                -0.0124 |                                 0.056  |                                -18.6511 |                                 0      |                                -0.0122 |                                 0.0531 |                                -18.3005 |                                 0      |                                -0.012  |                                 0.0504 |                                -17.9673 |                                 0      |                                -0.0119 |                                 0.048  |                                -17.6502 |                                 0      |                                -0.0117 |                                 0.0458 |                                -17.3482 |
|            305 |                                 0.0012 |                                 0.0282 |                                -3.2278 |                                  9.1553 |                                 0.0012 |                                 0.0187 |                                -1.083  |                                -15.6878 |                                 0.0009 |                                 0.0074 |                                -0.2912 |                                -30.891  |                                 0.0006 |                                 0.0003 |                                -0.0165 |                                -38.2668 |                                 0.0005 |                                -0.004  |                                 0.086  |                                -41.7381 |                                 0.0004 |                                -0.0068 |                                 0.1238 |                                -43.2291 |                                 0.0003 |                                -0.0085 |                                 0.1353 |                                -43.6692 |                                 0.0003 |                                -0.0097 |                                 0.1353 |                                -43.5318 |                                 0.0002 |                                -0.0105 |                                 0.1304 |                                -43.0714 |                                 0.0002 |                                -0.011  |                                 0.1235 |                                -42.4311 |                                 0.0002 |                                -0.0114 |                                 0.116  |                                -41.6942 |                                 0.0001 |                                -0.0116 |                                 0.1085 |                                -40.9103 |                                 0.0001 |                                -0.0118 |                                 0.1015 |                                -40.1097 |                                 0.0001 |                                -0.0118 |                                 0.0949 |                                -39.3108 |                                 0.0001 |                                -0.0119 |                                 0.0888 |                                -38.5249 |                                 0.0001 |                                -0.0118 |                                 0.0832 |                                -37.7587 |                                 0.0001 |                                -0.0118 |                                 0.0782 |                                -37.0161 |                                 0.0001 |                                -0.0118 |                                 0.0735 |                                -36.299  |                                 0.0001 |                                -0.0117 |                                 0.0693 |                                -35.6085 |                                 0      |                                -0.0116 |                                 0.0654 |                                -34.9444 |                                 0      |                                -0.0115 |                                 0.0618 |                                -34.3064 |                                 0      |                                -0.0114 |                                 0.0586 |                                -33.6937 |                                 0      |                                -0.0113 |                                 0.0556 |                                -33.1055 |                                 0      |                                -0.0112 |                                 0.0528 |                                -32.5408 |                                 0      |                                -0.0111 |                                 0.0503 |                                -31.9985 |                                 0      |                                -0.011  |                                 0.0479 |                                -31.4776 |                                 0      |                                -0.0109 |                                 0.0457 |                                -30.977  |                                 0      |                                -0.0108 |                                 0.0437 |                                -30.4958 |                                 0      |                                -0.0107 |                                 0.0418 |                                -30.0329 |
|            310 |                                 0.0005 |                                 0.0159 |                                -1.8152 |                                 14.1154 |                                 0.0008 |                                 0.0224 |                                -1.2862 |                                  2.4962 |                                 0.0008 |                                 0.0159 |                                -0.6122 |                                -18.04   |                                 0.0006 |                                 0.0093 |                                -0.2734 |                                -32.4401 |                                 0.0005 |                                 0.0044 |                                -0.1059 |                                -41.551  |                                 0.0004 |                                 0.0008 |                                -0.0198 |                                -47.2149 |                                 0.0004 |                                -0.0018 |                                 0.0257 |                                -50.6996 |                                 0.0003 |                                -0.0038 |                                 0.05   |                                -52.7898 |                                 0.0003 |                                -0.0052 |                                 0.0627 |                                -53.9701 |                                 0.0002 |                                -0.0063 |                                 0.0688 |                                -54.5454 |                                 0.0002 |                                -0.0071 |                                 0.0712 |                                -54.7122 |                                 0.0002 |                                -0.0077 |                                 0.0713 |                                -54.6002 |                                 0.0001 |                                -0.0082 |                                 0.0702 |                                -54.2971 |                                 0.0001 |                                -0.0086 |                                 0.0683 |                                -53.8626 |                                 0.0001 |                                -0.0089 |                                 0.066  |                                -53.3388 |                                 0.0001 |                                -0.0091 |                                 0.0635 |                                -52.7552 |                                 0.0001 |                                -0.0093 |                                 0.061  |                                -52.1328 |                                 0.0001 |                                -0.0094 |                                 0.0584 |                                -51.487  |                                 0.0001 |                                -0.0095 |                                 0.056  |                                -50.8286 |                                 0.0001 |                                -0.0096 |                                 0.0536 |                                -50.1658 |                                 0.0001 |                                -0.0096 |                                 0.0513 |                                -49.5044 |                                 0.0001 |                                -0.0097 |                                 0.0492 |                                -48.8485 |                                 0      |                                -0.0097 |                                 0.0471 |                                -48.2012 |                                 0      |                                -0.0097 |                                 0.0452 |                                -47.5646 |                                 0      |                                -0.0097 |                                 0.0433 |                                -46.9404 |                                 0      |                                -0.0096 |                                 0.0416 |                                -46.3295 |                                 0      |                                -0.0096 |                                 0.04   |                                -45.7325 |                                 0      |                                -0.0096 |                                 0.0384 |                                -45.1499 |                                 0      |                                -0.0096 |                                 0.037  |                                -44.5818 |
|            315 |                                 0.0002 |                                 0.0062 |                                -0.7113 |                                  9.4638 |                                 0.0005 |                                 0.0186 |                                -1.0681 |                                 16.2431 |                                 0.0006 |                                 0.0185 |                                -0.7095 |                                  0.1321 |                                 0.0005 |                                 0.0145 |                                -0.4214 |                                -17.5555 |                                 0.0005 |                                 0.0104 |                                -0.2429 |                                -31.5765 |                                 0.0004 |                                 0.0068 |                                -0.135  |                                -41.885  |                                 0.0004 |                                 0.004  |                                -0.0688 |                                -49.3073 |                                 0.0003 |                                 0.0017 |                                -0.0274 |                                -54.617  |                                 0.0003 |                                -0.0002 |                                -0.0011 |                                -58.3983 |                                 0.0002 |                                -0.0017 |                                 0.0158 |                                -61.0701 |                                 0.0002 |                                -0.0028 |                                 0.0267 |                                -62.9293 |                                 0.0002 |                                -0.0038 |                                 0.0336 |                                -64.1874 |                                 0.0002 |                                -0.0046 |                                 0.038  |                                -64.9967 |                                 0.0002 |                                -0.0052 |                                 0.0406 |                                -65.4679 |                                 0.0001 |                                -0.0058 |                                 0.042  |                                -65.6828 |                                 0.0001 |                                -0.0062 |                                 0.0425 |                                -65.7022 |                                 0.0001 |                                -0.0066 |                                 0.0425 |                                -65.5721 |                                 0.0001 |                                -0.0069 |                                 0.0421 |                                -65.3272 |                                 0.0001 |                                -0.0071 |                                 0.0415 |                                -64.9944 |                                 0.0001 |                                -0.0073 |                                 0.0406 |                                -64.5944 |                                 0.0001 |                                -0.0075 |                                 0.0397 |                                -64.1434 |                                 0.0001 |                                -0.0077 |                                 0.0387 |                                -63.6539 |                                 0.0001 |                                -0.0078 |                                 0.0376 |                                -63.1359 |                                 0.0001 |                                -0.0079 |                                 0.0366 |                                -62.5975 |                                 0.0001 |                                -0.008  |                                 0.0355 |                                -62.0447 |                                 0.0001 |                                -0.008  |                                 0.0344 |                                -61.4826 |                                 0      |                                -0.0081 |                                 0.0334 |                                -60.9151 |                                 0      |                                -0.0081 |                                 0.0324 |                                -60.3455 |                                 0      |                                -0.0082 |                                 0.0314 |                                -59.7764 |
|            320 |                                 0      |                                 0.0018 |                                -0.208  |                                  4.0675 |                                 0.0003 |                                 0.0124 |                                -0.7105 |                                 20.4355 |                                 0.0004 |                                 0.0168 |                                -0.6437 |                                 15.6615 |                                 0.0004 |                                 0.0161 |                                -0.4649 |                                  0.63   |                                 0.0004 |                                 0.0137 |                                -0.317  |                                -15.1564 |                                 0.0004 |                                 0.0109 |                                -0.212  |                                -28.7858 |                                 0.0003 |                                 0.0083 |                                -0.1397 |                                -39.8192 |                                 0.0003 |                                 0.006  |                                -0.09   |                                -48.5363 |                                 0.0003 |                                 0.0041 |                                -0.0555 |                                -55.3576 |                                 0.0002 |                                 0.0025 |                                -0.0312 |                                -60.674  |                                 0.0002 |                                 0.0011 |                                -0.014  |                                -64.8074 |                                 0.0002 |                                -0.0001 |                                -0.0016 |                                -68.0115 |                                 0.0002 |                                -0.0011 |                                 0.0072 |                                -70.4833 |                                 0.0002 |                                -0.0019 |                                 0.0136 |                                -72.3752 |                                 0.0002 |                                -0.0027 |                                 0.0182 |                                -73.8055 |                                 0.0001 |                                -0.0033 |                                 0.0215 |                                -74.8663 |                                 0.0001 |                                -0.0038 |                                 0.0239 |                                -75.6297 |                                 0.0001 |                                -0.0043 |                                 0.0255 |                                -76.1527 |                                 0.0001 |                                -0.0047 |                                 0.0265 |                                -76.4807 |                                 0.0001 |                                -0.005  |                                 0.0272 |                                -76.6498 |                                 0.0001 |                                -0.0053 |                                 0.0275 |                                -76.689  |                                 0.0001 |                                -0.0056 |                                 0.0277 |                                -76.6221 |                                 0.0001 |                                -0.0058 |                                 0.0276 |                                -76.4681 |                                 0.0001 |                                -0.006  |                                 0.0274 |                                -76.2428 |                                 0.0001 |                                -0.0062 |                                 0.0271 |                                -75.9591 |                                 0.0001 |                                -0.0063 |                                 0.0268 |                                -75.6275 |                                 0.0001 |                                -0.0065 |                                 0.0263 |                                -75.257  |                                 0.0001 |                                -0.0066 |                                 0.0259 |                                -74.8548 |                                 0      |                                -0.0067 |                                 0.0254 |                                -74.4271 |
|            325 |                                 0      |                                 0.0004 |                                -0.0471 |                                  1.2505 |                                 0.0001 |                                 0.007  |                                -0.3988 |                                 17.2785 |                                 0.0003 |                                 0.013  |                                -0.4987 |                                 24.0019 |                                 0.0003 |                                 0.015  |                                -0.4314 |                                 16.3753 |                                 0.0003 |                                 0.0145 |                                -0.3349 |                                  2.9038 |                                 0.0003 |                                 0.013  |                                -0.2502 |                                -11.395  |                                 0.0003 |                                 0.0111 |                                -0.1841 |                                -24.5228 |                                 0.0003 |                                 0.0092 |                                -0.1342 |                                -35.8895 |                                 0.0003 |                                 0.0074 |                                -0.097  |                                -45.4719 |                                 0.0002 |                                 0.0058 |                                -0.0692 |                                -53.4473 |                                 0.0002 |                                 0.0044 |                                -0.0482 |                                -60.0437 |                                 0.0002 |                                 0.0031 |                                -0.0323 |                                -65.4825 |                                 0.0002 |                                 0.002  |                                -0.0202 |                                -69.9586 |                                 0.0002 |                                 0.0011 |                                -0.011  |                                -73.6368 |                                 0.0002 |                                 0.0002 |                                -0.0038 |                                -76.6536 |                                 0.0001 |                                -0.0005 |                                 0.0017 |                                -79.1213 |                                 0.0001 |                                -0.0012 |                                 0.006  |                                -81.1318 |                                 0.0001 |                                -0.0017 |                                 0.0094 |                                -82.7604 |                                 0.0001 |                                -0.0023 |                                 0.0119 |                                -84.0691 |                                 0.0001 |                                -0.0027 |                                 0.0139 |                                -85.1088 |                                 0.0001 |                                -0.0031 |                                 0.0155 |                                -85.9217 |                                 0.0001 |                                -0.0035 |                                 0.0166 |                                -86.5427 |                                 0.0001 |                                -0.0038 |                                 0.0175 |                                -87.001  |                                 0.0001 |                                -0.0041 |                                 0.0181 |                                -87.3211 |                                 0.0001 |                                -0.0043 |                                 0.0186 |                                -87.5234 |                                 0.0001 |                                -0.0045 |                                 0.0189 |                                -87.6251 |                                 0.0001 |                                -0.0047 |                                 0.0191 |                                -87.641  |                                 0.0001 |                                -0.0049 |                                 0.0191 |                                -87.5835 |                                 0.0001 |                                -0.0051 |                                 0.0191 |                                -87.463  |
|            330 |                                 0      |                                 0.0001 |                                -0.0085 |                                  0.2902 |                                 0.0001 |                                 0.0034 |                                -0.194  |                                 11.4717 |                                 0.0002 |                                 0.009  |                                -0.3423 |                                 24.9764 |                                 0.0002 |                                 0.0124 |                                -0.3557 |                                 26.2306 |                                 0.0003 |                                 0.0135 |                                -0.3116 |                                 18.3284 |                                 0.0003 |                                 0.0133 |                                -0.2554 |                                  6.3315 |                                 0.0003 |                                 0.0123 |                                -0.2034 |                                 -6.6745 |                                 0.0003 |                                 0.011  |                                -0.1598 |                                -19.1847 |                                 0.0002 |                                 0.0096 |                                -0.1247 |                                -30.5727 |                                 0.0002 |                                 0.0082 |                                -0.0967 |                                -40.6498 |                                 0.0002 |                                 0.0069 |                                -0.0746 |                                -49.4309 |                                 0.0002 |                                 0.0057 |                                -0.0571 |                                -57.0173 |                                 0.0002 |                                 0.0047 |                                -0.0432 |                                -63.54   |                                 0.0002 |                                 0.0037 |                                -0.0321 |                                -69.1327 |                                 0.0002 |                                 0.0028 |                                -0.0232 |                                -73.9199 |                                 0.0002 |                                 0.002  |                                -0.016  |                                -78.0129 |                                 0.0001 |                                 0.0013 |                                -0.0102 |                                -81.5087 |                                 0.0001 |                                 0.0006 |                                -0.0055 |                                -84.491  |                                 0.0001 |                                 0      |                                -0.0017 |                                -87.0312 |                                 0.0001 |                                -0.0005 |                                 0.0014 |                                -89.1905 |                                 0.0001 |                                -0.001  |                                 0.0039 |                                -91.0207 |                                 0.0001 |                                -0.0014 |                                 0.006  |                                -92.5662 |                                 0.0001 |                                -0.0018 |                                 0.0077 |                                -93.8649 |                                 0.0001 |                                -0.0022 |                                 0.0091 |                                -94.9491 |                                 0.0001 |                                -0.0025 |                                 0.0102 |                                -95.8465 |                                 0.0001 |                                -0.0028 |                                 0.0111 |                                -96.5811 |                                 0.0001 |                                -0.003  |                                 0.0118 |                                -97.1732 |                                 0.0001 |                                -0.0033 |                                 0.0124 |                                -97.6407 |                                 0.0001 |                                -0.0035 |                                 0.0128 |                                -97.9989 |
|            335 |                                 0      |                                 0      |                                -0.0012 |                                  0.0526 |                                 0      |                                 0.0015 |                                -0.0833 |                                  6.3455 |                                 0.0001 |                                 0.0056 |                                -0.2125 |                                 21.1018 |                                 0.0001 |                                 0.0093 |                                -0.2675 |                                 29.558  |                                 0.0002 |                                 0.0115 |                                -0.2647 |                                 28.5708 |                                 0.0002 |                                 0.0123 |                                -0.2369 |                                 21.1676 |                                 0.0002 |                                 0.0122 |                                -0.2023 |                                 10.5125 |                                 0.0002 |                                 0.0116 |                                -0.1687 |                                 -1.306  |                                 0.0002 |                                 0.0108 |                                -0.1391 |                                -13.1035 |                                 0.0002 |                                 0.0098 |                                -0.1138 |                                -24.272  |                                 0.0002 |                                 0.0087 |                                -0.0928 |                                -34.538  |                                 0.0002 |                                 0.0077 |                                -0.0753 |                                -43.8119 |                                 0.0002 |                                 0.0067 |                                -0.0609 |                                -52.1018 |                                 0.0002 |                                 0.0058 |                                -0.049  |                                -59.4638 |                                 0.0002 |                                 0.0049 |                                -0.0392 |                                -65.9752 |                                 0.0002 |                                 0.0041 |                                -0.0311 |                                -71.7194 |                                 0.0001 |                                 0.0034 |                                -0.0243 |                                -76.7785 |                                 0.0001 |                                 0.0027 |                                -0.0187 |                                -81.2291 |                                 0.0001 |                                 0.0021 |                                -0.014  |                                -85.1413 |                                 0.0001 |                                 0.0015 |                                -0.01   |                                -88.5775 |                                 0.0001 |                                 0.001  |                                -0.0067 |                                -91.5934 |                                 0.0001 |                                 0.0005 |                                -0.0039 |                                -94.2379 |                                 0.0001 |                                 0      |                                -0.0015 |                                -96.5542 |                                 0.0001 |                                -0.0004 |                                 0.0005 |                                -98.5799 |                                 0.0001 |                                -0.0007 |                                 0.0022 |                               -100.348  |                                 0.0001 |                                -0.0011 |                                 0.0036 |                               -101.888  |                                 0.0001 |                                -0.0014 |                                 0.0048 |                               -103.225  |                                 0.0001 |                                -0.0017 |                                 0.0058 |                               -104.382  |                                 0.0001 |                                -0.002  |                                 0.0067 |                               -105.377  |
|            340 |                                 0      |                                 0      |                                -0.0001 |                                  0.0076 |                                 0      |                                 0.0006 |                                -0.0319 |                                  3.0177 |                                 0      |                                 0.0032 |                                -0.1209 |                                 15.3892 |                                 0.0001 |                                 0.0065 |                                -0.1863 |                                 27.7438 |                                 0.0001 |                                 0.0091 |                                -0.209  |                                 33.0366 |                                 0.0002 |                                 0.0106 |                                -0.2043 |                                 31.2554 |                                 0.0002 |                                 0.0113 |                                -0.1866 |                                 24.5975 |                                 0.0002 |                                 0.0114 |                                -0.1645 |                                 15.1676 |                                 0.0002 |                                 0.011  |                                -0.1421 |                                  4.4673 |                                 0.0002 |                                 0.0104 |                                -0.1214 |                                 -6.5493 |                                 0.0002 |                                 0.0097 |                                -0.103  |                                -17.3181 |                                 0.0002 |                                 0.0089 |                                -0.087  |                                -27.5287 |                                 0.0002 |                                 0.0081 |                                -0.0733 |                                -37.0282 |                                 0.0002 |                                 0.0073 |                                -0.0616 |                                -45.7591 |                                 0.0002 |                                 0.0065 |                                -0.0516 |                                -53.7193 |                                 0.0001 |                                 0.0058 |                                -0.0431 |                                -60.9379 |                                 0.0001 |                                 0.0051 |                                -0.0359 |                                -67.4605 |                                 0.0001 |                                 0.0044 |                                -0.0297 |                                -73.3397 |                                 0.0001 |                                 0.0038 |                                -0.0244 |                                -78.63   |                                 0.0001 |                                 0.0032 |                                -0.0199 |                                -83.3849 |                                 0.0001 |                                 0.0027 |                                -0.016  |                                -87.6549 |                                 0.0001 |                                 0.0022 |                                -0.0127 |                                -91.487  |                                 0.0001 |                                 0.0017 |                                -0.0098 |                                -94.9242 |                                 0.0001 |                                 0.0013 |                                -0.0074 |                                -98.0055 |                                 0.0001 |                                 0.0009 |                                -0.0052 |                               -100.766  |                                 0.0001 |                                 0.0005 |                                -0.0034 |                               -103.238  |                                 0.0001 |                                 0.0001 |                                -0.0018 |                               -105.449  |                                 0.0001 |                                -0.0002 |                                -0.0004 |                               -107.424  |                                 0.0001 |                                -0.0005 |                                 0.0008 |                               -109.188  |
|            345 |                                 0      |                                 0      |                                 0      |                                  0.0009 |                                 0      |                                 0.0002 |                                -0.011  |                                  1.2588 |                                 0      |                                 0.0017 |                                -0.0636 |                                  9.9869 |                                 0.0001 |                                 0.0042 |                                -0.1213 |                                 22.977  |                                 0.0001 |                                 0.0068 |                                -0.1553 |                                 32.6056 |                                 0.0001 |                                 0.0087 |                                -0.1662 |                                 36.1614 |                                 0.0001 |                                 0.0099 |                                -0.1624 |                                 34.2431 |                                 0.0001 |                                 0.0105 |                                -0.151  |                                 28.3973 |                                 0.0002 |                                 0.0106 |                                -0.1364 |                                 20.0943 |                                 0.0002 |                                 0.0104 |                                -0.1211 |                                 10.4568 |                                 0.0002 |                                 0.0101 |                                -0.1064 |                                  0.2635 |                                 0.0002 |                                 0.0096 |                                -0.0928 |                                 -9.9754 |                                 0.0002 |                                 0.009  |                                -0.0806 |                                -19.9413 |                                 0.0001 |                                 0.0083 |                                -0.0698 |                                -29.4465 |                                 0.0001 |                                 0.0077 |                                -0.0603 |                                -38.3896 |                                 0.0001 |                                 0.0071 |                                -0.052  |                                -46.7256 |                                 0.0001 |                                 0.0064 |                                -0.0448 |                                -54.4449 |                                 0.0001 |                                 0.0058 |                                -0.0385 |                                -61.5604 |                                 0.0001 |                                 0.0052 |                                -0.033  |                                -68.0975 |                                 0.0001 |                                 0.0047 |                                -0.0282 |                                -74.0892 |                                 0.0001 |                                 0.0042 |                                -0.024  |                                -79.5715 |                                 0.0001 |                                 0.0037 |                                -0.0203 |                                -84.5816 |                                 0.0001 |                                 0.0032 |                                -0.0171 |                                -89.156  |                                 0.0001 |                                 0.0027 |                                -0.0143 |                                -93.3297 |                                 0.0001 |                                 0.0023 |                                -0.0118 |                                -97.1357 |                                 0.0001 |                                 0.0019 |                                -0.0097 |                               -100.605  |                                 0.0001 |                                 0.0016 |                                -0.0077 |                               -103.766  |                                 0.0001 |                                 0.0012 |                                -0.0061 |                               -106.644  |                                 0.0001 |                                 0.0009 |                                -0.0046 |                               -109.264  |
|            350 |                                 0      |                                 0      |                                 0      |                                  0.0001 |                                 0      |                                 0.0001 |                                -0.0035 |                                  0.4671 |                                 0      |                                 0.0008 |                                -0.0312 |                                  5.8737 |                                 0      |                                 0.0026 |                                -0.0745 |                                 17.2698 |                                 0.0001 |                                 0.0048 |                                -0.1094 |                                 28.8862 |                                 0.0001 |                                 0.0067 |                                -0.1286 |                                 36.5375 |                                 0.0001 |                                 0.0082 |                                -0.1346 |                                 39.1848 |                                 0.0001 |                                 0.0092 |                                -0.1321 |                                 37.4404 |                                 0.0001 |                                 0.0097 |                                -0.1247 |                                 32.4049 |                                 0.0001 |                                 0.0099 |                                -0.1148 |                                 25.1434 |                                 0.0001 |                                 0.0099 |                                -0.1042 |                                 16.5173 |                                 0.0001 |                                 0.0097 |                                -0.0936 |                                  7.1678 |                                 0.0001 |                                 0.0093 |                                -0.0835 |                                 -2.4513 |                                 0.0001 |                                 0.0089 |                                -0.0741 |                                -12.0304 |                                 0.0001 |                                 0.0084 |                                -0.0656 |                                -21.3656 |                                 0.0001 |                                 0.0079 |                                -0.058  |                                -30.3287 |                                 0.0001 |                                 0.0074 |                                -0.0511 |                                -38.8445 |                                 0.0001 |                                 0.0069 |                                -0.045  |                                -46.8741 |                                 0.0001 |                                 0.0063 |                                -0.0396 |                                -54.4032 |                                 0.0001 |                                 0.0058 |                                -0.0347 |                                -61.4341 |                                 0.0001 |                                 0.0053 |                                -0.0304 |                                -67.9799 |                                 0.0001 |                                 0.0049 |                                -0.0266 |                                -74.0599 |                                 0.0001 |                                 0.0044 |                                -0.0233 |                                -79.6977 |                                 0.0001 |                                 0.004  |                                -0.0202 |                                -84.9187 |                                 0.0001 |                                 0.0036 |                                -0.0176 |                                -89.7488 |                                 0.0001 |                                 0.0032 |                                -0.0152 |                                -94.2139 |                                 0.0001 |                                 0.0028 |                                -0.013  |                                -98.3392 |                                 0.0001 |                                 0.0025 |                                -0.0111 |                               -102.149  |                                 0.0001 |                                 0.0021 |                                -0.0094 |                               -105.665  |

---

## get_speed
Calculate the speed of an option based on the Black Scholes Model: how much the gamma changes for a 1.00 change in the price of the underlying asset.

The speed is the rate of change of the gamma with respect to the price of the underlying asset.

The formula for the speed in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
\text{Speed} = -\exp\left(-q \cdot t\right) \cdot \left(\left(\frac{\phi(d_{1})}{S^{2} \cdot \sigma \cdot \sqrt{t}}\right)\right) \cdot \left(\left(\frac{d_{1}}{\sigma \cdot \sqrt{t}}\right) + 1\right)
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and $$\phi$$ is the standard normal probability density.

The Speed can be interpreted as follows:

- If Speed is positive, the option's Gamma rises as the underlying price rises, so the position's convexity builds up on the way up.
- If Speed is negative, the option's Gamma falls as the underlying price rises, which is the usual case just below the strike where Gamma is already close to its peak.

The speed of a call option and a put option are equal.

**Also known as:** DgammaDspot.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the speed values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["F"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_speed(
    strike_price_range=0.25, strike_step_size=1
).loc["F", ["2026-01-07", "2026-01-14", "2026-01-28"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-28 |
|---------------:|-------------:|-------------:|-------------:|
|              9 |       0      |       0      |      -0.0002 |
|             10 |       0      |      -0.0003 |      -0.0094 |
|             11 |      -0.0025 |      -0.0357 |      -0.0821 |
|             12 |      -0.3206 |      -0.3006 |      -0.181  |
|             13 |      -0.2865 |      -0.1279 |      -0.0636 |
|             14 |       0.5608 |       0.31   |       0.1256 |
|             15 |       0.0475 |       0.137  |       0.1331 |

---

## get_zomma
Calculate the zomma of an option based on the Black Scholes Model: how much the gamma changes for a 1.00 change in the volatility.

The zomma is the rate of change of the gamma with respect to the volatility.

The formula for the zomma in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Zomma} = \frac{\exp\left(-q \cdot t\right) \cdot (\phi(d_{1}) \cdot (d_{1} \cdot d_{2} - 1))}{S \cdot \sigma^{2} \cdot \sqrt{t}}
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and $$\phi$$ is the standard normal probability density. This is equivalently $$\frac{\Gamma \cdot (d_{1} \cdot d_{2} - 1)}{\sigma}$$.

The Zomma can be interpreted as follows:

- If Zomma is positive, the option's Gamma rises as implied volatility rises, which is typical for strikes well away from the money.
- If Zomma is negative, the option's Gamma falls as implied volatility rises, which is typical for strikes near the money where Gamma is already at its peak.

The zomma of a call option and a put option are equal.

**Also known as:** DgammaDvol.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the zomma values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- Zomma is reported unscaled, per 1.00 of volatility.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CSCO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_zomma(
    strike_price_range=0.15, strike_step_size=2
).loc["CSCO", ["2026-01-07", "2026-01-14", "2026-01-28"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-28 |
|---------------:|-------------:|-------------:|-------------:|
|             64 |       0      |       0.0022 |       0.0379 |
|             66 |       0.0002 |       0.0169 |       0.085  |
|             68 |       0.0062 |       0.0729 |       0.1319 |
|             70 |       0.0671 |       0.1714 |       0.1245 |
|             72 |       0.2478 |       0.177  |       0.0181 |
|             74 |       0.1558 |      -0.0714 |      -0.1588 |
|             76 |      -0.4946 |      -0.4013 |      -0.3027 |
|             78 |      -0.5371 |      -0.4263 |      -0.3183 |
|             80 |       0.1029 |      -0.1275 |      -0.2014 |
|             82 |       0.2942 |       0.1513 |      -0.032  |
|             84 |       0.1312 |       0.2137 |       0.0996 |
|             86 |       0.0274 |       0.1414 |       0.1536 |

---

## get_color
Calculate the color of an option based on the Black Scholes Model: how much the gamma changes as time passes.

The color, or gamma decay, is the rate of change of the gamma as time passes.

The formula for the color in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Color} = \exp\left(-q \cdot t\right) \cdot \left(\frac{\phi(d_{1})}{2 \cdot S \cdot t \cdot \sigma \cdot \sqrt{t}}\right) \cdot \left(2 \cdot q \cdot t + 1 + \left(\frac{2 \cdot (r - q) \cdot t - d_{2} \cdot \sigma \cdot \sqrt{t}}{\sigma \cdot \sqrt{t}}\right) \cdot d_{1}\right)
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and $$\phi$$ is the standard normal probability density.

The Color can be interpreted as follows:

- If Color is positive, the option's Gamma builds up with each day that passes, which is what happens to a near-the-money option as expiration approaches.
- If Color is negative, the option's Gamma bleeds away with each day that passes, which is what happens to a strike far from the money that is running out of time to reach it.

The color of a call option and a put option are equal. It is per year; divide it by 365 for the change in one day.

**Also known as:** gamma decay, DgammaDtime.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the color values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- This expression equals dGamma/dt, the change in Gamma as calendar time passes (the negative of the
derivative with respect to the remaining time to maturity t), so Color, like Theta, Charm and Veta, measures
the change per unit of time that passes. Tables that print the expression with a leading minus sign give the
derivative with respect to the time to maturity instead. The result is per year, matching Charm; divide by
365 for gamma decay per calendar day.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["PEP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_color(
    strike_price_range=0.15, strike_step_size=5
).loc["PEP", ["2026-01-07", "2026-01-14", "2026-01-28"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-28 |
|---------------:|-------------:|-------------:|-------------:|
|            120 |       0      |      -0.0035 |      -0.0324 |
|            125 |      -0.0026 |      -0.0528 |      -0.0911 |
|            130 |      -0.1388 |      -0.2563 |      -0.1154 |
|            135 |      -0.9333 |      -0.2702 |       0.0109 |
|            140 |       0.6316 |       0.475  |       0.2228 |
|            145 |       1.9639 |       0.756  |       0.2789 |
|            150 |      -0.8502 |       0.0104 |       0.1184 |
|            155 |      -0.6023 |      -0.3775 |      -0.0688 |
|            160 |      -0.069  |      -0.2174 |      -0.1353 |

---

## get_ultima
Calculate the ultima of an option based on the Black Scholes Model: how much the vomma changes for a 1.00 change in the volatility.

The ultima is the rate of change of the vomma with respect to the volatility.

The formula for the ultima in the Black-Scholes model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Ultima} = \left(-\frac{\text{Vega}}{\sigma^{2}}\right) \cdot \left(d_{1} \cdot d_{2} \cdot (1 - d_{1} \cdot d_{2}) + d_{1}^{2} + d_{2}^{2}\right)
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years, $$\phi$$ is the standard normal probability density and Vega is the unscaled vega.

The Ultima can be interpreted as follows:

- If Ultima is positive, the option's Vomma rises as implied volatility rises, so the volatility convexity of the position builds up in a rising volatility regime.
- If Ultima is negative, the option's Vomma falls as implied volatility rises, which is the usual case for strikes near the money.

The ultima of a call option and a put option are equal.

**Also known as:** DvommaDvol.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 19.
- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None which
means it will use the current dividend yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: the ultima values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- Vega in the formula is the unscaled $$S \cdot \exp\left(-q \cdot t\right) \cdot \phi(d_{1}) \cdot \sqrt{t}$$, i.e. the vega before the division
by 100 of the vega measure. Ultima itself is likewise reported unscaled, per 1.00 of volatility.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NKE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_ultima(
    strike_price_range=0.15, strike_step_size=2, expiration_time_range=91
).loc["NKE", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|             54 |     -30.462  |     -65.1596 |     -73.0513 |
|             56 |     -46.1469 |     -58.2358 |     -57.7726 |
|             58 |     -42.7099 |     -40.8971 |     -37.7182 |
|             60 |     -25.0057 |     -20.7534 |     -18.6318 |
|             62 |      -6.6506 |      -5.5439 |      -5.3419 |
|             64 |      -0.2363 |      -0.4387 |      -0.7623 |
|             66 |      -9.4787 |      -6.7179 |      -5.544  |
|             68 |     -28.2953 |     -21.9944 |     -18.308  |
|             70 |     -45.8728 |     -41.5316 |     -36.2623 |

---

## get_put_call_ratio
Calculate the put-call ratio of every expiry, by volume and by open interest: how many puts are traded or held per call, above one when more puts than calls are traded or held.

The put-call ratio compares the number of put options on an underlying with the number of call options. Puts gain when the price falls and calls when it rises, so the ratio shows how investors position around a stock: a ratio above one means more puts than calls, so more positions that gain from or protect against a fall, and a ratio below one the other way round.

The formula for the put-call ratio is as follows:

$$
\text{Volume Put-Call Ratio} = \frac{\text{Put Volume}}{\text{Call Volume}}
$$

$$
\text{Open Interest Put-Call Ratio} = \frac{\text{Put Open Interest}}{\text{Call Open Interest}}
$$

Where the volume is the number of contracts traded today and the open interest the number of contracts outstanding, each summed over all strikes of an expiry, from the option chains Yahoo Finance publishes. By volume it reflects today's trading, by open interest the positions that remain. After the expiries of a ticker, an All row gives the summed volume and open interest of every expiry shown and the ratios of those sums.

A high ratio is often read as bearish sentiment or as demand for protection, and a low one as optimism. Pan and Poteshman (2006) find that put-call ratios built from the volume of new positions opened by buyers predict stock returns over the following weeks, but that information sits in the opening trades of buyers, which the total volume here mixes with closing trades and with the trades of sellers.

A put is not always a bet on a fall: investors who own the stock buy puts as insurance, and the trader on the other side of every put is short it, so the same volume can come from bearish and bullish positions. Puts are also used in hedged trades (a long stock with a protective put, a conversion), which raise the ratio without any view on the price. Stocks differ in their normal level, as some have a habit of heavy put buying, so compare a stock's ratio with its own history rather than across stocks. Volume on a single day is noisy, and open interest is reported with a delay of a day. The max pain, the gamma exposure and the volatility skew read the same chains from other angles.

**Also known as:** PCR, put/call ratio.

**References:**

- paper | Pan, J. and Poteshman, A.M. (2006). "The Information in Option Volume for Future Stock Prices." Review of Financial Studies, 19(3), 871-908. [https://doi.org/10.1093/rfs/hhj024](https://doi.org/10.1093/rfs/hhj024){:target="_blank"}
- source | Yahoo Finance, [option chains](https://finance.yahoo.com/quote/AAPL/options/){:target="_blank"} (options)

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use. Defaults to
None, the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 6.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry, and over all of them ("All"), the Days to
Expiration, Call Volume, Put Volume, Volume Put-Call Ratio, Call Open Interest,
Put Open Interest and Open Interest Put-Call Ratio.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL", "TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_put_call_ratio(number_of_expirations=3)
```

Which returns:

|      |     |   Days to Expiration |   Call Volume |   Put Volume |   Volume Put-Call Ratio |   Call Open Interest |   Put Open Interest |   Open Interest Put-Call Ratio |
|:-----|:----|---------------------:|--------------:|-------------:|------------------------:|---------------------:|--------------------:|-------------------------------:|
| AAPL | All |                      |        117895 |       172939 |                  1.4669 |               467397 |              454917 |                         0.9733 |
| TSLA | All |                      |        222838 |       192067 |                  0.8619 |               383562 |              508747 |                         1.3264 |

---

## get_max_pain
Calculate the max pain strike of every expiry: the expiry price at which the options outstanding would pay their holders the least, the sum over every call of open interest times max(price - strike, 0) and over every put of open interest times max(strike - price, 0) being smallest.

Max pain is the price at which the options on a stock would expire with the least value to their holders. At expiration a call pays the amount by which the price exceeds its strike and a put the amount by which it falls short of it. Weighted by the open interest, these payouts add up to what all option holders receive at a given expiry price, and the max pain strike is the price where that sum is smallest.

The formula for the max pain is as follows:

$$
\text{Payout}(P) = \sum_{i=1}^{N_{c}} \text{OI}_{i} \cdot \max\left(P - K_{i}, 0\right) + \sum_{j=1}^{N_{p}} \text{OI}_{j} \cdot \max\left(K_{j} - P, 0\right)
$$

$$
\text{Distance to Max Pain} = \frac{\text{Max Pain}}{\text{Stock Price}} - 1
$$

Where P is an expiry price, $$K_{i}$$ and $$\text{OI}_{i}$$ the strike and open interest of each of the $$N_{c}$$ calls and $$K_{j}$$ and $$\text{OI}_{j}$$ those of each of the $$N_{p}$$ puts of the expiry, from the option chains Yahoo Finance publishes. The candidate prices are the listed strikes, and the max pain strike is the one with the smallest Payout. The Distance to Max Pain is how far it lies from the current price, as a decimal: -0.03 means the max pain strike is 3% below the price.

Option writers pay out the least there, and some traders expect the price to drift towards it as the expiry nears. There is some evidence for a pull towards strikes around expiry: Ni, Pearson and Poteshman (2005) find that the prices of stocks with listed options cluster at strike prices on expiration dates, which they trace to the hedging of option market makers and to traders who sell options and move the price. That is a pull towards strikes in general with heavy open interest, not a forecast of the max pain strike.

It is best read as a description of where open interest is concentrated. The calculation treats the open interest as if every holder were long and every writer short, while much of it is part of spreads and hedges whose payouts offset each other. Open interest is reported with a delay of a day and changes up to expiry, so the max pain of a far expiry moves a lot before it matters. For a stock that moves with the market, news and the market itself outweigh any pull towards a strike. The gamma exposure measures the hedging flows behind the pinning effect more directly, and the put-call ratio summarizes the same open interest.

**Also known as:** max pain, maximum pain, option pain.

**References:**

- paper | Ni, S.X., Pearson, N.D. and Poteshman, A.M. (2005). "Stock Price Clustering on Option Expiration Dates." Journal of Financial Economics, 78(1), 49-87. [https://doi.org/10.1016/j.jfineco.2004.08.005](https://doi.org/10.1016/j.jfineco.2004.08.005){:target="_blank"}
- source | Yahoo Finance, [option chains](https://finance.yahoo.com/quote/AAPL/options/){:target="_blank"} (options)

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use. Defaults to
None, the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 6.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry the Days to Expiration, Max Pain strike,
Stock Price and the Distance to Max Pain (as a fraction of the price).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_max_pain(number_of_expirations=4)
```

Which returns:

|      |            |   Days to Expiration |   Max Pain |   Stock Price |   Distance to Max Pain |
|:-----|:-----------|---------------------:|-----------:|--------------:|-----------------------:|
| AAPL | 2026-11-18 |                    2 |      355   |        352.78 |                 0.0063 |
| AAPL | 2026-11-20 |                    4 |      337.5 |        352.78 |                -0.0433 |
| AAPL | 2026-11-23 |                    7 |      355   |        352.78 |                 0.0063 |
| AAPL | 2026-11-25 |                    9 |      357.5 |        352.78 |                 0.0134 |

---

## get_gamma_exposure
Calculate the dealer gamma exposure (GEX): the dollar value of shares market makers would have to buy or sell for every 1% move in the underlying to keep their option books delta-neutral.

Gamma exposure (GEX) estimates how much stock the market makers who take the other side of option trades must buy or sell to stay hedged. A market maker hedges the options it holds with shares, and as the price moves the delta of each option changes by its gamma, so the hedge has to be adjusted. Summed over strikes and expiries and weighted by the open interest, this gives the dollar value of shares the dealers would trade for a 1% move in the underlying.

Following SqueezeMetrics (2017), dealers are assumed long the calls and short the puts that investors trade, so the exposure is positive for calls and negative for puts.

The formula for the gamma exposure is as follows:

$$
\text{Gamma Exposure} = \Gamma \cdot \text{Open Interest} \cdot 100 \cdot \text{Price}^{2} \cdot 0.01
$$

Where $$\Gamma$$ is the gamma of each option, 100 the number of shares per contract, Price the price of the underlying and 0.01 the 1% move.

With positive exposure dealers buy dips and sell rallies, which dampens volatility; with negative exposure they trade in the direction of the move and amplify it. The gamma flip point is the price at which the total exposure changes sign.

**Also known as:** GEX, dealer gamma exposure, net gamma exposure.

**References:**

- paper | SqueezeMetrics (2017). "Gamma Exposure (GEX)." White paper.

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to include. Defaults
to None, the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to include
when no dates are given, at least 1. Defaults to 6.
- <u>by_strike (bool, optional):</u> Whether to return the exposure per strike instead of
the totals. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Stock Price, Call, Put and Net Gamma Exposure (in
dollars per 1% move) and the Gamma Flip Point; or, when returned per strike, the
Call, Put and Net Gamma Exposure per ticker and strike.

**Notes:**

- The assumption about who holds which side is the main uncertainty: when
investors sell calls (covered calls) the sign of that part flips.
- Gamma uses each option's own implied volatility, solved from its mid price with the
Black-Scholes formula as `get_implied_volatility` does, so the exposure agrees with
`get_implied_volatility` of the same chain. Where the price admits no solution (no
quote, or a price outside the no-arbitrage bounds) the implied volatility Yahoo
Finance quotes is used.
- The stock price is the price of the underlying quoted with the live option chain
(Yahoo Finance's regular market price), so both come from the same moment; when
the chain quotes none, the traded Close of the last historical date is used. The
implied volatilities and the gamma use the risk free rate of the last historical
date and the yield of the dividends projected before the expiry (both continuously compounded), so leave `end_date` at
today: a warning is logged when the history ends more than 5 days before today.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["QQQ", "AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_gamma_exposure()
```

Which returns:

|      |   Stock Price |   Call Gamma Exposure |   Put Gamma Exposure |   Net Gamma Exposure |   Gamma Flip Point |
|:-----|--------------:|----------------------:|---------------------:|---------------------:|-------------------:|
| QQQ  |        650.99 |           2.14996e+09 |         -2.08893e+09 |          6.10351e+07 |            650.208 |
| AAPL |        358.54 |           3.62448e+08 |         -1.84064e+08 |          1.78383e+08 |            352.148 |

---

## get_implied_volatility_term_structure
Calculate the term structure of implied volatility: the at-the-money implied volatility of every expiry, interpolated at the current price and averaged over calls and puts.

The term structure of implied volatility shows how the volatility the options market prices in changes with the time to expiration. Taking the at-the-money volatility of each expiry, averaged over calls and puts, leaves out the effect of the strike, so the curve shows how much movement the market expects over each horizon: whether it sees a calm or a turbulent stretch ahead, and when.

The formula for the at-the-money volatility of an expiry is as follows:

$$
\text{ATM Volatility} = \frac{\text{IV}_{\text{call}}(S) + \text{IV}_{\text{put}}(S)}{2}
$$

Where S is the current price of the underlying and $$\text{IV}_{\text{call}}(S)$$ and $$\text{IV}_{\text{put}}(S)$$ the implied volatilities of the calls and of the puts of that expiry, interpolated linearly between the two listed strikes around S, from the option chains Yahoo Finance publishes. Strikes without a positive implied volatility are left out, and an expiry with fewer than two such strikes on a side uses the other side alone. The volatilities are annualized, as decimals.

A curve in which longer expiries carry a higher volatility is in contango. An inverted curve, with short-dated options dearer than long-dated ones, shows that the market expects more movement soon than later, as before an earnings release or in a sell-off. Gatheral (2006) treats the term structure as one dimension of the volatility surface, and Vasquez (2017) finds that the slope of a stock's term structure predicts the returns of its options, so the shape carries information beyond the level.

A single event in the life of short expiries, such as an earnings date, lifts their implied volatility without saying anything about the market's view of later periods; the implied move isolates that. The implied volatilities come from quoted prices, which for far expiries and illiquid strikes can be stale or wide, so the far end of the curve is less reliable than the near end. Interpolating linearly in the strike ignores the curvature of the skew, and an at-the-money volatility near the edge of the listed strikes can be off. The volatility skew shows the strike dimension of the same chains, and the model-free implied volatility, the variance swap and the volatility risk premium of the same module measure the expected volatility of an expiry from all strikes.

**Also known as:** volatility term structure, IV curve, volatility curve.

**References:**

- paper | Gatheral, J. (2006). "The Volatility Surface: A Practitioner's Guide." Wiley.
- paper | Vasquez, A. (2017). "Equity Volatility Term Structures and the Cross Section of Option Returns." Journal of Financial and Quantitative Analysis, 52(6), 2727-2754. [https://doi.org/10.1017/S002210901700076X](https://doi.org/10.1017/S002210901700076X){:target="_blank"}
- source | Yahoo Finance, [option chains](https://finance.yahoo.com/quote/AAPL/options/){:target="_blank"} (options)

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use. Defaults to
None, the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 10.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry the Days to Expiration and the At-the-Money
Volatility (annualized, as a decimal).

**Notes:**

- The stock price is the price of the underlying quoted with the live option chain
(Yahoo Finance's regular market price), so both come from the same moment; when
the chain quotes none, the traded Close of the last historical date is used. The
risk free rate and dividend yield come from the historical data as well, so
leave `end_date` at today: a warning is logged when the history ends more than 5
days before today.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL", "TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_implied_volatility_term_structure(number_of_expirations=5)
```

Which returns:

|      |            |   Days to Expiration |   At-the-Money Volatility |
|:-----|:-----------|---------------------:|--------------------------:|
| AAPL | 2026-11-18 |                    2 |                    0.2889 |
| AAPL | 2026-11-20 |                    4 |                    0.2983 |
| AAPL | 2026-11-23 |                    7 |                    0.2516 |
| AAPL | 2026-11-25 |                    9 |                    0.2711 |
| AAPL | 2026-11-27 |                   11 |                    0.2508 |
| TSLA | 2026-11-18 |                    2 |                    0.6121 |
| TSLA | 2026-11-20 |                    4 |                    0.6225 |
| TSLA | 2026-11-23 |                    7 |                    0.526  |
| TSLA | 2026-11-25 |                    9 |                    0.5349 |
| TSLA | 2026-11-27 |                   11 |                    0.5078 |

---

## get_volatility_skew
Calculate the volatility skew of every expiry: how much more the market pays for downside than for upside protection (the risk reversal) and how much both tails cost relative to the centre (the butterfly), from the 25-delta and 10-delta options, so skew compares across underlyings and dates.

The volatility skew describes how implied volatility differs across the strikes of one expiry. Measuring it at a fixed delta rather than at a fixed strike makes it comparable across underlyings and dates. Two measures summarise it: the risk reversal, how much more the market pays for downside than for upside protection, and the butterfly, how much both tails cost relative to the centre.

The formula for the risk reversal and the butterfly at each delta is as follows:

$$
\text{Risk Reversal}(\Delta) = \text{IV}_{\text{Call}}(\Delta) - \text{IV}_{\text{Put}}(\Delta)
$$

$$
\text{Butterfly}(\Delta) = \frac{\text{IV}_{\text{Call}}(\Delta) + \text{IV}_{\text{Put}}(\Delta)}{2} - \text{ATM IV}
$$

Where $$\Delta$$ is the delta of the options (25 for 0.25), $$\text{IV}_{\text{Call}}(\Delta)$$ and $$\text{IV}_{\text{Put}}(\Delta)$$ the implied volatility of the call and the put with that delta and ATM IV the at-the-money volatility.

For equities the risk reversal is usually negative: out-of-the-money puts are dearer than calls. A more negative risk reversal means more fear of a fall, and a higher butterfly a more curved smile: the market prices large moves either way as more likely than a normal distribution does. The 10-delta options lie further in the tails, so their risk reversal and butterfly show the price of crash and tail protection that the 25-delta options only partly reflect.

**Also known as:** volatility smirk, implied volatility skew.

**References:**

- paper | Gatheral, J. (2006). "The Volatility Surface: A Practitioner's Guide." Wiley.
- paper | Clark, I. J. (2011). "Foreign Exchange Option Pricing: A Practitioner's Guide." Wiley.

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use. Defaults to
None, the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 6.
- <u>deltas (list[float] &#124; None, optional):</u> The absolute deltas of the wings, each
between 0 and 0.5. Defaults to None, which uses 0.25 and 0.10.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry the Days to Expiration, per delta the Put
Volatility, the At-the-Money Volatility, per delta the Call Volatility, and per
delta the Risk Reversal and Butterfly (decimals), such as "25-Delta Risk
Reversal" and "10-Delta Butterfly".

**Notes:**

- The stock price is the price of the underlying quoted with the live option chain
(Yahoo Finance's regular market price), so both come from the same moment; when
the chain quotes none, the traded Close of the last historical date is used. The
implied volatilities and the deltas use the risk free rate of the last historical
date and the yield of the dividends projected before the expiry (both continuously compounded), so leave `end_date` at
today: a warning is logged when the history ends more than 5 days before today.
- A delta that the quoted strikes of an expiry do not reach (often 10 delta on the
nearest expiries, which list few far out-of-the-money strikes) is NaN.
- Risk Reversal(Delta) and Butterfly(Delta) are the Delta-Delta Risk Reversal and Butterfly columns.
- The implied volatility of each option is solved from its mid price with the Black-Scholes formula, the
continuously compounded risk free rate and dividend yield, as `get_implied_volatility` does, so the skew
agrees with `get_implied_volatility` of the same chain. Where the price admits no solution (no quote, or a
price outside the no-arbitrage bounds) the implied volatility Yahoo Finance quotes is used. The delta of
each option is its Black-Scholes spot delta, e^(-qT) N(d1) for a call and -e^(-qT) N(-d1) for a put, from
that implied volatility, and the volatility at exactly the delta is interpolated linearly in delta between
the quoted strikes around it (not from a fitted smile). The at-the-money volatility is that of calls and
puts interpolated at the stock price and averaged.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["QQQ", "AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_volatility_skew(
    number_of_expirations=3,
    show_columns=["At-the-Money Volatility", "25-Delta Risk Reversal", "10-Delta Risk Reversal"],
)
```

Which returns:

|      |            |   At-the-Money Volatility |   25-Delta Risk Reversal |   10-Delta Risk Reversal |
|:-----|:-----------|--------------------------:|-------------------------:|-------------------------:|
| QQQ  | 2026-11-30 |                    0.2501 |                  -0.0919 |                  -0.1139 |
| QQQ  | 2026-12-01 |                    0.2889 |                  -0.0956 |                  -0.1337 |
| QQQ  | 2026-12-02 |                    0.3073 |                  -0.1022 |                  -0.1542 |
| AAPL | 2026-11-30 |                    0.1668 |                  -0.0298 |                  -0.0572 |
| AAPL | 2026-12-02 |                    0.2059 |                  -0.0417 |                  -0.0913 |
| AAPL | 2026-12-04 |                    0.2215 |                  -0.0472 |                  -0.101  |

---

## get_implied_move
Calculate the move the options market expects up to every expiry: the size of the move, in either direction, that the price of the at-the-money straddle (buying the call and the put at the strike closest to the current price) prices in.

The implied move is the size of the price move, in either direction, that the options market expects up to an expiry. It is read from the at-the-money straddle, buying the call and the put at the strike closest to the current price. The straddle pays the absolute move, so its price is the market's expected size of the move, regardless of direction.

The formula for the implied move is as follows:

$$
\text{Implied Move} = \frac{\text{Call Price} + \text{Put Price}}{\text{Stock Price}}
$$

$$
\text{Upper Range} = \text{Stock Price} + \text{Straddle Price}
$$

$$
\text{Lower Range} = \text{Stock Price} - \text{Straddle Price}
$$

$$
\text{Bid Ask Spread} = \frac{\text{Call Ask} - \text{Call Bid} + \text{Put Ask} - \text{Put Bid}}{\text{Straddle Price}}
$$

Where the Straddle Price is the Call Price plus the Put Price. The Upper and Lower Range give the range the market expects the price to end in, and the Bid Ask Spread shows how firmly the straddle is quoted.

Around earnings the first expiry after the next earnings date gives the move the market prices for the earnings announcement (an expiry on the announcement day itself settles at that day's close, before an announcement made after the close).

**Also known as:** expected move, straddle-implied move.

**References:**

- source | Yahoo Finance, [option chains](https://finance.yahoo.com/quote/AAPL/options/){:target="_blank"} (options)
- source | FinancialModelingPrep, [Earnings Report](https://site.financialmodelingprep.com/developer/docs/stable/earnings-company){:target="_blank"} (earnings)

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use. Defaults to
None, the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 4.
- <u>around_earnings (bool, optional):</u> Whether to use the first expiry after the next
earnings date instead. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry the Days to Expiration, Straddle Strike,
Straddle Price, Bid-Ask Spread (as a fraction of the straddle price), Last Trade
Legs, Implied Move (as a fraction of the price) and the Lower and Upper Price of
the expected range.

**Notes:**

- The move up to an expiry after earnings also includes the ordinary daily moves
until then; the closer the expiry is to the announcement, the purer the measure.
- The prices are the middle of the bid and ask, or the last traded price of an option
without a two-sided quote that is still held or traded. The Bid-Ask Spread shows
how firmly the straddle is quoted (NaN when a leg has no two-sided quote) and the
Last Trade Legs how many of the two legs (0, 1 or 2) are priced from their last
trade, which can be days or weeks old.
- A warning names the ticker, expiry and strike when a leg is priced from its last
trade (with its last trade date and open interest) or when the bid-ask spread is
wider than half the straddle (above 0.5), as the implied move then may not reflect
the live market. Outside US market hours Yahoo Finance reports a bid and ask of 0,
so every leg is priced from its last trade; one warning then names the expiries.
- The stock price is the price of the underlying quoted with the live option chain
(Yahoo Finance's regular market price), so both come from the same moment; when
the chain quotes none, the traded Close of the last historical date is used. The
risk free rate and dividend yield come from the historical data as well, so
leave `end_date` at today: a warning is logged when the history ends more than 5
days before today.
- The Upper and Lower Range are the Expected Range and the Bid Ask Spread is the Bid-Ask Spread column.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL", "NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_implied_move(around_earnings=True)
```

Which returns:

|      |            | Earnings Date   |   Days to Expiration |   Straddle Strike |   Straddle Price |   Bid-Ask Spread |   Last Trade Legs |   Implied Move |   Lower Price |   Upper Price |
|:-----|:-----------|:----------------|---------------------:|------------------:|-----------------:|-----------------:|------------------:|---------------:|--------------:|--------------:|
| AAPL | 2027-02-19 | 2027-02-04      |                   85 |               360 |           36.925 |           0.0447 |                 0 |         0.1038 |       318.655 |       392.505 |
| NVDA | 2027-03-19 | 2027-02-24      |                  113 |               150 |           38.725 |           0.0374 |                 0 |         0.2594 |       110.575 |       188.025 |

---

## get_earnings_volatility
Calculate how far the options market expects the stock price to move on the next earnings announcement itself, apart from the ordinary moves of the days around it.

The options that expire after an earnings announcement cost more than their ordinary days explain. The implied move of `get_implied_move` contains both, and thus grows with the days up to the expiry. This method separates the two, so that the announcements of companies can be compared, also when they are weeks away or when the first expiry after them is not close.

The formula for the earnings volatility is as follows:

$$
w(T) = \sigma(T)^{2} \cdot T
$$

$$
\text{Earnings Volatility} = \sqrt{w_{\text{after},t} - w_{\text{before},t}}
$$

$$
\text{Expected Earnings Move} = 4 \cdot N\left(\frac{\text{Earnings Volatility}}{2}\right) - 2
$$

$$
\text{Earnings Share} = \frac{\text{Earnings Volatility}^{2}}{w(T_{1})}
$$

Where $$\sigma(T)$$ is the implied volatility at the forward price of the expiry at time T in years, w its variance up to that expiry, t the time of the announcement, $$T_{1}$$ the first expiry after it and N the cumulative standard normal distribution. The variance of the ordinary days grows with time and that of the announcement is added at once, so w makes a step at t. $$w_{\text{before}}$$ and $$w_{\text{after}}$$ are the lines through w of the two closest expiries before and after the announcement, and the difference between them at t is the step.

Without an expiry before the announcement the ordinary volatility before it is taken equal to the one after, which gives the term structure estimator of Dubinsky, Johannes, Kaeck and Seeger (2019):

$$
\text{Earnings Volatility} = \sqrt{\frac{\sigma(T_{1})^{2} - \sigma(T_{2})^{2}}{\frac{1}{T_{1}} - \frac{1}{T_{2}}}}
$$

The Volatility After is what the implied volatility of these options falls to after the announcement if nothing else changes, known as the volatility crush. Compare the Expected Earnings Move with the price reactions of `toolkit.get_earnings_surprise` to see whether the options price a larger move than the company usually makes.

**Also known as:** implied earnings move, earnings jump volatility, event volatility, implied event move.

**References:**

- paper | Dubinsky, A., Johannes, M., Kaeck, A. and Seeger, N.J. (2019). "Option Pricing of Earnings Announcement Risks." The Review of Financial Studies, 32(2), 646-687.
- paper | Leung, T. and Santoli, M. (2014). "Accounting for Earnings Announcements in the Pricing of Equity Options." Journal of Financial Engineering, 1(4), 1450031.
- source | Yahoo Finance, [option chains](https://finance.yahoo.com/quote/AAPL/options/){:target="_blank"} (options)
- source | FinancialModelingPrep, [Earnings Report](https://site.financialmodelingprep.com/developer/docs/stable/earnings-company){:target="_blank"} (earnings)

**Args:**

- <u>earnings_dates (str &#124; dict[str, str] &#124; None, optional):</u> The date of the next announcement
(YYYY-MM-DD), one for all tickers or a dictionary with one per ticker. Another event,
such as a court ruling or a trial result, works as well. Defaults to None, which
retrieves the next earnings date of every ticker.
- <u>american_option (bool &#124; None, optional):</u> Whether the options can be exercised early.
Defaults to None, which is False for an index (a ticker that starts with ^, other
than ^OEX) and True for the others.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Earnings Date, the Days to Earnings, the Earnings Volatility and
Expected Earnings Move (not per year), the first Expiration after the announcement and its
At-the-Money Volatility, the ordinary Volatility Before and Volatility After the announcement
(per year), the Earnings Share of the variance up to that expiration, and the number of
Expiries used.

**Raises:**

InvalidArgumentError: If an earnings date is not a date, lies in the past or belongs to
another ticker, or if no dates are given and there is no source for them.

**Notes:**

- The announcement is placed at the close of its date. One before the opening moves the price that same day,
which hardly matters as both lines are read at the same time. An expiry on the date itself is not used,
as it is unknown whether it includes the announcement.
- An unconfirmed date that is off by more than the days to the next expiry puts expiries on the wrong side of the
announcement, and the result is then wrong as well. A Volatility After far above the Volatility
Before can show that the options expect the announcement later.
- Any other event between the closest expiries on both sides, such as a decision on interest rates, counts as
part of the step.
- Expiries more than 60 days after the announcement are left out as they can contain the next one, and those
before it with fewer than 5 days left as well. With one expiry after the announcement the ordinary
volatility before it is used on both sides.
- The volatilities are risk-neutral and include any premium that buyers of these options pay.
- The volatility is NaN, with a warning, when the variance makes no upward step at the announcement. For a small
expected move the noise in the quotes can be larger than the step.
- Outside US market hours Yahoo Finance can report a bid and ask of 0, and the values are NaN.
- Related measures: `get_implied_move`, `get_implied_volatility_term_structure`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["JPM", "NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_earnings_volatility(
    earnings_dates={"JPM": "2027-01-14", "NVDA": "2027-02-24"}
)
```

Which returns:

| Ticker   | Earnings Date   |   Days to Earnings |   Earnings Volatility |   Expected Earnings Move | Expiration   |   At-the-Money Volatility |   Volatility Before |   Volatility After |   Earnings Share |   Expiries |
|:---------|:----------------|-------------------:|----------------------:|-------------------------:|:-------------|--------------------------:|--------------------:|-------------------:|-----------------:|-----------:|
| JPM      | 2027-01-14      |                 14 |                0.0451 |                   0.036  | 2027-01-15   |                    0.3123 |              0.2212 |             0.1914 |           0.507  |          3 |
| NVDA     | 2027-02-24      |                 55 |                0.0862 |                   0.0687 | 2027-03-19   |                    0.5257 |              0.4907 |             0.4623 |           0.1258 |          4 |

---

## get_model_free_implied_volatility
Calculate the model-free implied volatility with the Cboe VIX methodology, for any ticker with listed options: the volatility the options market expects over the coming days, without a pricing model.

Model-free implied volatility is the volatility the options market expects over a coming period, read from option prices without a pricing model. Rather than inverting a model such as Black-Scholes for one option, it reads the expected variance directly from the prices of out-of-the-money options across all strikes, weighted by 1/K², for the two expiries around the target maturity, and interpolates their variances to a constant maturity. This is the methodology of the Cboe Volatility Index (VIX).

The formula for the model-free implied volatility is as follows:

$$
\sigma^{2} = \frac{2}{T} \cdot \sum_{i=1}^{n} \frac{\Delta K_{i}}{K_{i}^{2}} \cdot \exp\left(R \cdot T\right) \cdot Q(K_{i}) - \frac{1}{T} \cdot \left(\frac{F}{K_{0}} - 1\right)^{2}
$$

$$
\text{Volatility} = \sqrt{\text{Variance}(\texttt{days})}
$$

Where T is the time to expiration in years, $$K_{i}$$ the strike of the i-th out-of-the-money option, $$\Delta K_{i}$$ the interval between the strikes around it, $$Q(K_{i})$$ the midpoint of its bid and ask, R the continuously compounded risk free rate, F the forward price and $$K_{0}$$ the first strike at or below the forward price. The variance of the two expiries is interpolated at the target number of days.

Applied to the S&P 500 index options ("^SPX") over 30 days it approximates the VIX, which differs in that the Cboe counts the time to expiry in minutes, uses Treasury rates for each expiry and the Friday expiries between 23 and 37 days away. For a single stock it gives the equivalent volatility index.

**Also known as:** MFIV, VIX-style implied volatility.

**References:**

- paper | Cboe Global Markets (2023). "Cboe Volatility Index (VIX) White Paper."
- paper | Britten-Jones, M. and Neuberger, A. (2000). "Option Prices, Implied Price Processes, and Stochastic Volatility." The Journal of Finance, 55(2), 839-866.

**Args:**

- <u>days (int, optional):</u> The constant maturity in calendar days, at least 1. Defaults to 30.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Near-Term and Next-Term Expiration and Volatility,
the Forward Price and the Model-Free Implied Volatility (annualized, as a
decimal).

**Notes:**

- Options without a bid are left out of the strip, as in the Cboe method. Outside
market hours Yahoo Finance reports a bid and ask of 0, so a ValueError names the
ticker and expiry. Last traded prices are not used instead: they are of different
moments of the session, so put-call parity and the tails no longer agree.
- A target shorter than the nearest usable expiry (at least 7 days away) is
extrapolated from the two nearest terms, as in the Cboe method. A target beyond
the longest usable expiry raises a ValueError naming the ticker and that expiry,
since there is no later term to interpolate towards.
- The time to each expiry runs from the current time to 16:00 New York time on the
expiration date, in minutes over the 525,600 minutes of a year as in the Cboe method, and
the variance of a term and its weight in the interpolation use that same time.
- The risk free rate comes from the historical data, so leave `end_date` at today: a
warning is logged when the history ends more than 5 days before today.
- Variance(days) in the formula is the variance interpolated between the two expiries at the days
argument.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["^SPX", "AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_model_free_implied_volatility()
```

Which returns:

|      | Near-Term Expiration   | Next-Term Expiration   |   Near-Term Volatility |   Next-Term Volatility |   Forward Price |   Model-Free Implied Volatility |
|:-----|:-----------------------|:-----------------------|-----------------------:|-----------------------:|----------------:|--------------------------------:|
| ^SPX | 2026-12-16             | 2026-12-17             |                 0.2274 |                 0.2284 |        7436.64  |                          0.2276 |
| AAPL | 2026-12-11             | 2026-12-18             |                 0.2655 |                 0.2724 |         353.871 |                          0.2709 |

---

## get_volatility_risk_premium
Calculate the volatility risk premium: the model-free implied volatility over the coming days minus the volatility the stock actually realized over the same span in the past, and the same in variance units.

The volatility risk premium is the gap between the volatility the options market prices in and the volatility the stock actually delivers. Implied volatility usually exceeds realized volatility (Carr and Wu, 2009), a premium investors pay for protection and option sellers earn. A premium that turns negative means the market prices less movement than it has just seen.

The formula for the volatility risk premium is as follows:

$$
\text{Realized Volatility} = \operatorname{std}\left(\text{Return}\right) \cdot \sqrt{252}
$$

$$
\text{Volatility Risk Premium} = \text{Implied Volatility} - \text{Realized Volatility}
$$

$$
\text{Variance Risk Premium} = \text{Implied Volatility}^{2} - \text{Realized Volatility}^{2}
$$

Where Implied Volatility is the model-free implied volatility and $$\operatorname{std}\left(\text{Return}\right)$$ the standard deviation of the daily returns over the same number of calendar days in the past.

Both compare the implied figure with the realized one of the past, which is known today, as Bollerslev, Tauchen and Zhou (2009) do. Carr and Wu (2009) measure the premium after the fact instead: the variance realized over the coming days minus the variance swap rate, which is negative on average.

**Also known as:** VRP, variance risk premium.

**References:**

- paper | Bollerslev, T., Tauchen, G. and Zhou, H. (2009). "Expected Stock Returns and Variance Risk Premia." The Review of Financial Studies, 22(11), 4463-4492.
- paper | Carr, P. and Wu, L. (2009). "Variance Risk Premiums." The Review of Financial Studies, 22(3), 1311-1341.

**Args:**

- <u>days (int, optional):</u> The horizon in calendar days of both volatilities, at least 1.
Defaults to 30.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Implied Volatility, Realized Volatility, Volatility
Risk Premium, Variance Risk Premium and the ratio of implied to realized
volatility.

**Notes:**

- The realized volatility covers the last `days` calendar days of the historical
data, while the implied volatility comes from the live option chains. Leave
`end_date` at today so both describe the same moment: a warning is logged when the
history ends more than 5 days before today.
- A `days` beyond the longest usable expiry raises a ValueError, see
`get_model_free_implied_volatility`.
- The realized volatility is the standard deviation of the daily returns over the last days calendar days,
annualized with the square root of 252.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["QQQ", "AAPL", "TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_volatility_risk_premium()
```

Which returns:

|      |   Implied Volatility |   Realized Volatility |   Volatility Risk Premium |   Variance Risk Premium |   Implied to Realized Ratio |
|:-----|---------------------:|----------------------:|--------------------------:|------------------------:|----------------------------:|
| QQQ  |               0.3272 |                0.3555 |                   -0.0283 |                 -0.0193 |                      0.9203 |
| AAPL |               0.2709 |                0.2745 |                   -0.0036 |                 -0.002  |                      0.9867 |
| TSLA |               0.5498 |                0.5943 |                   -0.0445 |                 -0.0509 |                      0.9251 |

---

## get_risk_neutral_moments
Calculate the risk-neutral (option-implied) volatility, skewness and kurtosis of the log return up to every expiry: the shape of the return distribution that the option prices imply, with the method of Bakshi, Kapadia and Madan (2003).

The risk-neutral moments describe the shape of the return distribution that option prices imply. Any payoff can be built from a position in the underlying and a strip of out-of-the-money options (Carr and Madan, 2001), so the prices of the quadratic, cubic and quartic contracts on the log return follow from the option prices, and with them the volatility, skewness and kurtosis the market prices in, without a pricing model.

The formula for the risk-neutral moments is as follows:

$$
V = \sum_{i=1}^{n} \frac{2 \cdot (1 - y_{i}) \cdot Q(K_{i}) \cdot \Delta K_{i}}{K_{i}^{2}}
$$

$$
W = \sum_{i=1}^{n} \frac{\left(6 \cdot y_{i} - 3 \cdot y_{i}^{2}\right) \cdot Q(K_{i}) \cdot \Delta K_{i}}{K_{i}^{2}}
$$

$$
X = \sum_{i=1}^{n} \frac{\left(12 \cdot y_{i}^{2} - 4 \cdot y_{i}^{3}\right) \cdot Q(K_{i}) \cdot \Delta K_{i}}{K_{i}^{2}}
$$

$$
\mu = \frac{F}{K_{0}} - 1 - \frac{\exp\left(r \cdot T\right) \cdot V}{2} - \frac{\exp\left(r \cdot T\right) \cdot W}{6} - \frac{\exp\left(r \cdot T\right) \cdot X}{24}
$$

$$
\text{Skewness} = \frac{\exp\left(r \cdot T\right) \cdot W - 3 \cdot \mu \cdot \exp\left(r \cdot T\right) \cdot V + 2 \cdot \mu^{3}}{\left(\exp\left(r \cdot T\right) \cdot V - \mu^{2}\right)^{3/2}}
$$

$$
\text{Kurtosis} = \frac{\exp\left(r \cdot T\right) \cdot X - 4 \cdot \mu \cdot \exp\left(r \cdot T\right) \cdot W + 6 \cdot \exp\left(r \cdot T\right) \cdot \mu^{2} \cdot V - 3 \cdot \mu^{4}}{\left(\exp\left(r \cdot T\right) \cdot V - \mu^{2}\right)^{2}}
$$

$$
\text{Volatility} = \sqrt{\frac{\exp\left(r \cdot T\right) \cdot V - \mu^{2}}{T}}
$$

$$
\text{Expected Log Return} = \mu - \ln\left(\frac{F}{K_{0}}\right)
$$

Where $$R = \ln\left(\frac{S_{T}}{K_{0}}\right)$$ is the log return, $$y_{i} = \ln\left(\frac{K_{i}}{K_{0}}\right)$$, $$K_{i}$$, $$Q(K_{i})$$ and $$\Delta K_{i}$$ the strikes, prices and intervals of the VIX methodology, F the forward price, $$K_{0}$$ the first strike at or below it, r the continuously compounded risk free rate and T the time to expiration in years. V, W and X are the prices of the quadratic, cubic and quartic contracts and the Expected Log Return is $$\mathbb{E}\left[\ln\left(\frac{S_{T}}{F}\right)\right]$$.

A negative skewness means the options price a larger chance of a fall than of a rise of the same size; a kurtosis above 3 means fatter tails than a normal distribution.

**Also known as:** BKM moments, option-implied moments.

**References:**

- paper | Bakshi, G., Kapadia, N. and Madan, D. (2003). "Stock Return Characteristics, Skew Laws, and the Differential Pricing of Individual Equity Options." The Review of Financial Studies, 16(1), 101-143.
- paper | Carr, P. and Madan, D. (2001). "Optimal Positioning in Derivative Securities." Quantitative Finance, 1(1), 19-37.
- paper | Cboe Global Markets (2023). "Cboe Volatility Index (VIX) White Paper."

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use. Defaults to
None, the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 4.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry the Days to Expiration, Forward Price,
Expected Log Return (relative to the forward price, over the time to
expiration), Volatility (annualized), Skewness and Kurtosis of the log return.

**Notes:**

- The sums approximate the integrals over the strikes, so the moments depend on how
finely the strikes are spaced and how far they reach into the tails; the kurtosis is
the most sensitive. On a Black-Scholes chain (20% volatility, 30 days) with strikes
from 50% to 150% of the price, the kurtosis is within 0.031 of the normal value of 3
(and the skewness within 0.001 of 0) for strikes 1% of the price apart, and within
0.001 for strikes 0.1% apart; strikes from 10% to 190% give the same values, as the
options beyond 50% and 150% are worth almost nothing. The reach matters when the
strip ends within a few standard deviations of the price: from 80% to 120% (3.5
standard deviations) the kurtosis is 0.008 low at the finest spacing.
- Prices are the middle of the bid and ask, or the last price of an option with
volume or open interest when there is no two-sided quote. Outside market hours,
when bids are missing, an expiry has no strip and its moments are NaN.
- The time to each expiry runs from the current time to 16:00 New York time on the
expiration date, in minutes over the 525,600 minutes of a year. The risk free rate
comes from the historical data, so leave `end_date` at today: a warning is logged
when the history ends more than 5 days before today.
- The integrals of the paper are discretised as in the Cboe VIX methodology: the forward price F follows from
put-call parity at the strike where call and put prices are closest, $$K_{0}$$ is the first strike at or below it,
$$Q(K_{i})$$ is the put price below $$K_{0}$$, the call price above and their average at $$K_{0}$$, and $$\Delta K_{i}$$
is half the distance between the neighbouring strikes (the distance to the one neighbour at the ends). Puts and
calls are added away from $$K_{0}$$ while they have a bid, up to two consecutive strikes without one.
- The paper expands around the spot price without dividends (F / S = e^(rT)); the expansion around $$K_{0}$$
keeps the replication exact and takes in dividends through the forward price, and leaves the skewness and
kurtosis unchanged.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["^SPX", "AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_risk_neutral_moments(
    number_of_expirations=3, show_columns=["Volatility", "Skewness", "Kurtosis"]
)
```

Which returns:

|      |            |   Volatility |   Skewness |   Kurtosis |
|:-----|:-----------|-------------:|-----------:|-----------:|
| ^SPX | 2026-11-19 |       0.2852 |    -0.9794 |    10.6888 |
| ^SPX | 2026-11-20 |       0.2745 |    -2.5062 |    28.0073 |
| ^SPX | 2026-11-23 |       0.2381 |    -3.069  |    41.0756 |
| AAPL | 2026-11-20 |       0.3401 |    -1.4245 |    12.0253 |
| AAPL | 2026-11-23 |       0.2615 |    -1.4104 |     9.5121 |
| AAPL | 2026-11-25 |       0.2763 |    -1.4946 |     8.8768 |

---

## get_skew_index
Calculate a SKEW index with the Cboe SKEW Index methodology, for any ticker with listed options: the risk-neutral skewness S of the log return over the coming days, read from the prices of out-of-the-money options and expressed as 100 - 10 S.

The SKEW index measures the tail risk the options market prices in: the risk-neutral skewness of the log return, read from the prices of out-of-the-money options and expressed on a scale on which 100 is a symmetric distribution. The higher the index, the more the options price a large fall.

The formula for the skewness of each expiry is as follows:

$$
P_{1} = -\exp\left(r \cdot T\right) \cdot \sum_{i=1}^{n} \frac{Q(K_{i}) \cdot \Delta K_{i}}{K_{i}^{2}} + \epsilon_{1}
$$

$$
P_{2} = \exp\left(r \cdot T\right) \cdot \sum_{i=1}^{n} \frac{2 \cdot (1 - y_{i}) \cdot Q(K_{i}) \cdot \Delta K_{i}}{K_{i}^{2}} + \epsilon_{2}
$$

$$
P_{3} = \exp\left(r \cdot T\right) \cdot \sum_{i=1}^{n} \frac{3 \cdot \left(2 \cdot y_{i} - y_{i}^{2}\right) \cdot Q(K_{i}) \cdot \Delta K_{i}}{K_{i}^{2}} + \epsilon_{3}
$$

$$
\epsilon_{1} = -\left(1 + \ln\left(\frac{F_{0}}{K_{0}}\right) - \frac{F_{0}}{K_{0}}\right)
$$

$$
\epsilon_{2} = 2 \cdot \ln\left(\frac{K_{0}}{F_{0}}\right) \cdot \left(\frac{F_{0}}{K_{0}} - 1\right) + \ln\left(\frac{K_{0}}{F_{0}}\right)^{2}
$$

$$
\epsilon_{3} = 3 \cdot \ln\left(\frac{K_{0}}{F_{0}}\right)^{2} \cdot \left(\frac{\ln\left(\frac{K_{0}}{F_{0}}\right)}{3} - 1 + \frac{F_{0}}{K_{0}}\right)
$$

$$
S = \frac{P_{3} - 3 \cdot P_{1} \cdot P_{2} + 2 \cdot P_{1}^{3}}{\left(P_{2} - P_{1}^{2}\right)^{3/2}}
$$

Where $$R = \ln\left(\frac{S_{T}}{F_{0}}\right)$$ is the log return, $$y_{i} = \ln\left(\frac{K_{i}}{F_{0}}\right)$$, $$K_{i}$$, $$Q(K_{i})$$ and $$\Delta K_{i}$$ the strikes, prices and intervals of the VIX methodology, $$P_{1}$$, $$P_{2}$$ and $$P_{3}$$ the prices of R, $$R^{2}$$ and $$R^{3}$$, $$F_{0}$$ the forward price, $$K_{0}$$ the first strike at or below it, r the continuously compounded risk free rate and T the time to expiration in years. The epsilon terms correct for the expansion around the forward price $$F_{0}$$ while the puts and calls are split at $$K_{0}$$.

The formula over the near and next term around the target number of days is as follows:

$$
w = \frac{T_{\text{next}} - T_{\text{days}}}{T_{\text{next}} - T_{\text{near}}}
$$

$$
\text{Skewness} = w \cdot S_{\text{near}} + (1 - w) \cdot S_{\text{next}}
$$

$$
\text{SKEW Index} = 100 - 10 \cdot \text{Skewness}
$$

Where $$T_{\text{near}}$$ and $$T_{\text{next}}$$ are the times to the near and next expiry and $$T_{\text{days}}$$ the target time. Unlike the variance of the VIX, the skewness is interpolated linearly in time. Applied to the S&P 500 index options ("^SPX") over 30 days it approximates the Cboe SKEW Index, which uses the Cboe's own quotes and Treasury bill rates per expiry.

The SKEW index reads against 100, the value of a symmetric distribution: each 10 points above it is a risk- neutral skewness of one unit below zero. Because it is read from out-of-the-money options over the constant maturity (30 days by default), it prices tail risk and is not a forecast of a crash. Compare it over time for the same ticker, since each ticker's options have their own skew.

**Also known as:** SKEW index.

**References:**

- paper | Cboe Global Markets (2010). "The Cboe SKEW Index - SKEW." White paper.
- paper | Bakshi, G., Kapadia, N. and Madan, D. (2003). "Stock Return Characteristics, Skew Laws, and the Differential Pricing of Individual Equity Options." The Review of Financial Studies, 16(1), 101-143.

**Args:**

- <u>days (int, optional):</u> The constant maturity in calendar days, at least 1. Defaults to 30.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Near-Term and Next-Term Expiration and Skewness, the
Forward Price of the near term, the Skewness at `days` and the SKEW Index.

**Notes:**

- The skewness depends on how far the strikes reach into the tails, so a stock with
few listed strikes shows a SKEW closer to 100 than its options imply.
- A target shorter than the nearest usable expiry (at least 7 days away) is
extrapolated from the two nearest terms, as in the Cboe method. A target beyond
the longest usable expiry raises a ValueError naming the ticker and that expiry.
- Outside market hours (at the weekend) Yahoo Finance reports a bid and ask of 0, so
a ValueError names the ticker and expiry instead of a NaN index. Last traded
prices are not used: they are of different moments of the session, which gives a
forward price and tails that do not agree (for ^SPX a skewness of -12 on a Sunday).
- The near and next term are the expiries just before and after `days` (at least 7
days away), whichever weekday they expire on. The Cboe VIX only uses the SPX
options that expire on a Friday, more than 23 and less than 37 days away, so for
^SPX the terms can be daily expiries with fewer strikes than the Cboe's.
- The time to each expiry runs from the current time to 16:00 New York time on the
expiration date, in minutes over the 525,600 minutes of a year. The risk free rate
comes from the historical data, so leave `end_date` at today: a warning is logged
when the history ends more than 5 days before today.
- The terms, the forward price, $$K_{0}$$ and the strikes used are those of the VIX methodology (see
`get_model_free_implied_volatility`), as the white paper prescribes. $$\epsilon_{2}$$ holds the full
$$\ln\left(\frac{K_{0}}{F_{0}}\right)^{2}$$ of the expansion of $$R^{2}$$ around $$K_{0}$$, where the white paper prints half of it (see
`market_metrics_model.get_cboe_skewness`); for index options the difference is negligible.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["^SPX", "AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_skew_index(
    show_columns=["Near-Term Expiration", "Next-Term Expiration", "Skewness", "SKEW Index"]
)
```

Which returns:

|      | Near-Term Expiration   | Next-Term Expiration   |   Skewness |   SKEW Index |
|:-----|:-----------------------|:-----------------------|-----------:|-------------:|
| ^SPX | 2026-12-18             | 2026-12-21             |    -4.2626 |      142.626 |
| AAPL | 2026-12-18             | 2026-12-24             |    -1.7288 |      117.288 |

---

## get_variance_swap
Calculate the fair strike of a variance swap up to every expiry from the option chain: the variance at which a swap on the stock's realized variance is worth nothing today, replicated with the discrete strike weights of Demeterfi, Derman, Kamal and Zou (1999), and with a strike the value of a swap, also of one traded in the past.

A variance swap pays the variance the stock realizes up to maturity minus the strike agreed at the start. Its fair strike is the variance at which the swap is worth nothing today: the price of a portfolio of out-of-the-money options that replicates the log contract, whose payoff grows with the realized variance whatever the path. Once traded, the swap's value follows from the variance realized so far and the fair variance of the time that remains.

The formula for the variance swap is as follows:

$$
f(S) = \frac{2}{T} \cdot \left(\frac{S - S^{*}}{S^{*}} - \ln\left(\frac{S}{S^{*}}\right)\right)
$$

$$
w(K_{0}) = \frac{f(K_{1}) - f(K_{0})}{\left\lvert K_{1} - K_{0}\right\rvert}
$$

$$
w(K_{i}) = \frac{f(K_{i+1}) - f(K_{i})}{\left\lvert K_{i+1} - K_{i}\right\rvert} - \sum_{j=0}^{i - 1} w(K_{j})
$$

$$
\text{Fair Variance} = \frac{2}{T} \cdot \left(\ln\left(\frac{F}{S^{*}}\right) - \left(\frac{F}{S^{*}} - 1\right)\right) + \exp\left(r \cdot T\right) \cdot \left(\sum_{p=1}^{n_{p}} w(K_{p}) \cdot P(K_{p}) + \sum_{c=1}^{n_{c}} w(K_{c}) \cdot C(K_{c})\right)
$$

$$
\text{Fair Volatility} = \sqrt{\text{Fair Variance}}
$$

$$
\text{Realized Variance} = \frac{252}{m} \cdot \sum_{i=1}^{m} \ln\left(\frac{S_{i}}{S_{i-1}}\right)^{2}
$$

$$
\text{Value} = \exp\left(-r \cdot (T - t)\right) \cdot \left(\frac{t}{T} \cdot \text{Realized Variance} + \frac{T - t}{T} \cdot \text{Fair Variance} - \texttt{strike}^{2}\right)
$$

Where the weight $$w(K_{i})$$ of each strike is the change in the slope of f at $$K_{i}$$, with f linear between the strikes, F the forward price and $$S^{*} = K_{0}$$ the boundary strike, the highest strike at or below it, both from put-call parity as in the Cboe VIX methodology, $$P(K_{p})$$ the $$n_{p}$$ puts below $$S^{*}$$ and $$C(K_{c})$$ the $$n_{c}$$ calls above it, r the continuously compounded risk free rate, T the time to expiration in years, t the time since the trade date, m the number of returns since the trade date and strike the swap's strike.

The fair strike is an annualized variance, and its square root is the volatility the options price for the whole period. Compare it with the variance the stock realized over the same dates, not with one point of implied volatility. The value is for the buyer of variance, and it is positive when the realized variance so far, weighted with the fair variance of the time left, is above the strike. The strike is a volatility that the value squares, so pass the volatility, not the variance.

**Also known as:** variance strike, fair variance strike.

**References:**

- paper | Demeterfi, K., Derman, E., Kamal, M. and Zou, J. (1999). "More Than You Ever Wanted to Know About Volatility Swaps." Goldman Sachs Quantitative Strategies Research Notes.
- paper | Carr, P. and Madan, D. (1998). "Towards a Theory of Volatility Trading." In Volatility: New Estimation Techniques for Pricing Derivatives, Risk Books, 417-427.
- library | Referenced against QuantLib's [ReplicatingVarianceSwapEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_replicating_variance_swap_engine.html){:target="_blank"}
- library | Referenced against FinancePy's [EquityVarianceSwap.fair_strike](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/equity/equity_variance_swap.py#L102){:target="_blank"}
- library | Referenced against FinancePy's [EquityVarianceSwap.value](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/equity/equity_variance_swap.py#L61){:target="_blank"}
- library | Shares similar logic as QuantLib's [VarianceSwap](https://www.quantlib.org/reference/class_quant_lib_1_1_variance_swap.html){:target="_blank"}

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use, the maturities
of the swaps. Defaults to None, the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 4.
- <u>strike (float &#124; None, optional):</u> The volatility strike of the swap as a decimal
(0.25 for 25%), whose square is the variance strike. Defaults to None, which
gives the fair strike only.
- <u>trade_date (str &#124; None, optional):</u> The date the swap was traded, whose returns
since then count towards the realized variance. Requires a strike. Defaults to
None, a swap traded today.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry the Days to Expiration, Forward Price, Boundary
Strike, Fair Variance, Fair Volatility and Cboe Variance (annualized, as decimals),
and with a strike the Variance Strike, the Realized Variance and its share of the
swap (Elapsed Fraction) and the Variance Swap Value per unit of variance notional.

**Notes:**

- The value is per unit of variance notional, paying σ² - K² on decimal variances. A
vega notional $$N_{\text{vega}}$$, the profit per volatility point, is $$\frac{N_{\text{vega}}}{2 \cdot \text{Strike}}$$ units of
variance notional, so $$\frac{\text{Value} \cdot 100}{2 \cdot \text{Strike}}$$ is the value per unit of vega notional
in volatility points.
- The fair strike uses the strip of the Cboe methodology: options with a bid, walking
away from $$K_{0}$$ until two strikes in a row have none. Outside US market hours Yahoo
Finance reports a bid of 0, and the fair strike is NaN.
- The realized variance counts the daily log returns of the Adjusted Close since
`trade_date`, without subtracting their mean, as variance swaps settle. The share t/T
counts those returns against the returns still to come, the weekdays up to the
expiry, and the value discounts over the time to expiration with the risk free rate
of the historical data (continuously compounded). Leave `end_date` at today: a warning
is logged when the history ends more than 5 days before today.
- The Cboe Variance column is the VIX methodology's variance of the same expiry (see
`get_model_free_implied_volatility`): it discretises the same integral with the midpoint rule, so the two
agree when the strikes are close together and the Fair Variance replicates the payoff at the quoted
strikes exactly when they are not.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL", "^SPX"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_variance_swap(
    number_of_expirations=2,
    strike=0.3,
    show_columns=["Forward Price", "Fair Variance", "Fair Volatility", "Cboe Variance", "Variance Swap Value"],
)
```

Which returns:

|      |            |   Forward Price |   Fair Variance |   Fair Volatility |   Cboe Variance |   Variance Swap Value |
|:-----|:-----------|----------------:|----------------:|------------------:|----------------:|----------------------:|
| AAPL | 2026-11-25 |          349.55 |          0.1281 |            0.358  |          0.1281 |                0.0381 |
| AAPL | 2026-11-27 |          349.65 |          0.0887 |            0.2979 |          0.0887 |               -0.0013 |
| ^SPX | 2026-11-24 |         7253.05 |          0.1076 |            0.328  |          0.1076 |                0.0176 |
| ^SPX | 2026-11-25 |         7255    |          0.1055 |            0.3248 |          0.1055 |                0.0155 |

---

## get_volatility_swap
Calculate the fair strike of a volatility swap up to every expiry from the option chain: the volatility the options expect the stock to realize, with the method of Carr and Lee (2009), next to the strike of a variance swap.

A volatility swap pays the volatility the stock realizes up to maturity minus the strike agreed at the start. A variance swap pays the square of that volatility, so it gains more from a rise in volatility than it loses from an equal fall. The buyer pays for that with a higher strike, and the difference between the two strikes, the convexity adjustment, shows how uncertain the options are about the volatility itself.

The formula for the volatility swap is as follows:

$$
\text{Volatility Swap Strike} = \frac{\mathbb{E}\left[f(S_{T})\right]}{\sqrt{T}}
$$

$$
f(S_{T}) = \sqrt{\frac{\pi}{2}} \cdot \exp\left(\frac{x}{2}\right) \cdot \left\lvert x \cdot I_{0}\left(\frac{x}{2}\right) - x \cdot I_{1}\left(\frac{x}{2}\right)\right\rvert
$$

$$
x = \ln\left(\frac{S_{T}}{F}\right)
$$

$$
\mathbb{E}\left[f(S_{T})\right] = f(K_{0}) + \exp\left(r \cdot T\right) \cdot \left(\sum_{p=1}^{n_{p}} w(K_{p}) \cdot P(K_{p}) + \sum_{c=1}^{n_{c}} w(K_{c}) \cdot C(K_{c})\right)
$$

$$
w(K_{0}) = \frac{f(K_{1}) - f(K_{0})}{\left\lvert K_{1} - K_{0}\right\rvert}
$$

$$
w(K_{i}) = \frac{f(K_{i+1}) - f(K_{i})}{\left\lvert K_{i+1} - K_{i}\right\rvert} - \sum_{j=0}^{i - 1} w(K_{j})
$$

$$
\text{Convexity Adjustment} = \text{Variance Swap Strike} - \text{Volatility Swap Strike}
$$

Where F is the forward price from put-call parity, $$K_{0}$$ the highest strike at or below it, $$P(K_{p})$$ the $$n_{p}$$ puts at the strikes up to $$K_{0}$$, $$C(K_{c})$$ the $$n_{c}$$ calls from $$K_{0}$$, $$w(K_{i})$$ the number of options at each strike counted from $$K_{0}$$, r the continuously compounded risk free rate, T the time to expiration in years and $$I_{0}$$ and $$I_{1}$$ the modified Bessel functions of the first kind. The Variance Swap Strike is the square root of the Fair Variance of `get_variance_swap`.

The payoff f looks like a straddle at the forward price with curved arms. Its value is the expected volatility when the volatility moves independently of the price, and it is built so that a correlation between the two has no first-order effect. A variance swap needs no such assumption. Both assume that the price does not jump.

The Volatility Swap Strike is the number to compare with a forecast of the realized volatility. The strike of a variance swap is higher because of its convexity, even when the options expect the same volatility.

**Also known as:** vol swap, fair volatility strike, realized volatility swap.

**References:**

- paper | Carr, P. and Lee, R. (2009). "Robust Replication of Volatility Derivatives." Working paper. [https://www.ma.imperial.ac.uk/~ajacquie/IC_AMDP/IC_AMDP_Docs/Literature/Projects/CarrLee.pdf](https://www.ma.imperial.ac.uk/~ajacquie/IC_AMDP/IC_AMDP_Docs/Literature/Projects/CarrLee.pdf){:target="_blank"}
- paper | Demeterfi, K., Derman, E., Kamal, M. and Zou, J. (1999). "More Than You Ever Wanted to Know About Volatility Swaps." Goldman Sachs Quantitative Strategies Research Notes.

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use, the maturities
of the swaps. Defaults to None, the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 4.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry the Days to Expiration, Forward Price, Volatility Swap
Strike, Variance Swap Strike and Convexity Adjustment, the last three as annualized
volatilities in decimals.

**Notes:**

- The strikes use the strip of the Cboe methodology: options with a bid, walking away from $$K_{0}$$ until two
strikes in a row have none. Outside US market hours Yahoo Finance reports a bid of 0, and the strikes are NaN.
- The options are taken at the quoted strikes, with the payoff linear in between. When the strikes are far apart
for the time left, the results come out slightly too high: up to about 1.4% too high when the distance between
the strikes is a third of $$F \cdot \sigma \cdot \sqrt{T}$$, and less when they are closer.
- The options of single stocks are American and are used as if they were European, as in the other methods here.
- A strong correlation between the price and the volatility still has a small effect on the strike: in the Heston
model with a correlation of -0.7 and a volatility of variance of 0.6 it was 1.3% too low for a maturity of a
year and 0.01% for three months. The Convexity Adjustment is small itself, so that error weighs more on it:
for that year it was about a quarter too high. When every strike has nearly the same implied volatility it
is close to zero, and the distance between the strikes can then make it slightly negative.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL", "^SPX"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_volatility_swap(expiration_dates=["2027-01-15", "2027-03-19"])
```

Which returns:

|      |            |   Days to Expiration |   Forward Price |   Volatility Swap Strike |   Variance Swap Strike |   Convexity Adjustment |
|:-----|:-----------|---------------------:|----------------:|-------------------------:|-----------------------:|-----------------------:|
| AAPL | 2027-01-15 |                   18 |         344.699 |                   0.206  |                 0.2206 |                 0.0146 |
| AAPL | 2027-03-19 |                   81 |         346.84  |                   0.2573 |                 0.2738 |                 0.0165 |
| ^SPX | 2027-01-15 |                   18 |        7434.5   |                   0.1181 |                 0.1435 |                 0.0254 |
| ^SPX | 2027-03-19 |                   81 |        7479.19  |                   0.1417 |                 0.1824 |                 0.0407 |

---

## get_weighted_variance_swap
Calculate the fair strikes of a gamma swap and of corridor variance swaps up to every expiry from the option chain: how the variance the options expect is divided between low and high stock prices.

A variance swap counts the variance of every day equally. A gamma swap weighs it with the price of the stock on that day, so the variance after a fall counts for less, and a corridor variance swap only counts the days on which the price is between two barriers. All of them can be replicated with the options of the expiry, whatever the volatility does as long as the price does not jump, so together they show where the options place the variance: a down variance well above the up variance means that they expect a more volatile stock after a fall.

The formula for the weighted variance swaps is as follows:

$$
\text{Fair Variance} = \mathbb{E}\left[f(S_{T})\right] - f(F)
$$

$$
f_{\text{Corridor}}(S_{T}) = \frac{2}{T} \cdot \left(S_{T} \cdot \left(\frac{1}{s} - \frac{1}{m}\right) - \ln\left(\frac{m}{s}\right)\right)
$$

$$
f_{\Gamma}(S_{T}) = \frac{2}{T \cdot F} \cdot \left(S_{T} \cdot \ln\left(\frac{S_{T}}{K_{0}}\right) - S_{T} + K_{0}\right)
$$

$$
m = \min\left(\max\left(S_{T}, L\right), U\right)
$$

$$
s = \min\left(\max\left(K_{0}, L\right), U\right)
$$

$$
\mathbb{E}\left[f(S_{T})\right] = f(K_{0}) + \exp\left(r \cdot T\right) \cdot \left(\sum_{p=1}^{n_{p}} w(K_{p}) \cdot P(K_{p}) + \sum_{c=1}^{n_{c}} w(K_{c}) \cdot C(K_{c})\right)
$$

$$
w(K_{0}) = \frac{f(K_{1}) - f(K_{0})}{\left\lvert K_{1} - K_{0}\right\rvert}
$$

$$
w(K_{i}) = \frac{f(K_{i+1}) - f(K_{i})}{\left\lvert K_{i+1} - K_{i}\right\rvert} - \sum_{j=0}^{i - 1} w(K_{j})
$$

$$
\text{Downside Share} = \frac{\text{Down Variance}}{\text{Fair Variance}}
$$

Where F is the forward price from put-call parity, $$K_{0}$$ the highest strike at or below it, $$P(K_{p})$$ the $$n_{p}$$ puts at the strikes up to $$K_{0}$$, $$C(K_{c})$$ the $$n_{c}$$ calls from $$K_{0}$$, $$w(K_{i})$$ the number of options at each strike counted from $$K_{0}$$, r the continuously compounded risk free rate, T the time to expiration in years and L and U the barriers of the corridor. The payoff f is $$f_{\Gamma}$$ for the Gamma Variance and $$f_{\text{Corridor}}$$ for the others. Without barriers (L is 0, U infinite) $$f_{\text{Corridor}}$$ is the payoff of the variance swap. The Down Variance has $$U = F$$ and no lower barrier, the Up Variance $$L = F$$ and no upper barrier, so the two add up to the Fair Variance. The Corridor Variance uses the given barriers times F.

When the implied volatility falls with the strike, as for most stock indices, the Gamma Variance is below the Fair Variance. Going long a gamma swap and short a variance swap is a position against a steep skew (Lee, 2008).

**Also known as:** gamma swap, corridor variance swap, up variance, down variance, semivariance swap.

**References:**

- paper | Carr, P. and Madan, D. (1998). "Towards a Theory of Volatility Trading." In Volatility: New Estimation Techniques for Pricing Derivatives, Risk Books, 417-427.
- paper | Lee, R. (2008). "Gamma Swap." University of Chicago. [https://math.uchicago.edu/~rl/EQF_gammaswap.pdf](https://math.uchicago.edu/~rl/EQF_gammaswap.pdf){:target="_blank"}

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use, the maturities
of the swaps. Defaults to None, the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 4.
- <u>lower_barrier (float &#124; None, optional):</u> The lower barrier of a corridor as a fraction of
the forward price, 0.9 for 90%. Defaults to None, no lower barrier.
- <u>upper_barrier (float &#124; None, optional):</u> The upper barrier of a corridor as a fraction of
the forward price, 1.1 for 110%. Defaults to None, no upper barrier.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry the Days to Expiration, Forward Price, Fair Variance, Gamma
Variance, Down Variance, Up Variance (annualized, as decimals) and Downside Share, and with
a barrier the Corridor Variance.

**Raises:**

InvalidArgumentError: If a barrier is not a number above 0 or the lower barrier is not below
the upper one.

**Notes:**

- With the same volatility at every strike the Downside Share is slightly above one half, as a stock that grows at
the forward rate is more often a little below its forward price than above it.
- The variance outside a corridor counts as zero, and the average is taken over all days up to the expiry, not
only over those within the corridor. The Down and Up Variance are therefore parts of the Fair Variance.
- The weights follow the forward price for the expiry, relative to its level today. A contract that uses the
stock price itself differs a little when the interest rate and the dividend yield are far apart or the expiry
is long, as the stock price then moves away from the forward price for a known reason.
- The strikes use the strip of the Cboe methodology: options with a bid, walking away from $$K_{0}$$ until two
strikes in a row have none. Outside US market hours Yahoo Finance reports a bid of 0, and the strikes are NaN.
- The options are taken at the quoted strikes, with the payoff linear in between. When the strikes are far apart
for the time left, the results come out slightly too high: about 2% too high when the distance between
the strikes is a third of $$F \cdot \sigma \cdot \sqrt{T}$$, and less when they are closer.
- The options of single stocks are American and are used as if they were European, as in the other methods here.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL", "^SPX"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_weighted_variance_swap(
    expiration_dates=["2027-01-15", "2027-03-19"],
    lower_barrier=0.9,
    upper_barrier=1.1,
)
```

Which returns:

|      |            |   Days to Expiration |   Forward Price |   Fair Variance |   Gamma Variance |   Down Variance |   Up Variance |   Downside Share |   Corridor Variance |
|:-----|:-----------|---------------------:|----------------:|----------------:|-----------------:|----------------:|--------------:|-----------------:|--------------------:|
| AAPL | 2027-01-15 |                   18 |         344.699 |          0.0487 |           0.0475 |          0.03   |        0.0187 |           0.6157 |              0.0442 |
| AAPL | 2027-03-19 |                   81 |         346.84  |          0.075  |           0.0714 |          0.048  |        0.0269 |           0.6406 |              0.0517 |
| ^SPX | 2027-01-15 |                   18 |        7434.5   |          0.0206 |           0.0197 |          0.015  |        0.0056 |           0.729  |              0.0176 |
| ^SPX | 2027-03-19 |                   81 |        7479.19  |          0.0333 |           0.0294 |          0.0261 |        0.0072 |           0.7848 |              0.0208 |

---

## get_implied_dividends
Calculate the dividends that the option chain expects a stock to pay up to every expiry, with the forward price and the interest rate that belong to them, next to the dividends the stock would pay if it kept paying as it did.

A call and a put with the same strike together give the same exposure as the stock, except that the holder of the options does not receive the dividends and pays the strike later. The difference between the two option prices therefore tells which dividends the market expects. An implied dividend below the expected one can point to a dividend cut, and one above it to an increase, or to a stock that is expensive to borrow.

The formula for the implied dividends is as follows:

$$
\text{Implied Dividend Yield} = -\frac{\ln\left(1 - \frac{\text{Implied Dividends}}{S}\right)}{T}
$$

$$
\text{Forward Price} = (S - \text{Implied Dividends}) \cdot \exp\left(r \cdot T\right)
$$

$$
\text{Expected Dividends} = \sum_{i=1}^{n} D_{i} \cdot \exp\left(-r \cdot t_{i}\right)
$$

For European options, such as those on an index, both follow from put-call parity:

$$
\text{Implied Dividends} = S - A
$$

$$
r = -\frac{\ln\left(D\right)}{T}
$$

$$
B_{\text{ij}} = \frac{P(K_{j}) - C(K_{j}) - P(K_{i}) + C(K_{i})}{K_{j} - K_{i}}
$$

$$
A_{i} = C(K_{i}) - P(K_{i}) + D \cdot K_{i}
$$

Where S is the stock price, $$C(K)$$ and $$P(K)$$ the mid price of the call and the put with strike K, T the time to expiration in years, r the continuously compounded Interest Rate, D the discount factor, the median of $$B_{\text{ij}}$$ over every pair of strikes whose quotes agree, A the present value of the forward price, the median of $$A_{i}$$ over those strikes, and $$D_{i}$$ the n projected dividends with their ex-dividend dates $$t_{i}$$ years from now.

The options on single stocks are American, for which put-call parity does not hold. For those the method finds the dividends and the volatility at which the American call and put of a strike are both worth their mid price, and takes the median over the five strikes nearest to the stock price. It uses the projected ex-dividend dates, as a dividend just before or just after the expiry changes when it pays to exercise. A stock without projected dividends before the expiry gets a continuous yield instead.

Compare the difference between the implied and the expected dividends with the Quote Uncertainty before drawing a conclusion: a smaller difference lies within the bid-ask spreads. The implied dividends are the price of the dividends today, which includes a discount for their risk, so they are not a pure forecast.

**Also known as:** option-implied dividend, dividend strip price, implied forward, box spread rate, implied borrow cost, implied repo rate.

**References:**

- paper | van Binsbergen, J., Brandt, M. and Koijen, R. (2012). "On the Timing and Pricing of Dividends." American Economic Review, 102(4), 1596-1618.
- paper | van Binsbergen, J.H., Diamond, W.F. and Grotteria, M. (2022). "Risk-Free Interest Rates." Journal of Financial Economics, 143(1), 1-29.
- paper | Haug, E.G., Haug, J. and Lewis, A. (2003). "Back to Basics: a New Approach to the Discrete Dividend Problem." Wilmott Magazine, September, 37-47.

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use. Defaults to None,
the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 6.
- <u>american_option (bool &#124; None, optional):</u> Whether the options can be exercised early.
Defaults to None, which is False for an index (a ticker that starts with ^, other
than ^OEX) and True for the others.
- <u>risk_free_rate (float &#124; None, optional):</u> The continuously compounded interest rate for
American options. Defaults to None, which uses that of `rate_ticker`.
- <u>rate_ticker (str &#124; None, optional):</u> The index whose European options give the interest
rate for American options, from the expiry nearest to that of the stock. Defaults to
"^SPX". None uses the Toolkit's risk-free rate, as does an index without quotes.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry the Days to Expiration, Stock Price, Forward Price, Interest
Rate, Implied Dividends and Expected Dividends (present values per share up to the expiry),
Implied Dividend Yield (per year), Quote Uncertainty (per share, of the best quoted strike) and the
number of Strikes used.

**Raises:**

InvalidArgumentError: If the risk_free_rate is not a number.

**Notes:**

- The implied dividends include every other cost or income of holding the stock. A stock that is hard to borrow
has higher implied dividends, also when it pays none.
- An error in the interest rate of 0.1% per year changes the implied dividend yield by about as much, as the
options only show the difference between the two. The Treasury yield is usually below the rate that options
imply (van Binsbergen, Diamond and Grotteria, 2022), which is why the rate comes from index options.
- Only strikes with a bid and an ask for both options count. Outside US market hours Yahoo Finance can report
a bid and ask of 0, or one from months ago. European options need at least ten strikes of which half or
more agree with put-call parity within their bid-ask spreads, and give NaN otherwise. The quotes of an index can also be from the night session,
while the index itself is from the last close: the implied dividends are then off by the move in between.
- For an expiry within a few weeks the yield per year is a small amount divided by a short time, so it moves a
lot with the quotes. Look at the Implied Dividends themselves there.
- The Expected Dividends repeat those of the past year at the latest amount, without special dividends (see
`get_projected_dividends`), so they do not know of a dividend that has been announced since. They are NaN for an index, which has no
dividends of its own in the data.
- Options on ^VIX follow the futures rather than the index, so their implied dividends have no meaning.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["KO", "AAPL", "^NDX"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_implied_dividends(
    expiration_dates=["2027-03-19", "2027-06-17"], rate_ticker="^NDX"
)
```

Which returns:

|                        |   Days to Expiration |   Stock Price |   Forward Price |   Interest Rate |   Implied Dividends |   Expected Dividends |   Implied Dividend Yield |   Quote Uncertainty |   Strikes |
|:-----------------------|---------------------:|--------------:|----------------:|----------------:|--------------------:|---------------------:|-------------------------:|--------------------:|----------:|
| ('KO', '2027-03-19')   |                   80 |          94.7 |         95.2559 |          0.0479 |              0.4391 |               0.5255 |                   0.0212 |               0.175 |         5 |
| ('KO', '2027-06-17')   |                  170 |          94.7 |         95.8608 |          0.0501 |              1.0474 |               1.0439 |                   0.0239 |               0.175 |         5 |
| ('AAPL', '2027-03-19') |                   80 |         343.4 |        346.837  |          0.0479 |              0.1856 |               0.2684 |                   0.0025 |               0.35  |         5 |
| ('AAPL', '2027-06-17') |                  170 |         343.4 |        350.835  |          0.0501 |              0.6468 |               0.5334 |                   0.004  |               0.35  |         5 |
| ('^NDX', '2027-03-19') |                   80 |       27755.8 |      28006.5    |          0.0479 |             41.7884 |             nan      |                   0.0069 |              53.7   |        73 |
| ('^NDX', '2027-06-17') |                  170 |       27755.8 |      28328.8    |          0.0501 |             79.5964 |             nan      |                   0.0062 |              90.75  |        37 |

---

## get_option_implied_returns
Calculate the return above the interest rate that investors expect according to the option prices, with the volatility and the probability of a large fall or rise they expect, for every expiry.

Expected returns are usually estimated from decades of past returns, so they hardly move. Option prices show how much risk investors see today, and Martin (2017) derives from them how much extra return investors at least require for that risk. The estimate reacts at once: it rises when options become expensive, such as in a crisis.

The formula for the expected excess return is as follows:

$$
\text{SVIX} = \sqrt{\frac{\mathbb{E}\left[\left(\frac{S_{T}}{F}\right)^{2}\right] - 1}{T}}
$$

$$
\text{Expected Excess Return} = \frac{\exp\left(r \cdot T\right) \cdot (m_{1} - 1)}{T}
$$

$$
\text{Expected Volatility} = \exp\left(r \cdot T\right) \cdot \sqrt{\frac{m_{2} - m_{1}^{2}}{T}}
$$

$$
m_{n} = \frac{\mathbb{E}\left[\left(\frac{S_{T}}{F}\right)^{g + n}\right]}{\mathbb{E}\left[\left(\frac{S_{T}}{F}\right)^{g}\right]}
$$

Where $$S_{T}$$ is the stock price at expiration, F the forward price, T the time to expiration in years, r the continuously compounded risk-free rate, g the risk aversion, E the expectation according to the prices of all out-of-the-money options of the expiry and $$m_{n}$$ the moments that the investor expects. All are per year.

With a risk aversion of 1 the Expected Excess Return equals $$\exp\left(r \cdot T\right) \cdot \text{SVIX}^{2}$$. Martin (2017) shows that this is a lower bound for the expected excess return of the market under a mild condition, and finds that it is close to the return itself. The options show the probabilities of an investor without risk aversion. An investor who holds only the market and requires a reward for risk must find a rise more likely, and a fall less likely, to pay those prices. The Probability of Fall and Probability of Rise are what such an investor believes, and the Risk-Neutral ones what the option prices say without that correction.

The method is made for the market, such as ^SPX or SPY. For a single stock the Expected Excess Return with a risk aversion of 1 is a lower bound under a stricter condition (Kadan and Tang, 2020), which can fail for a stock whose risk is mostly its own: a high SVIX of such a stock is no promise of a high return. Martin and Wagner (2019) expect the returns of two stocks to differ by about half the difference between their $$\text{SVIX}^{2}$$.

**Also known as:** SVIX, option-implied equity risk premium, Martin bound, crash probability index.

**References:**

- paper | Martin, I. (2017). "What is the Expected Return on the Market?" The Quarterly Journal of Economics, 132(1), 367-433.
- paper | Kadan, O. and Tang, X. (2020). "A Bound on Expected Stock Returns." The Review of Financial Studies, 33(4), 1565-1617.
- paper | Martin, I. and Wagner, C. (2019). "What Is the Expected Return on a Stock?" The Journal of Finance, 74(4), 1887-1929.
- paper | Bliss, R.R. and Panigirtzoglou, N. (2004). "Option-Implied Risk Aversion Estimates." The Journal of Finance, 59(1), 407-446.

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiries to use. Defaults to None,
the nearest `number_of_expirations` expiries.
- <u>number_of_expirations (int, optional):</u> The number of nearest expiries to use when
no dates are given, at least 1. Defaults to 6.
- <u>risk_aversion (float, optional):</u> The relative risk aversion of the investor, from 0 to 10.
Defaults to 1, which gives the lower bound of Martin (2017). 0 gives an expected
excess return of 0.
- <u>price_change (float, optional):</u> The fall and the rise in the stock price to give the
probability of, between 0 and 1. Defaults to 0.1, for 10%.
- <u>american_option (bool &#124; None, optional):</u> Whether the options can be exercised early.
Defaults to None, which is False for an index (a ticker that starts with ^, other
than ^OEX) and True for the others.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and expiry the Days to Expiration, Stock Price, Forward Price, SVIX, Expected
Excess Return and Expected Volatility (per year), the Probability of Fall and Probability of Rise up
to the expiry, the same two Risk-Neutral, and the number of Strikes used.

**Raises:**

InvalidArgumentError: If the risk_aversion or the price_change is out of range.

**Notes:**

- The returns include dividends. The probabilities are of the stock price at the expiry compared to today's,
so without dividends and without a fall that recovers before it.
- An excess return per year is the one up to the expiry divided by the time in years, not compounded. For an
expiry within days it moves a lot with the quotes.
- Options on single stocks are American. The volatility of each option is solved with the right to exercise
early, and the European price at that volatility is used. The forward price of these comes from
`get_implied_dividends` with the Toolkit's risk-free rate.
- Only out-of-the-money options with a bid count, without the ones whose volatility lies far from a smooth smile.
Nothing is added for prices beyond the lowest and the highest strike, so the SVIX and the Expected Excess
Return are somewhat low when few strikes are quoted. A probability there is NaN.
- Outside US market hours Yahoo Finance can report a bid and ask of 0, and the values are NaN.
- The higher the risk aversion, the more the result depends on the prices of the highest strikes.
- Related measures: `get_model_free_implied_volatility`, `get_risk_neutral_moments`, `get_implied_dividends`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["^SPX"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_option_implied_returns(
    expiration_dates=["2027-01-29", "2027-03-19", "2027-06-17"]
)
```

Which returns:

| Ticker   | Expiration   |   Days to Expiration |   Stock Price |   Forward Price |   SVIX |   Expected Excess Return |   Expected Volatility |   Probability of Fall |   Probability of Rise |   Risk-Neutral Probability of Fall |   Risk-Neutral Probability of Rise |   Strikes |
|:---------|:-------------|---------------------:|--------------:|----------------:|-------:|-------------------------:|----------------------:|----------------------:|----------------------:|-----------------------------------:|-----------------------------------:|----------:|
| ^SPX     | 2027-01-29   |                   29 |       7288.85 |         7309.9  | 0.1681 |                   0.0284 |                0.157  |                0.0258 |                0.0024 |                             0.0304 |                             0.0021 |       529 |
| ^SPX     | 2027-03-19   |                   78 |       7288.47 |         7343.23 | 0.1771 |                   0.0317 |                0.1598 |                0.0678 |                0.0564 |                             0.0833 |                             0.0507 |       468 |
| ^SPX     | 2027-06-17   |                  168 |       7301.38 |         7427.61 | 0.1836 |                   0.0345 |                0.162  |                0.1037 |                0.2599 |                             0.1343 |                             0.2319 |       232 |

---

## get_delta_hedging_backtest
Calculate the realized profit and loss of selling a European option on each ticker and delta hedging it on the ticker's own prices until it expires a chosen number of trading days later: how much the hedged seller gained or lost when the volatility the stock realized differed from the one the option was sold at (Hull, 2022, chapter 19).

Delta hedging is how an option seller removes the exposure to the direction of the stock: it holds the option's delta in shares and adjusts that holding as the price moves. What remains is a position on volatility, and its profit and loss shows what the volatility the option was sold at earned against the volatility the stock then realized.

The formula for the hedged profit and loss is as follows:

$$
\text{Cash}_{0} = V_{0} - \Delta_{0} \cdot S_{0} - k \cdot \left\lvert \Delta_{0}\right\rvert \cdot S_{0}
$$

$$
\text{Cash}_{i+1} = \text{Cash}_{i} \cdot \exp\left(r \cdot \Delta t\right) + \Delta_{i} \cdot D_{i+1} - (\Delta_{i+1} - \Delta_{i}) \cdot S_{i+1} - k \cdot \left\lvert \Delta_{i+1} - \Delta_{i}\right\rvert \cdot S_{i+1}
$$

$$
\text{Profit and Loss} = \exp\left(-r \cdot T\right) \cdot (\text{Cash}_{T} + \Delta_{T} \cdot S_{T} - \text{Payoff}(S_{T}))
$$

Where $$V_{0}$$ is the Black-Scholes value of the option at the volatility $$\sigma$$ on the sale date, $$\Delta_{i}$$ the delta held in shares, $$S_{i}$$ the stock price, k the proportional cost paid on every trade, $$D_{i}$$ the dividends received on the shares held, $$\text{Cash}_{i}$$ the rest kept in cash at the continuously compounded risk free rate r, $$\Delta t$$ the time step, T the time to expiration and $$\text{Payoff}(S_{T})$$ what the option pays at expiration.

The seller gains about ½ Γ S² (σ² - σ²_realized) per unit of time (Wilmott, 2006), so a positive result means the stock moved less than the option priced, less the costs of hedging (Leland, 1985).

**Also known as:** delta hedging P&L, hedged option P&L.

**References:**

- paper | Hull, J. C. (2022). "Options, Futures, and Other Derivatives." 11th edition, chapter 19.
- paper | Leland, H. E. (1985). "Option Pricing and Replication with Transactions Costs." The Journal of Finance, 40(5), 1283-1301.
- paper | Wilmott, P. (2006). "Paul Wilmott on Quantitative Finance." 2nd edition, chapter 12.

**Args:**

- <u>days (int, optional):</u> The trading days from the sale to expiration, at least 1. Defaults to 63,
about three months.
- <u>sale_date (str &#124; None, optional):</u> The date the option is sold, or the last
trading day before it. Defaults to None, `days` trading days before the end
of the historical data, so the option expires on its last date.
- <u>moneyness (float, optional):</u> The strike as a fraction of the stock price on the
sale date. Defaults to 1.0, at the money.
- <u>volatility (float &#124; None, optional):</u> The volatility the option is sold and hedged
at, such as an implied volatility, for every ticker, 0 or above (at 0 the option
is sold at its discounted intrinsic value and the delta is 0 or 1). Defaults to
None, the volatility of the year of daily returns up to the sale date, which is
known on that date.
- <u>put_option (bool, optional):</u> Whether the option is a put. Defaults to False.
- <u>transaction_cost (float, optional):</u> The cost of a trade as a fraction of its value
(0.001 is 10 basis points), 0 or above. Defaults to 0.0.
- <u>rebalancing_days (int, optional):</u> The trading days between rebalances. Defaults to
1, daily.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Start Date, Expiration Date, Stock Price, Strike Price,
Volatility, Realized Volatility, Option Value, Payoff, Transaction Costs and Profit
and Loss. The costs and the profit and loss are discounted to the sale date.

**Raises:**

InvalidArgumentError: When the days or rebalancing days are below 1, the moneyness
is not positive, or the volatility or transaction cost is negative.

**Notes:**

- Time runs on each ticker's own trading days, 252 to a year, the same clock as the
volatility, so the option's time value and the variance the stock realizes count
the same days.
- The stock follows the traded Close and the hedge receives the cash dividends on
their ex-dates; the option is valued with the trailing dividend yield and the risk
free rate on the sale date, both continuously compounded.
- At expiration the hedge moves to the position the option settles with (one share
for a call in the money, none out of the money), and that trade pays the cost as
well, as for physical settlement.
- The Realized Volatility is the square root of the mean squared daily log return of
the Adjusted Close over the option's life, annualized, as a variance swap settles.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-01-01", end_date="2025-12-31"
)

toolkit.options.get_delta_hedging_backtest(
    sale_date="2025-06-02",
    transaction_cost=0.0005,
    show_columns=["Volatility", "Realized Volatility", "Option Value", "Payoff", "Transaction Costs", "Profit and Loss"],
)
```

Which returns:

|      |   Volatility |   Realized Volatility |   Option Value |   Payoff |   Transaction Costs |   Profit and Loss |
|:-----|-------------:|----------------------:|---------------:|---------:|--------------------:|------------------:|
| AAPL |       0.3304 |                0.2141 |        14.2012 |    28.02 |              0.2146 |            2.9596 |
| MSFT |       0.2574 |                0.1516 |        25.7479 |    43.15 |              0.3291 |            5.2927 |

---

## get_delta_hedging_simulation
Calculate the distribution of the hedging error of selling a European option and delta hedging it: how much the hedged seller can gain or lose across simulated Geometric Brownian Motion paths of the stock from its price on the start date.

A delta hedge that is rebalanced only at discrete times does not remove all risk: between the rebalances the hedge drifts away from the option, which leaves a hedging error. Simulating many paths of the stock shows the distribution of that error. Each path is hedged as in the delta hedging backtest: the option is sold at its Black-Scholes value at the implied volatility and the hedge holds its delta, rebalanced at a fixed number of trading days at a proportional cost, while the stock moves with its own volatility.

The formula for the simulation is as follows:

$$
S_{t+\Delta t} = S_{t} \cdot \exp\left(\left(r - q - \frac{\sigma^{2}}{2}\right) \cdot \Delta t + \sigma \cdot \sqrt{\Delta t} \cdot Z\right)
$$

$$
\text{Profit and Loss} = \exp\left(-r \cdot T\right) \cdot (\text{Cash}_{T} + \Delta_{T} \cdot S_{T} - \text{Payoff}(S_{T}))
$$

$$
\text{Approximate Standard Deviation} = \frac{\sqrt{\frac{\pi}{4}} \cdot \text{Vega} \cdot \sigma}{\sqrt{N}}
$$

Where $$S_{t}$$ is the stock price, r the continuously compounded risk free rate, q the continuously compounded dividend yield, $$\sigma$$ the volatility, $$\Delta t = \frac{1}{252}$$ the time step, Z a standard normal draw, $$\text{Cash}_{T}$$ and $$\Delta_{T}$$ the cash and shares of the hedge at expiration, $$\text{Payoff}(S_{T})$$ what the option pays, Vega the option's vega and N the number of rebalances. The profit and loss is that of each path.

Hedging at discrete times leaves an error whose mean is near zero and whose standard deviation falls with the square root of the number of rebalances N, as Boyle and Emanuel (1980) and Derman and Kamal (1999) derive for an at-the-money option; the Approximate Standard Deviation is their approximation. An implied volatility above the volatility gives the seller a profit on average, transaction costs a loss that grows as the hedge is rebalanced more often (Leland, 1985).

**Also known as:** discrete delta hedging simulation, delta hedging Monte Carlo.

**References:**

- paper | Boyle, P. P. and Emanuel, D. (1980). "Discretely Adjusted Option Hedges." Journal of Financial Economics, 8(3), 259-282.
- paper | Derman, E. and Kamal, M. (1999). "When You Cannot Hedge Continuously: The Corrections of Black-Scholes." Risk, 12(1), 82-85.
- paper | Leland, H. E. (1985). "Option Pricing and Replication with Transactions Costs." The Journal of Finance, 40(5), 1283-1301.
- library | Referenced against FinancePy's [simulate_hedge_paths](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/black_scholes_hedging_sim.py#L592){:target="_blank"}

**Args:**

- <u>days (int, optional):</u> The trading days to expiration, at least 1. Defaults to 63, about three
months.
- <u>start_date (str &#124; None, optional):</u> The date of the stock price, volatility, risk
free rate and dividend yield, or the last trading day before it. Defaults to
None, the last date of the historical data.
- <u>moneyness (float, optional):</u> The strike as a fraction of the stock price. Defaults
to 1.0, at the money.
- <u>volatility (float &#124; None, optional):</u> The volatility the stock moves with, for every
ticker, 0 or above (at 0 every path grows at the risk free rate less the
dividend yield). Defaults to None, the volatility of the year of daily returns
up to the start date.
- <u>implied_volatility (float &#124; None, optional):</u> The volatility the option is sold and
hedged at, 0 or above (at 0 the option is sold at its discounted intrinsic value
and the delta is 0 or 1). Defaults to None, the volatility the stock moves with.
- <u>put_option (bool, optional):</u> Whether the option is a put. Defaults to False.
- <u>transaction_cost (float, optional):</u> The cost of a trade as a fraction of its value
(0.001 is 10 basis points), 0 or above. Defaults to 0.0.
- <u>rebalancing_days (int, optional):</u> The trading days between rebalances. Defaults to
1, daily.
- <u>simulations (int, optional):</u> The number of simulated paths, at least 1. Defaults to 10,000.
- <u>seed (int &#124; None, optional):</u> The seed of the random numbers, None for a different
draw on every call. Defaults to 0.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Stock Price, Strike Price, Volatility, Implied
Volatility, Option Value, the Mean, Standard Deviation and 5% and 95% Quantiles of
the Profit and Loss, the Mean Transaction Costs (both discounted to the start date)
and the Approximate Standard Deviation.

**Raises:**

InvalidArgumentError: When the days or rebalancing days are below 1, the moneyness
is not positive, the simulations are not a whole number of at least 1, or the
volatility, implied volatility or transaction cost is negative.

**Notes:**

- The paths drift at the risk free rate. The real-world drift barely moves the hedging
error, since the hedge removes the exposure to the direction of the stock.
- The dividend yield is the trailing yield on the start date, continuously
compounded, paid on the shares held; the risk free rate is continuously compounded.
- The approximate standard deviation holds near the money without costs; the
simulated one also covers other strikes and costs.
- FinancePy's `simulate_hedge_paths` reports the profit and loss at expiration rather than discounted and
closes the hedge in cash at expiration.
- Related measures: `get_delta_hedging_backtest`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-01-01", end_date="2025-12-31"
)

toolkit.options.get_delta_hedging_simulation(
    start_date="2025-12-31",
    rebalancing_days=5,
    transaction_cost=0.0005,
    show_columns=["Option Value", "Mean Profit and Loss", "Standard Deviation", "Approximate Standard Deviation"],
)
```

Which returns:

|      |   Option Value |   Mean Profit and Loss |   Standard Deviation |   Approximate Standard Deviation |
|:-----|---------------:|-----------------------:|---------------------:|---------------------------------:|
| AAPL |        18.7557 |                -0.2161 |               4.1012 |                           4.2758 |
| MSFT |        25.3213 |                -0.3942 |               5.4501 |                           5.6839 |

---

## get_exchange_option
Calculate the price of an option to exchange a second asset (the benchmark by default) for each ticker, an outperformance option: what the right to receive the ticker for the second asset at expiration is worth, with the formula of Margrabe (1978).

An exchange option is the right to swap one asset for another at expiration, and on two stocks it is the right to the outperformance of one over the other. Margrabe (1978) priced it in closed form: measured in units of the second asset the payoff is a call on the ratio of the two prices, so the risk-free rate drops out and the volatility is that of the ratio.

The option receives one share of the ticker and delivers the number of units of the second asset that are worth the exchange ratio times the ticker's price today. At an exchange ratio of 1 it therefore pays at expiration what the ticker gained over the second asset since today, if anything, per share of the ticker.

An American exchange option may be exercised at any time. It is an American call on the ticker with the second asset as strike, a risk-free rate of q2 and a dividend yield of q1 (Bjerksund and Stensland, 1993), priced with the QD+ exercise boundary and its integral (Li, 2010; Andersen, Lake and Offengenden, 2016), within about 0.1% of a 999-step Leisen-Reimer tree. Without a dividend yield on the ticker early exercise is never optimal and the American option is worth the European one.

The formula for the exchange option is as follows:

$$
S_{2} = \text{Exchange Ratio} \cdot S_{1}
$$

$$
\text{Exchange} = S_{1} \cdot \exp\left(-q_{1} \cdot T\right) \cdot N(d_{1}) - S_{2} \cdot \exp\left(-q_{2} \cdot T\right) \cdot N(d_{2})
$$

$$
\sigma = \sqrt{\sigma_{1}^{2} + \sigma_{2}^{2} - 2 \cdot \rho \cdot \sigma_{1} \cdot \sigma_{2}}
$$

$$
d_{1} = \frac{\ln\left(\frac{S_{1}}{S_{2}}\right) + \left(q_{2} - q_{1} + \frac{\sigma^{2}}{2}\right) \cdot T}{\sigma \cdot \sqrt{T}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{T}
$$

Where $$S_{1}$$ is the ticker's price, $$S_{2}$$ the value today of the units of the second asset delivered, $$\sigma_{1}$$ and $$\sigma_{2}$$ the annualized volatilities of the two assets, $$\rho$$ the correlation of their returns, $$q_{1}$$ and $$q_{2}$$ the continuously compounded dividend yields, T the time to expiration in years and N the cumulative standard normal distribution.

The less the two assets move together, the more volatile their ratio and the more the option is worth.

**Also known as:** Margrabe option.

**References:**

- paper | Margrabe, W. (1978). "The Value of an Option to Exchange One Asset for Another." Journal of Finance, 33(1), 177-186.
- paper | Bjerksund, P. and Stensland, G. (1993). "American Exchange Options and a Put-Call Transformation: A Note." Journal of Business Finance & Accounting, 20(5), 761-764.
- paper | Li, M. (2010). "Analytical Approximations for the Critical Stock Prices of American Options: A Performance Comparison." Review of Derivatives Research, 13(1), 75-99.
- paper | Andersen, L., Lake, M. and Offengenden, D. (2016). "High-Performance American Option Pricing." Journal of Computational Finance, 20(1), 39-87.
- paper | Haug, E. G. (2007). "The Complete Guide to Option Pricing Formulas." 2nd edition, McGraw-Hill, chapter 5.
- library | Referenced against QuantLib's [AnalyticEuropeanMargrabeEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_margrabe_engine.html){:target="_blank"}
- library | Shares similar logic as QuantLib's [AnalyticAmericanMargrabeEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_american_margrabe_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose prices, volatilities and correlation the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price or a month of returns shared with the second asset is left out with a warning.
Defaults to None, which uses the last date of the historical data.
- <u>second_ticker (str &#124; None, optional):</u> The asset delivered, "Benchmark" or one of the tickers (which is
then left out of the rows). Defaults to None, which uses the benchmark.
- <u>american_option (bool, optional):</u> Whether the option can be exercised before expiration. Defaults to
False.
- <u>exchange_ratio (float, optional):</u> The value today of the units of the second asset delivered, as a
share of the ticker's price: below 1 the option is in the money, above 1 out of the money. Defaults
to 1.0, at the money.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Exchange option values per share of the ticker, with the tickers as the index and the
expiration dates as the columns.

**Raises:**

InvalidArgumentError: If exchange_ratio is not positive.
ValueError: If the second asset is not in the historical data.

**Notes:**

- $$S_{1}$$ is the ticker's traded close on the pricing date, $$\sigma_{1}$$ and $$\sigma_{2}$$ the standard deviations of
the daily returns over the trailing 252 trading days times $$\sqrt{252}$$, $$\rho$$ the correlation of the daily
returns over the trailing 252 days on which both traded, $$q_{1}$$ and $$q_{2}$$ the dividend yields as
$$\ln\left(1 + \text{Dividend Yield}\right)$$ and T the days to expiration divided by 365.
- The American value is checked against a Leisen-Reimer tree of 999 steps on the call it equals
(QuantLib's AnalyticAmericanMargrabeEngine takes the Bjerksund-Stensland (1993) approximation, a lower
bound about 1% below it).
- Options on other two-asset payoffs, and the exchange option on prices and correlations of your own, are
priced by the model functions in `financetoolkit.options.multiasset.multi_asset_model`.
- Related measures: `get_spread_option`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

exchange_option = toolkit.options.get_exchange_option(expiration_time_range=91)

exchange_option[["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

| Ticker   |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|:---------|-------------:|-------------:|-------------:|
| AAPL     |       6.7664 |       9.5415 |      11.659  |
| MSFT     |       9.5013 |      13.351  |      16.2696 |

---

## get_spread_option
Calculate the price of a European spread option of each ticker over a second asset (the benchmark by default): what an option on how much the ticker gains over the second asset is worth, with the closed-form approximation of Bjerksund and Stensland (2014) or of Kirk (1995).

A spread option pays the difference between two prices less a strike: a call pays max(S1 - S2 - K, 0) at expiration and a put max(K - S1 + S2, 0). Spread options trade on the crack spread between crude oil and its products, the spark spread between power and gas and the calendar spread between futures of two maturities, and on two stocks they price the right to the outperformance of one over the other. The difference of two lognormal prices is not lognormal and can be negative, so a spread option has no exact closed-form price, except at a strike of zero, where it is the option to exchange one asset for the other that Margrabe priced exactly.

The Kirk Approximation (Kirk, 1995) treats the second asset's forward price plus the strike as the price of one lognormal asset, which turns the spread option into an option to exchange that asset for the first and prices it with Margrabe's formula.

The formula for the Kirk Approximation starts from the forward prices $$F_{1}$$ and $$F_{2}$$ of the two assets, with $$S_{1}$$ and $$S_{2}$$ their prices today, r the continuously compounded risk free rate, $$q_{1}$$ and $$q_{2}$$ their continuously compounded dividend yields and T the time to expiration in years:

$$
F_{1} = S_{1} \cdot \exp\left((r - q_{1}) \cdot T\right)
$$

$$
F_{2} = S_{2} \cdot \exp\left((r - q_{2}) \cdot T\right)
$$

The volatility $$\sigma_{K}$$ of the ratio of $$F_{1}$$ to $$F_{2} + K$$, with K the strike price, combines the volatilities $$\sigma_{1}$$ and $$\sigma_{2}$$ of the two assets and the correlation rho of their returns, with the second volatility weighted by the share b of $$F_{2}$$ in $$F_{2} + K$$:

$$
b = \frac{F_{2}}{F_{2} + K}
$$

$$
\sigma_{K}^{2} = \sigma_{1}^{2} - 2 \cdot \rho \cdot \sigma_{1} \cdot \sigma_{2} \cdot b + \sigma_{2}^{2} \cdot b^{2}
$$

The call is the exchange option of the first asset for $$F_{2} + K$$, with N the standard normal cumulative distribution function, and the put follows from put-call parity:

$$
d_{1} = \frac{\ln\left(\frac{F_{1}}{F_{2} + K}\right) + \frac{\sigma_{K}^{2} \cdot T}{2}}{\sigma_{K} \cdot \sqrt{T}}
$$

$$
d_{2} = d_{1} - \sigma_{K} \cdot \sqrt{T}
$$

$$
\text{Call} = \exp\left(-r \cdot T\right) \cdot (F_{1} \cdot N(d_{1}) - (F_{2} + K) \cdot N(d_{2}))
$$

$$
\text{Put} = \text{Call} - \exp\left(-r \cdot T\right) \cdot (F_{1} - F_{2} - K)
$$

The further the strike lies from zero, the less $$F_{2} + K$$ behaves like a lognormal price and the larger the error, which becomes large as $$F_{2} + K$$ approaches zero (a strike near minus the second asset's forward price): there the put can be worth several tenths where the exact value is close to zero.

The gap between the Kirk and Bjerksund-Stensland values is the cost of the Kirk lognormal shortcut, which grows where that approximation is least accurate. At a strike of zero both are Margrabe's exact value, so a gap there points to an input problem rather than to the approximation.

The Bjerksund-Stensland Approximation (Bjerksund and Stensland, 2014) values the spread option as the strategy that exercises when the first asset's forward price at expiration exceeds a boundary in the second asset's forward price, a boundary fitted to the exact exercise region. As that strategy is a feasible one, the price is a lower bound of the exact value, and it lies closer to the exact value than the Kirk Approximation.

The formula for the Bjerksund-Stensland Approximation starts from the forward prices $$F_{1}$$ and $$F_{2}$$ of the two assets, with $$S_{1}$$ and $$S_{2}$$ their prices today, r the continuously compounded risk free rate, $$q_{1}$$ and $$q_{2}$$ their continuously compounded dividend yields and T the time to expiration in years:

$$
F_{1} = S_{1} \cdot \exp\left((r - q_{1}) \cdot T\right)
$$

$$
F_{2} = S_{2} \cdot \exp\left((r - q_{2}) \cdot T\right)
$$

The volatility $$\sigma_{K}$$ combines the volatilities $$\sigma_{1}$$ and $$\sigma_{2}$$ of the two assets and the correlation rho of their returns, with the second volatility weighted by the share b of $$F_{2}$$ in $$F_{2} + K$$, with K the strike price:

$$
b = \frac{F_{2}}{F_{2} + K}
$$

$$
\sigma_{K}^{2} = \sigma_{1}^{2} - 2 \cdot \rho \cdot \sigma_{1} \cdot \sigma_{2} \cdot b + \sigma_{2}^{2} \cdot b^{2}
$$

The call then has one term for each part of the payoff, the first asset, the second asset and the strike, each with its own probability under the fitted exercise boundary, with N the standard normal cumulative distribution function, and the put follows from put-call parity:

$$
e_{1} = \frac{\ln\left(\frac{F_{1}}{F_{2} + K}\right) + \left(\frac{\sigma_{1}^{2}}{2} - b \cdot \rho \cdot \sigma_{1} \cdot \sigma_{2} + \frac{b^{2} \cdot \sigma_{2}^{2}}{2}\right) \cdot T}{\sigma_{K} \cdot \sqrt{T}}
$$

$$
e_{2} = \frac{\ln\left(\frac{F_{1}}{F_{2} + K}\right) + \left(-\frac{\sigma_{1}^{2}}{2} + \rho \cdot \sigma_{1} \cdot \sigma_{2} + \frac{b^{2} \cdot \sigma_{2}^{2}}{2} - b \cdot \sigma_{2}^{2}\right) \cdot T}{\sigma_{K} \cdot \sqrt{T}}
$$

$$
e_{3} = \frac{\ln\left(\frac{F_{1}}{F_{2} + K}\right) + \left(-\frac{\sigma_{1}^{2}}{2} + \frac{b^{2} \cdot \sigma_{2}^{2}}{2}\right) \cdot T}{\sigma_{K} \cdot \sqrt{T}}
$$

$$
\text{Call} = \exp\left(-r \cdot T\right) \cdot (F_{1} \cdot N(e_{1}) - F_{2} \cdot N(e_{2}) - K \cdot N(e_{3}))
$$

$$
\text{Put} = \text{Call} - \exp\left(-r \cdot T\right) \cdot (F_{1} - F_{2} - K)
$$

At a strike of zero the price is Margrabe's exact value. Both approximations take $$F_{2} + K$$ as a lognormal price and lose accuracy as it approaches zero, but the Bjerksund-Stensland Approximation stays close to the exact value there, where the Kirk Approximation can overprice the put by several tenths.

The spread value is the price of the right to the difference between the two prices above the strike, so a call rises with the first asset's forward price and falls with the second's. A higher correlation lowers the volatility of the spread and so the value of both the call and the put. Where the spread is near its intrinsic value with little time left, there is little volatility left to pay for.

**Also known as:**

- Bjerksund-Stensland Approximation: Bjerksund-Stensland spread option formula
- Kirk Approximation: Kirk's approximation, Kirk's formula

**References:**

- paper | Kirk Approximation: Kirk, E. (1995). "Correlation in the Energy Markets." In Managing Energy Price Risk, Risk Publications, 71-78.
- paper | Bjerksund-Stensland Approximation: Bjerksund, P. and Stensland, G. (2014). "Closed Form Spread Option Valuation." Quantitative Finance, 14(10), 1785-1794.
- paper | Kirk Approximation, Bjerksund-Stensland Approximation: Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." 2nd edition, McGraw-Hill, chapter 5.
- library | Referenced against QuantLib's [BjerksundStenslandSpreadEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_bjerksund_stensland_spread_engine.html){:target="_blank"} (Bjerksund-Stensland Approximation)
- library | Referenced against QuantLib's [KirkEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_kirk_engine.html){:target="_blank"} (Kirk Approximation)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose prices, volatilities, correlation and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price or a month of returns shared with the second asset is left out with a warning.
Defaults to None, which uses the last date of the historical data.
- <u>second_ticker (str &#124; None, optional):</u> The second asset, "Benchmark" or one of the tickers (which is
then left out of the rows). Defaults to None, which uses the benchmark.
- <u>put_option (bool, optional):</u> Whether the option is a put. Defaults to False.
- <u>method (str, optional):</u> The approximation. Options are: "bjerksund_stensland" (Bjerksund-Stensland
Approximation, the more accurate), "kirk" (Kirk Approximation). Defaults to "bjerksund_stensland".
- <u>strike_price_range (float):</u> The range of the strike prices around a spread of 0, as a share of the
ticker's price, at most 0.5 (both approximations take the second asset's forward price plus the strike
as a lognormal price, which lower strikes bring close to zero). Defaults to 0.25, which gives strikes from -25 to 25 for a price of 100.
- <u>strike_step_size (float):</u> The step size of the strike prices. Defaults to 5, which gives the strikes
-25, -20, ..., 20 and 25 for a price of 100.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Spread option values per share of the ticker, with the tickers and strike prices as the
index and the expiration dates as the columns.

**Raises:**

InvalidArgumentError: If strike_price_range is not between 0 and 0.5, strike_step_size is not above 0 or
the method is not one of the two.
ValueError: If the second asset is not in the historical data.

**Notes:**

- The option is on one share of the ticker less the units of the second asset worth the same today, so
$$S_{2} = S_{1}$$, the spread starts at 0 and $$S_{1} - S_{2}$$ at expiration is what the ticker gained over the second
asset per share. The strikes run from the strike price range below to the strike price range above a spread of 0,
as a share of the ticker's price.
- $$S_{1}$$ is the ticker's traded close on the pricing date, r the Toolkit's risk free rate converted to continuous
compounding, $$q_{1}$$ and $$q_{2}$$ the dividend yields as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma_{1}$$ and $$\sigma_{2}$$
the standard deviations of the daily returns over the trailing 252 trading days times $$\sqrt{252}$$, $$\rho$$ the
correlation of the daily returns over the trailing 252 days on which both traded and T the days to expiration
divided by 365.
- The Bjerksund-Stensland Approximation follows the 2014 article, which was a working paper from 2006 and
revised in 2011.
- Spread options on prices, strikes and correlations of your own (such as a crack or a calendar spread of
futures) are priced by the model function `financetoolkit.options.multiasset.multi_asset_model.get_spread_option`.
- Related measures: `get_exchange_option`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

spread_option = toolkit.options.get_spread_option(
    strike_price_range=0.1, expiration_time_range=91
)

spread_option.loc["AAPL", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            -30 |      29.995  |      30.5915 |      31.4131 |
|            -25 |      25.2477 |      26.2471 |      27.3611 |
|            -20 |      20.7127 |      22.1749 |      23.58   |
|            -15 |      16.4979 |      18.431  |      20.1017 |
|            -10 |      12.7141 |      15.0607 |      16.9489 |
|             -5 |       9.4529 |      12.0938 |      14.1342 |
|              0 |       6.7664 |       9.5415 |      11.659  |
|              5 |       4.6569 |       7.3963 |       9.5148 |
|             10 |       3.0798 |       5.6345 |       7.6844 |
|             15 |       1.9575 |       4.2199 |       6.1438 |
|             20 |       1.1965 |       3.1087 |       4.8645 |
|             25 |       0.7041 |       2.2539 |       3.8161 |
|             30 |       0.3994 |       1.6094 |       2.9672 |

---

## get_black_scholes_model
Calculate the Black Scholes Model: what European calls and puts on each ticker are worth today, for a range of strike prices and times to expiration, when the stock follows a lognormal process with a constant volatility.

The Black Scholes Model gives the value of a European option, one that can only be exercised at expiration, when the price of the underlying stock follows a lognormal process with a constant volatility. It gives the theoretical value of an option and, with that, the potential risks and rewards of a position. A long put held to hedge a portfolio, for example, can be valued with it to see what the protection is worth.

The Black Scholes Model is based on several assumptions, including the following:

- The option is European and can only be exercised at expiration.
- The underlying stock follows a lognormal distribution.
- The risk-free rate and volatility of the underlying stock are known and constant.
- The returns on the underlying stock are normally distributed.

The formula for the Black Scholes Model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Call Option Price} = S \cdot \exp\left(-q \cdot t\right) \cdot N(d_{1}) - K \cdot \exp\left(-r \cdot t\right) \cdot N(d_{2})
$$

$$
\text{Put Option Price} = K \cdot \exp\left(-r \cdot t\right) \cdot N(-d_{2}) - S \cdot \exp\left(-q \cdot t\right) \cdot N(-d_{1})
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and N is the cumulative standard normal distribution.

The model price is only as good as its volatility input, and here that input is realised (historical) volatility, while traded options are priced off implied volatility, which can differ from it and varies by strike and expiry. The Black Scholes value is therefore a benchmark to compare with the market prices of the option chains, from which the market's volatility can be backed out as the implied volatility. Deep out-of-the-money options are most sensitive to that choice, since the model's flat volatility ignores the skew.

Dividends are paid in cash on their ex-dividend dates, which the dividend yield q spreads evenly over the year. For short options that difference matters: an option that expires just after an ex-date loses the whole dividend, one that expires just before it none of it. The Escrowed Dividend Model and the Haug-Haug-Lewis Model therefore replace the dividend yield with the projected cash dividends.

The Escrowed Dividend Model of Hull (2022, chapter 17) applies the Black-Scholes formula with $$q = 0$$ to the stock price net of the present value of the dividends up to expiration.

The formula for the Escrowed Dividend Model is as follows:

$$
S^{*} = S - \sum_{i=1}^{m} D_{i} \cdot \exp\left(-r \cdot t_{i}\right)
$$

$$
\text{Escrowed Call} = S^{*} \cdot N(d_{1}) - K \cdot \exp\left(-r \cdot t\right) \cdot N(d_{2})
$$

$$
\text{Escrowed Put} = K \cdot \exp\left(-r \cdot t\right) \cdot N(-d_{2}) - S^{*} \cdot N(-d_{1})
$$

Where $$d_{1}$$ and $$d_{2}$$ are those of the Black-Scholes formula on $$S^{*}$$ with $$q = 0$$, $$D_{i}$$ is the cash dividend with ex-date $$t_{i}$$ years after the pricing date and m is the number of dividends up to expiration.

The gap between the escrowed and yield values is the timing of the dividends. The yield spreads them evenly over the year, while the escrowed model takes each one out of the stock price in full on its ex-date, so the two differ most for an expiry shortly after an ex-date, where the escrowed model has removed the whole dividend and the yield model only a small share.

The Haug-Haug-Lewis Model of Haug, Haug and Lewis (2003) lets the stock price drop by $$D_{i}$$ at $$t_{i}$$ and integrates the option value over the lognormal stock price at each ex-date, from the Black-Scholes value after the last dividend backwards.

The formula for the Haug-Haug-Lewis Model is as follows:

$$
V_{i}(x) = \exp\left(-r \cdot (t_{i+1} - t_{i})\right) \cdot \mathbb{E}\left[V_{i+1}(S(t_{i+1}) - D_{i+1})\right]
$$

Where $$D_{i}$$ is the cash dividend with ex-date $$t_{i}$$ years after the pricing date, r is the continuously compounded risk free rate and E is the expectation over the lognormal stock price $$S(t_{i+1})$$ given $$S(t_{i}) = x$$. It applies the volatility to S, where the Escrowed Dividend Model applies it to $$S^{*}$$, so it gives slightly higher prices when the dividends are large.

Both the Haug-Haug-Lewis and the escrowed models use the same projected dividends, so a difference between their values comes from how the dividend enters each model, not from the stock or its volatility. Values that nearly agree say the dividends are too small for the choice to matter.

**Also known as:** BSM, Black-Scholes-Merton model.

**References:**

- paper | Black, F. and Scholes, M. (1973). "The Pricing of Options and Corporate Liabilities." Journal of Political Economy, 81(3), 637-654.
- paper | Merton, R.C. (1973). "Theory of Rational Option Pricing." The Bell Journal of Economics and Management Science, 4(1), 141-183.
- paper | Escrowed Dividend Model: Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 17.
- paper | Haug-Haug-Lewis Model: Haug, E.G., Haug, J. and Lewis, A. (2003). "Back to Basics: A New Approach to the Discrete Dividend Problem." Wilmott Magazine, September, 37-47.
- library | Referenced against QuantLib's [AnalyticDividendEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_dividend_european_engine.html){:target="_blank"} (Escrowed Dividend Model)
- library | Referenced against QuantLib's [CashDividendEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_cash_dividend_european_engine.html){:target="_blank"} (Haug-Haug-Lewis Model)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield. Only used with
dividends="yield".
- <u>dividends (str, optional):</u> How the dividends enter the price. Options are: "yield" (a continuous
dividend yield), "escrowed" (Escrowed Dividend Model, the projected cash dividends), "haug_haug_lewis"
(Haug-Haug-Lewis Model, the projected cash dividends with the stock price dropping on each ex-date).
Defaults to "yield".
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Black Scholes values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- By default the stock price (the traded close), risk free rate, dividend yield and volatility of the most
recent date are used; changing the start date prices the option as of that date instead. The volatility is
the annualized standard deviation of the daily returns over the year before that date (252 returns, or 365
for a ticker that trades every day) and the dividend yield the dividends of the 365 days up to that date
relative to its close, so an earlier start date only uses what was known on that date.
- The exception is a date in the first year of the price history: without a full year before it, the
volatility is taken over the returns there are (from 21 on) and the dividend yield is that of the first
date that has one or, when no date has a full year before it, that of the latest calendar year in the
data. A warning then names the inputs used; set the Toolkit's `start_date` a year or more before the
pricing date to avoid this.
- With the escrowed or the Haug-Haug-Lewis dividend model the projected cash dividends repeat those
of the year before the pricing date at the latest dividend per share, without special dividends (see
`options_model.get_projected_dividends`), so a past pricing date only uses what was known on that date.
- Related measures: `get_option_chains`, `get_implied_volatility`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

black_scholes = toolkit.options.get_black_scholes_model(
    strike_price_range=0.15, strike_step_size=5, expiration_time_range=91
)

black_scholes.loc["NVDA", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            160 |      28.7163 |      31.7618 |      34.5225 |
|            165 |      24.6254 |      28.1297 |      31.1413 |
|            170 |      20.8379 |      24.7547 |      27.9827 |
|            175 |      17.3918 |      21.6473 |      25.0494 |
|            180 |      14.313  |      18.8122 |      22.3412 |
|            185 |      11.6133 |      16.2484 |      19.855  |
|            190 |       9.29   |      13.9503 |      17.5848 |
|            195 |       7.3277 |      11.9077 |      15.5227 |
|            200 |       5.7004 |      10.1071 |      13.6589 |
|            205 |       4.3748 |       8.5321 |      11.9824 |
|            210 |       3.3136 |       7.1649 |      10.4811 |

---

## get_binomial_model
Calculate the Binomial Option Pricing Model: what European and American calls and puts on each ticker are worth at every node of a binomial tree of stock prices, from the payoffs at expiration back to today.

A binomial tree divides the time to expiration into n steps of equal length and lets the stock price move up by a factor u or down by a factor d in every step, so that after n steps it can end at $$n + 1$$ prices. Under the risk-neutral probability p of an up move, the stock earns the risk free rate less its dividend yield on average, and an option is valued backwards from its payoffs at expiration: at every node it is worth the discounted expected value of the two nodes that follow, and an American option at least what exercising it there pays.

As the number of steps grows, the prices at expiration approach the lognormal distribution of the Black-Scholes model and the price of a European option converges to its Black-Scholes price. The tree values early exercise, for which an American option has no closed-form price. Trees differ in how they choose u, d and p, which sets how fast and how smoothly the price converges as the number of steps grows.

Every tree prices the option in the same way. After j up moves and $$n - j$$ down moves, the stock price S today has become $$S_{j}$$, where a call with strike price K pays its value above the strike and a put its value below:

$$
S_{j} = S \cdot u^{j} \cdot d^{n - j}
$$

$$
\text{Call Payoff} = \max\left(S_{j} - K, 0\right)
$$

$$
\text{Put Payoff} = \max\left(K - S_{j}, 0\right)
$$

Every node before expiration is worth the discounted expected value of the node after an up move, $$V_{u}$$, and after a down move, $$V_{d}$$, with r the continuously compounded risk free rate, $$\Delta t$$ the length of a step and $$V_{\text{European}}$$ the value of holding the option; an American option is worth the larger of that value and its exercise value at the node, with $$S_{i}$$ the stock price at the node:

$$
V_{\text{European}} = \exp\left(-r \cdot \Delta t\right) \cdot (p \cdot V_{u} + (1 - p) \cdot V_{d})
$$

$$
\text{American Call} = \max\left(S_{i} - K, V_{\text{European}}\right)
$$

$$
\text{American Put} = \max\left(K - S_{i}, V_{\text{European}}\right)
$$

Without dividends and at a non-negative rate, an American call is never exercised early and is worth as much as the European call.

The Cox-Ross-Rubinstein Tree (Cox, Ross and Rubinstein, 1979) is the original binomial option pricing model. Its up and down moves are each other's inverse, so the tree recombines symmetrically around today's price in the logarithm, and their size matches the volatility of the stock over a step; the probability then makes the expected stock price grow at the risk free rate less the dividend yield.

The formula for the Cox-Ross-Rubinstein Tree splits the time to expiration T in years into n steps of length $$\Delta t$$ and sets the up move u and the down move d from the annualized volatility $$\sigma$$:

$$
\Delta t = \frac{T}{n}
$$

$$
u = \exp\left(\sigma \cdot \sqrt{\Delta t}\right)
$$

$$
d = \frac{1}{u}
$$

The risk-neutral probability p of an up move makes the expected stock price grow at the continuously compounded risk free rate r less the continuously compounded dividend yield q:

$$
p = \frac{\exp\left((r - q) \cdot \Delta t\right) - d}{u - d}
$$

The price converges to the Black-Scholes price at a rate of $$\frac{1}{n}$$, but not smoothly: it oscillates as the strike falls at a different place between two nodes from one number of steps to the next (Leisen and Reimer, 1996). With few steps and a volatility that is low against $$r - q$$, $$\exp\left((r - q) \cdot \Delta t\right)$$ can exceed u and put p above 1, which leaves the tree without a valid probability.

The Jarrow-Rudd Tree (Jarrow and Rudd, 1983) gives the up and down move equal probabilities of one half and centres both moves on the drift of the logarithm of the stock price, so that every step matches the mean and the variance of the log price.

The formula for the Jarrow-Rudd Tree splits the time to expiration T in years into n steps of length Delta t and takes the drift $$\nu$$ of the log stock price from the continuously compounded risk free rate r, the continuously compounded dividend yield q and the annualized volatility $$\sigma$$:

$$
\Delta t = \frac{T}{n}
$$

$$
\nu = r - q - \frac{\sigma^{2}}{2}
$$

The up move u and the down move d lie one standard deviation of the log price above and below that drift, and the probability p of an up move is one half:

$$
u = \exp\left(\nu \cdot \Delta t + \sigma \cdot \sqrt{\Delta t}\right)
$$

$$
d = \exp\left(\nu \cdot \Delta t - \sigma \cdot \sqrt{\Delta t}\right)
$$

$$
p = \frac{1}{2}
$$

Its probability can never leave the range of 0 to 1, but in a single step the expected stock price grows at $$r - q$$ only approximately, and exactly in the limit of small steps. It converges at the same rate of $$\frac{1}{n}$$ as the Cox-Ross-Rubinstein Tree, with the same oscillations.

The gap between the Jarrow-Rudd and Cox-Ross-Rubinstein values at the same number of steps is convergence error, since the two trees differ only in how the moves and probabilities are set. The gap shrinks as the steps grow.

The Tian Tree (Tian, 1993) chooses the up move, the down move and the probability so that every step matches the first three moments of the lognormal distribution of the stock price, where the Cox-Ross-Rubinstein Tree matches two. Matching the third moment brings the distribution of the prices at expiration closer to the lognormal one when the tree has few steps.

The formula for the Tian Tree splits the time to expiration T in years into n steps of length $$\Delta t$$ and takes the variance factor v of a step from the annualized volatility $$\sigma$$:

$$
\Delta t = \frac{T}{n}
$$

$$
v = \exp\left(\sigma^{2} \cdot \Delta t\right)
$$

The up move u and the down move d grow with the carry, the continuously compounded risk free rate r less the continuously compounded dividend yield q, and the probability p of an up move makes the expected stock price grow at that carry:

$$
u = \frac{\exp\left((r - q) \cdot \Delta t\right) \cdot v}{2} \cdot \left(v + 1 + \sqrt{v^{2} + 2 \cdot v - 3}\right)
$$

$$
d = \frac{\exp\left((r - q) \cdot \Delta t\right) \cdot v}{2} \cdot \left(v + 1 - \sqrt{v^{2} + 2 \cdot v - 3}\right)
$$

$$
p = \frac{\exp\left((r - q) \cdot \Delta t\right) - d}{u - d}
$$

As $$u \cdot d$$ is not 1, the middle of the tree drifts away from today's price. Its price converges at a rate of $$\frac{1}{n}$$ and still oscillates as the number of steps changes.

The gap between the Tian and Cox-Ross-Rubinstein values at the same step count comes from the moves and probabilities of the two trees at that count, not from a different view of the option. Compare several step counts before reading the result.

The Trigeorgis Tree (Trigeorgis, 1991) works in the logarithm of the stock price: it takes equal up and down steps in the log price, sized to match the mean and the variance of the log price over a step, and puts the drift into the probability rather than into the moves.

The formula for the Trigeorgis Tree splits the time to expiration T in years into n steps of length Delta t and takes the drift $$\nu$$ of the log stock price from the continuously compounded risk free rate r, the continuously compounded dividend yield q and the annualized volatility $$\sigma$$:

$$
\Delta t = \frac{T}{n}
$$

$$
\nu = r - q - \frac{\sigma^{2}}{2}
$$

The step $$\Delta x$$ in the log price matches the second moment of the change in the log price, the up move u and the down move d are its exponential and the inverse of that, and the probability p of an up move sets the mean change in the log price to nu * Delta t:

$$
\Delta x = \sqrt{\sigma^{2} \cdot \Delta t + \nu^{2} \cdot \Delta t^{2}}
$$

$$
u = \exp\left(\Delta x\right)
$$

$$
d = \frac{1}{u}
$$

$$
p = \frac{1}{2} + \frac{\nu \cdot \Delta t}{2 \cdot \Delta x}
$$

As $$\Delta x$$ is never smaller than the absolute value of nu * $$\Delta t$$, the probability stays between 0 and 1 for every number of steps, where that of the Cox-Ross-Rubinstein Tree can leave that range with few steps and a low volatility. It converges at a rate of $$\frac{1}{n}$$, with oscillations.

The Leisen-Reimer Tree (Leisen and Reimer, 1996) centres the tree on the strike: it chooses the probabilities so that the chance of ending above the strike in the tree matches the normal probability of the Black-Scholes model, using the Peizer-Pratt inversion of the binomial distribution. That removes the oscillation of the other trees: the price of a European option converges smoothly at a rate of $$\frac{1}{n^{2}}$$ instead of $$\frac{1}{n}$$.

The formula for the Leisen-Reimer Tree starts from the terms $$d_{1}$$ and $$d_{2}$$ of the Black-Scholes model, with S the stock price, K the strike price, r the continuously compounded risk free rate, q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility and T the time to expiration in years:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot T}{\sigma \cdot \sqrt{T}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{T}
$$

The Peizer-Pratt inversion h turns a standard normal value z into the probability of an up move for which a tree of n steps, n odd, ends above its middle with about the standard normal probability $$N(z)$$, with w an intermediate term:

$$
w = \left(\frac{z}{n + \frac{1}{3} + \frac{0.1}{n + 1}}\right)^{2} \cdot \left(n + \frac{1}{6}\right)
$$

$$
h(z) = \frac{1}{2} + \frac{\operatorname{sign}\left(z\right)}{2} \cdot \sqrt{1 - \exp\left(-w\right)}
$$

The probability p of an up move applies h to $$d_{2}$$, and the up move u and the down move d follow from applying it to $$d_{1}$$ as well, with $$\Delta t = \frac{T}{n}$$ the length of a step:

$$
p = h(d_{2})
$$

$$
u = \frac{\exp\left((r - q) \cdot \Delta t\right) \cdot h(d_{1})}{h(d_{2})}
$$

$$
d = \frac{\exp\left((r - q) \cdot \Delta t\right) - p \cdot u}{1 - p}
$$

The tree is built for one strike, so every strike has its own tree, and it needs an odd number of steps. As the price no longer oscillates, a tree of few steps already gives a close European price, and the price of one number of steps can be compared with that of the next.

The Leisen-Reimer value is close to converged at a few steps, and a small change from one odd step count to the next is the sign of convergence. Each strike has its own tree, so compare prices for one strike across step counts, and read the up and down moves and the probabilities of the tree behind the value.

The Exact Inversion Tree is the Leisen-Reimer Tree with the Peizer-Pratt inversion replaced by the exact inverse of the binomial distribution: the probability for which a tree of n steps ends above its middle with exactly the normal probability. Joshi (2010) studied this tree and gave a fourth-order expansion of the inverse. It prices a European option at its Black-Scholes value at every odd number of steps.

The formula for the Exact Inversion Tree starts from the terms $$d_{1}$$ and $$d_{2}$$ of the Black-Scholes model, with S the stock price, K the strike price, r the continuously compounded risk free rate, q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility and T the time to expiration in years:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot T}{\sigma \cdot \sqrt{T}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{T}
$$

The exact inversion $$h(z)$$ of a standard normal value z is the probability for which a tree of n steps, n odd, has at least $$\frac{n + 1}{2}$$ up moves with the standard normal probability $$N(z)$$, with $$I_{x}(a, b)$$ the regularized incomplete beta function, which gives that chance for a probability x:

$$
I_{h}\left(\frac{n + 1}{2}, \frac{n + 1}{2}\right) = N(z)
$$

The probability p of an up move applies h to $$d_{2}$$, and the up move u and the down move d follow from applying it to $$d_{1}$$ as well, with $$\Delta t = \frac{T}{n}$$ the length of a step:

$$
p = h(d_{2})
$$

$$
u = \frac{\exp\left((r - q) \cdot \Delta t\right) \cdot h(d_{1})}{h(d_{2})}
$$

$$
d = \frac{\exp\left((r - q) \cdot \Delta t\right) - p \cdot u}{1 - p}
$$

Like the Leisen-Reimer Tree it is built for one strike and needs an odd number of steps.

Use the Exact Inversion Tree at a few steps when a fast European price is needed, and compare it with Leisen- Reimer to see how much the choice of inversion matters.

**Also known as:**

- Cox-Ross-Rubinstein Tree: CRR, binomial option pricing model
- Jarrow-Rudd Tree: JR tree, equal probabilities tree
- Tian Tree: moment matching tree, third moment tree
- Trigeorgis Tree: log-transformed binomial tree
- Leisen-Reimer Tree: LR tree, Peizer-Pratt tree
- Exact Inversion Tree: Joshi tree, J4 tree

**References:**

- paper | Cox-Ross-Rubinstein Tree: Cox, J.C., Ross, S.A. and Rubinstein, M. (1979). "Option Pricing: A Simplified Approach." Journal of Financial Economics, 7(3), 229-263.
- paper | Jarrow-Rudd Tree: Jarrow, R. and Rudd, A. (1983). "Option Pricing." Irwin.
- paper | Tian Tree: Tian, Y. (1993). "A Modified Lattice Approach to Option Pricing." Journal of Futures Markets, 13(5), 563-577.
- paper | Trigeorgis Tree: Trigeorgis, L. (1991). "A Log-Transformed Binomial Numerical Analysis Method for Valuing Complex Multi-Option Investments." Journal of Financial and Quantitative Analysis, 26(3), 309-326.
- paper | Leisen-Reimer Tree, Exact Inversion Tree: Leisen, D.P.J. and Reimer, M. (1996). "Binomial Models for Option Valuation - Examining and Improving Convergence." Applied Mathematical Finance, 3(4), 319-346.
- paper | Exact Inversion Tree: Joshi, M.S. (2010). "Achieving Higher Order Convergence for the Prices of European Options in Binomial Trees." Mathematical Finance, 20(1), 89-103.
- library | Referenced against QuantLib's [BinomialJRVanillaEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_binomial_vanilla_engine.html){:target="_blank"} (Jarrow-Rudd Tree)
- library | Referenced against QuantLib's [BinomialTianVanillaEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_binomial_vanilla_engine.html){:target="_blank"} (Tian Tree)
- library | Referenced against QuantLib's [BinomialTrigeorgisVanillaEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_binomial_vanilla_engine.html){:target="_blank"} (Trigeorgis Tree)
- library | Referenced against QuantLib's [BinomialLRVanillaEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_binomial_vanilla_engine.html){:target="_blank"} (Leisen-Reimer Tree)
- library | Referenced against QuantLib's [BinomialJ4VanillaEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_binomial_vanilla_engine.html){:target="_blank"} (Exact Inversion Tree)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>american_option (bool, optional):</u> Whether to value an American option, which can be exercised at every
node, instead of a European option. Defaults to False.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>time_to_expiration (float):</u> The number of years to use for the time to expiration, above 0. Defaults to 1 which equals
one year.
- <u>time_steps (int):</u> The number of time steps to use for the binomial tree, from 1 to 1,000. Defaults to 10 which equals 10
time steps. This will be evenly distributed over the time to expiration.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information, with the up and down movement
and the risk neutral probability per ticker, or per ticker and strike for the Leisen-Reimer and exact
inversion trees, which are centred on the strike. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>method (str, optional):</u> The tree. Options are: "cox_ross_rubinstein" (Cox-Ross-Rubinstein Tree),
"jarrow_rudd" (Jarrow-Rudd Tree), "tian" (Tian Tree), "trigeorgis" (Trigeorgis Tree),
"leisen_reimer" (Leisen-Reimer Tree), "exact_inversion" (Exact Inversion Tree, the exact inverse
of the binomial distribution). Defaults to "cox_ross_rubinstein".

**Returns:**

pd.DataFrame: Binomial Trees values containing the tickers, strike prices and movements as the index and the
time steps as the columns.

**Notes:**

- The index holds the tickers, the strike prices and the movements, the up (U) and down (D) moves that lead to
a node, and the columns the dates of the time steps, so each strike shows the tree as a table.
- By default the stock price (the traded close), risk free rate, dividend yield and volatility of the most
recent date are used; a start date prices the option as of that date instead. The volatility is the
annualized standard deviation of the daily returns over the year before that date (252 returns, or 365 for a
ticker that trades every day) and the dividend yield the dividends of the 365 days up to that date relative
to its close, as $$\ln\left(1 + \text{Dividend Yield}\right)$$, so an earlier start date only uses what was known on that date.
- For a date in the first year of the price history, without a full year before it, the volatility is taken
over the returns there are (from 21 on) and the dividend yield is that of the first date that has one or,
when no date has a full year before it, that of the latest calendar year in the data. A warning then names
the inputs used; set the Toolkit's `start_date` a year or more before the pricing date to avoid this.
- The risk free rate is converted from the semi-annual bond-equivalent quote of the Treasury yield to
continuous compounding.
- The Leisen-Reimer and Exact Inversion Trees need an odd number of time steps; an even number is raised by
one (the default of 10 becomes 11). They are centred on the strike, so `show_input_info` gives their up and
down movements and probability per ticker and strike.
- The Jarrow-Rudd, Tian, Trigeorgis and Leisen-Reimer Trees agree with QuantLib's within 1e-9, and its J4
tree, Joshi's fourth-order expansion, lies within 1e-6 of the Exact Inversion Tree at 101 steps.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

binomial_model = toolkit.options.get_binomial_model(
    strike_price_range=0, strike_step_size=1, time_steps=5
)

binomial_model.loc["KO"]
```

Which returns:

|   Strike Price | Movement   |   2025-12-31 |   2026-03-14 |   2026-05-26 |   2026-08-07 |   2026-10-19 |   2026-12-31 |
|---------------:|:-----------|-------------:|-------------:|-------------:|-------------:|-------------:|-------------:|
|             70 | UUUUU      |       5.3445 |       8.4014 |      12.7664 |      18.5956 |      25.7101 |      33.495  |
|             70 | DUUUU      |              |       2.4212 |       4.24   |       7.2343 |      11.8932 |      18.4642 |
|             70 | DDUUU      |              |              |       0.6695 |       1.3603 |       2.764  |       5.6163 |
|             70 | DDDUU      |              |              |              |       0      |       0      |       0      |
|             70 | DDDDU      |              |              |              |              |       0      |       0      |
|             70 | DDDDD      |              |              |              |              |              |       0      |

---

## get_stock_price_simulation
Calculate the binomial stock price tree: the prices each ticker can reach after every combination of up and down movements up to expiration.

A binomial tree describes the prices a stock can reach by the time an option expires. The time to expiration is split into steps, and in every step the price moves up by a factor u or down by a factor d, sized to the volatility of the stock, so after n steps it can end at $$n + 1$$ prices. The tree is the basis of the binomial model, which values European and American style options backwards from the prices at expiration.

The formula for the binomial stock price tree is as follows:

$$
u = \exp\left(\sigma \cdot \sqrt{\Delta t}\right)
$$

$$
d = \frac{1}{u}
$$

$$
\text{Stock Price}_{j} = S \cdot u^{j} \cdot d^{n - j}
$$

Where S is the stock price, $$\sigma$$ is the annualized volatility, $$\Delta t$$ is the length of a time step (the time to expiration in years divided by the number of time steps), u and d are the up and down movements, j is the number of up movements and n is the number of time steps. The risk free rate and the dividend yield do not affect the tree.

Every column of the table is a time step and every row a combination of up and down movements, so the table is the binomial tree itself. Plotted per ticker it shows the fan of prices the stock can reach, which widens with the volatility and the time to expiration.

**Also known as:** binomial tree, binomial lattice, stock price tree.

**References:**

- paper | Cox, J.C., Ross, S.A. and Rubinstein, M. (1979). "Option Pricing: A Simplified Approach." Journal of Financial Economics, 7(3), 229-263.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 13.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>time_to_expiration (float):</u> The number of years to use for the time to expiration, above 0. Defaults to 1 which equals
one year.
- <u>time_steps (int):</u> The number of time steps to use for the binomial tree, from 1 to 1,000, and at
most 16 when listing every path (show_unique_combinations=False). Defaults to 10 which equals 10
time steps. This will be evenly distributed over the time to expiration.
- <u>risk_free_rate (float, optional):</u> The risk free rate shown with show_input_info; it does not affect the
simulated prices. Defaults to None, which uses the Toolkit's risk-free rate on the pricing date: the
10-year Treasury yield unless the Toolkit's risk_free_rate parameter selects another rate,
converted from its semi-annual bond-equivalent quote to continuous compounding. A rate passed here is used
as given, as a continuously compounded rate.
- <u>show_unique_combinations (bool, optional):</u> Whether to show the unique combinations of the stock prices.
Defaults to False.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Simulated Stock Price values containing the tickers and movements as the index and the
time steps as the columns.

**Notes:**

- By default the most recent stock price is used; changing the start date uses the price on that date. The
volatility is the annualized standard deviation of the daily returns over the year before that date (252
returns, or 365 for a ticker that trades every day), so an earlier start date only uses what was known on
that date.
- The movements index contains the number of up movements and the number of down movements. With 10 time
steps the table of each company holds the stock prices of a binomial tree of 10 steps.
- Plotting the result per company visualizes the binomial tree, for the example below with
`stock_price_simulation.loc`['AMD'].T.plot(legend=False).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AMD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

stock_price_simulation = toolkit.options.get_stock_price_simulation(
    time_steps=5, show_unique_combinations=True
)

stock_price_simulation.loc["AMD"]
```

Which returns:

| Movement   |   2025-12-31 |   2026-03-14 |   2026-05-26 |   2026-08-07 |   2026-10-19 |   2026-12-31 |
|:-----------|-------------:|-------------:|-------------:|-------------:|-------------:|-------------:|
| UUUUU      |       214.16 |      280.99  |      368.676 |     483.724  |     634.674  |     832.73   |
| DUUUU      |       214.16 |      163.225 |      214.16  |     280.99   |     368.676  |     483.724  |
| DDUUU      |       214.16 |      163.225 |      124.403 |     163.225  |     214.16   |     280.99   |
| DDDUU      |       214.16 |      163.225 |      124.403 |      94.8154 |     124.403  |     163.225  |
| DDDDU      |       214.16 |      163.225 |      124.403 |      94.8154 |      72.2646 |      94.8154 |
| DDDDD      |       214.16 |      163.225 |      124.403 |      94.8154 |      72.2646 |      55.0773 |

---

## get_put_call_parity
Calculate the Put-Call Parity gap: a check that the Black-Scholes call and put prices satisfy the no-arbitrage relationship between them, zero up to rounding.

Put-Call Parity is the no-arbitrage relationship between the prices of a European call and a European put with the same strike price and time to expiration: $$C - P = S \cdot e^{-q \cdot t} - K \cdot e^{-r \cdot t}$$. Owning the call and selling the put pays the same at expiration as owning the stock and borrowing the present value of the strike, so both positions must cost the same today; otherwise buying one and selling the other gives a riskless profit.

The formula for the parity gap is as follows:

$$
\text{Parity Gap} = (C - P) - \left(S \cdot e^{-q \cdot t} - K \cdot e^{-r \cdot t}\right)
$$

Where C is the Black-Scholes call option price, P is the Black-Scholes put option price, S is the stock price, K is the strike price, r is the continuously compounded risk-free rate, q is the continuous dividend yield and t is the time to expiration in years.

Both prices here come from the Black-Scholes model with the same inputs, which satisfies the parity by construction, so the gap is always zero up to rounding: the table is a check that the call and put prices are consistent with each other, not a measure of mispricing. Applied to observed market prices of a call and a put, the same relationship shows a gap where the quotes allow an arbitrage, before trading costs, or where the option is American and can be exercised early.

**Also known as:** PCP.

**References:**

- paper | Stoll, H.R. (1969). "The Relationship Between Put and Call Option Prices." The Journal of Finance, 24(5), 801-824.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 11.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Put-Call Parity gap containing the tickers and strike prices as the index and the
time to expiration as the columns. Values should be (approximately) zero.

**Notes:**

- The dividend yield is $$\ln\left(1 + \text{Dividend Yield}\right)$$ and the time to expiration the days divided by 365.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JNJ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

parity_gap = toolkit.options.get_put_call_parity(
    strike_price_range=0.1, strike_step_size=5
)

parity_gap.loc["JNJ", ["2026-01-07", "2026-01-14", "2026-01-28"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-28 |
|---------------:|-------------:|-------------:|-------------:|
|            185 |            0 |            0 |            0 |
|            190 |            0 |            0 |            0 |
|            195 |            0 |            0 |            0 |
|            200 |            0 |            0 |            0 |
|            205 |            0 |            0 |            0 |
|            210 |            0 |            0 |            0 |
|            215 |            0 |            0 |            0 |
|            220 |            0 |            0 |            0 |

---

## get_garman_kohlhagen
Calculate the Garman-Kohlhagen Model: what European calls and puts on each currency pair are worth, the Black-Scholes model with the foreign interest rate in the role of a dividend yield.

The Garman-Kohlhagen Model prices European options on currencies. Holding foreign currency earns the foreign risk-free rate, much as holding a stock earns a continuous dividend yield, so the model is the Black-Scholes model with the foreign risk-free rate in place of the dividend yield.

The formula for the Garman-Kohlhagen Model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - r_{f} + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Call Option Price} = S \cdot \exp\left(-r_{f} \cdot t\right) \cdot N(d_{1}) - K \cdot \exp\left(-r \cdot t\right) \cdot N(d_{2})
$$

$$
\text{Put Option Price} = K \cdot \exp\left(-r \cdot t\right) \cdot N(-d_{2}) - S \cdot \exp\left(-r_{f} \cdot t\right) \cdot N(-d_{1})
$$

Where S is the spot exchange rate, K is the strike price, r is the continuously compounded domestic risk-free rate, $$r_{f}$$ is the continuously compounded foreign risk-free rate, $$\sigma$$ is the annualized volatility of the exchange rate, t is the time to expiration in years and N is the cumulative standard normal distribution.

The higher the foreign rate is against the domestic one, the lower the forward exchange rate and so the lower the value of a call on the foreign currency and the higher that of a put.

**Also known as:** GK model, FX Black-Scholes model.

**References:**

- paper | Garman, M.B. and Kohlhagen, S.W. (1983). "Foreign Currency Option Values." Journal of International Money and Finance, 2(3), 231-237.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 17.
- library | Referenced against QuantLib's [GarmanKohlagenProcess](https://www.quantlib.org/reference/class_quant_lib_1_1_garman_kohlagen_process.html){:target="_blank"}
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The domestic risk free rate to use for the calculation. Defaults to
None, which uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the
Toolkit's risk_free_rate parameter selects another rate, converted from its semi-annual
bond-equivalent quote to continuous compounding. A rate passed here is used as given, as a continuously
compounded rate.
- <u>foreign_risk_free_rate (float, optional):</u> The foreign risk free rate to use for the calculation, which
plays the role of the dividend yield in the standard Black-Scholes model. Defaults to 0.0.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Garman-Kohlhagen values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["USDJPY"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

garman_kohlhagen = toolkit.options.get_garman_kohlhagen(
    strike_price_range=0.05,
    strike_step_size=2,
    expiration_time_range=91,
    risk_free_rate=0.0075,
    foreign_risk_free_rate=0.0375,
)

garman_kohlhagen.loc["USDJPY", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            148 |       8.4856 |       8.2657 |       8.1457 |
|            150 |       6.555  |       6.4899 |       6.4972 |
|            152 |       4.7419 |       4.8787 |       5.018  |
|            154 |       3.15   |       3.4876 |       3.7399 |
|            156 |       1.8838 |       2.3562 |       2.6819 |
|            158 |       0.9965 |       1.4964 |       1.8457 |
|            160 |       0.4596 |       0.8896 |       1.2167 |
|            162 |       0.183  |       0.4935 |       0.767  |

---

## get_binary_option
Calculate the price of a Binary (Digital) Option: what a payoff of all or nothing at expiration is worth, a fixed cash amount or the stock itself when the option ends in the money, using the Black-Scholes framework.

A binary, or digital, option has an all-or-nothing payoff: it pays out when it expires in the money and nothing otherwise. The cash-or-nothing option pays a fixed cash amount and the asset-or-nothing option pays the value of the underlying asset. In the Black-Scholes framework the cash-or-nothing option is worth the discounted risk-neutral probability of finishing in the money times the cash amount.

The formula for the binary option is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Cash Call} = \texttt{cash\_payout} \cdot \exp\left(-r \cdot t\right) \cdot N(d_{2})
$$

$$
\text{Cash Put} = \texttt{cash\_payout} \cdot \exp\left(-r \cdot t\right) \cdot N(-d_{2})
$$

$$
\text{Asset Call} = S \cdot \exp\left(-q \cdot t\right) \cdot N(d_{1})
$$

$$
\text{Asset Put} = S \cdot \exp\left(-q \cdot t\right) \cdot N(-d_{1})
$$

Where Cash Call and Cash Put are the cash-or-nothing options, which pay the cash payout, Asset Call and Asset Put the asset-or-nothing options, S is the stock price, K is the strike price, r is the continuously compounded risk-free rate, q is the continuously compounded dividend yield, $$\sigma$$ is the annualized volatility, t is the time to expiration in years and N is the cumulative standard normal distribution.

The cash call and cash put add up to the discounted payout, so a rise in the stock price moves value from the put to the call. The change in value around the strike shows how much the payoff depends on which side of it the stock finishes.

**Also known as:** digital option, all-or-nothing option, cash-or-nothing option, asset-or-nothing option.

**References:**

- paper | Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." McGraw-Hill, 2nd edition.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 26.
- library | Referenced against QuantLib's [CashOrNothingPayoff](https://www.quantlib.org/reference/class_quant_lib_1_1_cash_or_nothing_payoff.html){:target="_blank"} (cash-or-nothing)
- library | Referenced against QuantLib's [AssetOrNothingPayoff](https://www.quantlib.org/reference/class_quant_lib_1_1_asset_or_nothing_payoff.html){:target="_blank"} (asset-or-nothing)
- library | Referenced against QuantLib's [AnalyticEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_european_engine.html){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>option_type (str, optional):</u> The payoff. Options are: "cash-or-nothing" (a fixed cash amount),
"asset-or-nothing" (the value of the stock). Defaults to "cash-or-nothing".
- <u>cash_payout (float, optional):</u> The fixed cash amount paid out by a cash-or-nothing option when it
expires in-the-money. Ignored for asset-or-nothing options. Defaults to 1.0.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Binary Option values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Notes:**

- S is the traded close on the pricing date, q the dividend yield as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma$$ the
standard deviation of the daily returns over the trailing 252 trading days times $$\sqrt{252}$$ and T the days
to expiration divided by 365.
- The cash payout defaults to 1.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GOOGL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

binary_option = toolkit.options.get_binary_option(
    strike_price_range=0.1, strike_step_size=5, expiration_time_range=91
)

binary_option.loc["GOOGL", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            280 |       0.8793 |       0.7914 |       0.7413 |
|            285 |       0.8376 |       0.7516 |       0.7053 |
|            290 |       0.7881 |       0.7086 |       0.6678 |
|            295 |       0.7315 |       0.6631 |       0.6291 |
|            300 |       0.6693 |       0.6157 |       0.5896 |
|            305 |       0.6029 |       0.5674 |       0.5498 |
|            310 |       0.5345 |       0.5187 |       0.5101 |
|            315 |       0.4662 |       0.4705 |       0.4709 |
|            320 |       0.3998 |       0.4234 |       0.4325 |
|            325 |       0.3371 |       0.3781 |       0.3952 |
|            330 |       0.2795 |       0.335  |       0.3595 |
|            335 |       0.2278 |       0.2945 |       0.3254 |
|            340 |       0.1827 |       0.257  |       0.2931 |

---

## get_american_option
Calculate American option prices: what calls and puts on each ticker that may be exercised at any time up to expiration are worth, with the method of choice.

Listed options on single stocks are American: they can be exercised at any time up to expiration. Exercising early gives up the option's remaining time value but captures the interest on the strike of a put, or the dividends a call holder would miss, which makes an in-the-money put, or a call on a stock with a high dividend yield, worth more than the European option the Black-Scholes model prices. A call on a stock without dividends is never exercised early, and is worth the European price.

Early exercise pays once the stock price crosses the early exercise boundary, a critical stock price that changes with the time to expiration, and as that boundary has no closed form, neither has the American option. Its price is the European price plus an early exercise premium, which is either approximated in closed form, found from the boundary solved numerically, or found by solving the Black-Scholes equation on a grid.

The QD+ Approximation (Li, 2010) values the American put as its European value plus the early exercise premium, which Kim (1990) wrote as an integral over the early exercise boundary, and approximates that boundary at every time to expiration with the smooth-pasting condition of the Ju-Zhong form of the premium. Andersen, Lake and Offengenden (2016) combined Kim's integral with Li's approximation of the boundary into a fast pricing method: the boundary is solved at the points of the integral, so it is never interpolated.

The formula for the QD+ Approximation starts from the exponent $$\lambda$$ of the quadratic approximation at a time to expiration $$\tau$$, with r the continuously compounded risk free rate, q the continuously compounded dividend yield and $$\sigma$$ the annualized volatility:

$$
\alpha = \frac{2 \cdot r}{\sigma^{2}}
$$

$$
\beta = \frac{2 \cdot (r - q)}{\sigma^{2}}
$$

$$
h = 1 - \exp\left(-r \cdot \tau\right)
$$

$$
\lambda = \frac{-(\beta - 1) - \sqrt{(\beta - 1)^{2} + \frac{4 \cdot \alpha}{h}}}{2}
$$

$$
\lambda_{h} = \frac{\alpha}{h^{2} \cdot \sqrt{(\beta - 1)^{2} + \frac{4 \cdot \alpha}{h}}}
$$

The exercise boundary $$B(\tau)$$ of a put with strike price K solves the QD+ equation, with $$p(\tau, B)$$ the European Black-Scholes put at a stock price of B, $$p_{\tau}$$ and $$p_{h}$$ its derivatives to $$\tau$$ and h, N the standard normal cumulative distribution function and $$d_{1}$$ and $$d_{2}$$ those of the Black-Scholes model at a time t and a ratio x of the stock price to the boundary or the strike:

$$
d_{1}(t, x) = \frac{\ln\left(x\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2}(t, x) = d_{1}(t, x) - \sigma \cdot \sqrt{t}
$$

$$
p_{h} = \frac{p_{\tau}}{r \cdot \exp\left(-r \cdot \tau\right)}
$$

$$
c_{0} = -\frac{(1 - h) \cdot \alpha}{2 \cdot \lambda + \beta - 1} \cdot \left(\frac{p_{h}(B)}{K - B - p(B)} + \frac{1}{h} + \frac{\lambda_{h}}{2 \cdot \lambda + \beta - 1}\right)
$$

$$
\left(1 - \exp\left(-q \cdot \tau\right) \cdot N\left(-d_{1}\left(\tau, \frac{B}{K}\right)\right)\right) \cdot B + (\lambda + c_{0}) \cdot (K - B - p(\tau, B)) = 0
$$

The put at the stock price S is its European value $$p(S)$$ plus the early exercise premium, the interest on the strike less the dividends given up while the stock lies below the boundary, integrated over the time t up to the time to expiration T in years with Integral(0, T, f) the integral of f over t from 0 to T. Below the boundary the put is worth its exercise value, and the call C follows from the put P by the put-call symmetry of McDonald and Schroder (1998):

$$
P = p(S) + \text{Integral}\left(0, T, r \cdot K \cdot \exp\left(-r \cdot t\right) \cdot N\left(-d_{2}\left(t, \frac{S}{B(T - t)}\right)\right) - q \cdot S \cdot \exp\left(-q \cdot t\right) \cdot N\left(-d_{1}\left(t, \frac{S}{B(T - t)}\right)\right)\right) \quad \text{if } S > B(T)
$$

$$
P = K - S \quad \text{if } S \leq B(T)
$$

$$
C(S, K, r, q) = P(K, S, q, r)
$$

Li (2010) found it more accurate than the earlier approximations he compared. It is slower than the closed forms as it solves the boundary at every point of the integral.

Read a QD+ value against the European Black-Scholes value of the same option, as the difference is the early exercise premium it finds. Compare it with the QD Fixed Point value where precision matters: a gap between the two is the error of approximating the exercise boundary instead of solving it.

The Barone-Adesi-Whaley Approximation (Barone-Adesi and Whaley, 1987) writes the early exercise premium as a power of the stock price, which solves the Black-Scholes equation once a term of the equation is left out. The premium is scaled so that the option value meets the exercise value at the critical stock price $$S^{*}$$, beyond which exercising is optimal.

The formula for the Barone-Adesi-Whaley Approximation starts from the exponent $$\lambda$$ of the premium, with r the continuously compounded risk free rate, q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility, T the time to expiration in years and $$\phi$$ equal to 1 for a call and -1 for a put:

$$
\alpha = \frac{2 \cdot r}{\sigma^{2}}
$$

$$
\beta = \frac{2 \cdot (r - q)}{\sigma^{2}}
$$

$$
h = 1 - \exp\left(-r \cdot T\right)
$$

$$
\lambda = \frac{-(\beta - 1) + \phi \cdot \sqrt{(\beta - 1)^{2} + \frac{4 \cdot \alpha}{h}}}{2}
$$

The critical stock price $$S^{*}$$, found numerically, is where the European Black-Scholes value $$V_{E}$$ plus the premium equals the exercise value for the strike price K, with N the standard normal cumulative distribution function and $$d_{1}$$ that of the Black-Scholes model at a stock price S:

$$
d_{1}(S) = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot T}{\sigma \cdot \sqrt{T}}
$$

$$
\phi \cdot (S^{*} - K) = V_{E}(S^{*}) + \frac{\phi \cdot \left(1 - \exp\left(-q \cdot T\right) \cdot N(\phi \cdot d_{1}(S^{*}))\right) \cdot S^{*}}{\lambda}
$$

The option at the stock price S is its European value plus the premium A, which decays as a power of $$\frac{S}{S^{*}}$$, and its exercise value beyond $$S^{*}$$:

$$
A = \frac{\phi \cdot \left(1 - \exp\left(-q \cdot T\right) \cdot N(\phi \cdot d_{1}(S^{*}))\right) \cdot S^{*}}{\lambda}
$$

$$
V = V_{E}(S) + A \cdot \left(\frac{S}{S^{*}}\right)^{\lambda} \quad \text{if } \phi \cdot (S^{*} - S) > 0
$$

$$
V = \phi \cdot (S - K) \quad \text{if } \phi \cdot (S^{*} - S) \leq 0
$$

It is fast and accurate for short maturities, but less so for long ones (Ju and Zhong, 1999).

Beyond the critical stock price the option is worth its exercise value, so the critical price marks where exercising starts to pay. Below it, the value is the European value plus the early exercise premium that the approximation adds.

The Ju-Zhong Approximation (Ju and Zhong, 1999) corrects the Barone-Adesi-Whaley Approximation for the term it leaves out, the derivative of the early exercise premium to $$h = 1 - \exp\left(-r \cdot T\right)$$, which it keeps to first order. That divides the premium by $$1 - \chi(S)$$, a quadratic in the log distance of the stock price from the critical stock price.

The formula for the Ju-Zhong Approximation starts from the exponent $$\lambda$$ of the premium and its derivative $$\lambda_{h}$$ to h, with r the continuously compounded risk free rate, q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility, T the time to expiration in years and $$\phi$$ equal to 1 for a call and -1 for a put:

$$
\alpha = \frac{2 \cdot r}{\sigma^{2}}
$$

$$
\beta = \frac{2 \cdot (r - q)}{\sigma^{2}}
$$

$$
h = 1 - \exp\left(-r \cdot T\right)
$$

$$
\lambda = \frac{-(\beta - 1) + \phi \cdot \sqrt{(\beta - 1)^{2} + \frac{4 \cdot \alpha}{h}}}{2}
$$

$$
\lambda_{h} = -\frac{\phi \cdot \alpha}{h^{2} \cdot \sqrt{(\beta - 1)^{2} + \frac{4 \cdot \alpha}{h}}}
$$

The critical stock price $$S^{*}$$, found numerically, is that of the Barone-Adesi-Whaley Approximation, with $$V_{E}$$ the European Black-Scholes value, K the strike price, N the standard normal cumulative distribution function and $$d_{1}$$ that of the Black-Scholes model at a stock price S:

$$
d_{1}(S) = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot T}{\sigma \cdot \sqrt{T}}
$$

$$
\phi \cdot (S^{*} - K) = V_{E}(S^{*}) + \frac{\phi \cdot \left(1 - \exp\left(-q \cdot T\right) \cdot N(\phi \cdot d_{1}(S^{*}))\right) \cdot S^{*}}{\lambda}
$$

The premium $$A_{h}$$ at $$S^{*}$$ and the coefficients b and c of the correction follow, with $$V_{E,T}$$ the derivative of the European value to T and $$V_{E,h}$$ its derivative to h at $$S^{*}$$:

$$
A_{h} = \phi \cdot (S^{*} - K) - V_{E}(S^{*})
$$

$$
V_{E,h} = \frac{V_{E,T}}{r \cdot \exp\left(-r \cdot T\right)}
$$

$$
b = \frac{(1 - h) \cdot \alpha \cdot \lambda_{h}}{2 \cdot (2 \cdot \lambda + \beta - 1)}
$$

$$
c = -\frac{(1 - h) \cdot \alpha}{2 \cdot \lambda + \beta - 1} \cdot \left(\frac{V_{E,h}(S^{*})}{A_{h}} + \frac{1}{h} + \frac{\lambda_{h}}{2 \cdot \lambda + \beta - 1}\right)
$$

The option at the stock price S is its European value plus the corrected premium, and its exercise value beyond $$S^{*}$$:

$$
\chi(S) = b \cdot \ln\left(\frac{S}{S^{*}}\right)^{2} + c \cdot \ln\left(\frac{S}{S^{*}}\right)
$$

$$
V = V_{E}(S) + \frac{A_{h} \cdot \left(\frac{S}{S^{*}}\right)^{\lambda}}{1 - \chi(S)} \quad \text{if } \phi \cdot (S^{*} - S) > 0
$$

$$
V = \phi \cdot (S - K) \quad \text{if } \phi \cdot (S^{*} - S) \leq 0
$$

It is as fast as the Barone-Adesi-Whaley Approximation and more accurate, most of all for the longer maturities (Ju and Zhong, 1999).

The gap between the Ju-Zhong and Barone-Adesi-Whaley values is the size of that correction, not a separate estimate of the American value.

The QD Fixed Point Method (Andersen, Lake and Offengenden, 2016) solves the early exercise boundary rather than approximating it. At the boundary the put is worth its exercise value, which gives an integral equation in the boundary (Kim, 1990) that Andersen, Lake and Offengenden rewrite as a fixed point and iterate from the QD+ boundary until it no longer changes. It converges to the exact American value.

The formula for the QD Fixed Point Method solves the boundary $$B(\tau)$$ of a put with strike price K at every time to expiration $$\tau$$ as the fixed point of their FP-A equation, with r the continuously compounded risk free rate, q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility, n and N the standard normal density and cumulative distribution function, $$d_{\text{Plus}}$$ and $$d_{\text{Minus}}$$ the terms of the Black-Scholes model at a time t and a ratio x of two prices, and Integral(0, $$\tau$$, f) the integral of f over u from 0 to $$\tau$$:

$$
d_{\text{Plus}}(t, x) = \frac{\ln\left(x\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{\text{Minus}}(t, x) = \frac{\ln\left(x\right) + \left(r - q - \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
N_{\text{FP}}(\tau, B) = \frac{n\left(d_{\text{Minus}}\left(\tau, \frac{B(\tau)}{K}\right)\right)}{\sigma \cdot \sqrt{\tau}} + r \cdot \text{Integral}\left(0, \tau, \frac{\exp\left(r \cdot u\right) \cdot n\left(d_{\text{Minus}}\left(\tau - u, \frac{B(\tau)}{B(u)}\right)\right)}{\sigma \cdot \sqrt{\tau - u}}\right)
$$

$$
D_{\text{FP}}(\tau, B) = \frac{n\left(d_{\text{Plus}}\left(\tau, \frac{B(\tau)}{K}\right)\right)}{\sigma \cdot \sqrt{\tau}} + N\left(d_{\text{Plus}}\left(\tau, \frac{B(\tau)}{K}\right)\right) + q \cdot \text{Integral}\left(0, \tau, \exp\left(q \cdot u\right) \cdot \left(\frac{n\left(d_{\text{Plus}}\left(\tau - u, \frac{B(\tau)}{B(u)}\right)\right)}{\sigma \cdot \sqrt{\tau - u}} + N\left(d_{\text{Plus}}\left(\tau - u, \frac{B(\tau)}{B(u)}\right)\right)\right)\right)
$$

$$
B(\tau) = \frac{K \cdot \exp\left(-(r - q) \cdot \tau\right) \cdot N_{\text{FP}}(\tau, B)}{D_{\text{FP}}(\tau, B)}
$$

With that boundary, the put at the stock price S is its European value $$p(S)$$ plus the early exercise premium, integrated over the time t up to the time to expiration T in years. Below the boundary the put is worth its exercise value, and the call C follows from the put P by the put-call symmetry of McDonald and Schroder (1998):

$$
P = p(S) + \text{Integral}\left(0, T, r \cdot K \cdot \exp\left(-r \cdot t\right) \cdot N\left(-d_{\text{Minus}}\left(t, \frac{S}{B(T - t)}\right)\right) - q \cdot S \cdot \exp\left(-q \cdot t\right) \cdot N\left(-d_{\text{Plus}}\left(t, \frac{S}{B(T - t)}\right)\right)\right) \quad \text{if } S > B(T)
$$

$$
P = K - S \quad \text{if } S \leq B(T)
$$

$$
C(S, K, r, q) = P(K, S, q, r)
$$

It lies within about 1e-6 of the exact American value, and within 1e-8 for most options, at the cost of about 30 to 150 milliseconds per price, which makes it the slowest method and the reference for the others.

The early exercise premium is the value above the European Black-Scholes price, and each approximation tries to recover it, so a gap between two methods is a gap in how well each recovers that premium.

The Finite Difference Method solves the Black-Scholes partial differential equation of the option value backwards from the payoff at expiration on a grid of stock prices and times, and holds the value at or above the exercise value at every time step, which is how early exercise enters (Brennan and Schwartz, 1977).

The formula for the Finite Difference Method writes the Black-Scholes equation for the option value V in the log ratio x of the stock price S to the strike price K and the time to expiration $$\tau$$, with r the continuously compounded risk free rate, q the continuously compounded dividend yield and $$\sigma$$ the annualized volatility, and $$V_{\tau}$$, $$V_{x}$$ and $$V_{\text{xx}}$$ the derivatives of V:

$$
x = \ln\left(\frac{S}{K}\right)
$$

$$
V_{\tau} = \frac{\sigma^{2}}{2} \cdot V_{\text{xx}} + \left(r - q - \frac{\sigma^{2}}{2}\right) \cdot V_{x} - r \cdot V
$$

The Crank-Nicolson scheme (Crank and Nicolson, 1947) steps it from $$\tau$$ to $$\tau + \Delta \tau$$ by averaging the discretized operator L of the right-hand side over the two times, with I the identity:

$$
\left(I - \frac{\Delta \tau}{2} \cdot L\right) \cdot V(\tau + \Delta \tau) = \left(I + \frac{\Delta \tau}{2} \cdot L\right) \cdot V(\tau)
$$

After every step the value is held at or above the exercise value, with $$\phi$$ equal to 1 for a call and -1 for a put:

- V >= phi * (S - K)

It is a general method rather than a formula for this one option, and its precision depends on the grid: within about 1e-3 of the exact value for a stock price of 100, with an error that scales with the price.

The Bjerksund-Stensland 2002 Approximation (Bjerksund and Stensland, 2002) values the American call as the strategy that exercises once the stock price reaches a flat trigger price. It splits the option's life into two periods, each with its own flat trigger price, which brings the price closer to the exact American value than the single trigger price of their 1993 version. As the strategy is a feasible one, the price is a lower bound of the exact value.

The formula for the Bjerksund-Stensland 2002 Approximation starts from the trigger prices, with K the strike price, r the continuously compounded risk free rate, $$b = r - q$$ the cost of carry with q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility and T the time to expiration in years. The trigger price $$I_{t}$$ of a period of length t lies between $$B_{0}$$, the trigger price just before expiration, and $$B_{\text{Infinity}}$$, that of a perpetual option, and the life is split at $$t_{1}$$:

$$
\beta = \left(0.5 - \frac{b}{\sigma^{2}}\right) + \sqrt{\left(\frac{b}{\sigma^{2}} - 0.5\right)^{2} + \frac{2 \cdot r}{\sigma^{2}}}
$$

$$
B_{\text{Infinity}} = \frac{\beta}{\beta - 1} \cdot K
$$

$$
B_{0} = \max\left(K, \frac{r}{r - b} \cdot K\right)
$$

$$
h_{t} = -\frac{\left(b \cdot t + 2 \cdot \sigma \cdot \sqrt{t}\right) \cdot K^{2}}{(B_{\text{Infinity}} - B_{0}) \cdot B_{0}}
$$

$$
I_{t} = B_{0} + (B_{\text{Infinity}} - B_{0}) \cdot \left(1 - \exp\left(h_{t}\right)\right)
$$

$$
t_{1} = \frac{\sqrt{5} - 1}{2} \cdot T
$$

$$
I_{1} = I(t_{1})
$$

$$
I_{2} = I(T)
$$

The call at the stock price S is worth $$S - K$$ at or above $$I_{2}$$, and below it a combination of knock-out claims: $$\Phi(S, t, \gamma, H, I)$$, the value of a claim paying $$S^{\gamma}$$ at t that only pays below H and is knocked out at the trigger price I, with N the standard normal cumulative distribution function, and $$\Psi$$ its counterpart over both periods, which uses the bivariate normal distribution:

$$
\lambda = \left(-r + \gamma \cdot b + 0.5 \cdot \gamma \cdot (\gamma - 1) \cdot \sigma^{2}\right) \cdot t
$$

$$
\kappa = \frac{2 \cdot b}{\sigma^{2}} + (2 \cdot \gamma - 1)
$$

$$
d = -\frac{\ln\left(\frac{S}{H}\right) + \left(b + (\gamma - 0.5) \cdot \sigma^{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
\Phi(S, t, \gamma, H, I) = \exp\left(\lambda\right) \cdot S^{\gamma} \cdot \left(N(d) - \left(\frac{I}{S}\right)^{\kappa} \cdot N\left(d - \frac{2 \cdot \ln\left(\frac{I}{S}\right)}{\sigma \cdot \sqrt{t}}\right)\right)
$$

$$
\alpha_{1} = (I_{1} - K) \cdot I_{1}^{-\beta}
$$

$$
\alpha_{2} = (I_{2} - K) \cdot I_{2}^{-\beta}
$$

$$
\text{Call} = \alpha_{2} \cdot S^{\beta} - \alpha_{2} \cdot \Phi(S, t_{1}, \beta, I_{2}, I_{2}) + \Phi(S, t_{1}, 1, I_{2}, I_{2}) - \Phi(S, t_{1}, 1, I_{1}, I_{2}) - K \cdot \Phi(S, t_{1}, 0, I_{2}, I_{2}) + K \cdot \Phi(S, t_{1}, 0, I_{1}, I_{2}) + \alpha_{1} \cdot \Phi(S, t_{1}, \beta, I_{1}, I_{2}) - \alpha_{1} \cdot \Psi(S, T, \beta, I_{1}, I_{2}, I_{1}, t_{1}) + \Psi(S, T, 1, I_{1}, I_{2}, I_{1}, t_{1}) - \Psi(S, T, 1, K, I_{2}, I_{1}, t_{1}) - K \cdot \Psi(S, T, 0, I_{1}, I_{2}, I_{1}, t_{1}) + K \cdot \Psi(S, T, 0, K, I_{2}, I_{1}, t_{1})
$$

The put follows from the call by the put-call transformation of Bjerksund and Stensland, which swaps the stock price and the strike price and turns the rate into $$r - b$$ and the cost of carry into -b:

$$
\text{Put}(S, K, T, r, b, \sigma) = \text{Call}(K, S, T, r - b, -b, \sigma)
$$

A call whose cost of carry b is at least r is never exercised early and is worth the Black-Scholes price, except a call with $$q \leq 0$$ and $$r < q$$ (and a put with $$r \leq 0$$ and $$q < r$$), which is exercised between two boundaries that no flat trigger price describes and is priced on a binomial tree averaged over 1,000 and 1,001 steps. The flat trigger prices can undervalue the option when the risk free rate or the cost of carry is negative.

Set the 2002 value against the QD Fixed Point value: the shortfall is the approximation error of the flat trigger prices, the part of the early exercise premium that this method misses.

The Bjerksund-Stensland 1993 Approximation (Bjerksund and Stensland, 1993) is the original version: it values the American call as the strategy that exercises once the stock price reaches one flat trigger price over the option's whole life. It is faster than the 2002 version and lies slightly further below the exact American value.

The formula for the Bjerksund-Stensland 1993 Approximation starts from the trigger price I, with K the strike price, r the continuously compounded risk free rate, $$b = r - q$$ the cost of carry with q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility and T the time to expiration in years. The trigger price lies between $$B_{0}$$, the trigger price just before expiration, and $$B_{\text{Infinity}}$$, that of a perpetual option:

$$
\beta = \left(0.5 - \frac{b}{\sigma^{2}}\right) + \sqrt{\left(\frac{b}{\sigma^{2}} - 0.5\right)^{2} + \frac{2 \cdot r}{\sigma^{2}}}
$$

$$
B_{\text{Infinity}} = \frac{\beta}{\beta - 1} \cdot K
$$

$$
B_{0} = \max\left(K, \frac{r}{r - b} \cdot K\right)
$$

$$
h(T) = -\frac{\left(b \cdot T + 2 \cdot \sigma \cdot \sqrt{T}\right) \cdot B_{0}}{B_{\text{Infinity}} - B_{0}}
$$

$$
I = B_{0} + (B_{\text{Infinity}} - B_{0}) \cdot \left(1 - \exp\left(h(T)\right)\right)
$$

The call at the stock price S is worth $$S - K$$ at or above I, and below it a combination of knock-out claims $$\Phi(S, T, \gamma, H, I)$$, the value of a claim paying $$S^{\gamma}$$ at T that only pays below H and is knocked out at the trigger price I, with N the standard normal cumulative distribution function:

$$
\lambda = \left(-r + \gamma \cdot b + 0.5 \cdot \gamma \cdot (\gamma - 1) \cdot \sigma^{2}\right) \cdot T
$$

$$
\kappa = \frac{2 \cdot b}{\sigma^{2}} + (2 \cdot \gamma - 1)
$$

$$
d = -\frac{\ln\left(\frac{S}{H}\right) + \left(b + (\gamma - 0.5) \cdot \sigma^{2}\right) \cdot T}{\sigma \cdot \sqrt{T}}
$$

$$
\Phi(S, T, \gamma, H, I) = \exp\left(\lambda\right) \cdot S^{\gamma} \cdot \left(N(d) - \left(\frac{I}{S}\right)^{\kappa} \cdot N\left(d - \frac{2 \cdot \ln\left(\frac{I}{S}\right)}{\sigma \cdot \sqrt{T}}\right)\right)
$$

$$
\alpha = (I - K) \cdot I^{-\beta}
$$

$$
\text{Call} = \alpha \cdot S^{\beta} - \alpha \cdot \Phi(S, T, \beta, I, I) + \Phi(S, T, 1, I, I) - \Phi(S, T, 1, K, I) - K \cdot \Phi(S, T, 0, I, I) + K \cdot \Phi(S, T, 0, K, I)
$$

The put follows from the call by the put-call transformation of Bjerksund and Stensland, which swaps the stock price and the strike price and turns the rate into $$r - b$$ and the cost of carry into -b:

$$
\text{Put}(S, K, T, r, b, \sigma) = \text{Call}(K, S, T, r - b, -b, \sigma)
$$

A call whose cost of carry b is at least r is never exercised early and is worth the Black-Scholes price, except where the option has two exercise boundaries, priced on the binomial tree as in the 2002 version. Like the 2002 version, the flat trigger price can undervalue the option when the risk free rate or the cost of carry is negative.

The difference between the American and the European Black-Scholes values is the early exercise premium. The premium is largest for a put deep in the money, and for a call it appears only where dividends make early exercise worthwhile. The methods differ only in how they find that premium, so the spread between them is the approximation error.

Where the 1993 and 2002 values agree closely, one trigger price describes this option well, and where they differ the 2002 value is the more accurate of the two.

**Also known as:**

- QD+ Approximation: QD+, QdPlus, Li's approximation
- Barone-Adesi-Whaley Approximation: BAW, quadratic approximation
- Ju-Zhong Approximation: Ju-Zhong quadratic approximation, corrected quadratic approximation
- QD Fixed Point Method: QdFp, Andersen-Lake-Offengenden
- Finite Difference Method: Crank-Nicolson, finite differences, PDE method
- Bjerksund-Stensland 2002 Approximation: BS2002, Bjerksund-Stensland approximation
- Bjerksund-Stensland 1993 Approximation: BS1993, flat boundary approximation

**References:**

- paper | QD+ Approximation: Li, M. (2010). "Analytical Approximations for the Critical Stock Prices of American Options: A Performance Comparison." Review of Derivatives Research, 13(1), 75-99.
- paper | QD+ Approximation, QD Fixed Point Method: Andersen, L., Lake, M. and Offengenden, D. (2016). "High-Performance American Option Pricing." Journal of Computational Finance, 20(1), 39-87.
- paper | QD+ Approximation, QD Fixed Point Method: Kim, I.J. (1990). "The Analytic Valuation of American Options." Review of Financial Studies, 3(4), 547-572.
- paper | Barone-Adesi-Whaley Approximation: Barone-Adesi, G. and Whaley, R.E. (1987). "Efficient Analytic Approximation of American Option Values." Journal of Finance, 42(2), 301-320.
- paper | Ju-Zhong Approximation: Ju, N. and Zhong, R. (1999). "An Approximate Formula for Pricing American Options." Journal of Derivatives, 7(2), 31-40.
- paper | Finite Difference Method: Brennan, M.J. and Schwartz, E.S. (1977). "The Valuation of American Put Options." Journal of Finance, 32(2), 449-462.
- paper | Finite Difference Method: Crank, J. and Nicolson, P. (1947). "A Practical Method for Numerical Evaluation of Solutions of Partial Differential Equations of the Heat-Conduction Type." Mathematical Proceedings of the Cambridge Philosophical Society, 43(1), 50-67.
- paper | Bjerksund-Stensland 2002 Approximation: Bjerksund, P. and Stensland, G. (2002). "Closed Form Valuation of American Options." Working paper, Norwegian School of Economics (NHH).
- paper | Bjerksund-Stensland 1993 Approximation: Bjerksund, P. and Stensland, G. (1993). "Closed-Form Approximation of American Options." Scandinavian Journal of Management, 9, S87-S99.
- paper | Bjerksund-Stensland 2002 Approximation, Bjerksund-Stensland 1993 Approximation: Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." 2nd edition, McGraw-Hill, sections 3.1.4 and 3.1.3.
- paper | QD+ Approximation, QD Fixed Point Method: McDonald, R.L. and Schroder, M.D. (1998). "A Parity Result for American Options." Journal of Computational Finance, 1(3), 5-13.
- paper | QD+ Approximation, Barone-Adesi-Whaley Approximation, Ju-Zhong Approximation, QD Fixed Point Method: Battauz, A., De Donno, M. and Sbuelz, A. (2015). "Real Options and American Derivatives: The Double Continuation Region." Management Science, 61(5), 1094-1107.
- library | Referenced against QuantLib's [QdPlusAmericanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_qd_plus_american_engine.html){:target="_blank"} (QD+ Approximation)
- library | Referenced against QuantLib's [BaroneAdesiWhaleyApproximationEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_barone_adesi_whaley_approximation_engine.html){:target="_blank"} (Barone-Adesi-Whaley Approximation)
- library | Referenced against QuantLib's [JuQuadraticApproximationEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_ju_quadratic_approximation_engine.html){:target="_blank"} (Ju-Zhong Approximation)
- library | Referenced against QuantLib's [QdFpAmericanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_qd_fp_american_engine.html){:target="_blank"} (QD Fixed Point Method)
- library | Referenced against QuantLib's [FdBlackScholesVanillaEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_fd_black_scholes_vanilla_engine.html){:target="_blank"} (QD Fixed Point Method)
- library | Referenced against QuantLib's [FdBlackScholesVanillaEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_fd_black_scholes_vanilla_engine.html){:target="_blank"} (Bjerksund-Stensland 2002 Approximation)
- library | Referenced against QuantLib's [BjerksundStenslandApproximationEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_bjerksund_stensland_approximation_engine.html){:target="_blank"} (Bjerksund-Stensland 1993 Approximation)
- library | Shares similar logic as QuantLib's [FdBlackScholesVanillaEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_fd_black_scholes_vanilla_engine.html){:target="_blank"} (Finite Difference Method)
- library | Shares similar logic as FinancePy's [black_scholes_fd](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/finite_difference.py#L318){:target="_blank"} (Finite Difference Method)
- library | Shares similar logic as FinancePy's [baw_value](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/black_scholes_analytic.py#L682){:target="_blank"} (Barone-Adesi-Whaley Approximation)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>method (str, optional):</u> The pricing method. Options are: "qd_plus" (QD+ Approximation),
"barone_adesi_whaley" (Barone-Adesi-Whaley Approximation), "ju_zhong" (Ju-Zhong Approximation),
"qd_fixed_point" (QD Fixed Point Method), "finite_difference" (Finite Difference Method, Crank-Nicolson),
"bjerksund_stensland" (Bjerksund-Stensland 2002 Approximation, two flat trigger prices) and
"bjerksund_stensland_1993" (Bjerksund-Stensland 1993 Approximation, one flat trigger price). Defaults to
"qd_plus".
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: American option values containing the tickers and strike prices as the index and the time
to expiration as the columns.

**Notes:**

- S is the stock price (the traded close on the pricing date), r the Toolkit's risk free rate converted to
continuous compounding, q the dividend yield as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma$$ the standard deviation of
the daily returns over the trailing 252 trading days times $$\sqrt{252}$$ and T the days to expiration divided by
365. At zero days to expiration the value is the exercise value.
- A call on a stock without dividends and a put at a non-positive rate with $$q \geq r$$ are never exercised early;
these are worth the Black-Scholes price, floored at the exercise value. A put at a non-positive rate with
$$q < r$$ (and a call with $$q \leq 0$$ and $$r < q$$) is exercised between two boundaries (Battauz, De Donno and
Sbuelz, 2015), which the single boundary of the QD+ Approximation, the Barone-Adesi-Whaley Approximation, the
Ju-Zhong Approximation and the QD Fixed Point Method does not describe; these price it on a binomial tree instead,
averaged over 1,000 and 1,001 steps.
- The QD+ Approximation solves the boundary at each of the 64 Gauss-Legendre points of the integral, taken
over $$\sqrt{t}$$, see `american_model.get_qd_plus`.
- The QD Fixed Point Method holds the boundary at 25 Chebyshev nodes in $$\sqrt{\tau}$$, starts from the QD+
boundary and iterates until it changes less than 1e-12, see `american_model.get_qd_fixed_point`.
- The Finite Difference Method uses a grid of 1,000 steps in $$\ln\left(\frac{S}{K}\right)$$ and at least 400 time steps (4 per
expiration day beyond 100 days), with a Rannacher start-up of the Crank-Nicolson scheme and the exercise
constraint solved at every step by the algorithm of Brennan and Schwartz (1977). As
$$V(S, K, \tau) = K \cdot v\left(\frac{S}{K}, \tau\right)$$, one solve gives every strike, and the expirations are solved in groups whose
longest is at most four times their shortest, each on a grid sized for it, so that an expiration a day away is as
precise as one months away (7.3e-4 at most from a day to a quarter at volatilities up to 100%), see
`finite_difference_model.get_finite_difference_option_values`.
- With the Bjerksund-Stensland Approximations, a call whose cost of carry b is at least r is worth the
Black-Scholes price, and where the trigger price $$I_{2}$$ (or I) falls to or below the strike, a 1,000-step
binomial tree prices the option instead. The result is floored at the European price and the exercise value.
- With the Bjerksund-Stensland Approximations, a call with $$q \leq 0$$ and $$r < q$$ and a put with $$r \leq 0$$ and $$q < r$$ are exercised
between two boundaries and priced on a binomial tree averaged over 1,000 and 1,001 steps. Elsewhere they can
undervalue an option when the risk free rate or the cost of carry is negative (with $$r = -3$$%, $$q = 3$$%,
$$\sigma = 10$$% and $$T = 1$$, an at-the-money call of 2.2419 against 2.2622 for the QD Fixed Point method). A
warning names the tickers this applies to; the QD+ Approximation prices them accurately.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["VZ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

american_put = toolkit.options.get_american_option(
    put_option=True, strike_price_range=0.15, strike_step_size=1, expiration_time_range=91
)

american_put.loc["VZ", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|             34 |       0.001  |       0.0226 |       0.0764 |
|             35 |       0.005  |       0.0551 |       0.1464 |
|             36 |       0.0193 |       0.1202 |       0.2605 |
|             37 |       0.0606 |       0.2369 |       0.4335 |
|             38 |       0.1584 |       0.4268 |       0.6798 |
|             39 |       0.3523 |       0.71   |       1.0107 |
|             40 |       0.6807 |       1.1012 |       1.4332 |
|             41 |       1.1664 |       1.6063 |       1.9493 |
|             42 |       1.8081 |       2.2221 |       2.5554 |
|             43 |       2.5816 |       2.9372 |       3.2441 |
|             44 |       3.4518 |       3.735  |       4.0046 |
|             45 |       4.3838 |       4.5974 |       4.8251 |
|             46 |       5.3505 |       5.507  |       5.6935 |
|             47 |       6.3345 |       6.449  |       6.5986 |

---

## get_cev_model
Calculate European option prices in the constant elasticity of variance (CEV) model of Cox (1975): what calls and puts on each ticker are worth when the volatility rises as the stock price falls, with the non-central chi-squared formula of Schroder (1989).

The constant elasticity of variance (CEV) model lets the volatility of a stock depend on its price, σ(S) = δ * S^(β - 1). With an elasticity β below 1 the volatility rises as the price falls (the leverage effect), so out-of-the-money puts are worth more and out-of-the-money calls less than in the Black-Scholes model (β = 1): a downward sloping skew. β = 0.5 is the square-root process and β = 0 an absolute (normal) volatility. The stock is absorbed at zero.

The historical volatility is taken as the local volatility at today's price, δ = σ * S^(1 - β), so the at-the-money options are priced close to Black-Scholes and β only adds the skew. β is a model choice rather than data.

The formula for the CEV model is as follows:

$$
v = \frac{\delta^{2} \cdot \left(\exp\left(2 \cdot (r - q) \cdot (1 - \beta) \cdot T\right) - 1\right)}{2 \cdot (r - q) \cdot (1 - \beta)} \quad \text{if } r \neq q
$$

$$
v = \delta^{2} \cdot T \quad \text{if } r = q
$$

$$
x = \frac{F^{2 \cdot (1 - \beta)}}{(1 - \beta)^{2} \cdot v}
$$

$$
y = \frac{K^{2 \cdot (1 - \beta)}}{(1 - \beta)^{2} \cdot v}
$$

$$
\text{Call} = \exp\left(-r \cdot T\right) \cdot (F \cdot (1 - \text{Chi Sq}(y, \nu + 2, x)) - K \cdot \text{Chi Sq}(x, \nu, y))
$$

$$
\text{Put} = \exp\left(-r \cdot T\right) \cdot (K \cdot (1 - \text{Chi Sq}(x, \nu, y)) - F \cdot \text{Chi Sq}(y, \nu + 2, x))
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk-free rate, q is the continuously compounded dividend yield, $$\sigma$$ is the annualized volatility, $$\beta$$ is the elasticity, T is the time to expiration in years, $$\delta = \sigma \cdot S^{1 - \beta}$$ the local volatility scale, $$F = S \cdot \exp\left((r - q) \cdot T\right)$$ the futures price of the expiration, nu = 1 / (1 - beta) and Chi Sq(z, k, λ) is the distribution function of the non-central chi-squared distribution with k degrees of freedom and non-centrality λ. With β = 1 the values are those of the Black-Scholes model. At zero days to expiration the value is the exercise value.

The CEV values match Black-Scholes at an elasticity of 1, and as the elasticity falls the out-of-the-money puts rise and the calls fall, so the gap by strike is the skew that the elasticity adds. The volatility is the local volatility at today's price, so the at-the-money level stays close to Black-Scholes and the change across strikes comes from the elasticity. A result that moves a lot with the elasticity is a model choice rather than a finding from the data.

**Also known as:** CEV model, constant elasticity of variance model.

**References:**

- paper | Cox, J. C. (1975). "Notes on Option Pricing I: Constant Elasticity of Variance Diffusions." Working paper, Stanford University (reprinted in The Journal of Portfolio Management, 23(2), 1996).
- paper | Schroder, M. (1989). "Computing the Constant Elasticity of Variance Option Pricing Formula." The Journal of Finance, 44(1), 211-219.
- library | Referenced against QuantLib's [AnalyticCEVEngine](https://github.com/lballabio/QuantLib/blob/v1.44/ql/pricingengines/vanilla/analyticcevengine.hpp#L62){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>beta (float, optional):</u> The elasticity β, between 0 and 1, where 1 is the Black-Scholes model. Defaults to
0.5, the square-root process.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: CEV option values containing the tickers and strike prices as the index and the time to
expiration as the columns.

**Notes:**

- S is the traded close on the pricing date, q the dividend yield as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma$$ the
standard deviation of the daily returns over the trailing 252 trading days times $$\sqrt{252}$$ and T the days
to expiration divided by 365.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

cev_put = toolkit.options.get_cev_model(
    put_option=True, beta=0.5, strike_price_range=0.15, strike_step_size=10, expiration_time_range=91
)

cev_put.loc["AAPL", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            230 |       0.3865 |       1.6792 |       3.1579 |
|            240 |       1.0437 |       3.082  |       5.0247 |
|            250 |       2.4176 |       5.2461 |       7.6031 |
|            260 |       4.8871 |       8.3465 |      10.9942 |
|            270 |       8.7686 |      12.5031 |      15.2615 |
|            280 |      14.1992 |      17.7584 |      20.424  |
|            290 |      21.0882 |      24.072  |      26.4555 |
|            300 |      29.1649 |      31.3332 |      33.2904 |
|            310 |      38.084  |      39.386  |      40.8347 |
|            320 |      47.5269 |      48.0578 |      48.9786 |

---

## get_black_76_model
Calculate the Black (1976) model: what European calls and puts on futures and forwards are worth, the Black-Scholes model with each ticker's price taken as the futures price.

The Black (1976) model prices European options on futures and forwards. A futures price already contains the cost of carry of the underlying (interest, storage, dividends or the convenience yield of a commodity), so it grows at no rate under the risk-neutral measure and the option only discounts its payoff. It suits tickers that quote futures prices, such as commodities (GCUSD for gold, CLUSD for crude oil) and index futures. It assumes the option expires with the futures contract, so the futures price of each expiration is the one quoted today; for an option that expires before its futures contract the price is the same with the time to the option's expiration.

The formula for the Black (1976) model is as follows:

$$
d_{1} = \frac{\ln\left(\frac{F}{K}\right) + \left(\frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Call Option Price} = \exp\left(-r \cdot t\right) \cdot (F \cdot N(d_{1}) - K \cdot N(d_{2}))
$$

$$
\text{Put Option Price} = \exp\left(-r \cdot t\right) \cdot (K \cdot N(-d_{2}) - F \cdot N(-d_{1}))
$$

Where F is the futures price, K is the strike price, r is the continuously compounded risk-free rate, $$\sigma$$ is the annualized volatility of the futures price, t is the time to expiration in years and N is the standard normal distribution. At zero days to expiration the value is the exercise value.

The Black-76 value is the value of a call or put on the futures price itself, so a futures price above the strike raises a call and lowers a put. The carry is already in the futures price, so the option discounts its payoff at the risk-free rate alone. The volatility is that of the futures price, not of the spot price, so a spot-based volatility sets the option wrongly for a contract that quotes futures.

**Also known as:** Black-76, Black's model, Black futures option model.

**References:**

- paper | Black, F. (1976). "The Pricing of Commodity Contracts." Journal of Financial Economics, 3(1-2), 167-179.
- library | Referenced against QuantLib's [blackFormula](https://www.quantlib.org/reference/namespace_quant_lib.html#adfe71f9b0b157cae6e4bd53faaa676af){:target="_blank"}
- library | Shares similar logic as FinancePy's [Black](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/black.py#L18){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current futures price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current futures price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Black-76 values containing the tickers and strike prices as the index and the time to
expiration as the columns.

**Notes:**

- F is the traded close on the pricing date, $$\sigma$$ the standard deviation of the daily returns over the
trailing 252 trading days times $$\sqrt{252}$$ and t the days to expiration divided by 365.
- The implied volatility of a quoted option on a futures contract is
`black_scholes_model.get_black_76_implied_volatility`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

black_76 = toolkit.options.get_black_76_model(
    strike_price_range=0.1, strike_step_size=100, expiration_time_range=91
)

black_76.loc["GCUSD", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|           3900 |     442.905  |     454.105  |     468.105  |
|           4000 |     349.15   |     368.535  |     388.087  |
|           4100 |     262.153  |     290.585  |     315.343  |
|           4200 |     185.691  |     222.011  |     250.855  |
|           4300 |     123.028  |     163.997  |     195.201  |
|           4400 |      75.7173 |     116.939  |     148.498  |
|           4500 |      43.0764 |      80.4062 |     110.409  |
|           4600 |      22.5863 |      53.2835 |      80.2235 |
|           4700 |      10.9008 |      34.0278 |      56.973  |
|           4800 |       4.843  |      20.9478 |      39.5581 |

---

## get_monte_carlo_option_price
Calculate option prices through Monte Carlo simulation: what European calls and puts on each ticker are worth on simulated Geometric Brownian Motion (GBM) stock price paths, or American ones by least-squares Monte Carlo (Longstaff and Schwartz, 2001).

Monte Carlo simulation prices an option by simulating a large number of possible future paths for the underlying stock price under the risk-neutral measure, computing the option's payoff at expiration for each simulated path, and then discounting the average payoff back to the present. It needs no closed form, so it also prices payoffs that have none, at the cost of a sampling error.

The formula for the Monte Carlo price is as follows:

$$
\Delta t = \frac{T}{\texttt{time\_steps}}
$$

$$
S_{t+\Delta t} = S_{t} \cdot \exp\left(\left(r - q - \frac{\sigma^{2}}{2}\right) \cdot \Delta t + \sigma \cdot \sqrt{\Delta t} \cdot Z\right)
$$

$$
\text{Call Price} = \exp\left(-r \cdot T\right) \cdot \operatorname{mean}\left(\max\left(S(T) - K, 0\right)\right)
$$

$$
\text{Put Price} = \exp\left(-r \cdot T\right) \cdot \operatorname{mean}\left(\max\left(K - S(T), 0\right)\right)
$$

$$
\text{Standard Error} = \frac{\operatorname{std}\left(\text{Discounted Payoff}\right)}{\sqrt{\texttt{simulations}}}
$$

Where $$S_{t}$$ is the stock price at time t, K is the strike price, r is the continuously compounded risk-free rate, q is the continuously compounded dividend yield, $$\sigma$$ is the annualized volatility, T is the time to expiration in years, Z is a standard normal random variable, std is the sample standard deviation over the paths, and the time steps and simulations are the numbers of steps and paths.

An American option can be exercised at each of the time steps: stepping back from expiration, the discounted cash flows of the paths in the money are regressed on a constant and the weighted Laguerre polynomials $$e^{-x/2} \cdot L_{n}(x)$$, $$n = 0$$, 1, 2, of $$x = \frac{S_{t}}{K}$$, and a path is exercised where its exercise value beats the fitted continuation value (Longstaff and Schwartz, 2001).

The formula for the American option is as follows:

$$
C_{t} = \beta_{0} + \sum_{n=1}^{2} \beta_{n} \cdot \exp\left(-\frac{x}{2}\right) \cdot L_{n}(x)
$$

$$
\text{Cash Flow}_{t} = \phi \cdot (S_{t} - K) \quad \text{if } \phi \cdot (S_{t} - K) > C_{t}
$$

$$
\text{Cash Flow}_{t} = \exp\left(-r \cdot \Delta t\right) \cdot \text{Cash Flow}_{t+\Delta t} \quad \text{if } \phi \cdot (S_{t} - K) \leq C_{t}
$$

$$
\text{American Price} = \max\left(\phi \cdot (S - K), \operatorname{mean}\left(\exp\left(-r \cdot \Delta t\right) \cdot \text{Cash Flow}(\Delta t)\right)\right)
$$

Where $$C_{t}$$ is the continuation value, fitted on the in-the-money paths at t, $$\beta_{n}$$ are the regression coefficients, $$L_{n}$$ the Laguerre polynomials and $$\phi$$ is 1 for a call and -1 for a put.

Two variance reductions and quasi-random numbers narrow the standard error at the same number of paths (Glasserman, 2003, chapters 4 and 5):

- Antithetic variates: every path Z is paired with -Z (simulations must be even) and the standard error comes from the averages of the pairs.
- Control variate: X is the discounted stock price at expiration (E[X] = S * e^(-q * T)) for a European option and the discounted European payoff (E[X] its Black-Scholes price) for an American option, with the formula below.
- Sobol sequence: scrambled Sobol points with a Brownian bridge in 16 independently scrambled replications, whose spread gives the standard error; the error shrinks close to 1 / simulations rather than 1 / √simulations.

The formula for the control variate is as follows:

$$
\text{Price} = \operatorname{mean}\left(Y - \beta \cdot \left(X - \mathbb{E}\left[X\right]\right)\right)
$$

$$
\beta = \frac{\operatorname{cov}\left(Y, X\right)}{\operatorname{var}\left(X\right)}
$$

Where Y is the discounted payoff of a path.

As it is a simulation, the result comes with sampling error. The standard error measures it: as a rule of thumb, the true price lies within plus or minus 2 times the standard error roughly 95% of the time.

**Also known as:** Monte Carlo option pricing, simulation-based option pricing.

**References:**

- paper | Boyle, P. P. (1977). "Options: A Monte Carlo Approach." Journal of Financial Economics, 4(3), 323-338.
- paper | Longstaff, F. A. and Schwartz, E. S. (2001). "Valuing American Options by Simulation: A Simple Least-Squares Approach." The Review of Financial Studies, 14(1), 113-147.
- paper | Glasserman, P. (2003). "Monte Carlo Methods in Financial Engineering." Springer.
- library | Shares similar logic as QuantLib's [MCEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_m_c_european_engine.html){:target="_blank"} (European)
- library | Shares similar logic as QuantLib's [MCAmericanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_m_c_american_engine.html){:target="_blank"} (American)
- library | Shares similar logic as FinancePy's [equity_lsmc](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/equity_lsmc.py#L39){:target="_blank"} (American)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>simulations (int, optional):</u> The number of simulated stock price paths, at least 1. Defaults to 10,000.
- <u>time_steps (int, optional):</u> The number of time steps used to build each simulated path, at least 1.
Defaults to 100.
- <u>seed (int &#124; None, optional):</u> The seed used to initialize the random number generator, ensuring
reproducible results; None draws new paths on every call. Defaults to 0.
- <u>show_standard_error (bool, optional):</u> Whether to also return the standard error of each Monte Carlo
estimate as a second DataFrame. Defaults to False.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>american_option (bool, optional):</u> Whether to price American options by least-squares Monte
Carlo, exercisable at each time step. Defaults to False.
- <u>variance_reduction (str &#124; None, optional):</u> The variance reduction. Options are: None (none),
"antithetic" (antithetic variates), "control_variate" (control variate). Defaults to None.
- <u>sequence (str, optional):</u> The random numbers. Options are: "pseudo_random" (pseudo-random numbers),
"sobol" (scrambled Sobol points, at least 32 simulations). Defaults to "pseudo_random".

**Returns:**

pd.DataFrame: Monte Carlo option values containing the tickers and strike prices as the index and the
time to expiration as the columns. If show_standard_error is True, a tuple of (prices, standard_errors)
is returned instead.

**Notes:**

- S is the traded close on the pricing date, q the dividend yield as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma$$ the
standard deviation of the daily returns over the trailing 252 trading days times $$\sqrt{252}$$ and T the days
to expiration divided by 365.
- The paths are simulated over the time steps (100 by default) and the payoffs averaged over the simulated
paths (10,000 by default).
- The American option is priced by `monte_carlo_model.get_longstaff_schwartz_option`.
- All strike prices of an expiry are priced on the same simulated paths (common random numbers), which keeps
the prices consistent across strikes and means the paths are simulated once per expiry rather than once
per strike. The European expiries share one set of standardised shocks, each scaled to its own time to
expiration, which with a seed gives the prices of simulating every expiry with that seed.
- The seed makes the results reproducible; without one (None) every call draws new paths. The libraries
below draw their own random numbers, which give other paths.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["COST"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

monte_carlo = toolkit.options.get_monte_carlo_option_price(
    strike_price_range=0.1, strike_step_size=10, expiration_time_range=31, seed=42
)

monte_carlo.loc["COST", ["2026-01-07", "2026-01-14", "2026-01-30"]]
```

Which returns:

|   Strike Price |   2026-01-07 |   2026-01-14 |   2026-01-30 |
|---------------:|-------------:|-------------:|-------------:|
|            770 |      92.8712 |      93.4178 |      95.1631 |
|            780 |      82.8804 |      83.4928 |      85.5947 |
|            790 |      72.8944 |      73.6473 |      76.2372 |
|            800 |      62.9375 |      63.9363 |      67.1776 |
|            810 |      53.0607 |      54.4486 |      58.49   |
|            820 |      43.3666 |      45.3481 |      50.2664 |
|            830 |      34.0541 |      36.7981 |      42.5944 |
|            840 |      25.4471 |      28.9931 |      35.5504 |
|            850 |      17.8995 |      22.0913 |      29.1762 |
|            860 |      11.7123 |      16.2119 |      23.5432 |
|            870 |       7.0923 |      11.4611 |      18.6827 |
|            880 |       3.9767 |       7.8036 |      14.5838 |
|            890 |       2.0394 |       5.1199 |      11.2047 |
|            900 |       0.961  |       3.213  |       8.4756 |
|            910 |       0.4225 |       1.9345 |       6.2838 |
|            920 |       0.1698 |       1.1303 |       4.5777 |
|            930 |       0.0582 |       0.6374 |       3.2774 |
|            940 |       0.018  |       0.3432 |       2.3097 |
|            950 |       0.0049 |       0.1773 |       1.6158 |

---

## get_barrier_option
Calculate the closed-form price of a barrier option: what a European option on each ticker is worth that knocks in or out when the stock price touches a barrier, single (up or down) with the Reiner & Rubinstein (1991) formulas, double, partial-time, soft or discretely watched.

A barrier option is a path-dependent option whose payoff (and existence) depends on whether the underlying stock price touches a pre-specified barrier level at any point before expiration:

- Knock-out: the option becomes worthless if the barrier is touched.
- Knock-in: the option only comes into existence if the barrier is touched.
- Down barrier: the barrier is below the current stock price.
- Up barrier: the barrier is above the current stock price.

Besides the single barrier watched continuously over the whole life, the barrier can be:

- Double: a lower barrier and an upper barrier, each a percentage of the stock price; the knock-out pays only when the stock price stays between the two, priced with the series of Ikeda and Kunitomo (1992) for flat barriers.
- Partial-time: watched only during the first (a start window) or the last (an end window) share of the life (Heynen & Kat, 1994). With an end window the option is also knocked out (or in) when the stock price is beyond the barrier at the start of the window.
- Soft: a band between the barrier and a second, soft barrier through which the option knocks out gradually (Hart & Ross, 1994): a soft down-and-out pays the vanilla payoff times $$\frac{\text{min S} - L}{U - L}$$, the share of the band the lowest price did not reach, which is the average of the hard barrier prices over the band.
- Discretely watched (daily, weekly or monthly): checked only at each close, which is priced by moving the barriers away from the stock price by e^(0.5826 * σ * √Δt), with Δt = 1/252, 1/52 or 1/12 (Broadie, Glasserman & Kou, 1997). A daily barrier is crossed noticeably less often than a continuous one, so it is worth setting for a knock-out with a barrier close to the stock price.

The formula for a single barrier (Reiner and Rubinstein, 1991, in the notation of Haug, 2007) is as follows:

$$
\mu = \frac{b - \frac{\sigma^{2}}{2}}{\sigma^{2}}
$$

$$
\lambda = \sqrt{\mu^{2} + \frac{2 \cdot r}{\sigma^{2}}}
$$

$$
x_{1} = \frac{\ln\left(\frac{S}{K}\right)}{\sigma \cdot \sqrt{T}} + (1 + \mu) \cdot \sigma \cdot \sqrt{T}
$$

$$
z = \frac{\ln\left(\frac{H}{S}\right)}{\sigma \cdot \sqrt{T}} + \lambda \cdot \sigma \cdot \sqrt{T}
$$

$$
A = \phi \cdot S \cdot \exp\left((b - r) \cdot T\right) \cdot N(\phi \cdot x_{1}) - \phi \cdot K \cdot \exp\left(-r \cdot T\right) \cdot N\left(\phi \cdot x_{1} - \phi \cdot \sigma \cdot \sqrt{T}\right)
$$

$$
C = \phi \cdot S \cdot \exp\left((b - r) \cdot T\right) \cdot \left(\frac{H}{S}\right)^{2 \cdot (\mu + 1)} \cdot N(\eta \cdot y_{1}) - \phi \cdot K \cdot \exp\left(-r \cdot T\right) \cdot \left(\frac{H}{S}\right)^{2 \cdot \mu} \cdot N\left(\eta \cdot y_{1} - \eta \cdot \sigma \cdot \sqrt{T}\right)
$$

$$
E = \texttt{rebate} \cdot \exp\left(-r \cdot T\right) \cdot \left(N\left(\eta \cdot x_{2} - \eta \cdot \sigma \cdot \sqrt{T}\right) - \left(\frac{H}{S}\right)^{2 \cdot \mu} \cdot N\left(\eta \cdot y_{2} - \eta \cdot \sigma \cdot \sqrt{T}\right)\right)
$$

$$
F = \texttt{rebate} \cdot \left(\left(\frac{H}{S}\right)^{\mu + \lambda} \cdot N(\eta \cdot z) + \left(\frac{H}{S}\right)^{\mu - \lambda} \cdot N\left(\eta \cdot z - 2 \cdot \eta \cdot \lambda \cdot \sigma \cdot \sqrt{T}\right)\right)
$$

Where H is the barrier, $$b = r - q$$ the cost of carry, $$\phi$$ is 1 for a call and -1 for a put, $$\eta$$ is 1 for a down barrier and -1 for an up barrier and the rebate is paid in the scenario where the option does not exist. $$x_{2}$$, $$y_{1}$$ and $$y_{2}$$ are $$x_{1}$$ with $$\ln\left(\frac{S}{H}\right)$$, $$\ln\left(\frac{H^{2}}{S \cdot K}\right)$$ and $$\ln\left(\frac{H}{S}\right)$$ in place of $$\ln\left(\frac{S}{K}\right)$$, B is A with $$x_{2}$$ in place of $$x_{1}$$ and D is C with $$y_{2}$$ in place of $$y_{1}$$.

Each price adds up these terms, the first sum when $$K > H$$ and the second when $$K \leq H$$: the Down and Out Call is $$A - C + F$$ or $$B - D + F$$, the Down and In Call $$C + E$$ or $$A - B + D + E$$, the Up and Out Call F or $$A - B + C - D + F$$, the Up and In Call $$A + E$$ or $$B - C + D + E$$, the Down and Out Put $$A - B + C - D + F$$ or F, the Down and In Put $$B - C + D + E$$ or $$A + E$$, the Up and Out Put $$B - D + F$$ or $$A - C + F$$ and the Up and In Put $$A - B + D + E$$ or $$C + E$$.

The formula for the double knock-out, with a lower barrier L and an upper barrier U, is as follows:

$$
\text{Double Knock Out Call} = S \cdot \exp\left((b - r) \cdot T\right) \cdot \sum_{n=-\infty}^{\infty} \left(\left(\frac{U^{n}}{L^{n}}\right)^{\mu_{D}} \cdot (N(d_{1,n}) - N(d_{2,n})) - \left(\frac{L^{n + 1}}{U^{n} \cdot S}\right)^{\mu_{D}} \cdot (N(d_{3,n}) - N(d_{4,n}))\right) - K \cdot \exp\left(-r \cdot T\right) \cdot \sum_{n=-\infty}^{\infty} \left(\left(\frac{U^{n}}{L^{n}}\right)^{\mu_{D} - 2} \cdot \left(N\left(d_{1,n} - \sigma \cdot \sqrt{T}\right) - N\left(d_{2,n} - \sigma \cdot \sqrt{T}\right)\right) - \left(\frac{L^{n + 1}}{U^{n} \cdot S}\right)^{\mu_{D} - 2} \cdot \left(N\left(d_{3,n} - \sigma \cdot \sqrt{T}\right) - N\left(d_{4,n} - \sigma \cdot \sqrt{T}\right)\right)\right)
$$

$$
d_{1,n} = \frac{\ln\left(\frac{S \cdot U^{2 \cdot n}}{K_{L} \cdot L^{2 \cdot n}}\right) + \left(b + \frac{\sigma^{2}}{2}\right) \cdot T}{\sigma \cdot \sqrt{T}}
$$

$$
d_{3,n} = \frac{\ln\left(\frac{L^{2 \cdot n + 2}}{K_{L} \cdot S \cdot U^{2 \cdot n}}\right) + \left(b + \frac{\sigma^{2}}{2}\right) \cdot T}{\sigma \cdot \sqrt{T}}
$$

$$
\mu_{D} = \frac{2 \cdot b}{\sigma^{2}} + 1
$$

Where $$K_{L} = \max\left(K, L\right)$$ is the lowest price at which the call pays, and $$d_{2,n}$$ and $$d_{4,n}$$ are $$d_{1,n}$$ and $$d_{3,n}$$ with U in place of $$K_{L}$$. The put is priced the same way over the prices between L and $$\min\left(K, U\right)$$.

The formula for the partial-time knock-out with a start window is as follows:

$$
\text{Start Window Knock Out} = \exp\left(-r \cdot t_{1}\right) \cdot \left(\mathbb{E}\left[\text{BS}(S(t_{1})) \cdot I_{S}\right] - \left(\frac{H}{S}\right)^{2 \cdot \mu} \cdot \mathbb{E}\left[\text{BS}\left(S(t_{1}) \cdot \left(\frac{H}{S}\right)^{2}\right) \cdot I_{R}\right]\right)
$$

Where $$t_{1}$$ is the end of the start window, a share of T, BS the Black-Scholes price over $$T - t_{1}$$, $$I_{S} = 1$$ when $$\eta \cdot S(t_{1}) > \eta \cdot H$$ and 0 otherwise and $$I_{R} = 1$$ when $$\eta \cdot S(t_{1}) \cdot \left(\frac{H}{S}\right)^{2} > \eta \cdot H$$ and 0 otherwise.

The formula for the partial-time knock-out with an end window is as follows:

$$
\text{End Window Knock Out} = \exp\left(-r \cdot t_{1}\right) \cdot \mathbb{E}\left[\text{KO}(S(t_{1})) \cdot I_{S}\right]
$$

Where $$t_{1}$$ is the start of the end window, the share of T before it, and KO the single barrier knock-out price above over $$T - t_{1}$$. Both expectations are closed form with the bivariate normal distribution.

The formula for the soft knock-out, with the soft barrier band from L to U, is as follows:

$$
\text{Soft Knock Out} = \frac{1}{U - L} \cdot \text{Integral}(L, U, \text{Knock Out}(H))
$$

Where L and U are the barrier and the soft barrier and $$\text{Integral}(L, U, f)$$ is the integral of f over H from L to U.

A discretely watched barrier moves away from the stock price. The formula for discrete monitoring is as follows:

$$
H_{\text{Discrete}} = H \cdot \exp\left(0.5826 \cdot \sigma \cdot \sqrt{\Delta t}\right) \quad \text{if } H > S
$$

$$
H_{\text{Discrete}} = H \cdot \exp\left(-0.5826 \cdot \sigma \cdot \sqrt{\Delta t}\right) \quad \text{if } H < S
$$

The formula for every knock-in of the double, partial-time and soft barriers is as follows:

$$
\text{Knock In} = \text{Black Scholes Price} - \text{Knock Out}
$$

Where $$\Delta t$$ is 1/252, 1/52 or 1/12 for daily, weekly or monthly monitoring, S is the stock price, K is the strike price, H is the barrier, r is the continuously compounded risk-free rate, q is the continuously compounded dividend yield, $$\sigma$$ is the annualized volatility, T is the time to expiration in years and N is the cumulative standard normal distribution.

A useful identity is in-out parity: without a rebate, a knock-in option plus its corresponding knock-out option (same direction and barrier) equals the price of the equivalent vanilla Black-Scholes option, since the underlying either does or does not touch the barrier. With a rebate, both legs pay it in the scenario where they do not exist, so the sum exceeds the vanilla price by the value of those rebates.

**Also known as:** knock-in option, knock-out option, down-and-out, down-and-in, up-and-out, up-and-in option, double barrier option, partial barrier option, window barrier option, soft barrier option, discrete barrier option.

**References:**

- paper | Reiner, E. and Rubinstein, M. (1991). "Breaking Down the Barriers." Risk, 4(8), 28-35.
- paper | Ikeda, M. and Kunitomo, N. (1992). "Pricing Options with Curved Boundaries." Mathematical Finance, 2(4), 275-298.
- paper | Heynen, R. C. and Kat, H. M. (1994). "Partial Barrier Options." The Journal of Financial Engineering, 3(3/4), 253-274.
- paper | Hart, I. and Ross, M. (1994). "Striking Continuity." Risk, 7(6), 51-56.
- paper | Broadie, M., Glasserman, P. and Kou, S. (1997). "A Continuity Correction for Discrete Barrier Options." Mathematical Finance, 7(4), 325-349.
- paper | Haug, E. G. (2007). "The Complete Guide to Option Pricing Formulas." 2nd edition, McGraw-Hill, section 4.17.
- library | Referenced against QuantLib's [AnalyticDoubleBarrierEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_double_barrier_engine.html){:target="_blank"} (double)
- library | Referenced against QuantLib's [AnalyticPartialTimeBarrierOptionEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_partial_time_barrier_option_engine.html){:target="_blank"} (partial-time)
- library | Referenced against QuantLib's [AnalyticSoftBarrierEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_soft_barrier_engine.html){:target="_blank"} (soft; the down-and-out call and the up-and-in put)
- library | Shares similar logic as QuantLib's [AnalyticBarrierEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_barrier_engine.html){:target="_blank"} (single)
- library | Shares similar logic as FinancePy's [EquityBarrierOption](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/equity/equity_barrier_option.py#L28){:target="_blank"} (discretely watched)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>barrier_percentage (float, optional):</u> The barrier level as a percentage of the current stock price,
above 0. Defaults to 0.9 which equals 90% of the current stock price. A down barrier needs a value below 1
and an up barrier a value above 1; otherwise the barrier is already breached.
- <u>barrier_direction (str, optional):</u> The side of the barrier. Options are: "down" (below the stock
price), "up" (above the stock price), "double" (barrier_percentage is then the lower and
upper_barrier_percentage the upper barrier). Defaults to "down".
- <u>knock_type (str, optional):</u> The knock. Options are: "in" (knock-in), "out" (knock-out). Defaults to
"out".
- <u>rebate (float, optional):</u> The fixed cash amount paid out if the option knocks out (or fails to knock
in), for a single barrier watched over the whole life only. Defaults to 0.0.
- <u>upper_barrier_percentage (float, optional):</u> The upper barrier of a double barrier option as a
percentage of the current stock price. Defaults to 1.1, 110% of the current stock price.
- <u>barrier_window (str, optional):</u> When the barrier is watched. Options are: "full" (the whole life),
"start" (the first window_share of the life), "end" (the last window_share of the life). Defaults to
"full".
- <u>window_share (float, optional):</u> The share of the life a "start" or "end" window covers, above 0 and at
most 1. Defaults to 0.5.
- <u>soft_barrier_percentage (float &#124; None, optional):</u> The other edge of a soft barrier band (the first is
barrier_percentage), on the same side of the stock price. Defaults to None, a hard barrier.
- <u>monitoring (str, optional):</u> How often the barrier is checked. Options are: "continuous"
(continuously), "daily" (252 times a year), "weekly" (52 times a year), "monthly" (12 times a year).
Defaults to "continuous".
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Barrier option values containing the tickers and strike prices as the index and the
time to expiration as the columns.

**Raises:**

InvalidArgumentError: If barrier_percentage is not above 0 or puts the barrier at or beyond the current stock price for the
given barrier_direction (at or below 1 for "up", at or above 1 for "down", or outside the lower and
upper barrier for "double"), since such a barrier is breached at the start and every price would
be the rebate (knock-out) or the vanilla price (knock-in); or when a rebate is combined with a
double, partial-time or soft barrier, or two of those are combined, or monitoring is not one of its values.

**Notes:**

- S is the traded close on the pricing date, q the dividend yield as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma$$ the
standard deviation of the daily returns over the trailing 252 trading days times $$\sqrt{252}$$ and T the days
to expiration divided by 365.
- The barrier level is defined relative to the current stock price as a percentage, e.g. a value of 0.9
sets the barrier at 90% of the current stock price (a sensible default for a down barrier). The lower
barrier of a double barrier is `barrier_percentage` times S and the upper one `upper_barrier_percentage`
times S; a start window ends at `window_share` times T and an end window starts at (1 - `window_share`)
times T.
- The down-and-out call is the default and the rebate defaults to 0.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["META"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

barrier_option = toolkit.options.get_barrier_option(
    strike_price_range=0.1, strike_step_size=10, expiration_time_range=91
)

barrier_option.loc["META", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            590 |      70.2113 |      70.5597 |      71.0164 |
|            600 |      63.6597 |      65.6622 |      66.9713 |
|            610 |      57.1768 |      60.7954 |      62.9442 |
|            620 |      50.8683 |      56.0068 |      58.9631 |
|            630 |      44.827  |      51.3397 |      55.0541 |
|            640 |      39.1295 |      46.8319 |      51.2401 |
|            650 |      33.8345 |      42.5151 |      47.5413 |
|            660 |      28.9823 |      38.4145 |      43.9749 |
|            670 |      24.5957 |      34.5495 |      40.5549 |
|            680 |      20.6814 |      30.9334 |      37.2922 |
|            690 |      17.2323 |      27.5738 |      34.1949 |
|            700 |      14.23   |      24.4735 |      31.2686 |
|            710 |      11.6473 |      21.6308 |      28.5162 |
|            720 |       9.4508 |      19.0403 |      25.9385 |

---

## get_asian_option
Calculate the price of an average price Asian option: what an option on each ticker is worth whose payoff depends on the average stock price over its life rather than the price at expiration.

An Asian option pays on the average A of the stock price over its life rather than on the price at expiration: a call pays $$\max\left(A - K, 0\right)$$ and a put $$\max\left(K - A, 0\right)$$, with K the strike price. Averaging makes the payoff harder to move by trading near expiration and lowers its variance, which typically makes an Asian option cheaper than the equivalent vanilla option, and it locks in an average price over a period. The average is taken continuously, or over n equally spaced fixings, the first a 1/n-th of the life from now and the last at expiration. The arithmetic average, the kind that is traded, has no known distribution when the price is lognormal, so its price is approximated, while the geometric average of lognormal prices is itself lognormal and has an exact price.

The Geometric Average Option (Kemna and Vorst, 1990) pays on the geometric average G of the stock price. As the logarithm of G is normally distributed, it is a Black-Scholes option on a price with its own mean and variance. The geometric average never exceeds the arithmetic average, so its call is a lower bound for the arithmetic call and its put an upper bound for the arithmetic put, and Kemna and Vorst use it as the control variate for a simulation of the arithmetic option.

The formula for the Geometric Average Option starts from the mean and the variance of the logarithm of G, with S the stock price, $$b = r - q$$ the cost of carry with r the continuously compounded risk free rate and q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility, T the time to expiration in years and n the number of fixings, $$n = \infty$$ for a continuous average:

$$
\mathbb{E}\left[\ln G\right] = \ln\left(S\right) + \frac{\left(b - \frac{\sigma^{2}}{2}\right) \cdot T}{2} \quad \text{if } n = \infty
$$

$$
\text{Var}(\ln G) = \frac{\sigma^{2} \cdot T}{3} \quad \text{if } n = \infty
$$

$$
\mathbb{E}\left[\ln G\right] = \ln\left(S\right) + \frac{\left(b - \frac{\sigma^{2}}{2}\right) \cdot T \cdot (n + 1)}{2 \cdot n} \quad \text{if } n < \infty
$$

$$
\text{Var}(\ln G) = \frac{\sigma^{2} \cdot T \cdot (n + 1) \cdot (2 \cdot n + 1)}{6 \cdot n^{2}} \quad \text{if } n < \infty
$$

The call is the Black-Scholes call on that lognormal average, discounted over T, with K the strike price and N the standard normal cumulative distribution function, and the put its mirror image:

$$
d_{1} = \frac{\mathbb{E}\left[\ln G\right] - \ln\left(K\right) + \text{Var}(\ln G)}{\sqrt{\text{Var}(\ln G)}}
$$

$$
d_{2} = d_{1} - \sqrt{\text{Var}(\ln G)}
$$

$$
\text{Call} = \exp\left(-r \cdot T\right) \cdot \left(\exp\left(\mathbb{E}\left[\ln G\right] + \frac{\text{Var}(\ln G)}{2}\right) \cdot N(d_{1}) - K \cdot N(d_{2})\right)
$$

$$
\text{Put} = \exp\left(-r \cdot T\right) \cdot \left(K \cdot N(-d_{2}) - \exp\left(\mathbb{E}\left[\ln G\right] + \frac{\text{Var}(\ln G)}{2}\right) \cdot N(-d_{1})\right)
$$

The variance of a continuous average is a third of that of the price at expiration, so the option is worth less than the vanilla option. It prices options on a geometric average exactly, but traded Asian options average arithmetically, and their call is worth more than this.

The Turnbull-Wakeman Approximation (Turnbull and Wakeman, 1991) takes the arithmetic average A to be lognormal with its exact first two moments and prices it as a Black-Scholes option on that lognormal price. For a continuous average that starts today, Levy (1992) matches the same two moments and gives the same price.

The formula for the Turnbull-Wakeman Approximation starts from the first two moments of the arithmetic average A relative to the stock price S, with $$b = r - q$$ the cost of carry with r the continuously compounded risk free rate and q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility, T the time to expiration in years, n the number of fixings at the times $$t_{i} = \frac{i \cdot T}{n}$$, $$n = \infty$$ for a continuous average, and Integral(0, T, f) the integral of f over t from 0 to T:

$$
M_{1} = \frac{\exp\left(b \cdot T\right) - 1}{b \cdot T} \quad \text{if } n = \infty
$$

$$
M_{2} = \frac{2}{T^{2}} \cdot \text{Integral}\left(0, T, \frac{\exp\left(b \cdot t\right) \cdot \left(\exp\left(\left(b + \sigma^{2}\right) \cdot t\right) - 1\right)}{b + \sigma^{2}}\right) \quad \text{if } n = \infty
$$

$$
M_{1} = \frac{\sum_{i=1}^{n} \exp\left(b \cdot t_{i}\right)}{n} \quad \text{if } n < \infty
$$

$$
M_{2} = \frac{\sum_{i=1}^{n} \sum_{j=1}^{n} \exp\left(b \cdot (t_{i} + t_{j}) + \sigma^{2} \cdot \min\left(t_{i}, t_{j}\right)\right)}{n^{2}} \quad \text{if } n < \infty
$$

The lognormal price with those moments has the forward price $$F_{A}$$ and the total variance v:

$$
F_{A} = S \cdot M_{1}
$$

$$
v = \ln\left(\frac{M_{2}}{M_{1}^{2}}\right)
$$

The call is the Black-Scholes call on that price, with K the strike price and N the standard normal cumulative distribution function, and the put follows from put-call parity of the average:

$$
d_{1} = \frac{\ln\left(\frac{F_{A}}{K}\right) + \frac{v}{2}}{\sqrt{v}}
$$

$$
d_{2} = d_{1} - \sqrt{v}
$$

$$
\text{Call} = \exp\left(-r \cdot T\right) \cdot (F_{A} \cdot N(d_{1}) - K \cdot N(d_{2}))
$$

$$
\text{Put} = \text{Call} - \exp\left(-r \cdot T\right) \cdot (F_{A} - K)
$$

It is fast and close at low volatilities and short maturities, but loses accuracy as both grow, as the distribution of the arithmetic average moves further from a lognormal one (off by up to 0.8 on a stock price of 100 at 60% volatility over two years).

Set the Turnbull-Wakeman value against the simulated value of the arithmetic average when the two differ much, since the gap then measures the error of the lognormal assumption.

The Curran Approximation (Curran, 1994) conditions on the geometric average G. On the paths where G ends above the strike, the arithmetic average does too (A >= G >= K), so that part of the price is exact; only the paths where G ends below the strike are approximated.

The formula for the Curran Approximation starts from the mean $$\mu_{i}$$ and the variance $$\sigma_{i}^{2}$$ of the log price at each fixing $$t_{i} = \frac{i \cdot T}{n}$$, and the mean $$\mu_{G}$$ and the variance $$\sigma_{G}^{2}$$ of the log of the geometric average, with S the stock price, $$b = r - q$$ the cost of carry with r the continuously compounded risk free rate and q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility, T the time to expiration in years and n the number of fixings:

$$
\mu_{i} = \ln\left(S\right) + \left(b - \frac{\sigma^{2}}{2}\right) \cdot t_{i}
$$

$$
\sigma_{i}^{2} = \sigma^{2} \cdot t_{i}
$$

$$
\mu_{G} = \frac{\sum_{i=1}^{n} \mu_{i}}{n}
$$

$$
\sigma_{G}^{2} = \frac{\sigma^{2} \cdot \sum_{i=1}^{n} \sum_{j=1}^{n} \min\left(t_{i}, t_{j}\right)}{n^{2}}
$$

The covariance $$\sigma_{i,G}$$ of each log price with the log of the geometric average sets the price the arithmetic average is expected to reach given G, and $$K_{\text{hat}}$$ is the value of G at which that conditional expectation equals the strike price K:

$$
\sigma_{i,G} = \frac{\sigma^{2} \cdot \sum_{j=1}^{n} \min\left(t_{i}, t_{j}\right)}{n}
$$

$$
K_{\text{hat}} = 2 \cdot K - \frac{\sum_{i=1}^{n} \exp\left(\mu_{i} + \frac{\sigma_{i,G}}{\sigma_{G}^{2}} \cdot \left(\ln\left(K\right) - \mu_{G}\right) + \frac{\sigma_{i}^{2} - \frac{\sigma_{i,G}^{2}}{\sigma_{G}^{2}}}{2}\right)}{n}
$$

The call adds up the expected value of each fixing on the paths where G ends above $$K_{\text{hat}}$$, less the strike, with N the standard normal cumulative distribution function, and the put follows from put-call parity of the average A:

$$
\text{Call} = \exp\left(-r \cdot T\right) \cdot \left(\frac{\sum_{i=1}^{n} \exp\left(\mu_{i} + \frac{\sigma_{i}^{2}}{2}\right) \cdot N\left(\frac{\mu_{G} - \ln\left(K_{\text{hat}}\right)}{\sigma_{G}} + \frac{\sigma_{i,G}}{\sigma_{G}}\right)}{n} - K \cdot N\left(\frac{\mu_{G} - \ln\left(K_{\text{hat}}\right)}{\sigma_{G}}\right)\right)
$$

$$
\text{Put} = \text{Call} - \exp\left(-r \cdot T\right) \cdot \left(\mathbb{E}\left[A\right] - K\right)
$$

For a continuous average the sums become integrals over the time to expiration. It lies within 0.05 of a simulation with 200,000 paths on a stock price of 100 at volatilities up to 60% and maturities up to two years, and within 0.002 at 15% volatility.

Compare the Curran value with the Monte Carlo value for the same inputs, and read a gap within the Monte Carlo standard error as no difference, since Curran itself carries no error bar.

The Monte Carlo Simulation prices the arithmetic Asian option by simulating paths of the stock price, averaging each path arithmetically and discounting the mean payoff. It corrects the simulation error with the Geometric Average Option as control variate (Kemna and Vorst, 1990): its simulated and exact prices differ by an error that is closely correlated with that of the arithmetic option.

The formula for the Monte Carlo Simulation moves the stock price S from one fixing to the next over steps of length $$\Delta t$$, with $$b = r - q$$ the cost of carry with r the continuously compounded risk free rate and q the continuously compounded dividend yield, $$\sigma$$ the annualized volatility and Z a standard normal draw:

$$
S(t_{i}) = S(t_{i-1}) \cdot \exp\left(\left(b - \frac{\sigma^{2}}{2}\right) \cdot \Delta t + \sigma \cdot \sqrt{\Delta t} \cdot Z\right)
$$

Each path gives the discounted payoff Y of the arithmetic average A and X of the geometric average G, with K the strike price and T the time to expiration in years:

$$
Y = \exp\left(-r \cdot T\right) \cdot \max\left(A - K, 0\right)
$$

$$
X = \exp\left(-r \cdot T\right) \cdot \max\left(G - K, 0\right)
$$

The price is the mean of Y corrected by the error of the mean of X against the exact price of the Geometric Average Option, scaled by the coefficient beta of a regression of Y on X across the paths:

$$
\beta = \frac{\operatorname{cov}\left(Y, X\right)}{\operatorname{var}\left(X\right)}
$$

$$
\text{Call} = \operatorname{mean}\left(Y\right) - \beta \cdot \left(\operatorname{mean}\left(X\right) - \text{Geometric Call}\right)
$$

The put is priced the same way with the put payoffs. The control variate makes the price about 50 to 100 times more precise than a plain simulation with the same paths; the remaining standard error falls with the square root of the number of paths.

Averaging lowers the variance of the payoff, so the arithmetic Asian call is worth less than the vanilla call with the same strike and expiry, and the difference is the discount the average gives the buyer.

Read a small difference between two Monte Carlo runs as noise until a second seed confirms it, since the estimate carries a standard error.

**Also known as:**

- Geometric Average Option: geometric Asian option, Kemna-Vorst, geometric average rate option
- Turnbull-Wakeman Approximation: arithmetic Asian option, Levy approximation, average rate option
- Curran Approximation: Curran's approximation, arithmetic average price option
- Monte Carlo Simulation: Monte Carlo Asian option, control variate, average price option

**References:**

- paper | Geometric Average Option, Monte Carlo Simulation: Kemna, A.G.Z. and Vorst, A.C.F. (1990). "A Pricing Method for Options Based on Average Asset Values." Journal of Banking and Finance, 14(1), 113-129.
- paper | Turnbull-Wakeman Approximation: Turnbull, S.M. and Wakeman, L.M. (1991). "A Quick Algorithm for Pricing European Average Options." Journal of Financial and Quantitative Analysis, 26(3), 377-389.
- paper | Turnbull-Wakeman Approximation: Levy, E. (1992). "Pricing European Average Rate Currency Options." Journal of International Money and Finance, 11(5), 474-491.
- paper | Curran Approximation: Curran, M. (1994). "Valuing Asian and Portfolio Options by Conditioning on the Geometric Mean Price." Management Science, 40(12), 1705-1711.
- paper | Geometric Average Option, Turnbull-Wakeman Approximation, Curran Approximation: Haug, E.G. (2007). "The Complete Guide to Option Pricing Formulas." 2nd edition, McGraw-Hill, section 4.20.
- library | Referenced against QuantLib's [AnalyticDiscreteGeometricAveragePriceAsianEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_discrete_geometric_average_price_asian_engine.html){:target="_blank"} (Geometric Average Option, fixings)
- library | Referenced against QuantLib's [TurnbullWakemanAsianEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_turnbull_wakeman_asian_engine.html){:target="_blank"} (Turnbull-Wakeman Approximation)
- library | Referenced against QuantLib's [ContinuousArithmeticAsianLevyEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_continuous_arithmetic_asian_levy_engine.html){:target="_blank"} (Turnbull-Wakeman Approximation, continuous)
- library | Referenced against QuantLib's [MCDiscreteArithmeticAPEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_m_c_discrete_arithmetic_a_p_engine.html){:target="_blank"} (Curran Approximation, Monte Carlo Simulation)
- library | Shares similar logic as QuantLib's [AnalyticContinuousGeometricAveragePriceAsianEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_continuous_geometric_average_price_asian_engine.html){:target="_blank"} (Geometric Average Option, continuous)
- library | Shares similar logic as FinancePy's [EquityAsianOption.value_geometric](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/equity/equity_asian_option.py#L180){:target="_blank"} (Geometric Average Option)
- library | Shares similar logic as FinancePy's [EquityAsianOption.value_turnbull_wakeman](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/equity/equity_asian_option.py#L332){:target="_blank"} (Turnbull-Wakeman Approximation)
- library | Shares similar logic as FinancePy's [EquityAsianOption.value_curran](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/equity/equity_asian_option.py#L256){:target="_blank"} (Curran Approximation)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>method (str, optional):</u> The pricing method. Options are: "geometric" (Geometric Average Option),
"turnbull_wakeman" (Turnbull-Wakeman Approximation, arithmetic average), "curran" (Curran
Approximation, arithmetic average), "monte_carlo" (Monte Carlo Simulation, arithmetic average). Defaults
to "geometric".
- <u>fixings (int &#124; None, optional):</u> The number of equally spaced fixings of the average, at least 1, the last on the
expiration date. Defaults to None, which averages continuously.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>simulations (int, optional):</u> The number of simulated paths of the Monte Carlo method, at least 1. Defaults
to 10,000.
- <u>time_steps (int, optional):</u> The fixings that approximate a continuous average with the Monte Carlo method,
at least 1 (fixings, when given, take their place). Defaults to 100.
- <u>seed (int &#124; None, optional):</u> The seed of the random number generator of the Monte Carlo method, which
makes the results reproducible; None draws new paths on every call. Defaults to 0.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Asian option values containing the tickers and strike prices as the index and the time to
expiration as the columns.

**Raises:**

InvalidArgumentError: If method is not one of the methods or fixings, simulations or time_steps is not a whole
number of at least 1.

**Notes:**

- S is the stock price (the traded close on the pricing date), r the Toolkit's risk free rate converted to
continuous compounding, q the dividend yield as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma$$ the standard deviation of
the daily returns over the trailing 252 trading days times $$\sqrt{252}$$ and T the days to expiration divided by
365.
- The Monte Carlo Simulation simulates n fixings, or `time_steps` fixings for a continuous average, so it
approximates a continuous average by discrete fixings. cov and var are sample estimates (with $$n - 1$$ in the
denominator).
- The Monte Carlo prices are reproducible with a seed, and all strike prices of an expiry are priced on the
same paths. Its standard error is around 0.1% of the price with the defaults.
- The Geometric Average Option and the Monte Carlo Simulation price the put directly; the Turnbull-Wakeman and
Curran Approximations price it from the call by put-call parity of the average.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

asian_option = toolkit.options.get_asian_option(
    method="curran", fixings=21, strike_price_range=0.1, strike_step_size=2, expiration_time_range=91
)

asian_option.loc["XOM", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            108 |      12.3465 |      12.4086 |      12.5336 |
|            110 |      10.3676 |      10.5055 |      10.7123 |
|            112 |       8.4205 |       8.678  |       8.9842 |
|            114 |       6.5487 |       6.9662 |       7.3786 |
|            116 |       4.8214 |       5.4133 |       5.9236 |
|            118 |       3.3215 |       4.0579 |       4.6412 |
|            120 |       2.1184 |       2.9257 |       3.5445 |
|            122 |       1.2399 |       2.0242 |       2.6359 |
|            124 |       0.6617 |       1.3417 |       1.9077 |
|            126 |       0.3207 |       0.8511 |       1.3431 |
|            128 |       0.1408 |       0.5164 |       0.9198 |
|            130 |       0.056  |       0.2997 |       0.6128 |
|            132 |       0.0202 |       0.1665 |       0.3973 |
|            134 |       0.0066 |       0.0885 |       0.2507 |

---

## get_lookback_option
Calculate the closed-form price of a lookback option: what an option on each ticker is worth whose payoff depends on the highest or lowest stock price over its life.

A lookback option pays on the best price the stock reached over the option's life, so its holder looks back at expiration and buys at the lowest or sells at the highest price. That removes the risk of timing the market badly, which makes a lookback option more expensive than the vanilla option. The formulas are those of Conze and Viswanathan (1991) for a fixed strike, Goldman, Sosin and Gatto (1979) for a floating strike and Heynen and Kat (1994) for a partial-time lookback.

The three kinds of lookback options are the following:

- Fixed strike: the call pays $$\max\left(S_{\text{max}} - K, 0\right)$$ and the put $$\max\left(K - S_{\text{min}}, 0\right)$$, the best price reached against the strike.
- Floating strike: the call pays $$S(T) - S_{\text{min}}$$, buying at the lowest price, and the put $$S_{\text{max}} - S(T)$$, selling at the highest. It has no strike, so the result has a row per ticker.
- Partial-time (a lookback period below 1): the extreme is only watched during part of the life, the first part for a floating strike and the last part for a fixed strike, which makes the option cheaper.

The options start on the pricing date, so the highest and lowest price so far are the stock price.

The formula for the term x and the Correction that every case shares is as follows:

$$
x = \frac{\ln\left(\frac{S}{E}\right) + \left(b + \frac{\sigma^{2}}{2}\right) \cdot T}{\sigma \cdot \sqrt{T}}
$$

$$
\text{Correction}(s) = \frac{s \cdot \sigma^{2}}{2 \cdot b} \cdot \left(\exp\left(b \cdot T\right) \cdot N(s \cdot x) - \left(\frac{S}{E}\right)^{-2 \cdot b/\sigma^{2}} \cdot N\left(s \cdot \left(x - \frac{2 \cdot b \cdot \sqrt{T}}{\sigma}\right)\right)\right)
$$

The formula for the fixed strike call is as follows:

$$
E = \max\left(S, K\right)
$$

$$
\text{Fixed Call} = \exp\left(-r \cdot T\right) \cdot (E - K) + S \cdot \exp\left((b - r) \cdot T\right) \cdot N(x) - E \cdot \exp\left(-r \cdot T\right) \cdot N\left(x - \sigma \cdot \sqrt{T}\right) + S \cdot \exp\left(-r \cdot T\right) \cdot \text{Correction}(1)
$$

The formula for the fixed strike put is as follows:

$$
E = \min\left(S, K\right)
$$

$$
\text{Fixed Put} = \exp\left(-r \cdot T\right) \cdot (K - E) - S \cdot \exp\left((b - r) \cdot T\right) \cdot N(-x) + E \cdot \exp\left(-r \cdot T\right) \cdot N\left(-x + \sigma \cdot \sqrt{T}\right) + S \cdot \exp\left(-r \cdot T\right) \cdot \text{Correction}(-1)
$$

The formula for the floating strike call is as follows:

$$
E = S
$$

$$
\text{Floating Call} = S \cdot \exp\left((b - r) \cdot T\right) \cdot N(x) - E \cdot \exp\left(-r \cdot T\right) \cdot N\left(x - \sigma \cdot \sqrt{T}\right) + S \cdot \exp\left(-r \cdot T\right) \cdot \text{Correction}(-1)
$$

The formula for the floating strike put is as follows:

$$
E = S
$$

$$
\text{Floating Put} = E \cdot \exp\left(-r \cdot T\right) \cdot N\left(-x + \sigma \cdot \sqrt{T}\right) - S \cdot \exp\left((b - r) \cdot T\right) \cdot N(-x) + S \cdot \exp\left(-r \cdot T\right) \cdot \text{Correction}(1)
$$

A partial fixed strike lookback is watched only over the last part of the life, from $$t_{1}$$ on, and is the fixed strike price above over $$T - t_{1}$$ at the stock price $$S(t_{1})$$, in closed form with the bivariate normal distribution.

The formula for the partial fixed strike lookback is as follows:

$$
\text{Partial Fixed} = \exp\left(-r \cdot t_{1}\right) \cdot \mathbb{E}\left[\text{Fixed}(S(t_{1}), T - t_{1})\right]
$$

A partial floating strike lookback is watched only over the first part of the life, up to $$t_{1}$$. Its call takes c, the Black-Scholes call on a unit stock price, at the strike $$\exp\left(-X\right)$$, with $$X = \ln\left(\frac{S(t_{1})}{S_{\text{min}}(t_{1})}\right)$$, which is distributed as the running maximum of a Brownian motion with drift b + σ² / 2 (time reversal); the expectation is integrated over its density.

The formula for the partial floating strike call is as follows:

$$
\text{Partial Floating Call} = S \cdot \exp\left((b - r) \cdot t_{1}\right) \cdot \mathbb{E}\left[c\left(\exp\left(-X\right), T - t_{1}\right)\right]
$$

Where S is the stock price, E the extreme so far, K is the strike price, r is the continuously compounded risk-free rate, q is the continuously compounded dividend yield, $$b = r - q$$ is the cost of carry, $$\sigma$$ is the annualized volatility, T is the time to expiration in years, $$t_{1}$$ the time at which the watched part of a partial lookback starts or ends, E() in the partial lookbacks is the risk-neutral expectation and N is the cumulative standard normal distribution. Where b = 0 the formulas are taken at b = ±0.00001 and averaged, which equals their limit to within O(b²).

The gap between a lookback value and a vanilla option with the same strike and expiry is what the holder gains by settling on the best price of the path rather than the price at expiration. A floating strike value has no strike and is a difference in the stock's own units, so compare it with the stock price rather than a strike.

**Also known as:** lookback option, fixed strike lookback, floating strike lookback, partial lookback, hindsight option, no-regret option.

**References:**

- paper | Goldman, M. B., Sosin, H. B. and Gatto, M. A. (1979). "Path Dependent Options: Buy at the Low, Sell at the High." The Journal of Finance, 34(5), 1111-1127.
- paper | Conze, A. and Viswanathan (1991). "Path Dependent Options: The Case of Lookback Options." The Journal of Finance, 46(5), 1893-1907.
- paper | Heynen, R. C. and Kat, H. M. (1994). "Selective Memory." Risk, 7(11), 73-76.
- paper | Haug, E. G. (2007). "The Complete Guide to Option Pricing Formulas." 2nd edition, McGraw-Hill, section 4.15.
- library | Referenced against QuantLib's [AnalyticContinuousFixedLookbackEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_continuous_fixed_lookback_engine.html){:target="_blank"} (fixed strike)
- library | Referenced against QuantLib's [AnalyticContinuousFloatingLookbackEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_continuous_floating_lookback_engine.html){:target="_blank"} (floating strike)
- library | Referenced against QuantLib's [AnalyticContinuousPartialFixedLookbackEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_continuous_partial_fixed_lookback_engine.html){:target="_blank"} (partial fixed strike)
- library | Referenced against QuantLib's [AnalyticContinuousPartialFloatingLookbackEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_continuous_partial_floating_lookback_engine.html){:target="_blank"} (partial floating strike)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>strike_type (str, optional):</u> The strike. Options are: "fixed" (fixed strike), "floating" (floating
strike). Defaults to "fixed".
- <u>lookback_period (float, optional):</u> The share of the life over which the extreme is watched, above 0 and
at most 1: the start of the life for a floating strike and the end for a fixed strike. Defaults to 1,
the whole life.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100. Not used for a
floating strike.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100. Not used for a
floating strike.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker (and strike price). Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Lookback option values containing the tickers and strike prices (only the tickers for a
floating strike) as the index and the time to expiration as the columns.

**Raises:**

InvalidArgumentError: If strike_type is not "fixed" or "floating" or lookback_period is not above 0 and at most 1.

**Notes:**

- S is the traded close on the pricing date, q the dividend yield as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma$$ the
standard deviation of the daily returns over the trailing 252 trading days times $$\sqrt{252}$$ and T the days
to expiration divided by 365.
- A fixed strike call pays $$\max\left(S_{\text{max}} - K, 0\right)$$ and put $$\max\left(K - S_{\text{min}}, 0\right)$$; a floating strike call pays
$$S(T) - S_{\text{min}}$$ and put $$S_{\text{max}} - S(T)$$. A floating strike option has no strike, so the result has a row per
ticker.
- A partial lookback has a lookback period below 1: a fixed strike one is watched from
$$t_1 = (1 - `lookback_period`) * T$$\text{and a floating strike one up to}$$t_1 = `lookback_period` * T$$.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

lookback_option = toolkit.options.get_lookback_option(
    strike_price_range=0.1, strike_step_size=5, expiration_time_range=91
)

lookback_option.loc["NVDA", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            165 |      43.8427 |      53.7637 |      61.6312 |
|            170 |      38.8596 |      48.7974 |      56.6817 |
|            175 |      33.8765 |      43.8312 |      51.7322 |
|            180 |      28.8934 |      38.8649 |      46.7827 |
|            185 |      23.9103 |      33.8986 |      41.8332 |
|            190 |      19.1196 |      29.0713 |      36.9989 |
|            195 |      15.0553 |      24.7714 |      32.6025 |
|            200 |      11.6939 |      20.9915 |      28.6406 |
|            205 |       8.9622 |      17.694  |      25.0864 |
|            210 |       6.7797 |      14.8381 |      21.9116 |

---

## get_touch_option
Calculate the closed-form price of a one-touch, no-touch, double one-touch or double no-touch option: what a binary option on whether the stock price of each ticker touches a barrier before expiration is worth.

A touch option is a binary option on whether the stock price touches a barrier before expiration. It pays a fixed cash amount, either when the barrier is touched or when it is not, which makes it a direct bet on how far the price will travel rather than where it ends. The formulas are those of Reiner and Rubinstein (1991) for a single barrier and Hui (1996) for two barriers.

The four kinds of touch options are the following:

- One-touch: pays the cash payout once the barrier is touched, at that moment or at expiration.
- No-touch: pays the cash payout at expiration when the barrier is never touched.
- Double one-touch: pays at expiration when either the lower or the upper barrier is touched.
- Double no-touch: pays at expiration when the stock price stays between the two barriers.

A barrier below the stock price is touched when the price falls to it, one above when the price rises to it. The price of a one-touch paid at expiration is the discounted risk-neutral probability of touching the barrier, so with a cash payout of 1 and the discounting removed it reads as that probability.

The formula for the single barrier is as follows:

$$
P_{\text{Touch}} = N\left(\frac{\eta \cdot (h - \nu \cdot T)}{\sigma \cdot \sqrt{T}}\right) + \left(\frac{H}{S}\right)^{2 \cdot \mu} \cdot N\left(\frac{\eta \cdot (h + \nu \cdot T)}{\sigma \cdot \sqrt{T}}\right)
$$

$$
\text{One Touch at Expiration} = \texttt{cash\_payout} \cdot \exp\left(-r \cdot T\right) \cdot P_{\text{Touch}}
$$

$$
\text{One Touch at Hit} = \texttt{cash\_payout} \cdot \left(\left(\frac{H}{S}\right)^{\mu + \lambda} \cdot N(\eta \cdot z) + \left(\frac{H}{S}\right)^{\mu - \lambda} \cdot N\left(\eta \cdot z - 2 \cdot \eta \cdot \lambda \cdot \sigma \cdot \sqrt{T}\right)\right)
$$

$$
z = \frac{h}{\sigma \cdot \sqrt{T}} + \lambda \cdot \sigma \cdot \sqrt{T}
$$

$$
\text{No Touch} = \texttt{cash\_payout} \cdot \exp\left(-r \cdot T\right) \cdot (1 - P_{\text{Touch}})
$$

Where S is the stock price, H is the barrier, $$h = \ln\left(\frac{H}{S}\right)$$, r is the continuously compounded risk-free rate, q is the continuously compounded dividend yield, ν = r - q - σ² / 2, μ = ν / σ², λ = √(μ² + 2r / σ²), η = 1 for a barrier below and -1 for one above the stock price, $$\sigma$$ is the annualized volatility, T is the time to expiration in years, N is the cumulative standard normal distribution and the cash payout is the amount paid. $$P_{\text{Touch}}$$ is the probability of touching the barrier.

A discretely watched barrier moves away from the stock price (Broadie, Glasserman and Kou, 1997).

The formula for discrete monitoring is as follows:

$$
H_{\text{Discrete}} = H \cdot \exp\left(0.5826 \cdot \sigma \cdot \sqrt{\Delta t}\right) \quad \text{if } H > S
$$

$$
H_{\text{Discrete}} = H \cdot \exp\left(-0.5826 \cdot \sigma \cdot \sqrt{\Delta t}\right) \quad \text{if } H < S
$$

Where $$\Delta t$$ is 1/252, 1/52 or 1/12 for daily, weekly or monthly monitoring.

The Double Barrier Touch Option prices the double one-touch and the double no-touch from the probability that the stock price stays between the lower and the upper barrier until expiration.

The formula for the Double Barrier Touch Option is as follows:

$$
P_{\text{Stay}} = \sum_{n=-\infty}^{\infty} \left(\exp\left(\frac{2 \cdot n \cdot Z \cdot \nu}{\sigma^{2}}\right) \cdot \left(N\left(\frac{u - 2 \cdot n \cdot Z - \nu \cdot T}{\sigma \cdot \sqrt{T}}\right) - N\left(\frac{l - 2 \cdot n \cdot Z - \nu \cdot T}{\sigma \cdot \sqrt{T}}\right)\right) - \exp\left(\frac{2 \cdot \nu \cdot (l - n \cdot Z)}{\sigma^{2}}\right) \cdot \left(N\left(\frac{u - 2 \cdot l + 2 \cdot n \cdot Z - \nu \cdot T}{\sigma \cdot \sqrt{T}}\right) - N\left(\frac{-l + 2 \cdot n \cdot Z - \nu \cdot T}{\sigma \cdot \sqrt{T}}\right)\right)\right)
$$

$$
\text{Double No Touch} = \texttt{cash\_payout} \cdot \exp\left(-r \cdot T\right) \cdot P_{\text{Stay}}
$$

$$
\text{Double One Touch} = \texttt{cash\_payout} \cdot \exp\left(-r \cdot T\right) \cdot (1 - P_{\text{Stay}})
$$

Where $$l = \ln\left(\frac{L}{S}\right)$$ and $$u = \ln\left(\frac{U}{S}\right)$$ with L and U the lower and upper barrier, $$Z = u - l$$ and the other symbols are those of the single barrier. $$P_{\text{Stay}}$$ is the probability of staying between the barriers from the method of images, summed until its terms are below machine precision; Hui (1996) writes the same probability as a sine series.

A touch value is the cash payout weighted by the probability that the barrier is reached, so a one-touch paid at expiration near the discounted payout means the barrier is almost sure to be touched, and near zero means it rarely is. The no-touch is the complement of the one-touch at expiration, so the two add up to the discounted payout. A one-touch paid when the barrier is hit is worth more than the same payout at expiration, since it arrives earlier.

The double value is the probability that the stock stays between the two barriers, applied to the discounted payout: the double no-touch is that probability times the payout, and the double one-touch is the rest. A wider band raises the probability of staying inside, and a barrier close to the stock price leaves little room, so the value falls as either barrier moves towards the price.

**Also known as:** one-touch option, no-touch option, double one-touch, double no-touch, American digital option, barrier binary option.

**References:**

- paper | Reiner, E. and Rubinstein, M. (1991). "Unscrambling the Binary Code." Risk, 4(9), 75-83.
- paper | Double Barrier Touch Option: Hui, C. H. (1996). "One-Touch Double Barrier Binary Option Values." Applied Financial Economics, 6(4), 343-346.
- paper | Broadie, M., Glasserman, P. and Kou, S. (1997). "A Continuity Correction for Discrete Barrier Options." Mathematical Finance, 7(4), 325-349.
- paper | Haug, E. G. (2007). "The Complete Guide to Option Pricing Formulas." 2nd edition, McGraw-Hill, section 4.19.
- library | Referenced against QuantLib's [AnalyticDigitalAmericanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_digital_american_engine.html){:target="_blank"} (one-touch)
- library | Referenced against QuantLib's [AnalyticBinaryBarrierEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_binary_barrier_engine.html){:target="_blank"} (no-touch)
- library | Referenced against QuantLib's [AnalyticDoubleBarrierBinaryEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_double_barrier_binary_engine.html){:target="_blank"} (double one-touch, double no-touch)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>option_type (str, optional):</u> The kind of touch option. Options are: "one-touch" (one-touch),
"no-touch" (no-touch), "double-one-touch" (double one-touch), "double-no-touch" (double no-touch).
Defaults to "one-touch".
- <u>barrier_percentage (float, optional):</u> The barrier (the lower barrier of a double touch option) as a
percentage of the current stock price, above 0. Defaults to 0.9, 90% of the current stock price.
- <u>upper_barrier_percentage (float, optional):</u> The upper barrier of a double touch option as a percentage of
the current stock price. Defaults to 1.1, 110% of the current stock price.
- <u>payment (str, optional):</u> When a one-touch option pays. Options are: "expiration" (at expiration),
"hit" (when the barrier is touched). The other touch options pay at expiration. Defaults to
"expiration".
- <u>cash_payout (float, optional):</u> The cash amount paid. Defaults to 1.0.
- <u>monitoring (str, optional):</u> How often the barrier is checked. Options are: "continuous"
(continuously), "daily" (252 times a year), "weekly" (52 times a year), "monthly" (12 times a year).
Defaults to "continuous".
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Touch option values containing the tickers as the index and the time to expiration as the
columns.

**Raises:**

InvalidArgumentError: If option_type, payment or monitoring is not one of its values, a touch option other
than the one-touch is asked to pay at the hit, barrier_percentage is not above 0, the barrier is at the
current stock price or a double touch option's barriers do not lie on either side of it.

**Notes:**

- S is the traded close on the pricing date, q the dividend yield as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma$$ the
standard deviation of the daily returns over the trailing 252 trading days times $$\sqrt{252}$$ and T the days
to expiration divided by 365.
- The barrier is `barrier_percentage` times the stock price, and the upper barrier of a double touch option
`upper_barrier_percentage` times it: `barrier_percentage` below 1 sets a barrier below the stock price, above
1 one above it. The payment argument sets whether a one-touch pays at the hit or at expiration.
- The cash payout defaults to 1.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["TSLA", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

touch_option = toolkit.options.get_touch_option(
    option_type="double-no-touch", barrier_percentage=0.9, upper_barrier_percentage=1.1,
    expiration_time_range=91,
)

touch_option[["2026-01-07", "2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

| Ticker   |   2026-01-07 |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|:---------|-------------:|-------------:|-------------:|-------------:|
| TSLA     |       0.4951 |       0.0223 |       0.0004 |       0      |
| KO       |       0.9991 |       0.9028 |       0.6768 |       0.4958 |

---

## get_autocallable_note
Calculate the fair coupon and the value of an autocallable note on each ticker, with the probability that it is redeemed early and that it ends in a loss. Without an autocall barrier it is a barrier reverse convertible.

An autocallable note is a structured product that banks sell to private investors. It pays a high coupon as long as the stock does not fall too far, and repays the nominal early once the stock is back at its starting price. In return the holder takes the loss of the stock when it ends below the protection barrier. The high coupon is the price of that risk: the holder has in effect sold a put option on the stock. The method shows what that risk is worth, so that the coupon a bank offers can be compared with the fair one.

The note is observed on N equally spaced dates, on each of which the following happens:

- The coupon is paid when the stock is at or above the coupon barrier. With a memory coupon, those missed before are paid as well.
- The note is redeemed at its nominal when the stock is at or above the autocall barrier.
- At maturity a note that is still outstanding repays its nominal, unless the stock crossed the protection barrier. Then it repays the stock price relative to the starting price, up to the nominal.

The usual notes are settings of these terms:

- Phoenix note: a coupon barrier below the autocall barrier (the default).
- Snowball or Athena note: `coupon_barrier` equal to `autocall_barrier` with memory, so the coupons of all periods are paid when the note is redeemed.
- Barrier reverse convertible: `autocall_barrier=None` and `coupon_barrier=0`, which pays every coupon.
- Step-down autocall barrier: a list with one barrier per observation date, None on a date without early redemption.

The formula is as follows:

$$
\text{Annuity} = \tau \cdot \sum_{i=1}^{N} D_{i} \cdot \text{Expected Coupons}_{i}
$$

$$
\text{Redemption} = \sum_{i=1}^{N} D_{i} \cdot \text{Redemption Probability}_{i} - D_{N} \cdot \text{Expected Loss}
$$

$$
\text{Value} = \text{Coupon Rate} \cdot \text{Annuity} + \text{Redemption}
$$

$$
\text{Fair Coupon} = \frac{\text{Issue Price} - \text{Redemption}}{\text{Annuity}}
$$

$$
D_{i} = \exp\left(-(r + s) \cdot i \cdot \tau\right)
$$

$$
\text{Expected Coupons}_{i} = \mathbb{E}\left[O_{i} \cdot C_{i} \cdot (1 + M_{i})\right]
$$

$$
\text{Redemption Probability}_{i} = \mathbb{E}\left[O_{i} \cdot H_{i}\right]
$$

$$
\text{Expected Loss} = \mathbb{E}\left[O_{N} \cdot (1 - H_{N}) \cdot B \cdot \max\left(1 - \frac{S_{N}}{S_{0}}, 0\right)\right]
$$

Where $$\tau$$ is the years between two observation dates, r the risk-free rate and s the credit spread of the issuer. $$O_{i}$$ is 1 while the note is outstanding before date i, $$C_{i}$$ and $$H_{i}$$ are 1 when the stock price $$S_{i}$$ is at or above the coupon barrier and the autocall barrier of that date, $$M_{i}$$ is the number of coupons missed since the last one paid (0 without memory), B is 1 when the protection barrier was crossed and $$S_{0}$$ is the starting price. On the last date every note that is still outstanding is redeemed, so the last Redemption Probability is $$\mathbb{E}\left[O_{N}\right]$$.

These probabilities follow from the density of the lognormal stock price over the paths on which the note is still outstanding, which is integrated from one observation date to the next (Andricopoulos et al., 2003). A protection barrier that is watched continuously is crossed between two dates with the probability of a Brownian bridge, and one that is watched daily, weekly or monthly is moved away from the stock price (Broadie, Glasserman and Kou, 1997).

A coupon on offer below the Fair Coupon means the note is worth less than its issue price: the difference between 1 and the Value at that `coupon_rate` is the margin of the seller. The Early Redemption Probability is often high, so the Expected Life is much shorter than the maturity. The Loss Probability and Expected Loss are risk-neutral, as they belong to the price: the probability in the real world is lower when the stock is expected to return more than the risk-free rate.

**Also known as:** autocall, auto-callable, phoenix note, Athena note, snowball, express certificate, kick-out plan, barrier reverse convertible, equity-linked note, structured note.

**References:**

- paper | Deng, G., Mallett, J. and McCann, C. (2011). "Modeling Autocallable Structured Products." Journal of Derivatives & Hedge Funds, 17(4), 326-340.
- paper | Guillaume, T. (2015). "Autocallable Structured Products." Journal of Derivatives, 22(3), 73-94.
- paper | Andricopoulos, A.D., Widdicks, M., Duck, P.W. and Newton, D.P. (2003). "Universal Option Valuation Using Quadrature Methods." Journal of Financial Economics, 67(3), 447-471.
- paper | Broadie, M., Glasserman, P. and Kou, S. (1997). "A Continuity Correction for Discrete Barrier Options." Mathematical Finance, 7(4), 325-349.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The issue date, whose price, volatility and rates the values start from; a
date without prices (a weekend or a holiday) uses the last trading day before it, and a ticker without a
price on that day is left out with a warning. Defaults to None, which uses the last date of the historical
data.
- <u>years_to_maturity (float, optional):</u> The years to maturity, a whole number of observation periods and at most
30. Defaults to 3.
- <u>observation_frequency (str, optional):</u> How often the note is observed and can pay a coupon. Options are:
"monthly" (12 times a year), "quarterly" (4 times a year), "semi-annual" (twice a year), "annual" (once a
year). Defaults to "quarterly".
- <u>autocall_barrier (float &#124; list[float &#124; None] &#124; None, optional):</u> The autocall barrier as a fraction of the
starting price, or a list with one per observation date. None is a date (or a note) without early
redemption. Defaults to 1.0.
- <u>coupon_barrier (float, optional):</u> The coupon barrier as a fraction of the starting price. 0 pays every
coupon. Defaults to 0.7.
- <u>protection_barrier (float, optional):</u> The protection barrier as a fraction of the starting price, at most 1.
0 protects the full nominal. Defaults to 0.6.
- <u>memory (bool, optional):</u> Whether a coupon also pays those missed before it. Defaults to True.
- <u>monitoring (str, optional):</u> When the protection barrier is watched. Options are: "expiration" (at maturity
only), "continuous" (continuously), "daily" (252 times a year), "weekly" (52 times a year), "monthly" (12
times a year). Defaults to "expiration".
- <u>coupon_rate (float &#124; None, optional):</u> The coupon on offer per year, 0.08 for 8%. Defaults to None, which
uses the fair coupon, so that the Value is the issue price.
- <u>issue_price (float, optional):</u> The value the fair coupon has to give per unit of nominal. 0.98 leaves 2% for
the costs and margin of the seller. Defaults to 1.0.
- <u>credit_spread (float, optional):</u> The credit spread of the issuer per year, continuously compounded, which
its payments are discounted with on top of the risk-free rate. Defaults to 0.0.
- <u>volatility (float &#124; None, optional):</u> The annualized volatility to use for every ticker, such as an implied
volatility. Defaults to None, which uses the volatility of the daily returns of the year up to the start
date.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>output (str, optional):</u> The result. Options are: "summary" (the coupon, value and probabilities per ticker),
"schedule" (the probabilities per observation date). Defaults to "summary".
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Fair Coupon (per year), the Value (per unit of nominal), the Early Redemption
Probability, the Loss Probability, the Expected Loss and the Expected Life (in years). With
output="schedule", the Redemption Probability, the Coupon Probability and the Expected Coupons per ticker and
observation date.

**Raises:**

InvalidArgumentError: If observation_frequency, monitoring or output is not one of its values, the maturity is
not a whole number of observation periods or longer than 30 years, a barrier is negative, the protection
barrier is above 1 or the number of autocall barriers is not that of the observation dates.

**Notes:**

- One volatility is used for every price and date. Options with a strike near the protection barrier usually
trade at a higher implied volatility, so with the volatility of the stock itself the loss and the fair coupon
tend to be too low. Pass the implied volatility of that strike as `volatility` to see by how much.
- The nominal, coupons and barriers belong to a note on one stock. Many notes are written on the worst of several
stocks, which pay a higher coupon as the risk of a loss is larger.
- The number of days to an observation date is 365 times the years, and the schedule names the nearest calendar
day, which can fall on a weekend.
- The Redemption Probabilities of the schedule add up to 1, as every note that is still outstanding is redeemed
on the last date, at a loss or not.
- A portfolio has no price of its own, so it is left out of the note values.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["TSLA", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2024-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_autocallable_note(protection_barrier=0.6, coupon_barrier=0.7)
```

Which returns:

| Ticker   |   Fair Coupon |   Value |   Early Redemption Probability |   Loss Probability |   Expected Loss |   Expected Life |
|:---------|--------------:|--------:|-------------------------------:|-------------------:|----------------:|----------------:|
| TSLA     |        0.3095 |       1 |                         0.7472 |             0.2183 |          0.1626 |          1.1703 |
| KO       |        0.0598 |       1 |                         0.8269 |             0.0308 |          0.0146 |          0.9793 |

---

## get_chooser_option
Calculate the closed-form price of a simple chooser option: what the right to decide at the choice time whether the option on each ticker becomes a European call or a European put is worth, with the formula of Rubinstein (1991).

A chooser option gives its holder the right to decide at a later choice time whether it becomes a European call or a European put. The call and the put share the strike price and expiration, so the chooser is worth at least as much as either and at most as much as the straddle of both: it suits an investor who expects a large move but not its direction.

The choice is made after a share of the life, the choice period: at a choice period of 0 the chooser is the larger of the call and the put today, at 1 a straddle. By put-call parity at the choice time t the chooser is a call on (K, T) plus a put on (K * e^(-(r - q)(T - t)), t), scaled by $$e^{-q(T - t)}$$.

The formula for the chooser option is as follows:

$$
t = \texttt{choice\_period} \cdot T
$$

$$
d = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot T}{\sigma \cdot \sqrt{T}}
$$

$$
y = \frac{\ln\left(\frac{S}{K}\right) + (r - q) \cdot T + \frac{\sigma^{2} \cdot t}{2}}{\sigma \cdot \sqrt{t}}
$$

$$
\text{Chooser} = S \cdot \exp\left(-q \cdot T\right) \cdot N(d) - K \cdot \exp\left(-r \cdot T\right) \cdot N\left(d - \sigma \cdot \sqrt{T}\right) - S \cdot \exp\left(-q \cdot T\right) \cdot N(-y) + K \cdot \exp\left(-r \cdot T\right) \cdot N\left(-y + \sigma \cdot \sqrt{t}\right)
$$

Where t is the choice time, the choice period times T, S is the stock price, K is the strike price, r is the continuously compounded risk-free rate, q is the continuously compounded dividend yield, $$\sigma$$ is the annualized volatility, T is the time to expiration in years and N is the cumulative standard normal distribution.

The chooser value is bounded below by the bigger of the call and the put and above by their sum, both with the same strike and expiry. A choice time of 0 gives the larger of the two, and a choice time at expiry gives the straddle, which is their sum. A later choice is worth more, since the holder chooses with more of the path known, and the excess over the bigger price is the value of waiting to choose.

**Also known as:** chooser option, as-you-like-it option, pay now choose later option.

**References:**

- paper | Rubinstein, M. (1991). "Options for the Undecided." Risk, 4(4), 43.
- paper | Haug, E. G. (2007). "The Complete Guide to Option Pricing Formulas." 2nd edition, McGraw-Hill, section 4.10.
- library | Referenced against QuantLib's [AnalyticSimpleChooserEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_simple_chooser_engine.html){:target="_blank"}
- library | Shares similar logic as FinancePy's [EquityChooserOption](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/equity/equity_chooser_option.py#L67){:target="_blank"}

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>choice_period (float, optional):</u> The share of the life after which the holder chooses between the call
and the put, at least 0 and at most 1. Defaults to 0.5, halfway.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which equals
25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that the
strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Chooser option values containing the tickers and strike prices as the index and the time
to expiration as the columns.

**Raises:**

InvalidArgumentError: If choice_period is not at least 0 and at most 1.

**Notes:**

- S is the traded close on the pricing date, q the dividend yield as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma$$ the
standard deviation of the daily returns over the trailing 252 trading days times $$\sqrt{252}$$ and T the days
to expiration divided by 365.
- A complex chooser, which chooses between a call and a put with their own strike and expiration, is priced
by the model function `financetoolkit.options.pricing.compound_model.get_chooser_option` with
`put_strike_price` and `put_time_to_expiration`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

chooser_option = toolkit.options.get_chooser_option(
    strike_price_range=0.1, strike_step_size=5, expiration_time_range=91
)

chooser_option.loc["NVDA", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            165 |      25.515  |      30.5881 |      35.0495 |
|            170 |      22.4621 |      28.3685 |      33.27   |
|            175 |      20.1357 |      26.7519 |      32.0089 |
|            180 |      18.6412 |      25.7699 |      31.2783 |
|            185 |      18.0413 |      25.4352 |      31.0788 |
|            190 |      18.3475 |      25.7412 |      31.4009 |
|            195 |      19.5216 |      26.6638 |      32.226  |
|            200 |      21.485  |      28.1649 |      33.5281 |
|            205 |      24.1331 |      30.1962 |      35.2753 |
|            210 |      27.3507 |      32.7032 |      37.4324 |

---

## get_forward_start_option
Calculate the closed-form price of a forward-start option: what a European option on each ticker is worth whose strike is set later at a share of the stock price then, with the formula of Rubinstein (1990), or of a cliquet (ratchet) option, a series of them, or of their performance versions.

A forward-start option is a European option whose strike is not known today: it is set later, at the start of the option, to a share of the stock price then, the moneyness. A series of forward-start options, each starting when the previous one ends, forms a cliquet or ratchet option, which locks in the gains of every period.

The three kinds are the following:

- Forward-start (one period): a European option whose strike is set after the start period of the life to moneyness times the stock price then, paying max(S(T) - α * S(t1), 0) for a call.
- Cliquet (more than one period): the time from the start to expiration is split into equal periods, and each period is a forward-start option whose strike is reset to moneyness times the stock price at its start and whose payoff is paid at its end. With a start period of 0 the first period starts today.
- Performance: each period pays the return S(t(i+1)) / S(ti) beyond the moneyness instead, max(S(t(i+1)) / S(ti) - α, 0) for a call, a decimal per unit of notional.

The formula for the forward-start option is as follows:

$$
t_{i} = t_{1} + \frac{(i - 1) \cdot (T - t_{1})}{m}
$$

$$
t_{m+1} = T
$$

$$
\text{Forward Start} = \sum_{i=1}^{m} S \cdot \exp\left(-q \cdot t_{i}\right) \cdot \text{BS}(1, \alpha, t_{i+1} - t_{i})
$$

$$
\text{Performance} = \sum_{i=1}^{m} \exp\left(-r \cdot t_{i}\right) \cdot \text{BS}(1, \alpha, t_{i+1} - t_{i})
$$

$$
\text{BS}(1, \alpha, \tau) = \exp\left(-q \cdot \tau\right) \cdot N(d_{1}) - \alpha \cdot \exp\left(-r \cdot \tau\right) \cdot N\left(d_{1} - \sigma \cdot \sqrt{\tau}\right)
$$

$$
\text{BS}(1, \alpha, \tau) = \alpha \cdot \exp\left(-r \cdot \tau\right) \cdot N\left(-d_{1} + \sigma \cdot \sqrt{\tau}\right) - \exp\left(-q \cdot \tau\right) \cdot N(-d_{1})
$$

$$
d_{1} = \frac{\ln\left(\frac{1}{\alpha}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot \tau}{\sigma \cdot \sqrt{\tau}}
$$

Where the first BS line is the call and the second the put, $$t_{1}$$ is the start, the start period times T, m is the number of periods, S is the stock price, α is the moneyness, r is the continuously compounded risk-free rate, q is the continuously compounded dividend yield, $$\sigma$$ is the annualized volatility, T is the time to expiration in years and N is the cumulative standard normal distribution. A performance option is a forward-start option divided by S only when $$r = q$$.

A forward-start option struck at a moneyness of 1 is at the money when it starts, and a higher moneyness puts the strike further above the stock price at that date. For a cliquet, the value is the sum of the periods, so a higher total can come from many small gains as well as from one large one. A performance value is a return per unit of notional, a decimal, so compare it with other performance values rather than with the stock price.

**Also known as:** forward-start option, delayed option, performance option.

**References:**

- paper | Rubinstein, M. (1990). "Pay Now, Choose Later." Risk, 3(2).
- paper | Haug, E. G. (2007). "The Complete Guide to Option Pricing Formulas." 2nd edition, McGraw-Hill, section 4.6.
- library | Referenced against QuantLib's [AnalyticCliquetEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_cliquet_engine.html){:target="_blank"} (cliquet)
- library | Referenced against QuantLib's [AnalyticPerformanceEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_performance_engine.html){:target="_blank"} (performance)
- library | Shares similar logic as QuantLib's [ForwardEuropeanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_forward_vanilla_engine.html){:target="_blank"} (forward-start)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>start_period (float, optional):</u> The share of the life after which the (first) strike is set, at least
0 and below 1. Defaults to 0.5, halfway.
- <u>moneyness (float, optional):</u> The strike as a share of the stock price at each start, above 0. Defaults
to 1, at the money.
- <u>periods (int, optional):</u> The number of equal periods from the start to expiration, 1 for a
forward-start option and more for a cliquet. Defaults to 1.
- <u>performance (bool, optional):</u> Whether each period pays its return beyond the moneyness instead of the
price difference. Defaults to False.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 days after the start date, so at least 2. Defaults to 30, which gives
expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to its close,
as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Forward-start option values containing the tickers as the index and the time to expiration
as the columns.

**Raises:**

InvalidArgumentError: If start_period is not at least 0 and below 1, moneyness is not positive or periods is not
a positive whole number.

**Notes:**

- S is the traded close on the pricing date, q the dividend yield as $$\ln\left(1 + \text{Dividend Yield}\right)$$, $$\sigma$$ the
standard deviation of the daily returns over the trailing 252 trading days times $$\sqrt{252}$$ and T the days
to expiration divided by 365.
- $$t_{1}$$ is `start_period` times T and the time from $$t_{1}$$ to T is split into periods equal parts.
- The options have no strike today, so the result has a row per ticker.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA", "AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

forward_start_option = toolkit.options.get_forward_start_option(
    expiration_time_range=91
)

forward_start_option[["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

| Ticker   |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|:---------|-------------:|-------------:|-------------:|
| NVDA     |       7.6351 |      10.8773 |      13.393  |
| AAPL     |       7.3395 |      10.4915 |      12.9514 |
| MSFT     |       9.834  |      14.0922 |      17.4287 |

---

## get_strategy_payoff
Calculate the net expiration profit and loss (P&L) profile of a multi-leg option (and, optionally, stock) strategy: what the combined position earns or loses at expiration across a range of stock prices.

An option strategy combines several option positions, and sometimes a stock position, into one trade with a payoff no single option has. Its expiration profile shows what the combined position earns or loses at each stock price at expiration, which makes its maximum profit, maximum loss and break-even prices visible at a glance.

Common strategies combine legs as follows:

- Straddle: long call + long put, same strike.

- Strangle: long call + long put, different (OTM) strikes.

- Bull call spread: long call (lower strike) + short call (higher strike).

- Bear put spread: long put (higher strike) + short put (lower strike).

- Covered call: long stock + short call.

- Protective put: long stock + long put.

- Iron condor: short put + long put (lower strikes) + short call + long call (higher strikes).

The formula for the strategy payoff is as follows:

$$
\text{Call Leg Value} = \max\left(S(T) - K, 0\right)
$$

$$
\text{Put Leg Value} = \max\left(K - S(T), 0\right)
$$

$$
\text{Stock Leg Value} = S(T)
$$

$$
\text{Leg PnL} = \text{Leg Value} - \text{Premium}
$$

$$
\text{Leg PnL} = \text{Premium} - \text{Leg Value}
$$

$$
\text{Strategy PnL} = \sum_{l=1}^{L} \text{Leg PnL}_{l}
$$

Where $$S(T)$$ is the stock price at expiration, the first Leg PnL line is a long leg and the second a short leg, L is the number of legs, K is the leg's strike price and the premium is the price paid (long) or received (short) for the leg, or the entry price of a stock leg, each for one unit per leg. The P&L (PnL) is not discounted.

The profile is the result at expiration only, before time value and before the financing of the premium. The points where it crosses zero are the break-even prices. A net premium paid lowers the whole profile by that amount and a net premium received raises it, so the premium shifts the profile rather than changing its shape. Because the result is not discounted, compare strategies on the same expiry.

**Also known as:** payoff diagram, profit and loss diagram.

**References:**

- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 12.

**Args:**

- <u>legs (list[dict] &#124; None, optional):</u> A list of leg dictionaries as described above. Must
contain at least one leg. The same legs are applied to every ticker, so
strike prices should be chosen with the relevant tickers' price levels in
mind. Defaults to None, which buys an at-the-money straddle on each ticker: a
call and a put with the stock price on the start date as strike and 30 days to
expiration, priced with the Black Scholes model on the volatility, risk free rate
and dividend yield of that date, as `get_black_scholes_model` does.
- <u>start_date (str &#124; None, optional):</u> The date whose price, volatility and rates the values
start from; a date without prices (a weekend or a holiday) uses the last trading day before it, and a
ticker without a price on that day is left out with a warning. Defaults to None, which uses the
last date of the historical data.
- <u>stock_price_range (float):</u> The percentage range to use for the stock prices at expiration. Defaults
to 0.5 which equals 50% and thus results in stock prices from 50 to 150 if the current stock price is
100.
- <u>stock_price_step_size (int):</u> The step size to use for the stock prices at expiration. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The strategy's net P&L (the Profit and Loss column) per ticker and stock price at
expiration (rows), each ticker on its own range of stock prices around its own price.

**Notes:**

- A strategy is a list of legs, each a dictionary that describes an option or a stock position:
an option leg has "instrument": "option" (default), `"strike_price"` (float, required), `"put_option"`
(bool, defaults to False), "position" ("long" or "short", defaults to "long") and "premium" (float,
defaults to 0); a stock leg has "instrument": "stock", "position" ("long" or "short", defaults to
"long") and "premium" (float, the entry price, defaults to 0).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.options.get_strategy_payoff(stock_price_range=0.25, stock_price_step_size=5)
```

Which returns:

| Ticker   |   Stock Price |   Profit and Loss |
|:---------|--------------:|------------------:|
| TSLA     |           335 |           49.7822 |
| TSLA     |           340 |           44.7822 |
| TSLA     |           345 |           39.7822 |
| TSLA     |           350 |           34.7822 |
| TSLA     |           355 |           29.7822 |
| TSLA     |           360 |           24.7822 |
| TSLA     |           365 |           19.7822 |
| TSLA     |           370 |           14.7822 |
| TSLA     |           375 |            9.7822 |
| TSLA     |           380 |            4.7822 |
| TSLA     |           385 |           -0.2178 |
| TSLA     |           390 |           -5.2178 |
| TSLA     |           395 |          -10.2178 |
| TSLA     |           400 |          -15.2178 |
| TSLA     |           405 |          -20.2178 |
| TSLA     |           410 |          -25.2178 |
| TSLA     |           415 |          -30.2178 |
| TSLA     |           420 |          -35.2178 |
| TSLA     |           425 |          -40.2178 |
| TSLA     |           430 |          -45.2178 |
| TSLA     |           435 |          -50.2178 |
| TSLA     |           440 |          -55.2178 |
| TSLA     |           445 |          -60.2178 |
| TSLA     |           450 |          -64.6578 |
| TSLA     |           455 |          -59.6578 |
| TSLA     |           460 |          -54.6578 |
| TSLA     |           465 |          -49.6578 |
| TSLA     |           470 |          -44.6578 |
| TSLA     |           475 |          -39.6578 |
| TSLA     |           480 |          -34.6578 |
| TSLA     |           485 |          -29.6578 |
| TSLA     |           490 |          -24.6578 |
| TSLA     |           495 |          -19.6578 |
| TSLA     |           500 |          -14.6578 |
| TSLA     |           505 |           -9.6578 |
| TSLA     |           510 |           -4.6578 |
| TSLA     |           515 |            0.3422 |
| TSLA     |           520 |            5.3422 |
| TSLA     |           525 |           10.3422 |
| TSLA     |           530 |           15.3422 |
| TSLA     |           535 |           20.3422 |
| TSLA     |           540 |           25.3422 |
| TSLA     |           545 |           30.3422 |
| TSLA     |           550 |           35.3422 |
| TSLA     |           555 |           40.3422 |
| TSLA     |           560 |           45.3422 |
| TSLA     |           565 |           50.3422 |

---

## get_implied_volatility
Calculate the Implied Volatility (IV): the volatility at which the Black Scholes Model (or the American price) reproduces the actual option prices, for any of the available expiration dates.

Implied Volatility (IV) is a measure of how much the market expects the price of the underlying asset to fluctuate in the future. Of the inputs of an option pricing model it is the only one that cannot be observed, so it is read back from the price at which the option trades: it is the volatility at which the model price equals the market price.

The formula for the Black Scholes price of a call and a put is as follows:

$$
d_{1} = \frac{\ln\left(\frac{S}{K}\right) + \left(r - q + \frac{\sigma^{2}}{2}\right) \cdot t}{\sigma \cdot \sqrt{t}}
$$

$$
d_{2} = d_{1} - \sigma \cdot \sqrt{t}
$$

$$
\text{Call Option Price} = S \cdot \exp\left(-q \cdot t\right) \cdot N(d_{1}) - K \cdot \exp\left(-r \cdot t\right) \cdot N(d_{2})
$$

$$
\text{Put Option Price} = K \cdot \exp\left(-r \cdot t\right) \cdot N(-d_{2}) - S \cdot \exp\left(-q \cdot t\right) \cdot N(-d_{1})
$$

Where S is the stock price, K is the strike price, r is the continuously compounded risk free rate, q is the continuous dividend yield, $$\sigma$$ is the volatility, t is the time to expiration in years and N is the cumulative standard normal distribution.

The formula for the Implied Volatility is as follows:

$$
\text{Black Scholes Price}(\text{Implied Volatility}) - \text{Actual Option Price} = 0
$$

The equation is solved for the Implied Volatility, the $$\sigma$$ at which the theoretical price equals the actual price, the middle of the option's bid and ask. Since that price rises strictly with $$\sigma$$, there is one such volatility for every price within the no-arbitrage bounds; prices outside them have none.

Listed options on single stocks are American and can be exercised before expiration, which the Black Scholes price leaves out. For American options the implied volatility is the $$\sigma$$ at which the American price of the QD+ method (Li, 2010; Andersen, Lake and Offengenden, 2016) equals the mid price. The European volatility attributes the value of exercising early to a higher volatility, so in-the-money puts and calls on stocks with a high dividend yield show a lower American implied volatility; for out-of-the-money options the two hardly differ. Index options such as those on the S&P 500 (^SPX) are European.

Deep in-the-money and far out-of-the-money strikes have wide quotes and can show extreme values (above 100%) that say more about the spread than about the market's view. The smile is most reliable around the money, and a fitted volatility surface, which filters outliers and fits a smooth curve, gives values across all strikes.

**Also known as:** IV, option-implied volatility.

**References:**

- library | Referenced against QuantLib's [QdPlusAmericanEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_qd_plus_american_engine.html){:target="_blank"} (American)

**Args:**

- <u>expiration_date (str &#124; None, optional):</u> The expiration date to use for the calculation. Defaults to None,
which uses the first expiration date at least one calendar day away (an expiry of today has hardly any
time left to price) that every ticker lists, if they share one. A ticker without options expiring on the
date is left out with a warning.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividends projected to be paid before the expiration date (see `get_implied_dividends`) as
the continuous yield that is worth as much. A given value is used as a continuous yield.
- <u>american_option (bool, optional):</u> Whether to solve the volatility of the American price (QD+) instead of the
European Black Scholes price. Defaults to False.
- <u>show_expiration_dates (bool, optional):</u> Whether to show the expiration dates: a list for a single ticker
and a list per ticker (a dictionary) for several. Defaults to False.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>strike_price_range (float &#124; None, optional):</u> Only the strikes within this fraction of each ticker's
stock price, e.g. 0.05 for the strikes within 5% of it. Defaults to None, which keeps every strike.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series &#124; list[str]: Implied Volatility values indexed by ticker and strike price, with the expiration
date as the Series name. If show_expiration_dates is True, it returns the expiration dates.

**Notes:**

- The price of the underlying quoted with the option chain and the most recent risk free rate and dividend
yield are used, and the implied volatility is solved at the option's mid price, the middle of its bid and
ask (the last traded price when the option has no two-sided quote, for example outside market hours). A
strike without a two-sided quote and without open interest or volume has no implied volatility: its last
trade can be weeks old, from when the underlying stood elsewhere.
- The time to expiration is the minutes up to 16:00 New York time on the expiration date over the 525,600
minutes of a year, as the Cboe counts it.
- The European implied volatility is the root of the difference between the theoretical and actual option
price, found with Brent's method on the interval [1e-6, 5]; prices outside the no-arbitrage bounds return
NaN. The American one is found with Brent's method on [0.001, 5]. The prices of QuantLib's
QdPlusAmericanEngine invert to the volatility they were priced at.
- Mid prices and the underlying price quoted with the chain describe the same moment, unlike last traded
prices, which can be hours or days old for illiquid strikes.
- The quotes, the underlying price quoted with them and the time to expiration are live, while the risk free
rate and the dividends the yield is projected from come from the historical data, as does the stock price
when a chain quotes no price of the underlying. When that date lies more than five days before today (for example with
an `end_date` in the past), a warning is logged.
- The dividends before the expiration date enter as one yield over the life of the option. That suits European
options; an American call that is worth exercising right before an ex-dividend date gets a volatility that
is too high or too low with `american_option=True`.
- Related measures: `get_american_option`, `get_volatility_surface`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY")

implied_volatility = toolkit.options.get_implied_volatility()

implied_volatility.loc["AAPL"].tail(20)
```

Which returns:

|   Strike Price |   2026-11-18 |
|---------------:|-------------:|
|          347.5 |       0.3258 |
|          352.5 |       0.2814 |
|          357.5 |       0.2722 |
|          362.5 |       0.2576 |
|          367.5 |       0.2675 |
|          372.5 |       0.2898 |
|          377.5 |       0.3803 |

---

## get_volatility_surface
Calibrate an implied volatility surface across multiple expiries: the smooth smile of each expiry that fits the market-implied smile, a raw SVI curve (Gatheral 2004) per expiry, an SSVI surface (Gatheral and Jacquier 2014) across all expiries at once, or a SABR smile (Hagan et al. 2002) per expiry.

The implied volatility of listed options differs by strike and by expiration: the smile, or skew, of one expiry and the term structure across expiries. The market quotes it only at the strikes and expirations that trade, with noise from wide bid-ask spreads, so a parametric model is fitted to the quotes. That gives a smooth surface that prices and interpolates options at strikes and expirations that do not trade, feeds local and stochastic volatility models, and shows where quotes are inconsistent with each other. A useful surface is free of static arbitrage: of butterfly arbitrage, where an option's price would not be convex in the strike, and of calendar-spread arbitrage, where an option of a longer expiry would be worth less than the same option of a shorter one.

The Stochastic Volatility Inspired Parametrization (SVI) of Gatheral (2004) describes the smile of one expiry with five parameters. Gatheral derived its form from the large-maturity limit of the Heston stochastic volatility model, and its total variance grows linearly in the log strike in both wings, the steepest growth an arbitrage-free smile allows (Lee, 2004). Gatheral devised it at Merrill Lynch in 1999.

The formula for the Stochastic Volatility Inspired Parametrization gives the total implied variance w, the implied volatility squared times the time to expiration t in years, at the log-moneyness $$k = \ln\left(\frac{K}{F}\right)$$, with K the strike price and F the forward price, $$F = S \cdot \exp\left((r - q) \cdot t\right)$$ with S the price of the underlying, r the continuously compounded risk free rate and q the continuously compounded dividend yield:

$$
w(k) = a + b \cdot \left(\rho \cdot (k - m) + \sqrt{(k - m)^{2} + \sigma^{2}}\right)
$$

$$
\text{Implied Volatility} = \sqrt{\frac{w(k)}{t}}
$$

Where a sets the overall level of the variance, b the slope of the wings, $$\rho$$ between -1 and 1 their asymmetry (a negative rho, the usual equity skew, makes the left wing steeper), m shifts the smile along the log-moneyness and $$\sigma$$ sets how rounded the smile is at its minimum. Each expiry is fitted on its own, which lets the smile follow the quotes closely, but a single slice can carry butterfly arbitrage and two slices can cross, which is calendar-spread arbitrage. The fit keeps the total variance non-negative through Gatheral's condition $$a + b \cdot \sigma \cdot \sqrt{1 - \rho^{2}} \geq 0$$.

A more negative rho in an SVI slice means lower strikes carry more implied volatility relative to higher ones, and a higher b means both wings rise faster away from the forward. Compare the parameters across expiries with care, as a slice fitted to few quotes can trade one parameter for another, and check whether neighbouring slices cross.

The Surface SVI Parametrization (SSVI) of Gatheral and Jacquier (2014) describes all expiries at once: every slice is an SVI smile whose shape depends only on the at-the-money total variance of its expiry, so three parameters fit the whole surface. Gatheral and Jacquier give conditions on those parameters under which the surface is free of static arbitrage.

The formula for the Surface SVI Parametrization gives the total implied variance w, the implied volatility squared times the time to expiration t in years, at the log-moneyness $$k = \ln\left(\frac{K}{F}\right)$$ of an expiry with at-the-money total variance $$\theta_{t}$$, with K the strike price and F the forward price, $$F = S \cdot \exp\left((r - q) \cdot t\right)$$ with S the price of the underlying, r the continuously compounded risk free rate and q the continuously compounded dividend yield. The curvature function $$\phi(\theta)$$ is the power law of Gatheral and Jacquier:

$$
\phi(\theta) = \frac{\eta}{\theta^{\gamma} \cdot (1 + \theta)^{1 - \gamma}}
$$

$$
w(k, \theta_{t}) = \frac{\theta_{t}}{2} \cdot \left(1 + \rho \cdot \phi(\theta_{t}) \cdot k + \sqrt{(\phi(\theta_{t}) \cdot k + \rho)^{2} + 1 - \rho^{2}}\right)
$$

$$
\text{Implied Volatility} = \sqrt{\frac{w(k, \theta_{t})}{t}}
$$

Where $$\rho$$ between -1 and 1 sets the skew of every slice, $$\eta$$ the curvature of the smile and $$\gamma$$ how that curvature falls as the at-the-money variance grows with the expiry. The fit takes $$\theta_{t}$$ from each expiry's at-the-money total variance and keeps $$\eta \cdot \left(1 + \left\lvert \rho\right\rvert\right) \leq 2$$ with 0 < gamma <= 1/2, which keeps every slice free of butterfly arbitrage and the surface free of calendar-spread arbitrage when $$\theta_{t}$$ rises with the expiry. With three parameters for the whole surface it follows each smile less closely than the Stochastic Volatility Inspired Parametrization.

The gaps between the SSVI and SVI smiles are largest where a smile takes a shape the common form cannot. The advantage of SSVI is that all expiries sit on one surface, so the at-the-money total variance has to rise with the expiry to keep the surface free of calendar-spread arbitrage, and that rise is the first thing to check.

The SABR Model (Hagan, Kumar, Lesniewski and Woodward, 2002), short for stochastic alpha, beta, rho, lets the forward price follow a process whose volatility is itself random and correlated with it. Hagan et al. expand the implied volatility of a European option in the time to expiration, which gives a closed formula for the smile of one expiry. Unlike local volatility it moves the smile in the same direction as the forward.

The formula for the SABR Model gives the implied volatility $$\sigma(K)$$ at the strike price K from the forward price F, $$F = S \cdot \exp\left((r - q) \cdot T\right)$$ with S the price of the underlying, r the continuously compounded risk free rate, q the continuously compounded dividend yield and T the time to expiration in years:

$$
D = 1 + \frac{(1 - \beta)^{2}}{24} \cdot \ln\left(\frac{F}{K}\right)^{2} + \frac{(1 - \beta)^{4}}{1920} \cdot \ln\left(\frac{F}{K}\right)^{4}
$$

$$
z = \frac{\nu}{\alpha} \cdot (F \cdot K)^{(1 - \beta)/2} \cdot \ln\left(\frac{F}{K}\right)
$$

$$
x(z) = \ln\left(\frac{\sqrt{1 - 2 \cdot \rho \cdot z + z^{2}} + z - \rho}{1 - \rho}\right)
$$

$$
I = \frac{\frac{(1 - \beta)^{2}}{24} \cdot \alpha^{2}}{(F \cdot K)^{1 - \beta}} + \frac{\rho \cdot \beta \cdot \nu \cdot \alpha}{4 \cdot (F \cdot K)^{(1 - \beta)/2}} + \frac{2 - 3 \cdot \rho^{2}}{24} \cdot \nu^{2}
$$

$$
\sigma(K) = \frac{\alpha}{(F \cdot K)^{(1 - \beta)/2} \cdot D} \cdot \left(\frac{z}{x(z)}\right) \cdot (1 + I \cdot T)
$$

Where $$\alpha$$ is the initial volatility of the forward, $$\beta$$ between 0 and 1 the elasticity that sets the backbone (how the at-the-money volatility moves with the forward, 1 for a lognormal forward), $$\rho$$ the correlation between the forward and its volatility, which sets the skew, and $$\nu$$ the volatility of the volatility, which sets the curvature of the wings. At the money $$\frac{z}{x(z)}$$ equals 1. The fit fixes beta, sets $$\alpha$$ so that the smile passes through the at-the-money volatility (West, 2005) and fits $$\rho$$ and $$\nu$$ per expiry. The expansion is accurate near the money and for short expirations; far in the wings and for long expirations it can imply a negative density, which is butterfly arbitrage.

The surface is the fitted smile rather than the quotes: the model's implied volatility is smooth by construction, so a gap to a market quote points to noise in that quote or to a poor fit at that strike. Check the residuals in the wings first, where the expansion is least accurate.

**Also known as:**

- Stochastic Volatility Inspired Parametrization: SVI, raw SVI, SVI surface
- Surface SVI Parametrization: SSVI, SSVI surface
- SABR Model: SABR, SABR smile, SABR volatility, Hagan formula

**References:**

- paper | Stochastic Volatility Inspired Parametrization: Gatheral, J. (2004). "A Parsimonious Arbitrage-Free Implied Volatility Parameterization with Application to the Valuation of Volatility Derivatives." Global Derivatives & Risk Management, Madrid.
- paper | Stochastic Volatility Inspired Parametrization, Surface SVI Parametrization: Gatheral, J. and Jacquier, A. (2014). "Arbitrage-Free SVI Volatility Surfaces." Quantitative Finance, 14(1), 59-71.
- paper | Stochastic Volatility Inspired Parametrization: Lee, R.W. (2004). "The Moment Formula for Implied Volatility at Extreme Strikes." Mathematical Finance, 14(3), 469-480.
- paper | SABR Model: Hagan, P.S., Kumar, D., Lesniewski, A.S. and Woodward, D.E. (2002). "Managing Smile Risk." Wilmott Magazine, September, 84-108.
- paper | SABR Model: West, G. (2005). "Calibration of the SABR Model in Illiquid Markets." Applied Mathematical Finance, 12(4), 371-385.
- library | Referenced against QuantLib's [sabrVolatility](https://github.com/lballabio/QuantLib/blob/v1.44/ql/termstructures/volatility/sabr.cpp#L163){:target="_blank"} (SABR Model)
- library | Referenced against FinancePy's [volatility_fns.g](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/volatility_fns.py#L247){:target="_blank"} (Stochastic Volatility Inspired Parametrization, Surface SVI Parametrization)
- library | Shares similar logic as QuantLib's [SABRInterpolation](https://www.quantlib.org/reference/class_quant_lib_1_1_s_a_b_r_interpolation.html){:target="_blank"} (SABR Model)
- library | Shares similar logic as FinancePy's [SABR](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/sabr.py#L157){:target="_blank"} (SABR Model)
- library | Shares similar logic as rateslib's [IRSabrSmile](https://rateslib.com/py/en/2.7.x/api/rateslib.volatility.IRSabrSmile.html){:target="_blank"} (SABR Model)
- library | Shares similar logic as FinancePy's [volatility_fns.ssvi](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/volatility_fns.py#L148){:target="_blank"} (Surface SVI Parametrization)

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiration dates to
fit the surface over. Defaults to None, meaning the first
`number_of_expirations` expiration dates at least one calendar day away
(those every ticker lists, if they share any).
- <u>put_option (bool, optional):</u> Whether to use put options instead of call
options. Defaults to False.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded
rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividends projected to be paid before the expiration date (see `get_implied_dividends`) as
the continuous yield that is worth as much. A given value is used as a continuous yield.
- <u>number_of_expirations (int, optional):</u> The number of near-term
expiration dates to fit when `expiration_dates` is not given.
Defaults to 6.
- <u>outlier_threshold (float, optional):</u> The number of median absolute
deviations from the median implied volatility beyond which a quote
is treated as an outlier and dropped before fitting. Defaults to
5.0.
- <u>method (str, optional):</u> The smile model. Options are: "svi" (Stochastic Volatility Inspired
Parametrization, raw SVI per expiry), "ssvi" (Surface SVI Parametrization, across the expiries),
"sabr" (SABR Model, per expiry). Defaults to "svi".
- <u>sabr_beta (float, optional):</u> The SABR elasticity β between 0 and 1, only used
for the SABR method: 1 is a lognormal backbone, the usual choice for equities.
Defaults to 1.0.
- <u>show_parameters (bool, optional):</u> Whether to return the fitted parameters per
ticker and expiration date instead of the surface. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The fitted implied volatility, indexed by (ticker, strike price),
with one column per expiration date, NaN where a given strike wasn't part of
that expiry's calibration. With show_parameters, the time to expiration (in
years), the forward price and the fitted parameters (a, b, rho, m and sigma for
SVI; theta, rho, eta and gamma for SSVI; alpha, beta, rho and nu for SABR),
indexed by (ticker, expiration date).

**Notes:**

- Before fitting, strikes whose market-implied volatility (see `get_implied_volatility`) is a statistical
outlier relative to its neighbors, a common symptom of a stale or illiquid quote, are dropped with a
median-absolute-deviation filter, since a single bad quote can otherwise dominate the least-squares fit of
that expiry. Every fit is bounded and runs from a fixed grid of starting points, so the same quotes always give
the same surface.
- The option chains, the price of the underlying quoted with them and the time to expiration (to 16:00 New
York time on the expiration date) are live, while the risk free rate and the dividends come from the
historical data; a warning is logged when that date lies more than five days before today. The risk free
rate is converted to continuous compounding, as is the yield of the dividends projected before each expiry.
- The Surface SVI Parametrization needs the at-the-money total variance of each expiry, so an expiry whose
quotes do not straddle the forward price is left out.
- The SABR Model uses the expansion of Hagan et al. with beta set by `sabr_beta` and $$\alpha$$ the smallest
positive root of the cubic of West (2005), see `sabr_model.get_sabr_alpha`. D, z, $$x(z)$$ and I are as in
`sabr_model.get_sabr_volatility`.
- For the Stochastic Volatility Inspired and Surface SVI Parametrizations a warning is logged (not raised) if
the fitted surface has calendar-spread arbitrage, total implied variance decreasing with time to expiration at
some log-moneyness, or butterfly arbitrage, $$g(k) < 0$$ for some slice (see
`svi_model.check_butterfly_arbitrage`). These reflect inconsistent market quotes or a slice the Stochastic
Volatility Inspired Parametrization cannot fit without arbitrage, and are only checked, not corrected; the Surface
SVI Parametrization avoids the butterfly arbitrage by construction.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["JPM"], api_key="FINANCIAL_MODELING_PREP_KEY")

volatility_surface = toolkit.options.get_volatility_surface(number_of_expirations=4)

volatility_surface.loc["JPM"]
```

Which returns:

|   Strike Price |   2026-11-27 |   2026-12-04 |   2026-12-11 |   2026-12-18 |
|---------------:|-------------:|-------------:|-------------:|-------------:|
|          160   |              |              |              |       1.7956 |
|          190   |              |              |              |       1.5848 |
|          210   |              |              |              |       1.448  |
|          220   |              |              |              |       1.3798 |
|          235   |              |              |              |       1.2768 |
|          240   |              |              |              |       1.2422 |
|          245   |              |              |              |       1.2073 |
|          250   |              |              |              |       1.1721 |
|          255   |              |              |              |       1.1365 |
|          260   |              |              |              |       1.1005 |
|          265   |       0.9504 |              |              |              |
|          270   |              |              |              |       1.0269 |
|          275   |              |              |              |       0.9892 |
|          280   |              |              |              |       0.9507 |
|          285   |       0.8015 |              |              |       0.9113 |
|          287.5 |       0.7829 |              |              |              |
|          290   |       0.7643 |              |              |       0.8708 |
|          292.5 |       0.7459 |              |              |              |
|          295   |       0.7274 |              |              |       0.8291 |
|          297.5 |       0.7091 |              |              |              |
|          300   |       0.6909 |              |              |       0.786  |
|          302.5 |              |       0.4209 |              |              |
|          305   |       0.6549 |       0.4109 |              |       0.7411 |
|          307.5 |       0.6372 |              |              |              |
|          310   |       0.6198 |       0.3907 |       0.3787 |       0.6941 |
|          312.5 |       0.6027 |       0.3804 |              |              |
|          315   |       0.5859 |       0.3701 |       0.3506 |       0.6445 |
|          317.5 |       0.5697 |       0.3598 |              |              |
|          320   |       0.5539 |       0.3494 |       0.3262 |       0.5917 |
|          322.5 |       0.5388 |       0.3391 |              |              |
|          325   |       0.5245 |       0.3291 |       0.3061 |       0.5346 |
|          327.5 |       0.5111 |       0.3194 |              |              |
|          330   |       0.4987 |       0.3104 |       0.2908 |       0.4717 |
|          332.5 |       0.4876 |       0.3025 |              |              |
|          335   |       0.4778 |       0.2966 |       0.2806 |       0.4002 |
|          337.5 |       0.4697 |              |              |              |
|          340   |       0.4634 |       0.2938 |       0.2758 |       0.3143 |
|          342.5 |       0.4592 |       0.2983 |              |              |
|          345   |       0.4573 |       0.3062 |       0.2762 |       0.1955 |
|          347.5 |       0.4579 |       0.3166 |              |              |
|          350   |       0.4613 |       0.3285 |       0.2816 |       0.1748 |
|          352.5 |       0.4676 |              |              |              |
|          355   |       0.477  |       0.3543 |       0.2913 |       0.2102 |
|          357.5 |       0.4897 |              |              |              |
|          360   |       0.5056 |       0.3802 |       0.3047 |       0.2399 |
|          362.5 |       0.5251 |              |              |              |
|          365   |       0.548  |       0.4052 |       0.321  |       0.2661 |
|          367.5 |       0.5745 |       0.4173 |              |              |
|          370   |       0.6047 |       0.429  |       0.3397 |       0.2895 |
|          375   |       0.6765 |       0.4516 |       0.3601 |       0.311  |
|          380   |       0.7646 |       0.4731 |       0.3819 |       0.3308 |
|          385   |       0.8712 |              |       0.4046 |       0.3492 |
|          390   |       0.9999 |              |              |       0.3665 |
|          395   |       1.1562 |              |              |       0.3828 |
|          400   |              |       0.5492 |              |       0.3982 |
|          405   |              |              |              |       0.4129 |
|          410   |              |              |              |       0.4269 |
|          415   |              |              |              |       0.4403 |
|          420   |              |              |              |       0.4532 |
|          425   |              |              |              |       0.4655 |
|          430   |              |              |              |       0.4774 |
|          435   |              |              |              |       0.4889 |
|          440   |              |              |              |       0.4999 |
|          445   |              |              |              |       0.5107 |
|          450   |              |              |              |       0.521  |
|          455   |              |              |              |       0.5311 |
|          460   |              |              |              |       0.5409 |
|          465   |              |              |              |       0.5504 |
|          470   |              |              |              |       0.5596 |
|          480   |              |              |              |       0.5774 |
|          490   |              |              |              |       0.5942 |

---

## get_local_volatility_surface
Calculate the Dupire (1994) local volatility surface: the volatility of the stock at each price and time that reproduces the SVI or SSVI implied volatility surface fitted to the option chains.

The Dupire Local Volatility (Dupire, 1994) is the volatility, as a function of the price of the underlying and the time, of the only diffusion of the stock price that reprices every European option of an implied volatility surface. Dupire showed that the prices of European options at all strikes and expirations determine that function.

Where the implied volatility at a strike is an average of the volatility along the paths to expiration, the local volatility is the instantaneous volatility the market prices for the moment the underlying stands at the strike K at the time T. It is the input of local volatility models, which price path-dependent options consistently with the smile, and it shows the skew more steeply than the implied volatility, about twice as steep near the money. The surface it starts from is either the Stochastic Volatility Inspired Parametrization, fitted per expiry, or the Surface SVI Parametrization, fitted to all expiries at once; the formula is the same for both.

The formula for the Dupire Local Volatility writes the Dupire equation in the total implied variance $$w(k, T)$$, the implied volatility squared times the time to expiration T in years, at the log-moneyness $$k = \ln\left(\frac{K}{F_{T}}\right)$$, with $$F_{T}$$ the forward price of the expiry, $$F_{T} = S \cdot \exp\left((r - q) \cdot T\right)$$ with S the price of the underlying, r the continuously compounded risk free rate and q the continuously compounded dividend yield. With $$w_{k}$$ and $$w_{\text{kk}}$$ the first and second derivative of w in k, the function $$g(k)$$ measures how convex the option prices are in the strike:

$$
g(k) = 1 - \frac{k}{w} \cdot w_{k} + \frac{1}{4} \cdot \left(-\frac{1}{4} - \frac{1}{w} + \frac{k^{2}}{w^{2}}\right) \cdot w_{k}^{2} + \frac{1}{2} \cdot w_{\text{kk}}
$$

The local variance is the derivative $$w_{T}$$ of the total variance in T, at a fixed log-moneyness, divided by g:

$$
\sigma_{\text{Loc}}(k, T)^{2} = \frac{w_{T}(k, T)}{g(k)}
$$

The local volatility exists where $$g(k) > 0$$, no butterfly arbitrage, and $$w_{T} \geq 0$$, no calendar-spread arbitrage. A local volatility that falls as the strike rises is the skew of the implied volatility in local form. As the local volatility depends on derivatives of the fitted surface, it is sensitive to the fit, and the more so in the wings and between expiries far apart.

**Also known as:** Dupire local volatility, local vol surface.

**References:**

- paper | Dupire Local Volatility: Dupire, B. (1994). "Pricing with a Smile." Risk, 7(1), 18-20.
- paper | Dupire Local Volatility: Gatheral, J. (2006). "The Volatility Surface: A Practitioner's Guide." Wiley, equation 1.10.
- paper | Dupire Local Volatility: Gatheral, J. and Jacquier, A. (2014). "Arbitrage-Free SVI Volatility Surfaces." Quantitative Finance, 14(1), 59-71.
- library | Referenced against QuantLib's [LocalVolSurface](https://www.quantlib.org/reference/class_quant_lib_1_1_local_vol_surface.html){:target="_blank"}
- library | Referenced against FinancePy's [volatility_fns.ssvi_local_varg](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/volatility_fns.py#L318){:target="_blank"}

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiration dates to build the
surface over, at least two. Defaults to None, meaning the first
`number_of_expirations` expiration dates at least one calendar day away (those
every ticker lists, if they share any).
- <u>put_option (bool, optional):</u> Whether to fit the implied volatility of the put
options instead of the call options. Defaults to False.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded
rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividends projected to be paid before the expiration date (see `get_implied_dividends`) as
the continuous yield that is worth as much. A given value is used as a continuous yield.
- <u>number_of_expirations (int, optional):</u> The number of near-term expiration dates
when `expiration_dates` is not given. Defaults to 6.
- <u>outlier_threshold (float, optional):</u> The number of median absolute deviations
from the median implied volatility beyond which a quote is treated as an
outlier and dropped before fitting. Defaults to 5.0.
- <u>method (str, optional):</u> The implied volatility surface to start from. Options are: "svi"
(Stochastic Volatility Inspired Parametrization, raw SVI per expiry), "ssvi" (Surface SVI
Parametrization, across the expiries). Defaults to "svi".
- <u>strike_price_range (float, optional):</u> The range of strikes, as a fraction of the
price of the underlying in each direction. Defaults to 0.25, from 75% to 125%.
- <u>number_of_strikes (int, optional):</u> The number of strikes in the grid. Defaults to
11.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit (4 unless set
otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The local volatility, indexed by (ticker, strike price), with one
column per expiration date; NaN where the fitted surface has arbitrage.

**Notes:**

- The implied volatility surface is fitted as in `get_volatility_surface`. The derivatives in k are analytic per
slice and $$w_{T}$$ is taken at fixed k by finite differences between the expiries (three-point for unequal spacing
at the inner expiries, one-sided at the first and the last), so the surface needs at least two expiries.
- The local volatility is NaN where $$g(k) \leq 0$$ or $$w_{T} < 0$$, which the Surface SVI Parametrization avoids by
construction where the at-the-money variance rises with the expiry.
- The strikes are an evenly spaced grid around the price of the underlying quoted with the chains, from
(1 - `strike_price_range`) to (1 + `strike_price_range`) times it, the same for every expiry, and every expiry
has its own forward price, so the same strike is another log-moneyness at each expiry.
- The risk free rate is converted to continuous compounding, as is the yield of the dividends projected before
each expiry.
- Related measures: `get_volatility_surface`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["JPM"], api_key="FINANCIAL_MODELING_PREP_KEY")

local_volatility = toolkit.options.get_local_volatility_surface(
    method="ssvi", number_of_expirations=4
)

local_volatility.loc["JPM"]
```

Which returns:

|   Strike Price |   2026-11-27 |   2026-12-04 |   2026-12-11 |   2026-12-18 |
|---------------:|-------------:|-------------:|-------------:|-------------:|
|         232.9  |       1.1416 |       1.182  |       0.9117 |       0.4401 |
|         248.42 |       1.0243 |       1.0581 |       0.8129 |       0.3938 |
|         263.95 |       0.8972 |       0.922  |       0.7033 |       0.3424 |
|         279.48 |       0.7504 |       0.7622 |       0.5753 |       0.2822 |
|         295    |       0.5552 |       0.5563 |       0.421  |       0.2093 |
|         310.53 |       0.2814 |       0.3193 |       0.2673 |       0.1359 |
|         326.06 |       0.3109 |       0.3004 |       0.2297 |       0.1165 |
|         341.58 |       0.4285 |       0.4135 |       0.2958 |       0.1467 |
|         357.11 |       0.5112 |       0.5059 |       0.3678 |       0.1803 |
|         372.64 |       0.5768 |       0.5786 |       0.4277 |       0.2083 |
|         388.16 |       0.6323 |       0.6391 |       0.4775 |       0.2316 |

---

## get_risk_neutral_density
Calculate the market-implied risk-neutral probability density of the underlying's price at expiration: how likely the market prices each price at expiration, via the Breeden-Litzenberger (1978) theorem, applied to a volatility smile calibrated to real market option prices rather than a single flat assumed volatility.

The risk-neutral density is the probability distribution of the underlying's price at expiration that option prices imply. Breeden and Litzenberger (1978) showed that it is the second derivative of the call price with respect to the strike, grown at the risk-free rate, so it can be read from the prices of calls across strikes. It shows how likely the market prices each outcome, including the skew and fat tails that a lognormal distribution leaves out.

The density is only as good as the smile it starts from. With one flat volatility at every strike the second derivative can only ever recover a lognormal density, regardless of what the real market smile looks like, so it would not show the density the market implies. The density therefore starts from a raw SVI curve (Gatheral, 2004) calibrated to the actual market smile.

The formula for the risk-neutral density is as follows:

$$
f(K) = \exp\left(r \cdot t\right) \cdot C_{\text{KK}}(K)
$$

$$
C_{\text{KK}}(K) = \frac{C(K - h) - 2 \cdot C(K) + C(K + h)}{h^{2}}
$$

Where $$C(K)$$ is the Black-Scholes call price at strike K, using the SVI-smoothed implied volatility at that strike, r is the continuously compounded risk-free rate and t is the time to expiration in years. $$C_{\text{KK}}$$ is the second derivative of the call price in the strike, approximated numerically by the three-point central difference on a fine, evenly-spaced strike grid with spacing h, since the smile only gives implied volatility at a sparse set of traded strikes.

A density that goes negative at some strike indicates a butterfly-arbitrage violation (the call price is not convex in the strike) in the underlying market quotes or the SVI fit, which a well-calibrated, liquid smile should not produce.

**Also known as:** Breeden-Litzenberger, implied risk-neutral distribution.

**References:**

- paper | Breeden, D.T. and Litzenberger, R.H. (1978). "Prices of State-Contingent Claims Implicit in Option Prices." The Journal of Business, 51(4), 621-651.
- paper | Gatheral, J. (2004). "A Parsimonious Arbitrage-Free Implied Volatility Parameterization with Application to the Valuation of Volatility Derivatives." Global Derivatives & Risk Management, Madrid.
- source | Yahoo Finance, [option chains](https://finance.yahoo.com/quote/AAPL/options/){:target="_blank"} (options)

**Args:**

- <u>expiration_date (str &#124; None, optional):</u> The expiration date to use.
Defaults to None which means it will use the first available
expiration date.
- <u>put_option (bool, optional):</u> Whether to use put options instead of call
options. Defaults to False.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded
rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividends projected to be paid before the expiration date (see `get_implied_dividends`) as
the continuous yield that is worth as much. A given value is used as a continuous yield.
- <u>strike_price_range (float, optional):</u> The range of strikes to evaluate
the density over, as a fraction of the forward price in each
direction. Defaults to 0.5, i.e. from 50% to 150% of the forward
price.
- <u>number_of_strikes (int, optional):</u> The number of strikes in the
evaluation grid, at least 3. Defaults to 200.
- <u>outlier_threshold (float, optional):</u> The number of median absolute
deviations from the median implied volatility beyond which a quote
is treated as an outlier and dropped before fitting. Defaults to
5.0.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If no implied volatility could be determined for the given
expiration date.

**Returns:**

pd.DataFrame: The risk-neutral probability density, indexed by strike
price, with one column per ticker.

**Notes:**

- The first and last grid points have no neighbour on one side and are left out.
- The option chains, the price of the underlying quoted with them and the time to expiration (to 16:00 New
York time on the expiration date) are live, while the risk free rate and the dividends come from the
historical data; a warning is logged when that date lies more than five days before today.
- A warning is logged (not raised) for any ticker whose density goes negative at some strike.
- Related measures: `get_implied_volatility`, `get_volatility_surface`, `get_partial_derivative`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

toolkit.options.get_risk_neutral_density(strike_price_range=0.1, number_of_strikes=81)
```

Which returns:

|   Strike Price |    SPY |
|---------------:|-------:|
|        667.867 | 0      |
|        669.717 | 0      |
|        671.567 | 0      |
|        673.417 | 0      |
|        675.267 | 0      |
|        677.117 | 0.0001 |
|        678.968 | 0.0001 |
|        680.818 | 0.0001 |
|        682.668 | 0.0001 |
|        684.518 | 0.0001 |
|        686.368 | 0.0001 |
|        688.218 | 0.0001 |
|        690.068 | 0.0001 |
|        691.918 | 0.0002 |
|        693.768 | 0.0002 |
|        695.618 | 0.0002 |
|        697.468 | 0.0003 |
|        699.318 | 0.0003 |
|        701.168 | 0.0004 |
|        703.018 | 0.0004 |
|        704.868 | 0.0005 |
|        706.718 | 0.0006 |
|        708.568 | 0.0008 |
|        710.418 | 0.001  |
|        712.268 | 0.0012 |
|        714.118 | 0.0015 |
|        715.968 | 0.002  |
|        717.819 | 0.0025 |
|        719.669 | 0.0033 |
|        721.519 | 0.0043 |
|        723.369 | 0.0056 |
|        725.219 | 0.0075 |
|        727.069 | 0.01   |
|        728.919 | 0.0133 |
|        730.769 | 0.0177 |
|        732.619 | 0.0233 |
|        734.469 | 0.0302 |
|        736.319 | 0.0378 |
|        738.169 | 0.0455 |
|        740.019 | 0.0518 |
|        741.869 | 0.0549 |
|        743.719 | 0.0537 |
|        745.569 | 0.0479 |
|        747.419 | 0.0389 |
|        749.269 | 0.0289 |
|        751.119 | 0.0198 |
|        752.969 | 0.0127 |
|        754.82  | 0.0078 |
|        756.67  | 0.0046 |
|        758.52  | 0.0028 |
|        760.37  | 0.0016 |
|        762.22  | 0.001  |
|        764.07  | 0.0006 |
|        765.92  | 0.0004 |
|        767.77  | 0.0003 |
|        769.62  | 0.0002 |
|        771.47  | 0.0001 |
|        773.32  | 0.0001 |
|        775.17  | 0.0001 |
|        777.02  | 0      |
|        778.87  | 0      |
|        780.72  | 0      |
|        782.57  | 0      |
|        784.42  | 0      |
|        786.27  | 0      |
|        788.12  | 0      |
|        789.97  | 0      |
|        791.82  | 0      |
|        793.671 | 0      |
|        795.521 | 0      |
|        797.371 | 0      |
|        799.221 | 0      |
|        801.071 | 0      |
|        802.921 | 0      |
|        804.771 | 0      |
|        806.621 | 0      |
|        808.471 | 0      |
|        810.321 | 0      |
|        812.171 | 0      |

---

## get_heston_parameters
Calibrate the Heston (1993) stochastic volatility model to each ticker's option chain: the one set of parameters per ticker that reproduces the market's implied volatility across the term structure, from about a month to a year and a half, at once.

The Heston (1993) model is a stochastic volatility model: the variance of the stock follows a mean-reverting square-root process correlated with the stock. The stock S drifts at $$r - q$$ with the volatility $$\sqrt{v}$$, and its variance v reverts to $$\theta$$ at the speed $$\kappa$$ with the volatility $$\sigma \cdot \sqrt{v}$$, the two driven by Brownian motions with the correlation $$\rho$$. With one set of parameters it produces both the smile and the term structure of implied volatility, and calibrating it means finding the parameters at which its prices match the market's.

Its five parameters read directly: $$\sqrt{v_{0}}$$ is today's volatility, $$\sqrt{\theta}$$ the volatility the market expects in the long run, $$\kappa$$ how fast it gets there (a half-life of $$\frac{\ln\left(2\right)}{\kappa}$$ years), $$\sigma$$ the volatility of the variance (the curvature of the smile) and $$\rho$$ the correlation of the stock with its variance (the skew: negative when the variance rises as the stock falls).

The fit uses expirations far apart, so that κ and θ, which describe how the variance moves across the term structure, are pinned down. Each expiration contributes its out-of-the-money quotes: the puts below the forward price and the calls above it. An in-the-money option is mostly its exercise value, so its implied volatility is dominated by the bid-ask spread. The parameters minimize the vega-weighted price errors, to first order the errors in implied volatility, with a soft-l1 loss so that a few stale quotes cannot dominate.

The formula for the Heston calibration is as follows:

$$
\phi(u) = \exp\left(C + D \cdot v_{0}\right)
$$

$$
\text{Call} = S \cdot \exp\left(-q \cdot T\right) - \frac{\sqrt{F \cdot K} \cdot \exp\left(-r \cdot T\right)}{\pi} \cdot \text{Integral}\left(0, \infty, \frac{\text{Re}\left(\exp\left(i \cdot u \cdot \ln\left(\frac{F}{K}\right)\right) \cdot \phi\left(u - \frac{i}{2}\right)\right)}{u^{2} + \frac{1}{4}}\right)
$$

$$
\text{Loss} = \sum_{i=1}^{n} \text{Soft Loss}\left(\frac{\text{Call}_{\text{Heston}}(K_{i}, T_{i}) - \text{Call}_{\text{BS}}(K_{i}, T_{i}, \sigma_{i})}{\text{Vega}_{\text{BS}}(K_{i}, T_{i}, \sigma_{i})}\right)
$$

$$
\text{Feller Ratio} = \frac{2 \cdot \kappa \cdot \theta}{\sigma^{2}}
$$

Where $$\phi(u)$$ is the characteristic function of $$\ln\left(\frac{S_{T}}{F}\right)$$ in the form of Albrecher et al. (2007), Re the real part, i the imaginary unit, Integral(0, Infinity, f) the integral of f over u from 0 to infinity and Soft Loss the soft-l1 loss. S is the price of the underlying, K the strike, F the forward price, r the continuously compounded risk-free rate, q the continuously compounded dividend yield, T the time to expiration in years and $$\sigma_{i}$$ the market implied volatility of quote i (a put and a call of the same strike have the same implied volatility error, as both models satisfy put-call parity).

A Feller ratio of 1 or more keeps the variance above zero. It is reported rather than imposed: a steep skew asks for a high σ, which can break it.

**Also known as:** Heston calibration, Heston model fit.

**References:**

- paper | Heston, S. L. (1993). "A Closed-Form Solution for Options with Stochastic Volatility with Applications to Bond and Currency Options." The Review of Financial Studies, 6(2), 327-343.
- paper | Gatheral, J. (2006). "The Volatility Surface: A Practitioner's Guide." Wiley.
- paper | Albrecher, H., Mayer, P., Schoutens, W. and Tistaert, J. (2007). "The Little Heston Trap." Wilmott Magazine.
- paper | Fang, F. and Oosterlee, C. W. (2008). "A Novel Pricing Method for European Options Based on Fourier-Cosine Series Expansions." SIAM Journal on Scientific Computing, 31(2), 826-848.
- library | Referenced against QuantLib's [HestonModelHelper](https://www.quantlib.org/reference/class_quant_lib_1_1_heston_model_helper.html){:target="_blank"}
- library | Referenced against QuantLib's [AnalyticHestonEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_analytic_heston_engine.html){:target="_blank"}
- library | Shares similar logic as QuantLib's [COSHestonEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_c_o_s_heston_engine.html){:target="_blank"}

**Args:**

- <u>expiration_dates (list[str] &#124; None, optional):</u> The expiration dates to fit over, used
as given (also those under 14 days). Defaults to None, which picks them with
expiration_months.
- <u>expiration_months (list[float] &#124; None, optional):</u> The times to expiration, in months,
whose nearest listed expiration (at least 14 days away, among each ticker's own
dates) is fitted; an expiration nearest to several of them is fitted once. Defaults to None, which uses 1, 2, 3, 6, 9, 12 and 18 months.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the calculation. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded
rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None, which
uses the dividends projected to be paid before the expiration date (see `get_implied_dividends`) as
the continuous yield that is worth as much. A given value is used as a continuous yield.
- <u>outlier_threshold (float, optional):</u> The number of median absolute deviations from the
median implied volatility of an expiration beyond which a quote is dropped before
fitting. Defaults to 5.0.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker, v0, kappa, theta, sigma and rho, the Feller Ratio, the RMSE
in implied volatility, the number of quotes and the number of expirations fitted, and
At Bound, the parameters that end at a bound of the search (empty when none does).

**Raises:**

ValueError: If no ticker lists an expiration 14 days or more away.

**Notes:**

- Heston is calibrated across the term structure because its parameters describe it: with one expiration,
or several within a few weeks, κ and θ are hardly identified separately and κ and σ run to their bounds.
The expirations under 14 days are left out by default: their smiles are dominated by jump risk (earnings
and other events) and by the bid-ask spread, which a diffusion like Heston cannot produce without an
implausibly fast mean reversion and volatile variance.
- The At Bound column names the parameters that end at a bound of the search (v0 and θ from 0.0001 to 4, κ
from 0.001 to 20, a half-life of under two weeks at 20, σ from 0.01 to 5 and ρ from -0.999 to 0.999), and
a warning is logged with it. A parameter at its bound is a sign that the quotes ask for more than the model
has, such as jumps or a humped term structure, and the other parameters then compensate for it, so they
are less meaningful.
- Even within the bounds κ and σ trade off: a faster mean reversion with a more volatile variance gives
much the same smile, so on a real surface the fit is flat along that direction and two similar smiles can
give a quite different κ. The long-run level θ, the Feller ratio and the at-the-money term structure are
far better determined than κ and σ separately.
- Listed options on single stocks are American; the fit treats their implied volatility as European, as
`get_volatility_surface` does. The Heston prices themselves are available as `heston_model.get_heston_price`.
- By default the fit uses the listed expiration nearest to each of 1, 2, 3, 6, 9, 12 and 18 months
(`expiration_months`), leaving out those less than 14 calendar days away. The implied volatility of each
side (see `get_implied_volatility`) is cleaned of outliers with the same median-absolute-deviation filter as
`get_volatility_surface`.
- Quotes whose vega is below 5% of the at-the-money vega of their expiration are left out. The fit is a
bounded least squares from two fixed starting points (see `heston_model.get_heston_parameters`), with every
expiration priced by the COS method of Fang and Oosterlee (2008) with as many terms as the fitted
parameters need, so the same quotes always give the same parameters.
- S is the price of the underlying quoted with the nearest chain and T runs to 16:00 New York time on the
expiration date.
- The RMSE is the root mean squared difference between the implied volatility of the fitted Heston prices,
from a COS series converged to 1e-10 per unit of the strike, and the market's, over the quotes fitted.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL", "MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.options.get_heston_parameters()
```

Which returns:

| Ticker   |     v0 |   kappa |   theta |   sigma |     rho |   Feller Ratio |   RMSE |   Quotes |   Expirations | At Bound   |
|:---------|-------:|--------:|--------:|--------:|--------:|---------------:|-------:|---------:|--------------:|:-----------|
| AAPL     | 0.0611 |  6.2395 |  0.0974 |  1.5007 | -0.5683 |         0.5398 | 0.0196 |      364 |             7 |            |
| MSFT     | 0.1404 | 11.815  |  0.1373 |  2.5277 | -0.5619 |         0.5077 | 0.0277 |      375 |             7 |            |

---

## get_heston_nandi_model
Calculate European option prices in the GARCH model of Heston and Nandi (2000): what calls and puts on each ticker are worth when its variance follows a GARCH process with a leverage effect, with the GARCH parameters fitted on each ticker's own daily returns.

The Heston-Nandi model prices options on a stock whose variance changes from day to day. Where the Black-Scholes model takes one volatility for the whole life of the option, the Heston-Nandi model lets the daily variance follow a GARCH(1, 1) process with a leverage effect: it starts from the variance the GARCH filter forecasts for tomorrow, reverts to its long-run level at the speed the returns show, and rises more after a fall than after a rise. The prices therefore follow the current volatility regime of the stock and carry a skew, without any option prices as input. It is a GARCH option pricing model with a closed form.

The parameters are fitted by maximum likelihood on the daily log returns over the risk-free rate, so a past pricing date only uses what was known then. Under the risk-neutral measure the price of risk λ becomes -½ and the asymmetry γ becomes γ + λ + ½, and the price follows from the moment generating function of the log price by Fourier inversion.

The formula for the Heston-Nandi model is as follows:

$$
R_{t} - \frac{r_{t}}{252} = \lambda \cdot h_{t} + \sqrt{h_{t}} \cdot z_{t}
$$

$$
h_{t+1} = \omega + \beta \cdot h_{t} + \alpha \cdot \left(z_{t} - \gamma \cdot \sqrt{h_{t}}\right)^{2}
$$

$$
\mathbb{E}\left[S_{T}^{\phi}\right] = S^{\phi} \cdot \exp\left(A + B \cdot h\right)
$$

$$
\text{Call} = S \cdot \exp\left(-q \cdot T\right) - \frac{\sqrt{F \cdot K} \cdot \exp\left(-r \cdot T\right)}{\pi} \cdot \text{Integral}\left(0, \infty, \frac{\text{Re}\left(\exp\left(i \cdot u \cdot \ln\left(\frac{F}{K}\right)\right) \cdot \phi_{X}\left(u - \frac{i}{2}\right)\right)}{u^{2} + \frac{1}{4}}\right)
$$

Where $$R_{t}$$ is the daily log return, $$r_{t}$$ the risk-free rate of that day, $$h_{t}$$ the conditional variance, $$z_{t}$$ the standard normal shock, $$\omega$$, $$\alpha$$, $$\beta$$, $$\gamma$$ and $$\lambda$$ the fitted parameters, S the price on the pricing date, K the strike, h the variance forecast for the next trading day, r the continuously compounded risk-free rate, q the continuously compounded dividend yield, T the time to expiration in years, A and B the result of a backward recursion over the trading days, $$\phi_{X}$$ the characteristic function of $$\ln\left(\frac{S_{T}}{F}\right)$$ with F the forward price, Re the real part, i the imaginary unit and Integral(0, Infinity, f) the integral of f over u from 0 to infinity.

A gap between the Heston-Nandi and Black-Scholes prices at the same inputs comes from the variance path, and the skew across strikes shows the leverage effect. The parameters come only from the ticker's own daily returns, so a short history gives a less reliable fit than a long one.

**Also known as:** HN-GARCH, Heston-Nandi GARCH model.

**References:**

- paper | Heston, S.L. and Nandi, S. (2000). "A Closed-Form GARCH Option Valuation Model." The Review of Financial Studies, 13(3), 585-625.
- paper | Fang, F. and Oosterlee, C.W. (2008). "A Novel Pricing Method for European Options Based on Fourier-Cosine Series Expansions." SIAM Journal on Scientific Computing, 31(2), 826-848.

**Args:**

- <u>start_date (str &#124; None, optional):</u> The date whose price, rates and fitted variance the
values start from; the GARCH parameters are fitted on the returns up to it. A date
without prices (a weekend or a holiday) uses the last trading day before it. Defaults
to None, which uses the last date of the historical data.
- <u>put_option (bool, optional):</u> Whether to calculate the put option price. Defaults to False which means
it will calculate the call option price.
- <u>strike_price_range (float):</u> The percentage range to use for the strike prices, between 0 and 1. Defaults to 0.25 which
equals 25% and thus results in strike prices from 75 to 125 if the current stock price is 100.
- <u>strike_step_size (float):</u> The step size to use for the strike prices, above 0. Defaults to 5 which means that
the strike prices will be 75, 80, 85, ..., 120 and 125 if the current stock price is 100.
- <u>strike_price (float &#124; list[float] &#124; None, optional):</u> The strike price or strike prices to value, each above 0,
such as 250 or [240, 250, 260], instead of the range around the stock price (strike_price_range and
strike_step_size are then not used). Defaults to None, which uses the range.
- <u>expiration_time_range (int):</u> The number of days to use for the time to expiration: the columns are the
expirations 1 up to expiration_time_range - 1 calendar days after the start date, so at least 2. Defaults to 30,
which gives expirations of 1 to 29 days.
- <u>days_to_expiration (int &#124; list[int] &#124; None, optional):</u> The days to expiration to value, each a whole
number of at least 1, such as 60 or [30, 60, 90], instead of the range of expiration_time_range (which is
then not used). Defaults to None, which uses the range.
- <u>risk_free_rate (float, optional):</u> The risk free rate to use for the pricing. Defaults to None, which
uses the Toolkit's risk-free rate on the pricing date: the 10-year Treasury yield unless the Toolkit's
risk_free_rate parameter selects another rate, converted from its semi-annual bond-equivalent
quote to continuous compounding. A rate passed here is used as given, as a continuously compounded
rate. The excess returns of the fit always use the Toolkit's daily rate.
- <u>dividend_yield (float, optional):</u> The dividend yield to use for the calculation. Defaults to None,
which uses the dividend yield on the pricing date (the dividends of the 365 days up to it relative to
its close, as the continuously compounded ln(1 + q)). A given value is used as a continuous yield.
- <u>show_parameters (bool, optional):</u> Whether to return the fitted GARCH parameters per ticker instead of
the prices: omega, alpha, beta, gamma and lambda (daily), the persistence β + αγ², the annualized
long-run and next-day volatility (√(252 * variance)) and the log-likelihood. Defaults to False.
- <u>show_input_info (bool, optional):</u> Whether to show the input information. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None,
which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result across the
time to expiration columns for each ticker and strike price. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Heston-Nandi option values with the tickers and strike prices as the index and the
expiration dates as the columns, or with show_parameters the fitted parameters per ticker.

**Notes:**

- The parameters are fitted on the daily log returns of the Adj Close over the risk-free rate of the
historical data up to the pricing date (see `garch_option_model.get_heston_nandi_parameters`).
- S is the traded close on the pricing date, q is $$\ln\left(1 + \text{Dividend Yield}\right)$$ and T is the number of trading days
to expiration over 252. The trading days to an expiration are the weekdays after the pricing date up to and
including it, so an expiration on a weekend has the value of the Friday before it and one on the next
weekday is one GARCH step away.
- The prices are computed with the COS method of Fang and Oosterlee (2008), which agrees with the Fourier
integral within 1e-10 here and prices all strikes of an expiration at once.
- The prices are checked against a Monte Carlo simulation of the risk-neutral process and the Black-Scholes
price at α = β = 0.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

heston_nandi_put = toolkit.options.get_heston_nandi_model(
    put_option=True, strike_price_range=0.15, strike_step_size=10, expiration_time_range=91
)

heston_nandi_put.loc["AAPL", ["2026-01-30", "2026-03-01", "2026-03-31"]]
```

Which returns:

|   Strike Price |   2026-01-30 |   2026-03-01 |   2026-03-31 |
|---------------:|-------------:|-------------:|-------------:|
|            230 |       0.3272 |       1.3428 |       2.6223 |
|            240 |       0.7636 |       2.367  |       4.1069 |
|            250 |       1.6753 |       3.9993 |       6.216  |
|            260 |       3.4452 |       6.477  |       9.1009 |
|            270 |       6.6014 |      10.0485 |      12.8997 |
|            280 |      11.6765 |      14.9192 |      17.7135 |
|            290 |      18.8495 |      21.1766 |      23.5828 |
|            300 |      27.6358 |      28.7298 |      30.4716 |
|            310 |      37.2321 |      37.313  |      38.2669 |
|            320 |      47.1053 |      46.5792 |      46.7986 |

---

