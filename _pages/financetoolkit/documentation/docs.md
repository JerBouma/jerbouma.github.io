---
title: Documentation
seo_title: "Finance Toolkit Documentation: 1400+ Metrics in Python"
seo_title_suffix: false
excerpt: "The Finance Toolkit is a free and open-source Python library with 1400+ financial metrics. Every metric has its own page with the definition, the formula and an example."
description: "Documentation of the Finance Toolkit, a free Python library with 1400+ financial metrics. Every page has the definition, the formula and an example."
author_profile: false
permalink: /projects/financetoolkit/docs
classes: wide-sidebar
layout: single
redirect_from:
    - /docs
    - /financetoolkit/docs
    - /projects/financetoolkit/getting-started
    - /projects/financetoolkit/functional-toolkit
    - /projects/financetoolkit/docs/toolkit
sidebar:
    nav: "financetoolkit-docs"
---

The Finance Toolkit is my free and open-source Python library with 1400+ financial metrics, from [ratios](/projects/financetoolkit/docs/ratios) and [valuation models](/projects/financetoolkit/docs/models) to [risk](/projects/financetoolkit/docs/risk), [performance](/projects/financetoolkit/docs/performance), [technical indicators](/projects/financetoolkit/docs/technicals), [options](/projects/financetoolkit/docs/options) and [macroeconomic data](/projects/financetoolkit/docs/economics). Every metric has its own page here with the definition, the formula, how to read the result and an example in Python. Every formula is written out in the code as well, so you can always check how a number was calculated.

You can use it in two ways: in Python, or by asking questions in ChatGPT, Claude and other AI assistants through the [Finance Toolkit MCP](/projects/financetoolkit/mcp). The [Playground](/playground?server=ft) has saved answers to hundreds of questions, which shows what that looks like. This page covers the data itself: historical prices, financial statements, company profiles, analyst estimates and more, which every module builds on.

{% include ft-docs-start.html %}

{% include financetoolkit-getting-started/getting-started.md %}

## ratios
Give access to the Ratios module, the ratios that show the valuation, profitability, solvency, liquidity and efficiency of companies.

Financial ratios relate the figures of a company's financial statements to each other and to its share price, so companies of different sizes and over different years can be compared. The Ratios module calculates them from the financial statements and prices of the Toolkit, in five categories: efficiency, liquidity, profitability, solvency and valuation.

Well-known examples are the Current Ratio, Debt to Equity Ratio, Return on Assets (ROA), Return on Equity (ROE), Return on Invested Capital (ROIC), Return on Capital Employed (ROCE), Price to Earnings Ratio (P/E), Price to Book Ratio (P/B), Price to Sales Ratio (P/S), Price to Cash Flow Ratio (P/CF), Price to Free Cash Flow Ratio (P/FCF), Dividend Yield and Dividend Payout Ratio. Custom ratios can be defined next to them.

More information is in the [Ratios documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/ratios){:target="_blank"}.


```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

profitability_ratios = toolkit.ratios.collect_profitability_ratios()

profitability_ratios.loc['AAPL']
```

Which returns:

|                                             |    2021 |    2022 |    2023 |     2024 |     2025 |
|:--------------------------------------------|--------:|--------:|--------:|---------:|---------:|
| Gross Margin                                |  0.4178 |  0.4331 |  0.4413 |   0.4621 |   0.4691 |
| Operating Margin                            |  0.2978 |  0.3029 |  0.2982 |   0.3151 |   0.3197 |
| Net Profit Margin                           |  0.2588 |  0.2531 |  0.2531 |   0.2397 |   0.2692 |
| EBITDA Margin                               |  0.3287 |  0.331  |  0.3283 |   0.3444 |   0.3478 |
| Free Cash Flow Margin                       |  0.2541 |  0.2826 |  0.2598 |   0.2783 |   0.2373 |
| Interest Coverage Ratio                     | 41.1905 | 40.7496 | 29.062  |          |          |
| Income Before Tax Profit Margin             |  0.2985 |  0.302  |  0.2967 |   0.3158 |   0.3189 |
| Effective Tax Rate                          |  0.133  |  0.162  |  0.1472 |   0.2409 |   0.1561 |
| Return on Assets                            |  0.2806 |  0.2836 |  0.275  |   0.2613 |   0.3093 |
| Cash Return on Assets                       |  0.3083 |  0.3471 |  0.3134 |   0.3296 |   0.3079 |
| Return on Equity                            |  1.4744 |  1.7546 |  1.7195 |   1.5741 |   1.7142 |
| Return on Invested Capital                  |  0.4879 |  0.5229 |  0.528  |   0.5166 |   0.6201 |
| Return on Capital Employed                  |  0.4831 |  0.6009 |  0.5514 |   0.6534 |   0.6872 |
| Return on Tangible Assets                   |  0.2806 |  0.2836 |  0.275  |   0.2613 |   0.3093 |
| Income Quality Ratio                        |  1.0988 |  1.2239 |  1.1397 |   1.2616 |   0.9953 |
| Free Cash Flow to Operating Cash Flow Ratio |  0.8935 |  0.9123 |  0.9009 |   0.9201 |   0.8859 |
| Cash Tax Rate                               |  0.2324 |  0.1643 |  0.1642 |   0.2114 |   0.3267 |
| Tax Rate Divergence                         |  0.0994 |  0.0023 |  0.017  |  -0.0295 |   0.1706 |

---

## models
Give access to the Models module, the valuation and decomposition models of companies, such as DuPont and the discounted cash flow.

The Models module applies well-known financial models to the data of the Toolkit: valuation models such as the Discounted Cash Flow (DCF), the Gordon Growth Model and residual income, decompositions such as the DuPont analysis, distress and earnings quality scores such as the Altman Z-Score, the Piotroski Score and the Beneish M-Score, and measures of value creation such as the Economic Value Added.

More information is in the [Models documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/models){:target="_blank"}.


```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["TSLA", "AMZN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    quarterly=True,
    start_date='2022-12-31',
    end_date="2025-12-31",
)

dupont_analysis = toolkit.models.get_dupont_analysis(method="extended")

dupont_analysis.loc['AMZN']
```

Which returns:

|                         |   2022Q4 |   2023Q1 |   2023Q2 |   2023Q3 |   2023Q4 |   2024Q1 |   2024Q2 |   2024Q3 |   2024Q4 |   2025Q1 |   2025Q2 |   2025Q3 |   2025Q4 |
|:------------------------|---------:|---------:|---------:|---------:|---------:|---------:|---------:|---------:|---------:|---------:|---------:|---------:|---------:|
| Interest Burden Ratio   |  -0.3467 |   0.863  |   0.9835 |   1.0891 |   1.0361 |   0.8426 |   1.0395 |   1.0358 |   1.0531 |   1.1779 |   1.0872 |   1.6127 |   1.0465 |
| Tax Burden Ratio        |  -0.2929 |   0.7699 |   0.8936 |   0.8108 |   0.7763 |   0.8087 |   0.8841 |   0.85   |   0.8959 |   0.79   |   0.8715 |   0.7541 |   0.8108 |
| Operating Profit Margin |   0.0183 |   0.0375 |   0.0572 |   0.0782 |   0.0777 |   0.1068 |   0.0992 |   0.1096 |   0.1129 |   0.1182 |   0.1143 |   0.0967 |   0.1171 |
| Asset Turnover          |          |   0.2748 |   0.2853 |   0.2967 |   0.335  |   0.2707 |   0.2726 |   0.2789 |   0.3105 |   0.2455 |   0.2531 |   0.2555 |   0.2761 |
| Equity Multiplier       |          |   3.0843 |   2.9152 |   2.7433 |   2.6367 |   2.5298 |   2.3963 |   2.2991 |   2.2188 |   2.1427 |   2.0721 |   2.0047 |   1.9802 |
| Return on Equity        |          |   0.0211 |   0.0418 |   0.0562 |   0.0552 |   0.0498 |   0.0595 |   0.0619 |   0.0734 |   0.0579 |   0.0568 |   0.0602 |   0.0543 |

---

## options
Give access to the Options module, the option prices and Greeks of the tickers.

The Options module values options on the tickers from real market data. It prices them with the Black-Scholes model, the Binomial model, Monte Carlo simulation and models such as Heston-Nandi and CEV, values exotic options such as barrier, Asian and lookback options, and calculates the first-order, second-order and third-order Greeks such as Delta, Gamma, Theta, Vega, Rho, Charm, Vanna, Vomma, Veta, Speed and Zomma.

The Greeks show how sensitive an option is to changes in the underlying asset price, the volatility, the years to maturity, the dividend yield and the interest rate, and how those sensitivities change in turn. Next to that, the module reads the market's option chains for implied volatility, its skew and surface, the put-call ratio and the risk-neutral density.

More information is in the [Options documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/options){:target="_blank"}.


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
|            180 |  1      |      -0.9999 | 0      | -0.0191 | 0.4931 |   -0.6533 |   4.0782 |  0      |       0      | -0      |   0      |  0      | -0      | -0      | 0      | -0      |  0      | -0      |   0      |
|            185 |  1      |      -0.9999 | 0      | -0.0196 | 0.5068 |   -0.6533 |   4.4595 |  0      |       0      | -0      |   0      |  0      | -0      | -0      | 0      | -0      |  0      | -0      |   0      |
|            190 |  1      |      -0.9999 | 0      | -0.0202 | 0.5205 |   -0.6533 |   4.9195 |  0      |       0      | -0      |   0      |  0      | -0      | -0      | 0      | -0      |  0      | -0      |   0      |
|            195 |  1      |      -0.9999 | 0      | -0.0207 | 0.5342 |   -0.6533 |   5.4853 |  0      |       0      | -0      |   0      |  0      | -0      | -0      | 0      | -0      |  0      | -0      |   0      |
|            200 |  1      |      -0.9999 | 0      | -0.0212 | 0.5479 |   -0.6533 |   6.1981 |  0      |       0      | -0      |   0      |  0      | -0      | -0      | 0      | -0      |  0      | -0      |   0.0001 |
|            205 |  1      |      -0.9999 | 0      | -0.0217 | 0.5616 |   -0.6533 |   7.1239 |  0      |       0      | -0      |   0.0002 |  0.0001 | -0      | -0      | 0      | -0      |  0      | -0.0002 |   0.0071 |
|            210 |  1      |      -0.9999 | 0      | -0.0223 | 0.5753 |   -0.6533 |   8.3748 |  0      |       0      | -0.0001 |   0.0124 |  0.0071 | -0.0001 | -0      | 0      | -0      |  0.0001 | -0.0079 |   0.2261 |
|            215 |  0.9999 |      -0.9998 | 0.0001 | -0.0243 | 0.5889 |   -0.6532 |  10.1573 |  0.0001 |       0.0001 | -0.0031 |   0.3048 |  0.1423 | -0.002  | -0.0004 | 0.0001 | -0      |  0.0016 | -0.1539 |   2.7483 |
|            220 |  0.9979 |      -0.9976 | 0.0008 | -0.0454 | 0.6013 |   -0.6519 |  12.8781 |  0.001  |       0.0011 | -0.0345 |   3.3891 |  1.2332 | -0.0227 | -0.0037 | 0.0011 | -0.0004 |  0.0129 | -1.2633 |  11.7212 |
|            225 |  0.9808 |      -0.9794 | 0.0058 | -0.1808 | 0.6037 |   -0.6408 |  17.297  |  0.0069 |       0.0078 | -0.1766 |  17.3444 |  4.5655 | -0.117  | -0.0152 | 0.0078 | -0.0022 |  0.0414 | -4.0652 |  10.4124 |
|            230 |  0.9022 |      -0.8971 | 0.0216 | -0.604  | 0.5653 |   -0.5894 |  24.4765 |  0.0256 |       0.0275 | -0.4047 |  39.6576 |  6.5361 | -0.2703 | -0.0283 | 0.0275 | -0.005  |  0.0303 | -2.9369 | -16.4877 |
|            235 |  0.7031 |      -0.6932 | 0.0432 | -1.1838 | 0.4463 |   -0.4593 |  35.2268 |  0.0513 |       0.0528 | -0.3236 |  31.4245 |  2.1541 | -0.2232 | -0.0273 | 0.0528 | -0.0043 | -0.0694 |  6.8815 | -10.901  |
|            240 |  0.4163 |      -0.4053 | 0.0487 | -1.3254 | 0.2665 |   -0.272  |  49.5371 |  0.0579 |       0.0571 |  0.173  | -17.5904 |  0.4562 |  0.0997 | -0.0256 | 0.0571 |  0.0016 | -0.1017 | 10.0098 |  -2.5045 |
|            245 |  0.1735 |      -0.1663 | 0.032  | -0.8684 | 0.1116 |   -0.1133 |  66.7011 |  0.038  |       0.036  |  0.4598 | -45.6744 |  5.3973 |  0.2916 | -0.0307 | 0.036  |  0.0051 | -0.0062 |  0.5668 | -20.8797 |
|            250 |  0.049  |      -0.0461 | 0.0127 | -0.343  | 0.0316 |   -0.032  |  85.8277 |  0.015  |       0.0137 |  0.316  | -31.292  |  6.5283 |  0.203  | -0.024  | 0.0137 |  0.0036 |  0.0497 | -4.9373 |  -2.5872 |
|            255 |  0.0092 |      -0.0086 | 0.0031 | -0.0841 | 0.006  |   -0.006  | 106.169  |  0.0037 |       0.0032 |  0.1099 | -10.8635 |  3.2297 |  0.0709 | -0.0103 | 0.0032 |  0.0013 |  0.0315 | -3.1218 |  15.635  |
|            260 |  0.0012 |      -0.0011 | 0.0005 | -0.0132 | 0.0008 |   -0.0008 | 127.197  |  0.0006 |       0.0005 |  0.0222 |  -2.1908 |  0.8418 |  0.0143 | -0.0025 | 0.0005 |  0.0003 |  0.0089 | -0.8831 |   9.8831 |
|            265 |  0.0001 |      -0.0001 | 0      | -0.0014 | 0.0001 |   -0.0001 | 148.561  |  0.0001 |       0      |  0.0028 |  -0.2741 |  0.1287 |  0.0018 | -0.0004 | 0      |  0      |  0.0014 | -0.1402 |   2.6    |
|            270 |  0      |      -0      | 0      | -0.0001 | 0      |   -0      | 170.037  |  0      |       0      |  0.0002 |  -0.0222 |  0.0123 |  0.0001 | -0      | 0      |  0      |  0.0001 | -0.0137 |   0.3703 |
|            275 |  0      |      -0      | 0      | -0      | 0      |   -0      | 191.483  |  0      |       0      |  0      |  -0.0012 |  0.0008 |  0      | -0      | 0      |  0      |  0      | -0.0009 |   0.0317 |
|            280 |  0      |      -0      | 0      | -0      | 0      |   -0      | 212.807  |  0      |       0      |  0      |  -0      |  0      |  0      | -0      | 0      |  0      |  0      | -0      |   0.0017 |
|            285 |  0      |      -0      | 0      | -0      | 0      |   -0      | 233.949  |  0      |       0      |  0      |  -0      |  0      |  0      | -0      | 0      |  0      |  0      | -0      |   0.0001 |
|            290 |  0      |      -0      | 0      | -0      | 0      |   -0      | 254.872  |  0      |       0      |  0      |  -0      |  0      |  0      | -0      | 0      |  0      |  0      | -0      |   0      |
|            295 |  0      |      -0      | 0      | -0      | 0      |   -0      | 275.552  |  0      |       0      |  0      |  -0      |  0      |  0      | -0      | 0      |  0      |  0      | -0      |   0      |

---

## technicals
Give access to the Technicals module, the technical indicators of the tickers' prices.

Technical indicators are calculated from prices and volumes to describe trends, momentum, volatility and the breadth of the market. The Technicals module groups them into breadth, momentum, overlap, volatility, cycle and pattern indicators, with tools for seasonality and labeling next to them. Well-known examples are the Average Directional Index (ADX), the Accumulation/Distribution Line (ADL), the Average True Range (ATR), the Bollinger Bands (BBANDS), the Commodity Channel Index (CCI), the Chaikin Oscillator (CHO), the Chaikin Money Flow (CMF), the Double Exponential Moving Average (DEMA), the Exponential Moving Average (EMA) and the Moving Average Convergence Divergence (MACD).

Each indicator is calculated from the prices of the Toolkit, from a year of prices before the start date onwards, so that averages smoothed over a window (RSI, ATR, ADX, MACD and moving averages) have their full history on the start date and an indicator's value on a day doesn't depend on the start date. Running totals (On-Balance Volume, Accumulation/Distribution Line, Negative and Positive Volume Index and the market breadth totals) start at the start date.

More information is in the [Technicals documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/technicals){:target="_blank"}.


```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

average_directional_index = toolkit.technicals.get_average_directional_index()
```

Which returns:

| Date       |    AAPL |    TSLA |   Benchmark |
|:-----------|--------:|--------:|------------:|
| 2025-12-24 | 22.018  | 24.0777 |     14.0995 |
| 2025-12-26 | 20.9256 | 24.3229 |     14.8314 |
| 2025-12-29 | 20.0592 | 23.2159 |     14.7624 |
| 2025-12-30 | 19.276  | 21.7824 |     14.6983 |
| 2025-12-31 | 18.7175 | 20.3475 |     13.7116 |

---

## performance
Give access to the Performance module, the risk-adjusted returns of the tickers against a benchmark.

Performance measures relate the return of an investment to the risk taken for it, often against a benchmark, which raw returns alone don't show. The Performance module calculates them for the tickers of the Toolkit: Beta, the Sharpe Ratio, the Sortino Ratio, the Capital Asset Pricing Model (CAPM), Alpha, the Treynor Ratio and factor models such as those of Fama and French. It is closely related to the Risk module, which measures the risk itself, such as the Value at Risk (VaR) and the Maximum Drawdown.

More information is in the [Performance documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/performance){:target="_blank"}.


```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.performance.get_capital_asset_pricing_model(period='quarterly')
```

Which returns:

| Date   |    AAPL |    TSLA |
|:-------|--------:|--------:|
| 2021Q2 |  0.1154 |  0.1364 |
| 2021Q3 |  0.0066 |  0.0052 |
| 2021Q4 |  0.1214 |  0.1869 |
| 2022Q1 | -0.0575 | -0.1007 |
| 2022Q2 | -0.2134 | -0.332  |
| 2022Q3 | -0.0594 | -0.0818 |
| 2022Q4 |  0.106  |  0.0998 |
| 2023Q1 |  0.083  |  0.1515 |
| 2023Q2 |  0.1032 |  0.1762 |
| 2023Q3 | -0.0414 | -0.1013 |
| 2023Q4 |  0.1021 |  0.2457 |
| 2024Q1 |  0.1038 |  0.1407 |
| 2024Q2 |  0.0524 |  0.0588 |
| 2024Q3 |  0.0571 |  0.1518 |
| 2024Q4 |  0.0215 |  0.0531 |
| 2025Q1 | -0.0386 | -0.1508 |
| 2025Q2 |  0.1473 |  0.2035 |
| 2025Q3 |  0.1029 |  0.1764 |
| 2025Q4 |  0.0236 |  0.0498 |

---

## risk
Give access to the Risk module, the measures of the downside and volatility of the tickers' returns.

Risk measures describe how much and how badly an investment can lose, which is not easily seen from its prices. The Risk module calculates them for the tickers of the Toolkit: the Value at Risk (VaR), the Conditional Value at Risk (CVaR), drawdowns, EWMA and GARCH volatility models and similar measures. It also holds cross-asset systemic risk and liquidity measures (CoVaR, Marginal Expected Shortfall, SRISK, Tail Dependence, Amihud Illiquidity, Roll Spread).

The Risk module is closely related to the Performance module, which relates returns to risk with measures such as the Sharpe Ratio and Sortino Ratio. The time-series diagnostic and econometric tests (unit root tests, cointegration, Granger causality, ARCH-LM, Jarque-Bera and similar tests) are in the Econometrics module.

More information is in the [Risk documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/risk){:target="_blank"}.


```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_value_at_risk(period='yearly')
```

Which returns:

|           |   Value |
|:----------|--------:|
| AAPL      | -0.2108 |
| TSLA      | -0.5357 |
| Benchmark | -0.1279 |

---

## econometrics
Give access to the Econometrics module, the regressions and statistical tests of the tickers' returns.

Econometrics applies statistical methods to economic and financial data to estimate relationships and test them. The Econometrics module runs the prices and returns of the Toolkit through least squares and test statistics of its own and the estimators of statsmodels and linearmodels: regression (OLS/WLS/GLS/Logit/Probit/Quantile), panel data (Fixed/Random Effects, Hausman), causal inference (IV-2SLS, Difference-in-Differences, Regression Discontinuity, Propensity Score Matching), specification and hypothesis tests (Breusch-Pagan, White, Durbin-Watson, VIF, RESET, Chow, t/F/LR/Wald tests), stationarity (Augmented Dickey-Fuller, KPSS, Phillips-Perron, Zivot-Andrews unit root tests), long-run equilibrium relationships (Engle-Granger and Johansen cointegration), predictive lead-lag relationships (Granger causality), model and residual diagnostics (ARCH-LM, Jarque-Bera, Ljung-Box, Variance Ratio, CUSUM), forecast comparison (Diebold-Mariano) and time series forecasting (ARIMA, VAR, VECM).

It is closely related to the Risk module, which holds the risk measures (VaR, CVaR, GARCH) that these tests often inform the choice of.

The module works without further installs. The methods built on statsmodels or linearmodels need the optional extra, `pip install financetoolkit[econometrics]`, and say so in their docstrings.

More information is in the [Econometrics documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/econometrics){:target="_blank"}.


```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_unit_root_test(period='yearly')
```

---

## etf
Give access to the ETF module, the analysis of the funds of the Toolkit.

Exchange traded funds and other funds hold a basket of assets, so analyzing one means looking through to what it holds and how well it does its job. The ETF module covers the Toolkit's funds: their holdings, sector and country weightings, profile and premium or discount to NAV, how closely they track the Benchmark, how concentrated and how much alike they are, what their holdings are valued at and how liquid they are.

More information is in the [ETF documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/etf){:target="_blank"}.


```python
from financetoolkit import Toolkit

toolkit = Toolkit(["VOO", "QQQ", "AGG"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.etf.get_profile()
```

---

## portfolio
Give access to the Portfolio Construction module, the optimal weights and analysis of portfolios of the tickers.

Portfolio construction decides how much of each asset to hold. The Portfolio Construction module builds and examines portfolios from the assets of the Toolkit: optimal weights (minimum variance, maximum Sharpe ratio, mean-variance, risk parity, Hierarchical Risk Parity, inverse volatility, minimum CVaR, Black-Litterman, maximum diversification, minimum tracking error and growth optimal), the efficient frontier, risk contributions, historical stress tests, look-through exposure of funds and a Brinson-Fachler attribution against the benchmark.

When the Toolkit comes from a Portfolio (`Portfolio.toolkit`), the methods that take weights use the Portfolio's latest weights by default. The value and returns of a portfolio you hold, from its transactions, holdings or weights over time, come from the `Portfolio` class instead.

More information is in the [Portfolio Optimization documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/portfolio-optimization){:target="_blank"}.


```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_risk_parity_weights()
```

---

## fixedincome
Give access to the Fixed Income module, the bond prices, yields and rates.

Fixed income covers bonds, loans and the interest rates they are priced from. The Fixed Income module calculates bond measures such as the Effective Yield, the Macaulay Duration, the Modified Duration, the Convexity and the Yield to Maturity, builds and fits yield curves, and values derivatives such as swaptions with models such as Black and Bachelier. It also collects market data from central banks, governments and index providers: central bank rates, government bond yields and yield curves, swap and inflation rates, and the ICE BofA indices such as the ICE BofA US High Yield Index, the ICE BofA US Corporate Index and the ICE BofA US Treasury Index.

The module is also available on its own, with `from financetoolkit import FixedIncome`, without the rest of the Toolkit.

More information is in the [Fixed Income documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/fixedincome){:target="_blank"}.


```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(
    start_date='2024-01-01',
    end_date='2024-01-15',
    fred_api_key='FRED_API_KEY',
)

fixedincome.get_ice_bofa_effective_yield(maturity=False)
```

Which returns:

| Date       |      AAA |       AA |        A |      BBB |       BB |        B |      CCC |
|:-----------|---------:|---------:|---------:|---------:|---------:|---------:|---------:|
| 2024-01-01 |          |          |          |          |          |          |          |
| 2024-01-02 |   0.0459 |   0.0473 |   0.0509 |   0.0543 |   0.0622 |   0.0763 |   0.1333 |
| 2024-01-03 |   0.0459 |   0.0474 |   0.051  |   0.0544 |   0.0634 |   0.0779 |   0.1358 |
| 2024-01-04 |   0.0466 |   0.0481 |   0.0518 |   0.0551 |   0.0639 |   0.0784 |   0.1367 |
| 2024-01-05 |   0.047  |   0.0485 |   0.0521 |   0.0554 |   0.0641 |   0.0787 |   0.137  |
| 2024-01-08 |   0.0465 |   0.0481 |   0.0517 |   0.055  |   0.0633 |   0.0776 |   0.1365 |
| 2024-01-09 |   0.0464 |   0.048  |   0.0516 |   0.0548 |   0.0629 |   0.0771 |   0.1359 |
| 2024-01-10 |   0.0464 |   0.048  |   0.0515 |   0.0547 |   0.0622 |   0.0762 |   0.1351 |
| 2024-01-11 |   0.0456 |   0.0472 |   0.0507 |   0.054  |   0.0619 |   0.076  |   0.1344 |
| 2024-01-12 |   0.0451 |   0.0467 |   0.0502 |   0.0534 |   0.0613 |   0.0753 |   0.1338 |
| 2024-01-15 |   0.0451 |   0.0467 |   0.0501 |   0.0533 |   0.0611 |   0.0751 |   0.1328 |

---

## economics
Give access to the Economics module, the macroeconomic data of countries.

Macroeconomic data describes the economy of a country as a whole: its output, prices, jobs, trade, government finances and financial conditions. The Economics module collects this data from the statistical offices, central banks and international organizations that publish it, such as the OECD, the IMF, the World Bank, the BIS, Eurostat and FRED. It covers series such as the Consumer Price Index (CPI), the Producer Price Index (PPI), the Unemployment Rate, the GDP Growth Rate, the Long and Short Term Interest Rate and the Consumer Confidence Index.

The module is also available on its own, with `from financetoolkit import Economics`, without the rest of the Toolkit.

A Toolkit created with `point_in_time`=True gives an Economics module with `point_in_time`=True: the US series from FRED as first published, indexed by the day they were published, and the other methods left out (see the Economics class).

More information is in the [Economics documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs/economics){:target="_blank"}.


```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AMZN", "ASML"], start_date="2021-01-01", end_date="2025-12-31")

cpi = toolkit.economics.get_consumer_price_index(period='yearly')

cpi.loc['2015':, ['United States', 'Netherlands', 'Japan']]
```

Which returns:

|      |   United States |   Netherlands |   Japan |
|:-----|----------------:|--------------:|--------:|
| 2021 |         114.325 |       110.389 | 101.567 |
| 2022 |         123.474 |       121.426 | 104.112 |
| 2023 |         128.557 |       126.092 | 107.503 |
| 2024 |         132.349 |       130.311 | 110.457 |
| 2025 |         135.831 |       134.486 | 113.98  |

---

## get_profile
Get the profile of every ticker: what the company is, where it is listed and how large it is.

A company profile sums up what a company is, where it is listed and how large it is, as Financial Modeling Prep publishes it. It holds key figures such as the beta, market capitalization, currency, ISIN, industry and IPO date, which together give an overall understanding of the company.

The profile is a snapshot of today, so its beta, market capitalization and industry describe the company now, not on the Toolkit's end date. A beta above one means the price has moved more than the market on average, and below one less. The price, market capitalization and DCF value are converted at today's exchange rate, so the amounts do not follow the exchange rate of an earlier period.

**Also known as:** company profile, company overview.

**References:**

- source | FinancialModelingPrep, [Company Profile Data](https://site.financialmodelingprep.com/developer/docs/stable/profile-symbol){:target="_blank"} (profile)
- source | Yahoo Finance, through yfinance, for the tickers the plan does not cover.

**Args:**

- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The profile per ticker, with the profile items as the index.

**Notes:**

- A ticker that the plan of the key does not cover, or that has no key at all, is taken from Yahoo
Finance, which does not publish every row (the ISIN, the CIK, the DCF and the IPO date are left
out), unless the source is enforced to Financial Modeling Prep.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["ASML.AS", "SAP.DE", "MC.PA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_profile().loc[["Industry", "Exchange", "Currency", "ISIN", "Beta"]]
```

Which returns:

|          | ASML.AS        | SAP.DE                 | MC.PA        |
|:---------|:---------------|:-----------------------|:-------------|
| Industry | Semiconductors | Software - Application | Luxury Goods |
| Exchange | AMS            | XETRA                  | PAR          |
| Currency | EUR            | EUR                    | EUR          |
| ISIN     | NL0010273215   | DE0007164600           | FR0000121014 |
| Beta     | 1.302          | 0.775                  | 0.879        |

---

## get_quote
Get the latest quote of every ticker, its price and trading statistics.

A quote is the latest price of a ticker with its trading statistics, as Financial Modeling Prep publishes it: the price and its change, the day's open, low and high, the previous close, the year low and high, the 50 and 200 day average prices, the volume, the market capitalization, the exchange and the time of the quote. Together they show where a ticker trades right now and how that compares with its recent range and averages.

The quote is as current as the provider's last update and does not follow the Toolkit's dates. A price near the Year High or Year Low shows where the stock sits in the past year's range, and a price above its 50 and 200 day averages shows it trades above its recent trend, with the reverse below. Amounts are converted at today's exchange rate, so the percentage change matches the listing currency while the price in the Toolkit's currency also carries today's currency move.

**Also known as:** real-time price, current stock price, live quote.

**References:**

- source | FinancialModelingPrep, [Stock Quote](https://site.financialmodelingprep.com/developer/docs/stable/quote){:target="_blank"} (quote)
- source | Yahoo Finance, through yfinance, for the tickers the plan does not cover.

**Args:**

- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The quote per ticker, with the quote items as the index.

**Notes:**

- A ticker that the plan of the key does not cover, or that has no key at all, is taken from Yahoo
Finance, which does not publish the earnings announcement, unless the source is enforced to
Financial Modeling Prep.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["V", "MA", "AXP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_quote().loc[["Price", "Year High", "Year Low"]]
```

Which returns:

|           |      V |     MA |    AXP |
|:----------|-------:|-------:|-------:|
| Price     | 407.92 | 623.6  | 313.03 |
| Year High | 414.6  | 633.29 | 387.49 |
| Year Low  | 293.89 | 464.52 | 290.97 |

---

## get_rating
Get the rating of every ticker: a letter rating and an overall score based on six scores from 1 (weak) to 5 (strong).

The rating is Financial Modeling Prep's quantitative assessment of a company: a letter rating and an overall score (the Rating Score), built from six scores that each run from 1 (weak) to 5 (strong). The six scores are:

- Discounted Cash Flow (DCF)
- Return on Equity (ROE)
- Return on Assets (ROA)
- Debt to Equity (DE)
- Price Earnings (PE)
- Price to Book (PB)

A row shows where the score stood on that date, so the history shows how it moved and not what the stock will do. A higher score on each of the six components means the company looked stronger on that test, and the components are read before the overall Rating Score, since a company can be strong on returns and weak on valuation. The scores come from FMP's own model, which the Toolkit does not recalculate.

**Also known as:** stock rating, fundamental score, quantitative rating.

**References:**

- source | FinancialModelingPrep, [Historical Ratings](https://site.financialmodelingprep.com/developer/docs/stable/historical-ratings){:target="_blank"} (ratings-historical)

**Args:**

- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The stock rating information for the specified tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["V"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

rating = toolkit.get_rating()

rating[["DCF Score", "ROE Score", "ROA Score", "DE Score", "PE Score", "PB Score"]].tail(1)
```

Which returns:

| date                |   DCF Score |   ROE Score |   ROA Score |   DE Score |   PE Score |   PB Score |
|:--------------------|------------:|------------:|------------:|-----------:|-----------:|-----------:|
| 2025-12-31 00:00:00 |           4 |           5 |           5 |          2 |          1 |          1 |

---

## get_analyst_estimates
Get the analyst estimates of revenues, EBITDA, EBIT, Net Income, SGA Expenses and EPS, with the number of analysts behind the consensus.

Analyst estimates are the forecasts of the analysts who follow a company, combined into a consensus for each fiscal period. Financial Modeling Prep publishes the current consensus for revenues, EBITDA, EBIT, net income, SGA expenses and EPS, with the number of analysts behind the revenue and the EPS consensus. The periods are labelled like the financial statements, with the calendar year (or quarter) holding most of the fiscal period: NVIDIA's fiscal year ending in January 2025 is labelled 2024. The source has no date on which each estimate was made.

The analyst counts show how much an estimate rests on: far-out years are often covered by a few analysts for EPS while many more still give a revenue estimate, and a consensus of one or two analysts is an opinion rather than a consensus. The forward ratios, such as the forward price-to-earnings ratio, take a minimum number of analysts to leave such periods out.

This data requires a Premium FMP subscription.

**Also known as:** earnings estimates, revenue estimates, consensus estimates.

**References:**

- source | FinancialModelingPrep, [Financial Estimates](https://site.financialmodelingprep.com/developer/docs/stable/financial-estimates){:target="_blank"} (analyst-estimates)

**Args:**

- <u>overwrite (bool, optional):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> Defines the number of decimal places to round the data to. Defaults to None.
- <u>growth (bool, optional):</u> Defines whether to return the growth of the data. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> Defines the number of periods to lag the growth data by. Defaults to 1.
- <u>compound (bool):</u> Defines whether the growth is the compound annual growth rate over the lag
(e.g. lag=5, or lag=20 with quarterly data, for the five-year CAGR) instead of the total change.
Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pandas.DataFrame: The analyst estimates for the specified tickers.

**Notes:**

- FinancialModelingPrep keeps the latest estimate for every fiscal year, so the fiscal
years already reported show today's estimates and look ahead: they are not the estimates
known before those years were reported.
- With `point_in_time`, only the fiscal years after each ticker's last period filed by the
end date are kept, and only with an end date within the last 7 days; with an earlier end
date the estimates are empty (see "Point in time" on the Toolkit).
- The analyst counts are "Number of Analysts Revenue" and "Number of Analysts EPS". The forward ratios are
functions such as the forward price earnings ratio.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA", "AMD", "AVGO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2026-01-01",
    end_date="2028-12-31",
)

toolkit.get_analyst_estimates(show_columns=["Estimated EPS Average", "Number of Analysts EPS"])
```

Which returns:

|      |                        |    2026 |    2027 |    2028 |    2029 |   2030 |
|:-----|:-----------------------|--------:|--------:|--------:|--------:|-------:|
| NVDA | Estimated EPS Average  |  9.6308 | 16.5757 | 21.919  | 25.1343 | 27     |
| NVDA | Number of Analysts EPS | 31      | 34      | 21      | 11      | 16     |
| AMD  | Estimated EPS Average  |  8.0814 | 17.8075 | 26.117  | 33.9157 | 45.124 |
| AMD  | Number of Analysts EPS | 30      | 32      | 22      | 10      | 10     |
| AVGO | Estimated EPS Average  | 11.6809 | 19.2777 | 30.3502 | 40.4831 | 64.01  |
| AVGO | Number of Analysts EPS | 28      | 29      | 17      |  2      |  1     |

---

## get_earnings_calendar
Get the earnings releases of the tickers, the reported and expected earnings per share and revenue.

The earnings calendar of Financial Modeling Prep holds every earnings release of the tickers with the reported and the estimated earnings per share (EPS) and revenue, either on the actual release dates or on the quarters they belong to. Companies release their earnings every quarter, and analysts estimate the EPS and revenue beforehand. The releases cover the Toolkit's start and end date; when the end date is today or later (the default), the scheduled releases after today are included too, with the estimates and without reported figures yet.

The surprise is the reported EPS against the estimate, usually as a percentage of the estimate. The size of the surprise and the share price reaction to it come from the earnings surprise.

This data requires a Premium FMP subscription.

**Also known as:** earnings dates, earnings schedule, reporting date.

**References:**

- source | FinancialModelingPrep, [Earnings Report](https://site.financialmodelingprep.com/developer/docs/stable/earnings-company){:target="_blank"} (earnings)

**Args:**

- <u>actual_dates (bool):</u> Defines whether to return the actual dates or the corresponding quarters. Defaults to
True.
- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>rounding (int &#124; None):</u> The number of decimals to round the results to. Defaults to None,
which uses the rounding set on the Toolkit.

**Returns:**

pd.DataFrame: The earnings calendar for the specified tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["COST"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2024-01-01",
    end_date="2025-12-31",
)

toolkit.get_earnings_calendar(show_columns=["EPS", "Estimated EPS"])
```

Which returns:

| date                |   EPS |   Estimated EPS |
|:--------------------|------:|----------------:|
| 2024-03-07 00:00:00 |  3.92 |            3.62 |
| 2024-05-30 00:00:00 |  3.78 |            3.7  |
| 2024-09-26 00:00:00 |  5.29 |            5.08 |
| 2024-12-12 00:00:00 |  4.04 |            3.79 |
| 2025-03-06 00:00:00 |  4.02 |            4.09 |
| 2025-05-29 00:00:00 |  4.28 |            4.24 |
| 2025-09-25 00:00:00 |  5.87 |            5.8  |
| 2025-12-11 00:00:00 |  4.5  |            4.27 |

---

## get_earnings_surprise
Calculate how far each reported EPS and revenue came in above or below the analyst consensus, and how the share price reacted to it, in one table per announcement.

An earnings surprise is how far a company's reported earnings per share (EPS) or revenue came in above or below what analysts expected, and the share price reaction shows how the market took it. Each announcement is measured as follows:

$$
\text{The EPS Surprise and Revenue Surprise are} \;\frac{\text{reported} - \text{estimate}}{\left|\text{estimate}\right|}
$$

- The SUE (standardized unexpected earnings) divides the EPS surprise by the standard deviation of the earlier EPS surprises.

- The Reaction is the share's return over the trading days around the announcement, the Benchmark Reaction that of the benchmark and the Abnormal Reaction the difference.

- The Analyst Optimism is the estimate minus the reported EPS, divided by the share price, and the Forecast Error the absolute value of that difference.

- The Surprise Streak counts the announcements in a row that beat or missed the consensus.

This data requires a Premium FMP subscription.

The EPS and revenue surprise are the reported figure less the consensus, as a fraction of the consensus's size, so 0.05 is a beat of 5% and a negative value a miss. The SUE divides the EPS surprise by the spread of the earlier EPS surprises, so a large SUE marks an unusual beat or miss for that company rather than a large sum of money. Read the reaction against the benchmark reaction, since the abnormal reaction is the part of the move the benchmark did not share.

**Also known as:** earnings beat or miss, standardized unexpected earnings, SUE, forecast error.

**References:**

- paper | Livnat, J., and Mendenhall, R. R. (2006). "Comparing the Post-Earnings Announcement Drift for Surprises Calculated from Analyst and Time Series Forecasts." Journal of Accounting Research, 44(1), 177-205.
- paper | Bernard, V. L., and Thomas, J. K. (1989). "Post-Earnings-Announcement Drift: Delayed Price Response or Risk Premium?" Journal of Accounting Research, 27 (Supplement), 1-36.
- paper | Loh, R. K., and Warachka, M. (2012). "Streaks in Earnings Surprises and the Cross-Section of Stock Returns." Management Science, 58(7), 1305-1321.
- paper | Frankel, R., and Lee, C. M. C. (1998). "Accounting Valuation, Market Expectation, and Cross-Sectional Stock Returns." Journal of Accounting and Economics, 25(3), 283-319.
- source | FinancialModelingPrep, [Earnings Report](https://site.financialmodelingprep.com/developer/docs/stable/earnings-company){:target="_blank"} (earnings)
- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | FinancialModelingPrep, [Dividend Adjusted Price Chart](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-dividend-adjusted){:target="_blank"} (historical-price-eod/dividend-adjusted)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>window (int, optional):</u> The trading days before and after the announcement the
reaction covers. Defaults to 1, the three days -1, 0 and +1.
- <u>sue_window (int, optional):</u> The number of earlier announcements whose EPS surprises
scale the SUE. Defaults to 8 (two years of quarterly reports).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding set on the Toolkit.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per reported announcement the EPS, Estimated EPS, EPS Surprise,
Revenue, Estimated Revenue, Revenue Surprise, SUE, Reaction, Analyst Optimism,
Forecast Error, Surprise Streak, Benchmark Reaction and Abnormal Reaction. The
surprises, reactions, optimism and error are decimals (0.05 is 5%).

**Notes:**

- Each ticker's own trading days are used. An announcement too close to the start date or end date of the
Toolkit for its window has no reaction, and the SUE needs as many earlier announcements as its window.
The full reporting history is retrieved for this, so it is usually available.
- The SUE uses the sample standard deviation of the EPS surprises of the announcements in the SUE window before
it. Only surprises known at the time are used, so it can be compared across companies and over time. This
follows Livnat and Mendenhall (2006), "Comparing the Post-Earnings Announcement Drift for Surprises Calculated
from Analyst and Time Series Forecasts", with the analyst consensus as the expectation. Bernard and Thomas
(1989), "Post-Earnings-Announcement Drift: Delayed Price Response or Risk Premium?", scale a time-series
surprise the same way and show that shares keep drifting in the direction of the SUE for weeks after the
announcement.
- The Reaction compounds the share's (dividend-adjusted) returns from window days before to window days after
the announcement. Day 0 is the announcement date or, when that isn't a trading day, the next one.
- The Abnormal Reaction is a market-adjusted return. It and the Benchmark Reaction need the Toolkit's
`benchmark_ticker`.
- The Analyst Optimism and Forecast Error are scaled by P, the share price at the close before day 0 (Frankel
and Lee, 1998), so both compare across companies; a positive optimism is a consensus that was too high. P is
the close as traded, as the EPS of that day is: the dividend-adjusted close falls with every later dividend.
It is taken in the currency and unit of the EPS, which FinancialModelingPrep publishes in dollars for a
listing in dollars and in the currency the company reports in for any other listing (pounds or dollars for a
London share quoted in pence), so both measures are the same with any currency of the Toolkit. A company that
changed the currency it reports in has each announcement taken in the currency of the period it reports on.
- The Surprise Streak counts +1, +2, ... for beats and -1, -2, ... for misses, the earnings streak of Loh and
Warachka (2012), who find that investors underreact to a streak of surprises of the same sign.
- The source doesn't say whether a company reported before the open or after the close. A window of one day on
either side, the default, covers days -1, 0 and +1, so the reaction is captured either way: on day 0 for a
report before the open and on day +1 for one after the close. This is the three-day window of the
post-earnings drift literature.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2024-06-01",
    end_date="2025-12-31",
)

toolkit.get_earnings_surprise(
    show_columns=["EPS Surprise", "SUE", "Surprise Streak", "Forecast Error", "Abnormal Reaction"]
)
```

Which returns:

| date                |   EPS Surprise |    SUE |   Surprise Streak |   Forecast Error |   Abnormal Reaction |
|:--------------------|---------------:|-------:|------------------:|-----------------:|--------------------:|
| 2024-08-28 00:00:00 |         0.0625 | 1.2834 |                 7 |           0.0003 |             -0.0658 |
| 2024-11-20 00:00:00 |         0.08   | 2.2478 |                 8 |           0.0004 |              0.0371 |
| 2025-02-26 00:00:00 |         0.0495 | 2.1    |                 9 |           0.0003 |             -0.0574 |
| 2025-05-28 00:00:00 |         0.0991 | 5.0616 |                10 |           0.0005 |              0.0413 |
| 2025-08-27 00:00:00 |         0.0396 | 3.6518 |                11 |           0.0002 |             -0.008  |
| 2025-11-19 00:00:00 |         0.0317 | 3.322  |                12 |           0.0002 |             -0.0122 |

---

## get_stock_news
Get the latest news articles for the tickers of this Toolkit instance, whether they are stocks, cryptocurrencies or currency pairs.

News articles are the qualitative companion to the Toolkit's quantitative data. Financial Modeling Prep collects the articles of financial publishers per ticker, and the articles here cover the Toolkit's start and end date.

Each ticker is matched with the right news feed. A currency pair such as EURUSD or EURUSD=X is searched in the forex news. Any other ticker is searched in both the stock and the crypto news, since a ticker such as BTCUSD cannot be told apart from a stock by its format; the feed it does not belong to simply returns nothing.

The feed carries no sentiment score, so counting articles shows how much coverage a ticker received, not how the news was received. It holds only the articles Financial Modeling Prep collects, so a ticker with no rows in the dates had no article in the feed searched for its type, which is no coverage in those dates rather than a quiet company.

**Also known as:** ticker news, company news feed, crypto news, forex news.

**References:**

- source | FinancialModelingPrep, [Search Stock News](https://site.financialmodelingprep.com/developer/docs/stable/search-stock-news){:target="_blank"} (news/stock)
- source | FinancialModelingPrep, [Search Crypto News](https://site.financialmodelingprep.com/developer/docs/stable/search-crypto-news){:target="_blank"} (news/crypto)
- source | FinancialModelingPrep, [Search Forex News](https://site.financialmodelingprep.com/developer/docs/stable/search-forex-news){:target="_blank"} (news/forex)

**Args:**

- <u>pages (int, optional):</u> The number of pages to collect per news feed, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The latest news articles for the specified tickers, newest first.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

stock_news = toolkit.get_stock_news(limit=5)

stock_news[["Symbol", "Publisher", "Title"]]
```

Which returns:

| Published Date      | Symbol   | Publisher       | Title                                                               |
|:--------------------|:---------|:----------------|:--------------------------------------------------------------------|
| 2025-12-31 17:34:00 | AAPL     | GuruFocus       | Market Today: Buffett era ends; Tesla warns; stocks cap strong 2025 |
| 2025-12-31 16:11:00 | AAPL     | The Motley Fool | Here Are My Top 2 Stocks to Buy for 2026 and Beyond                 |
| 2025-12-31 14:35:53 | AAPL     | Schwab Network  | Ca$htag$: Apple (AAPL) Strong Holiday Season                        |
| 2025-12-31 14:15:00 | MSFT     | The Motley Fool | The Best Tech Stocks to Buy in January for 2026 Gains               |
| 2025-12-31 14:14:48 | AAPL     | CNBC Television | Apple's AI challenges in 2026                                       |

---

## get_press_releases
Get the latest official company press releases for the tickers of this Toolkit instance, such as earnings announcements and corporate communications.

A press release is an official statement a company issues itself, for example to announce its earnings or another corporate event. Financial Modeling Prep collects the releases of the tickers, and the releases here cover the Toolkit's start and end date.

A count of releases reflects how often a company chose to announce, not how much happened to it, and a period without releases means none is in FMP's feed for the Toolkit's dates.

**Also known as:** corporate announcements, company press release feed.

**References:**

- source | FinancialModelingPrep, [Search Press Releases](https://site.financialmodelingprep.com/developer/docs/stable/search-press-releases){:target="_blank"} (news/press-releases)

**Args:**

- <u>pages (int, optional):</u> The number of pages to collect, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The latest press releases for the specified tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

press_releases = toolkit.get_press_releases(limit=5)

press_releases[["Symbol", "Publisher", "Title"]]
```

Which returns:

| Published Date      | Symbol   | Publisher     | Title                                                                                                 |
|:--------------------|:---------|:--------------|:------------------------------------------------------------------------------------------------------|
| 2025-12-18 09:00:00 | MSFT     | PRNewsWire    | Cognizant and Microsoft Expand Partnership to Advance AI Transformation and Frontier Firm Experiences |
| 2025-12-18 04:00:00 | MSFT     | Business Wire | Reply Recognized as a Microsoft Azure Expert Managed Services Provider for the Sixth Consecutive Year |
| 2025-12-17 20:00:00 | AAPL     | Business Wire | Apple announces changes to iOS in Japan                                                               |
| 2025-12-17 16:30:00 | MSFT     | Accesswire    | ProsperOps Achieves Microsoft Azure IP Co-Sell Status                                                 |
| 2025-12-17 08:00:00 | MSFT     | Business Wire | EcoVadis Wins Microsoft Local Partner Award FY25 in AI Transformation - Scale Category                |

---

## get_revenue_geographic_segmentation
Get the revenue by geographic segmentation (e.g. United States, Europe, Asia).

The geographic segments are the split of a company's revenue over the regions it sells in (e.g. United States, Europe, Asia), as companies report them in their filings. The split shows where a company earns its money, and so how exposed it is to each region.

Each breakdown sits under the same year or quarter as the income statement it splits up: the calendar period most of the fiscal period falls in (see "Fiscal periods and calendar periods" on the Toolkit), so NVIDIA's fiscal year ending in January 2025 is 2024. A fiscal period ending after the end date is left out, and with `point_in_time` a breakdown counts from the filing date of its statements, as the statements do.

This data requires a Premium FMP subscription.

A region's share of a period is its value over the total of the regions in that period, not its growth. A blank period is missing rather than zero revenue, so compare regions only over periods where they are all reported.

**Also known as:** revenue by region, geographic revenue breakdown.

**References:**

- source | FinancialModelingPrep, [Revenue Geographic Segments](https://site.financialmodelingprep.com/developer/docs/stable/revenue-geographic-segments){:target="_blank"} (revenue-geographic-segmentation)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The revenue by geographic segmentation for the specified tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_revenue_geographic_segmentation()
```

Which returns:

|                      |        2021 |        2022 |       2023 |        2024 |        2025 |
|:---------------------|------------:|------------:|-----------:|------------:|------------:|
| Americas             | 1.53306e+11 | 1.69658e+11 | 1.6256e+11 | 1.67045e+11 | 1.78353e+11 |
| Europe               | 8.9307e+10  | 9.5118e+10  | 9.4294e+10 | 1.01328e+11 | 1.11032e+11 |
| Greater China        | 6.8366e+10  | 7.42e+10    | 7.2559e+10 | 6.6952e+10  | 6.4377e+10  |
| Japan                | 2.8482e+10  | 2.5977e+10  | 2.4257e+10 | 2.5052e+10  | 2.8703e+10  |
| Rest of Asia Pacific | 2.6356e+10  | 2.9375e+10  | 2.9615e+10 | 3.0658e+10  | 3.3696e+10  |

---

## get_revenue_product_segmentation
Get the revenue by product segmentation (e.g. iPad, Advertisement, Windows).

The product segments are the split of a company's revenue over its products or business lines (e.g. iPad, Advertisement, Windows), as companies report them in their filings. The split shows which products drive the revenue and how much a company depends on each of them.

Each breakdown sits under the same year or quarter as the income statement it splits up: the calendar period most of the fiscal period falls in (see "Fiscal periods and calendar periods" on the Toolkit), so NVIDIA's fiscal year ending in January 2025 is 2024. A fiscal period ending after the end date is left out, and with `point_in_time` a breakdown counts from the filing date of its statements, as the statements do.

This data requires a Premium FMP subscription.

A line's share is read against the total of the lines in the same period, so a high share means the company depends on that line. Compare the lines within one period rather than their absolute sizes across companies that report them differently.

**Also known as:** revenue by product, product segment revenue.

**References:**

- source | FinancialModelingPrep, [Revenue Product Segmentation](https://site.financialmodelingprep.com/developer/docs/stable/revenue-product-segmentation){:target="_blank"} (revenue-product-segmentation)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The revenue by product segmentation for the specified tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_revenue_product_segmentation()
```

Which returns:

|                            |       2021 |       2022 |       2023 |        2024 |
|:---------------------------|-----------:|-----------:|-----------:|------------:|
| Automotive                 | 5.66e+08   | 9.03e+08   | 1.091e+09  | 1.694e+09   |
| Data Center                | 1.0613e+10 | 1.5005e+10 | 4.7525e+10 | 1.15186e+11 |
| Gaming                     | 1.2462e+10 | 9.067e+09  | 1.0447e+10 | 1.135e+10   |
| OEM And Other              | 1.162e+09  | 4.55e+08   | 3.06e+08   | 3.89e+08    |
| Professional Visualization | 2.111e+09  | 1.544e+09  | 1.553e+09  | 1.878e+09   |

---

## get_historical_data
Get the historical prices, volumes, dividends and returns of the tickers.

Historical data is the record of how a ticker traded over time: for each period its open, high, low, close and adjusted close price, its volume and dividends, and the return and cumulative return that follow from them. The cumulative return is the growth of 1 invested at the start: 1.0 on the first date and 1.25 after a 25% gain.

The adjusted close takes out every dividend paid up to today, as Financial Modeling Prep's own adjusted close does, without its rounding to cents: whatever the end date, the adjusted close of a date agrees with Financial Modeling Prep's to within that rounding, and the returns are those of the close with the dividends reinvested.

The benchmark ticker comes along with the results, SPY (the S&P 500) by default but any ticker can be chosen, as models such as CAPM, Alpha and Beta measure a ticker against it.

With an API key in the Toolkit, the data comes from Financial Modeling Prep, a more stable source that uses the subscription. Yahoo Finance can be enforced as the source instead, and is used automatically when the collection from Financial Modeling Prep fails.

Volatility, Excess Return and Excess Volatility are dedicated calculations in the Risk module (e.g. `toolkit.risk.get_volatility`, `toolkit.risk.get_excess_volatility`) and the Performance module (e.g. `toolkit.performance.get_excess_return`).

The cumulative return is the growth of one unit invested at the first date, so 1.25 means a 25% gain since then, and it is read against the benchmark column. The adjusted close includes dividends, so compare adjusted closes across dates for a total return, and use the close for the price actually traded.

**Also known as:** OHLCV, price history, open high low close volume.

**References:**

- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | FinancialModelingPrep, [Dividend Adjusted Price Chart](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-dividend-adjusted){:target="_blank"} (historical-price-eod/dividend-adjusted)
- source | FinancialModelingPrep, [Dividends Company](https://site.financialmodelingprep.com/developer/docs/stable/dividends-company){:target="_blank"} (dividends)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>enforce_source (str, optional):</u> The historical source to enforce. Options are:
"FinancialModelingPrep" (Financial Modeling Prep), "YahooFinance" (Yahoo Finance). Defaults to no
enforcement.
- <u>period (str):</u> The interval at which the historical data should be returned. Options are: "daily"
(daily data), "weekly" (weekly data), "monthly" (monthly data), "quarterly" (quarterly data),
"yearly" (yearly data). Defaults to "daily".
- <u>return_column (str):</u> The column to use for the return calculation. Defaults to "Adj Close".
- <u>include_dividends (bool):</u> Defines whether to include dividends in the return calculation. Without
them the Return is the price return, calculated on the Close rather than on the
dividend-adjusted close of `return_column`. Defaults to True.
- <u>fill_nan (bool):</u> Defines whether to forward fill NaN values. This defaults
to True to prevent holes in the dataset. This is especially relevant for
technical indicators.
- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. If this is not enabled, the function
will return the earlier retrieved data. This is done to prevent too many API calls. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>show_ticker_separation (bool, optional):</u> A boolean representing whether to show which tickers
acquired data from FinancialModelingPrep and which tickers acquired data from YahooFinance. Defaults to True.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If an invalid value is specified for period.

**Returns:**

pandas.DataFrame: The historical data for the specified tickers.

**Notes:**

- The columns are: Open (the opening price for the period), High (the highest price), Low (the lowest
price), Close (the closing price), Adj Close (the adjusted closing price), Volume, Dividends, Return
(the return for the period) and Cumulative Return (the product of ($$1 + \text{Return}$$)).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CAT", "DE", "URI"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.get_historical_data(show_columns=["Close"]).tail()
```

Which returns:

| Date       |    CAT |     DE |    URI |   Benchmark |
|:-----------|-------:|-------:|-------:|------------:|
| 2025-12-24 | 583.76 | 467.44 | 824.77 |      690.38 |
| 2025-12-26 | 583    | 468.93 | 827.94 |      690.31 |
| 2025-12-29 | 578.71 | 470.24 | 819.51 |      687.85 |
| 2025-12-30 | 577.39 | 469.94 | 817.25 |      687.01 |
| 2025-12-31 | 572.87 | 465.57 | 809.32 |      681.92 |

---

## get_intraday_data
Get the intraday prices, volumes and returns of the tickers.

Intraday data is the record of how a ticker traded within the day, in intervals from one minute to four hours: for each interval its open, high, low and close price and its volume, and the return and cumulative return that follow from them. The cumulative return is the growth of 1 invested at the start: 1.0 on the first date and 1.25 after a 25% gain.

The data covers the start date to the end date of the Toolkit, both days included, but intraday data is available for a shorter period than daily data. Without an API key, or with one of the Free plan, it comes from Yahoo Finance, which keeps one-minute prices for a week, prices per 5 to 30 minutes for about 60 days and hourly prices for about two years.

The times are in UTC, each bar at the minute it starts, so the bars of tickers on different exchanges line up by the moment they traded: New York's first hourly bar of the day, from 09:30 local time, is at 14:30 (13:30 in summer) and Amsterdam's, from 09:00, at 08:00 (07:00 in summer). A cryptocurrency, currency pair or commodity trades around the clock, with hourly bars from the full hour. The start and end date are UTC days as well. A ticker without a bar at a time another ticker has one, as it is outside the trading hours of its exchange or its bars start at other minutes (New York's hourly bars at 30 minutes past the hour, those of Amsterdam or a cryptocurrency at the full hour), repeats its last close there with a Volume of 0 and no Return (see `fill_nan`).

The benchmark ticker comes along with the results, SPY (the S&P 500) by default but any ticker can be chosen, as models such as CAPM, Alpha and Beta measure a ticker against it.

Volatility is a dedicated calculation in the Risk module (e.g. `toolkit.risk.get_volatility`).

Each bar is the open, high, low, close and volume of its interval, labelled with the minute it starts in UTC, so the bars of different tickers line up by the moment they traded.

**Also known as:** tick data, minute data, intraday price history.

**References:**

- source | FinancialModelingPrep, [1 Min Interval Stock Chart](https://site.financialmodelingprep.com/developer/docs/stable/intraday-1-min){:target="_blank"} (historical-chart/1min)
- source | FinancialModelingPrep, [5 Min Interval Stock Chart](https://site.financialmodelingprep.com/developer/docs/stable/intraday-5-min){:target="_blank"} (historical-chart/5min)
- source | FinancialModelingPrep, [15 Min Interval Stock Chart](https://site.financialmodelingprep.com/developer/docs/stable/intraday-15-min){:target="_blank"} (historical-chart/15min)
- source | FinancialModelingPrep, [30 Min Interval Stock Chart](https://site.financialmodelingprep.com/developer/docs/stable/intraday-30-min){:target="_blank"} (historical-chart/30min)
- source | FinancialModelingPrep, [1 Hour Interval Stock Chart](https://site.financialmodelingprep.com/developer/docs/stable/intraday-1-hour){:target="_blank"} (historical-chart/1hour)
- source | FinancialModelingPrep, [4 Hour Interval Stock Chart](https://site.financialmodelingprep.com/developer/docs/stable/intraday-4-hour){:target="_blank"} (historical-chart/4hour)
- source | Yahoo Finance, through yfinance, for the tickers the plan does not cover.

**Args:**

- <u>period (str &#124; None, optional):</u> The intraday interval to fetch. Options are: "1min" (1 minute), "5min"
(5 minutes), "15min" (15 minutes), "30min" (30 minutes), "1hour" (1 hour). Defaults to None, the
interval the Toolkit is set to (its `intraday_period`), or "1hour" without one.
- <u>return_column (str, optional):</u> The column to use for the return calculation. Defaults to "Close".
- <u>fill_nan (bool, optional):</u> Defines whether to forward fill NaN values. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> Defines the number of decimal places to round the data to. Defaults to
None, which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pandas.DataFrame: The intraday data for the specified tickers, indexed by the minute each bar starts, in
UTC.

**Notes:**

- The time zone of each ticker's exchange comes from Yahoo Finance's description of the listing; a ticker
whose exchange time zone is not known keeps the exchange's own time, with a warning.
- The columns are: Open (the opening price for the period), High (the highest price), Low (the lowest
price), Close (the closing price), Volume, Return (the return for the period) and Cumulative Return (the
product of ($$1 + \text{Return}$$)).
- The data is retrieved once per period, return column and NaN filling, so calling again with other values
retrieves it again.
- The other modules calculate on the interval retrieved last.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-12-29",
    end_date="2025-12-31",
)

toolkit.get_intraday_data(period="1hour", show_columns=["Close"]).tail()
```

Which returns:

| date             |   NVDA |   Benchmark |
|:-----------------|-------:|------------:|
| 2025-12-31 16:30 | 188.92 |      685    |
| 2025-12-31 17:30 | 188.97 |      685.35 |
| 2025-12-31 18:30 | 188.05 |      685.04 |
| 2025-12-31 19:30 | 187.13 |      682.69 |
| 2025-12-31 20:30 | 186.53 |      681.87 |

---

## get_dividend_calendar
Get the dividends of the tickers with their declaration, record and payment dates.

A dividend is a payment a company makes to its shareholders, and each comes with a few dates: the declaration date on which the company announces it, the record date on which a shareholder must be registered to receive it and the payment date. Financial Modeling Prep lists every dividend of the tickers with the amount, the adjusted amount and the annualized dividend yield at the time of the dividend, as a decimal (0.0054 is 0.54%).

The dividends cover the Toolkit's start and end date; when the end date is today or later (the default), the dividends scheduled after today are included too. A company that pays no dividend is logged as having no dividend data.

The yield is the one reported for each dividend against the price on that date, so if the price has risen since, today's yield is lower than the dated one. The amounts are in each listing's currency and are not converted to the Toolkit's, and dividends dated after today are scheduled rather than paid, so the company can still change them.

**Also known as:** dividend dates, ex-dividend date, dividend history.

**References:**

- source | FinancialModelingPrep, [Dividends Company](https://site.financialmodelingprep.com/developer/docs/stable/dividends-company){:target="_blank"} (dividends)
- source | Yahoo Finance, through yfinance, for the tickers the plan does not cover.

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The dividend calendar for the specified tickers.

**Notes:**

- The columns are: Date (the date of the dividend), Adj Dividend (the adjusted dividend amount), Dividend
(the dividend amount), Yield (the annualized dividend yield), Record Date, Payment Date and Declaration
Date.
- A ticker that the plan of the key does not cover, or that has no key at all, is taken from Yahoo Finance,
as are the payments before the latest ones a Free plan gives. Yahoo Finance has the adjusted dividend
only, so the other columns are empty.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JNJ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_dividend_calendar(show_columns=["Dividend"])
```

Which returns:

| date       |   Dividend |
|:-----------|-----------:|
| 2021-02-22 |       1.01 |
| 2021-05-24 |       1.06 |
| 2021-08-23 |       1.06 |
| 2021-11-22 |       1.06 |
| 2022-02-18 |       1.06 |
| 2022-05-23 |       1.13 |
| 2022-08-22 |       1.13 |
| 2022-11-21 |       1.13 |
| 2023-02-17 |       1.13 |
| 2023-05-22 |       1.19 |
| 2023-08-25 |       1.19 |
| 2023-11-20 |       1.19 |
| 2024-02-16 |       1.19 |
| 2024-05-20 |       1.24 |
| 2024-08-27 |       1.24 |
| 2024-11-26 |       1.24 |
| 2025-02-18 |       1.24 |
| 2025-05-27 |       1.3  |
| 2025-08-26 |       1.3  |
| 2025-11-25 |       1.3  |

---

## get_esg_scores
Get the Environmental, Social and Governance (ESG) scores of the tickers.

Environmental, Social and Governance (ESG) scores are a metric investors and organizations use to assess a company's sustainability and ethical practices. They rate a company's performance in three areas:

- Environmental (E): how the company affects the planet and how it mitigates environmental risks, with factors such as carbon emissions, energy efficiency, water management and waste reduction. A high environmental score indicates a commitment to eco-friendly practices and a smaller ecological footprint.
- Social (S): how the company treats its employees, customers, suppliers and the communities in which it operates, with factors such as labor practices, diversity and inclusion, human rights, product safety and community engagement. A strong social score reflects positive relationships and a positive contribution to society.
- Governance (G): the company's internal structures, policies and leadership, such as board independence, executive compensation, transparency and anti-corruption measures. A high governance score signifies strong leadership and a commitment to high ethical standards and accountability.

Together the scores give a holistic view of a company's sustainability and ethical practices. Investors use them to identify socially responsible investments and to guide capital towards companies that prioritize long-term sustainability and responsible business practices.

The three dimensions can point in different directions for the same company, so read them separately before the combined score. The scores are FMP's own and not on a scale the Toolkit defines, so compare a company with its earlier years or with its industry.

**Also known as:** environmental, social and governance scores, sustainability scores.

**References:**

- source | FinancialModelingPrep, [ESG Investment Search](https://site.financialmodelingprep.com/developer/docs/stable/esg-search){:target="_blank"} (esg-disclosures)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The ESG scores for the specified tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "SHEL", "BP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_esg_scores(show_columns=["ESG Score"])
```

Which returns:

| date   |   XOM |   SHEL |    BP |
|:-------|------:|-------:|------:|
| 2021   | 66.2  |        | 66.14 |
| 2022   | 66.13 |  65.39 | 67.54 |
| 2023   | 66.55 |  64.16 | 67.86 |
| 2024   | 66.31 |  64.17 | 66.14 |
| 2025   | 66.26 |  61.74 | 65.49 |

---

## get_esg_ratings
Get the ESG risk rating of each company per fiscal year: a letter rating, the industry the company is rated in and its rank within that industry.

An ESG risk rating places a company on a letter scale and ranks it against the companies of its own industry. Where the ESG scores give the Environmental, Social and Governance scores themselves, the rating compares the company within its industry, which is how ESG scores are best compared: what counts as a good environmental record differs between an oil producer and a software company. Financial Modeling Prep publishes the rating per fiscal year, and the ratings here cover the fiscal years of the Toolkit's start and end date.

The ESG risk rating is a letter rating per fiscal year, and the industry rank is written as a position out of the companies in its industry, so "1 out of 5" is the first of five. Read the rank against that count and against the rating's own history, because a letter that stays the same can still hide a change in rank. Ratings from different providers diverge widely, as Berg, Kölbel and Rigobon (2022) show, so this rating is FMP's view and not a fact about the company.

**Also known as:** ESG rating, ESG risk rating, sustainability rating, ESG industry rank.

**References:**

- paper | Berg, F., Kölbel, J. F., and Rigobon, R. (2022). "Aggregate Confusion: The Divergence of ESG Ratings." Review of Finance, 26(6), 1315-1344.
- source | FinancialModelingPrep, [ESG Ratings](https://site.financialmodelingprep.com/developer/docs/stable/esg-ratings){:target="_blank"} (esg-ratings)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The ESG Risk Rating (a letter), the Industry Rank (text such as "5 out of 7") and the
Industry per fiscal year (rows),
with the measure and the ticker as column levels (only the measure for a single ticker).

**Notes:**

The ratings are Financial Modeling Prep's, so they can differ from other ESG rating providers' ratings,
which often disagree (Berg, Kölbel and Rigobon, 2022, "Aggregate Confusion: The Divergence of ESG
Ratings"). The average scores per sector come from Discovery's ESG benchmark. A company
without a rating returns no data and stays among the Toolkit's tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
    end_date="2025-12-31",
)

toolkit.get_esg_ratings(show_columns="ESG Risk Rating")
```

Which returns:

| Fiscal Year   | AAPL   | MSFT   |
|:--------------|:-------|:-------|
| 2020          | B      | B      |
| 2021          | B      | B      |
| 2022          | B      | B      |
| 2023          | B      | B      |
| 2024          | B      | B      |
| 2025          | B      | B      |

---

## get_market_risk_premium
Get the equity risk premium of every country, the extra return investors require there for holding equities.

The equity risk premium is the extra return investors require for holding equities. For a country it is the equity risk premium of a mature market plus a country risk premium, the country's default spread scaled by the volatility of its equities relative to its bonds, following Aswath Damodaran (2012), and it gives country-specific costs of equity and discount rates in a multi-country setting. The table gives the country risk premium and the total equity risk premium, which already includes it, for every country.

In a cost of equity the premium can be applied in one of two ways: beta times the total equity risk premium, or beta times the mature market premium with the country risk premium added on top. For a company that earns its revenue in several countries the premium can be weighted by where the revenue comes from rather than by where the company is listed.

A higher total premium for a country means a higher cost of equity there and a lower value for the same cash flows. The total already includes the country risk premium, so the two are not added together, and the premium is a model input estimated with Damodaran's method rather than an observed return.

**Also known as:** market risk premium, MRP.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation: Tools and Techniques for Determining the Value of Any Asset." Wiley, 3rd edition.
- source | Aswath Damodaran (NYU Stern), [Country Default Spreads and Risk Premiums](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ctryprem.html){:target="_blank"}
- source | FinancialModelingPrep, [Market Risk Premium (market-risk-premium), when his website cannot be reached](https://site.financialmodelingprep.com/developer/docs/stable/market-risk-premium){:target="_blank"}

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The market risk premium by country, including the continent, Country
Risk Premium and Total Equity Risk Premium (both as decimals, 0.0446 for 4.46%).

The premiums are decimal fractions (0.0446 for 4.46%).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AMZN", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

market_risk_premium = toolkit.get_market_risk_premium()

market_risk_premium.loc[
    ["United States", "Germany", "Japan", "Brazil", "India", "South Africa"],
    ["Country Risk Premium", "Total Equity Risk Premium"],
]
```

Which returns:

| Country       |   Country Risk Premium |   Total Equity Risk Premium |
|:--------------|-----------------------:|----------------------------:|
| United States |                 0.0023 |                      0.0446 |
| Germany       |                 0      |                      0.0423 |
| Japan         |                 0.0091 |                      0.0514 |
| Brazil        |                 0.0324 |                      0.0747 |
| India         |                 0.0285 |                      0.0708 |
| South Africa  |                 0.039  |                      0.0813 |

---

## get_commitment_of_traders
Get the CFTC Commitment of Traders (COT) report for the tickers the Toolkit was initialized with.

The Commitment of Traders (COT) report, published weekly by the U.S. Commodity Futures Trading Commission (CFTC), breaks down the open interest in futures markets by trader type: Non-Commercial (large speculators), Commercial (hedgers) and Non-Reportable (small traders), which shows the positioning in commodity, currency, interest rate and stock index futures markets. The report shows the positions of Tuesday and is published on Friday. It covers only the futures markets the CFTC tracks, so tickers without a corresponding futures contract (e.g. most individual equities) return no data.

Positioning can be read from the net position of the non-commercial traders (long minus short), as a share of open interest and against its own history: an extreme reading points to a crowded trade. The CFTC classifies as commercial the traders who use futures to hedge their business, so a large commercial net short in a commodity reflects the hedging of physical supply rather than a bearish view.

Next to the long and short positions of every group, the report gives each group's net position and the net of the non-commercial and commercial traders as a share of open interest. The shares of open interest are decimals (0.559 is 55.9%). The spread positions of the non-commercial traders (long and short in the same market) cancel out, so they are not part of the net, and the three net positions add up to zero, as every long contract has a short side.

The formula is as follows, with the names spaced where the columns have a hyphen (Non-Commercial Net) and OI Non Commercial Net and OI Commercial Net the columns % OI Non-Commercial Net and % OI Commercial Net:

$$
\text{Non Commercial Net} = \text{Non Commercial Long} - \text{Non Commercial Short}
$$

$$
\text{Commercial Net} = \text{Commercial Long} - \text{Commercial Short}
$$

$$
\text{Non Reportable Net} = \text{Non Reportable Long} - \text{Non Reportable Short}
$$

$$
\text{OI Non Commercial Net} = \frac{\text{Non Commercial Net}}{\text{Open Interest}}
$$

$$
\text{OI Commercial Net} = \frac{\text{Commercial Net}}{\text{Open Interest}}
$$

A positive net position means speculators hold more long than short contracts, and its share of open interest puts that in relation to the market's size. Commercial traders mostly use futures to hedge physical business, so their net short reflects hedging rather than a bearish view, and the report is as of Tuesday and published on Friday.

**Also known as:** COT report, CFTC positioning data, speculator/hedger positioning, net speculative position, managed money positioning.

**References:**

- source | FinancialModelingPrep, [COT Report](https://site.financialmodelingprep.com/developer/docs/stable/cot-report){:target="_blank"} (commitment-of-traders-report)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Commitment of Traders report for the specified tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.get_commitment_of_traders(
    show_columns=["Non-Commercial Long", "Non-Commercial Short", "Non-Commercial Net", "% OI Non-Commercial Net"]
).tail()
```

Which returns:

| date                |   Non-Commercial Long |   Non-Commercial Short |   Non-Commercial Net |   % OI Non-Commercial Net |
|:--------------------|----------------------:|-----------------------:|---------------------:|--------------------------:|
| 2025-12-02 00:00:00 |                261331 |                  43771 |               217560 |                  0.519869 |
| 2025-12-09 00:00:00 |                268485 |                  44599 |               223886 |                  0.517573 |
| 2025-12-16 00:00:00 |                280920 |                  46942 |               233978 |                  0.496671 |
| 2025-12-23 00:00:00 |                290161 |                  49461 |               240700 |                  0.489125 |
| 2025-12-30 00:00:00 |                275592 |                  44419 |               231173 |                  0.479745 |

---

## get_executives
Get the key executives of each company: their title, pay, gender, year of birth and whether they are still active.

A company's key executives are the officers who lead it. Financial Modeling Prep lists them with their title, pay, gender, year of birth and whether they are still active. The list shows who leads the company and how the leadership team is composed, which is useful when assessing management quality or when following a change at the top.

The list describes who leads the company and not how well they lead it, so a change in it is a change in the leadership team.

**Also known as:** management team, company officers, leadership.

**References:**

- source | FinancialModelingPrep, [Company Executives](https://site.financialmodelingprep.com/developer/docs/stable/company-executives){:target="_blank"} (key-executives)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The executives per ticker, indexed by their name. Pay is only
disclosed for the executives named in the proxy statement, so the best paid
come first and the executives without disclosed pay follow.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JPM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_executives(show_columns=["Title", "Year Born"])
```

Which returns:

| Name                 | Title                                                                             |   Year Born |
|:---------------------|:----------------------------------------------------------------------------------|------------:|
| Mary Callahan Erdoes | Chief Executive Officer of Asset & Wealth Management and Executive Vice President |        1967 |
| Douglas Petno        | CEO of the Commercial & Investment Bank and Co-President                          |        1966 |
| Troy Larry Rohrbaugh | CEO of Consumer & Community Banking and Co-President                              |        1970 |
| Jeremy Barnum        | Executive Vice President & Chief Financial Officer                                |        1973 |
| James Dimon          | Chairman & Chief Executive Officer                                                |        1956 |
| Jennifer A. Piepszak | Chief Operating Officer                                                           |        1971 |
| Daniel Eduardo Pinto | Vice Chairman                                                                     |        1963 |
| Todd Anthony Combs   | Head Strategic Investment Group of Security & Resiliency Initiative               |        1971 |
| Lori Ann Beer        | Global Chief Information Officer                                                  |        1968 |
| Elena A. Korablina   | MD, Firmwide Controller & Principal Accounting Officer                            |        1974 |

---

## get_executive_compensation
Get the compensation of each company's executives per year as reported in the proxy statement (DEF 14A): salary, bonus, stock and option awards, incentive plan compensation, other compensation and the total.

Executive compensation is what a company pays its executives each year, as it reports in the proxy statement (DEF 14A) it files with the SEC: the salary, bonus, stock and option awards, incentive plan compensation, other compensation and the total. Comparing pay with the company's performance shows how well management incentives are aligned with shareholders. The years cover the Toolkit's start and end date.

Each row is one person and one year, and the total is the sum of the parts. Stock and option awards are the values the proxy reports for the grant, so a year's total can swing with the timing of grants, and one executive's totals across years show the trend more reliably than executives compared with each other.

**Also known as:** executive pay, management compensation, proxy statement compensation.

**References:**

- source | FinancialModelingPrep, [Executive Compensation](https://site.financialmodelingprep.com/developer/docs/stable/executive-compensation){:target="_blank"} (governance-executive-compensation)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The compensation per ticker, indexed by year and executive.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JPM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.get_executive_compensation(show_columns=["Salary", "Incentive Plan Compensation"])
```

Which returns:

|      |                                                     |   Salary |   Incentive Plan Compensation |
|:-----|:----------------------------------------------------|---------:|------------------------------:|
| 2025 | Douglas Petno Co-CEO, Commercial & Investment Bank  |  1000000 |                      26500000 |
| 2025 | James Dimon Chairman and CEO                        |  1500000 |                      41500000 |
| 2025 | Jeremy Barnum CFO                                   |  1000000 |                      18500000 |
| 2025 | Mary Callahan Erdoes CEO, Asset & Wealth Management |  1000000 |                      30000000 |
| 2025 | Troy Rohrbaugh Co-CEO, Commercial & Investment Bank |  1000000 |                      26500000 |

---

## get_company_notes
Get the securities other than common stock that each company has registered for listing, mostly notes with their coupon and maturity in the title (e.g. "1.625% Notes due 2026") and the exchange they are listed on.

Besides its common stock, a company can register other securities for listing on an exchange, mostly notes with their coupon and maturity in the title (e.g. "1.625% Notes due 2026"). Financial Modeling Prep lists them with the exchange they are listed on. The list can include notes that have since matured or been redeemed and other securities such as depositary shares of preferred stock, so it shows which debt a company has listed rather than what is outstanding today.

The coupon and maturity in each title identify the note, so compare the maturity with today's date before treating a note as outstanding.

**Also known as:** listed debt, bonds issued, debt securities.

**References:**

- source | FinancialModelingPrep, [Company Notes](https://site.financialmodelingprep.com/developer/docs/stable/company-notes){:target="_blank"} (company-notes)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The notes per ticker, indexed by their title.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_company_notes(show_columns=["Exchange"])
```

Which returns:

| Title                        | Exchange   |
|:-----------------------------|:-----------|
| Floating Rate Notes Due 2019 | NYSE       |
| 0.000% Notes Due 2021        | NYSE       |
| 1.125% Notes Due 2022        | NYSE       |
| 0.75% Notes Due 2023         | NYSE       |
| 0.500% Notes Due 2024        | NYSE       |
| 1.875% Notes Due 2026        | NYSE       |
| 1.125% Notes Due 2027        | NYSE       |
| 1.625% Notes Due 2035        | NYSE       |
| 1.100% Notes Due 2036        | NYSE       |

---

## get_employee_count
Get the number of employees each company reported in its annual filings over time.

The employee count is the number of employees a company reports in its annual filings. The most recent figure is the current one and the earlier ones show how the workforce developed, which can be set against revenue or profit to see how productive the workforce is. The figures cover the Toolkit's start and end date.

A company reports the count once a year, so a change between two filings can reflect a restructuring or a reclassification as well as hiring.

**Also known as:** headcount, number of employees, workforce size.

**References:**

- source | FinancialModelingPrep, [Historical Employee Count](https://site.financialmodelingprep.com/developer/docs/stable/historical-employee-count){:target="_blank"} (historical-employee-count)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The employee count per reporting year (rows) and ticker (columns). The
year is the calendar year in which the fiscal year ends, the period of the annual
filing: Walmart's count at the end of January 2025 is 2025, a year after the label of
its financial statements for that fiscal year (2024), which follow the calendar year
holding most of it. A 52/53-week year ending in the first week of January
(2 January 2021) counts as the year before (2020). The revenue and net income per
employee match the counts on the period end dates, so they divide each year by the
headcount of that year.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["WMT", "AMZN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_employee_count()
```

Which returns:

| Period   |     WMT |    AMZN |
|:---------|--------:|--------:|
| 2021     | 2300000 | 1608000 |
| 2022     | 2300000 | 1541000 |
| 2023     | 2100000 | 1525000 |
| 2024     | 2100000 | 1556000 |
| 2025     | 2100000 | 1576000 |

---

## get_shares_float
Get the free float of each company: the number of shares available for public trading, the number of shares outstanding and the free float as the share of the outstanding shares that can be traded (as a decimal).

The free float is the number of a company's shares available for public trading. Financial Modeling Prep publishes it next to the number of shares outstanding and as a share of those outstanding shares, as a decimal. A low free float means few shares are available to trade.

A low free float means a small tradable supply, so the same buying or selling moves the price more, and it is read beside the trading volume rather than alone.

**Also known as:** free float, float shares, public float, share liquidity.

**References:**

- source | FinancialModelingPrep, [Company Share Float and Liquidity](https://site.financialmodelingprep.com/developer/docs/stable/shares-float){:target="_blank"} (shares-float)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The share float figures (rows) per ticker (columns).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["META", "GOOGL", "BRK-B"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_shares_float().loc[["Free Float"]]
```

Which returns:

|            |     META |    GOOGL |    BRK-B |
|:-----------|---------:|---------:|---------:|
| Free Float | 0.863739 | 0.893911 | 0.656007 |

---

## get_mergers_acquisitions
Get the mergers and acquisitions each company took part in, as the acquirer or as the target, based on the merger filings (S-4) with the SEC.

A merger or an acquisition is a deal in which one company takes over another, or two companies combine, and the deal is registered with the SEC in a merger filing (S-4). Financial Modeling Prep lists every deal a company took part in, as the acquirer or as the target, with the other party, the filing date and a link to the filing. The deals cover the Toolkit's start and end date.

A deal in the list may not have closed, so the list shows deal activity and not the outcome of the deals, and a long list is not in itself a measure of success.

**Also known as:** M&A, acquisitions, mergers, takeovers.

**References:**

- source | FinancialModelingPrep, [Search Mergers & Acquisitions](https://site.financialmodelingprep.com/developer/docs/stable/search-mergers-acquisitions){:target="_blank"} (mergers-acquisitions-search)
- source | FinancialModelingPrep, [Company Profile Data](https://site.financialmodelingprep.com/developer/docs/stable/profile-symbol){:target="_blank"} (profile)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The deals per ticker, indexed by their transaction date.

**Notes:**

- The search uses the company name from the profile, so the profile is retrieved first when it is not
available yet. Deals of companies with a similar name are left out: only the deals in which the ticker
itself is involved are kept.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CVX"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_mergers_acquisitions(show_columns=["Role", "Acquirer Name", "Target Name"])
```

Which returns:

| Transaction Date    | Role     | Acquirer Name   | Target Name      |
|:--------------------|:---------|:----------------|:-----------------|
| 2021-03-22 00:00:00 | Acquirer | CHEVRON CORP    | NBLX             |
| 2023-06-20 00:00:00 | Acquirer | CHEVRON CORP    | PDC Energy, Inc. |
| 2023-08-03 00:00:00 | Acquirer | CHEVRON CORP    | PDC              |
| 2024-02-26 00:00:00 | Acquirer | CHEVRON CORP    | Hess             |

---

## get_stock_splits
Get the stock splits of each company, with the split ratio as a numerator and denominator.

A stock split divides each share into several, or in a reverse split combines several into one. It changes the number of shares but not the value of the company, which is why historical prices are adjusted for splits. The split ratio is a numerator and a denominator: a 4-for-1 split has numerator 4 and denominator 1, while a reverse split has a numerator smaller than its denominator. The splits cover the Toolkit's start and end date.

Shares and price per share move inversely: a 4-for-1 split multiplies the share count by four and divides the price by four. Historical prices are already adjusted for splits, but a per-share figure reported before a split is not, so check its date against the split. An empty result means no split is recorded in the dates.

**Also known as:** share splits, reverse splits, split history.

**References:**

- source | FinancialModelingPrep, [Stock Split Details](https://site.financialmodelingprep.com/developer/docs/stable/splits-company){:target="_blank"} (splits)
- source | Yahoo Finance, through yfinance, for the tickers the plan does not cover.

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The splits per ticker, indexed by their date.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA", "AAPL", "TSLA", "GOOGL", "AMZN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
    end_date="2025-12-31",
)

toolkit.get_stock_splits()[["Numerator", "Denominator"]]
```

Which returns:

|       | Date       |   Numerator |   Denominator |
|:------|:-----------|------------:|--------------:|
| NVDA  | 2021-07-20 |           4 |             1 |
| NVDA  | 2024-06-10 |          10 |             1 |
| AAPL  | 2020-08-31 |           4 |             1 |
| TSLA  | 2020-08-31 |           5 |             1 |
| TSLA  | 2022-08-25 |           3 |             1 |
| GOOGL | 2022-07-18 |          20 |             1 |
| AMZN  | 2022-06-06 |          20 |             1 |

---

## get_insider_trade_statistics
Get quarterly statistics on the trades of each company's insiders.

Company insiders (officers, directors and large shareholders) report their trades in the company's shares on Form 4. Financial Modeling Prep sums these filings up per quarter: the number of acquisitions and disposals, their ratio, the number of shares acquired and disposed of, and the number of open market purchases and sales.

Purchases by insiders have been followed by higher returns, while their sales say less about the future (Lakonishok and Lee, 2001). Many disposals are routine, such as sales to cover taxes on vested stock awards. The statistics cover the Toolkit's start and end date.

A value above one means insiders acquired more than they disposed of in the quarter, and the open market purchases and sales are the discretionary trades, so they say more than the totals do.

**Also known as:** insider trading statistics, Form 4 statistics.

**References:**

- paper | Lakonishok, J., and Lee, I. (2001). "Are Insider Trades Informative?" The Review of Financial Studies, 14(1), 79-111.
- source | FinancialModelingPrep, [Insider Trade Statistics](https://site.financialmodelingprep.com/developer/docs/stable/insider-trade-statistics){:target="_blank"} (insider-trading/statistics)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The statistics per ticker, indexed by quarter.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["META"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2024-01-01",
    end_date="2025-12-31",
)

toolkit.get_insider_trade_statistics(show_columns=["Acquired Transactions", "Disposed Transactions"])
```

Which returns:

| Period   |   Acquired Transactions |   Disposed Transactions |
|:---------|------------------------:|------------------------:|
| 2024Q1   |                     206 |                    1965 |
| 2024Q2   |                      59 |                     322 |
| 2024Q3   |                      38 |                     664 |
| 2024Q4   |                      56 |                     487 |
| 2025Q1   |                      77 |                     992 |
| 2025Q2   |                      67 |                     194 |
| 2025Q3   |                      50 |                     271 |
| 2025Q4   |                      41 |                      82 |

---

## get_institutional_ownership
Get the institutional ownership of each company per quarter.

Institutional investment managers that manage over $100 million in US equities report their holdings every quarter in Form 13F. Financial Modeling Prep sums these filings up per company and quarter: the number of holders and its change, the shares and value they hold, their share of the shares outstanding and its change, the positions opened, increased, reduced and closed, the put/call ratio of the options they report and the share of the shares outstanding held by the ten largest holders.

Institutional ownership shows how widely professional investors hold a company. A rising number of holders and ownership points to growing interest, while many closed and reduced positions can signal the opposite. A high ownership of the ten largest holders means a few holders own much of the company. The demand of institutions moves share prices (Gompers and Metrick, 2001), and changes in institutional ownership go together with returns (Sias, Starks and Titman, 2006).

The ownership covers the Toolkit's start and end date.

**Also known as:** 13F holdings, institutional holders, institutional investors, ownership concentration.

**References:**

- paper | Gompers, P. A., and Metrick, A. (2001). "Institutional Investors and Equity Prices." The Quarterly Journal of Economics, 116(1), 229-259.
- paper | Sias, R. W., Starks, L. T., and Titman, S. (2006). "Changes in Institutional Ownership and Stock Returns: Assessment and Methodology." The Journal of Business, 79(6), 2869-2910.
- source | FinancialModelingPrep, [Positions Summary](https://site.financialmodelingprep.com/developer/docs/stable/positions-summary){:target="_blank"} (institutional-ownership/symbol-positions-summary)
- source | FinancialModelingPrep, [Filings Extract With Analytics By Holder](https://site.financialmodelingprep.com/developer/docs/stable/filings-extract-with-analytics-by-holder){:target="_blank"} (institutional-ownership/extract-analytics/holder)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The ownership per ticker, indexed by quarter.

**Notes:**

- The figures are dated by the quarter end the holdings are reported for, but the
filings only become public up to 45 days later. Each quarter shows from the day
its filing deadline has passed; a quarter still within its 45 days is left out,
as its totals are still filling up. Late and amended filings can still change a
quarter slightly afterwards.
- Ownership, Ownership Change and Top 10 Ownership are decimals of the shares
outstanding as Financial Modeling Prep reports them (0.63 is 63%), and the
changes compare with the previous quarter. Ownership Change is the change in
percentage points, as a decimal.
- 13F filings cover US-listed shares only, so companies listed elsewhere have no
data, and the filings include holdings managed for clients (index funds
included). Ownership can exceed 100% when shares are lent out and the borrowed
shares are held by another filer.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.get_institutional_ownership(
    show_columns=["Holders", "Ownership", "Ownership Change", "New Positions", "Closed Positions", "Top 10 Ownership"]
)
```

Which returns:

| Period   |   Holders |   Ownership |   Ownership Change |   New Positions |   Closed Positions |   Top 10 Ownership |
|:---------|----------:|------------:|-------------------:|----------------:|-------------------:|-------------------:|
| 2025Q1   |      5882 |      0.6263 |             0      |             167 |                240 |             0.3302 |
| 2025Q2   |      5893 |      0.6319 |             0.0056 |             206 |                212 |             0.332  |
| 2025Q3   |      5898 |      0.6165 |            -0.0155 |             204 |                198 |             0.3267 |
| 2025Q4   |      6416 |      0.6474 |             0.0309 |             733 |                210 |             0.3343 |

---

## get_congressional_trades
Get the trades members of the United States Congress disclosed in each company: who traded, when, which way and for how much.

Congressional trades are the trades that members of the Senate and the House of Representatives, their spouses and dependent children disclose under the STOCK Act of 2012: every trade over $1,000, in a Periodic Transaction Report within 45 days. Financial Modeling Prep collects these disclosures per company: who traded, when, which way and for how much. The amount is disclosed as a range, such as $1,001 - $15,000.

Studies of these trades disagree on whether they beat the market: Ziobrowski, Cheng, Boyd and Ziobrowski (2004) found that senators' purchases outperformed by about 12% a year in 1993-1998, while Eggers and Hainmueller (2013) found that the portfolios of members of Congress lagged the market in 2004-2008. They do show which companies lawmakers, who vote on the rules those companies work under, buy and sell.

The trades cover the Toolkit's start and end date, by the transaction date.

**Also known as:** congressional trading disclosures, STOCK Act disclosures, politician trades.

**References:**

- paper | Ziobrowski, A. J., Cheng, P., Boyd, J. W., and Ziobrowski, B. J. (2004). "Abnormal Returns from the Common Stock Investments of the U.S. Senate." Journal of Financial and Quantitative Analysis, 39(4), 661-676.
- paper | Eggers, A. C., and Hainmueller, J. (2013). "Capitol Losses: The Mediocre Performance of Congressional Stock Portfolios." The Journal of Politics, 75(2), 535-551.
- source | FinancialModelingPrep, [Senate Trading Activity](https://site.financialmodelingprep.com/developer/docs/stable/senate-trading){:target="_blank"} (senate-trades)
- source | FinancialModelingPrep, [U.S. House Trades](https://site.financialmodelingprep.com/developer/docs/stable/house-trading){:target="_blank"} (house-trades)

**Args:**

- <u>chamber (str):</u> The chamber whose members' trades to get. Options are: "senate" (the Senate), "house" (the
House of Representatives), "both" (the trades of both). Defaults to "both".
- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The trades per ticker, indexed by transaction date, with the Disclosure Date, the Chamber,
the member's Name and District, the Owner (the member, a spouse, a child or a joint account), the
Asset Description and Asset Type, the Type of trade (a purchase, a full or partial sale or an exchange),
the Amount as disclosed with its lower (Amount Low) and upper (Amount High) bound in US dollars, and
the Link to the disclosure. An open-ended amount such as "Over $50,000,000" has no upper
bound (NaN).

**Notes:**

A company no member traded in the date range returns no data and stays
among the Toolkit's tickers.

Amount Low and Amount High give the disclosed range as numbers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2026-07-01",
    end_date="2026-11-30",
)

toolkit.get_congressional_trades(show_columns=["Chamber", "Name", "Type", "Amount"])
```

Which returns:

| Transaction Date    | Chamber   | Name                 | Type           | Amount              |
|:--------------------|:----------|:---------------------|:---------------|:--------------------|
| 2026-07-21 00:00:00 | Senate    | Shelley Moore Capito | Sale (Partial) | $1,001 - $15,000    |
| 2026-07-30 00:00:00 | House     | Rich McCormick       | Sale           | $1,001 - $15,000    |
| 2026-08-13 00:00:00 | House     | Cleo Fields          | Purchase       | $1,001 - $15,000    |
| 2026-08-13 00:00:00 | House     | Ed Case              | Purchase       | $1,001 - $15,000    |
| 2026-08-18 00:00:00 | House     | John J. McGuire      | Sale (Partial) | $1,001 - $15,000    |
| 2026-08-20 00:00:00 | House     | Scott Franklin       | Sale           | $1,001 - $15,000    |
| 2026-08-20 00:00:00 | House     | Scott Franklin       | Sale           | $1,001 - $15,000    |
| 2026-09-04 00:00:00 | House     | Ro Khanna            | Sale           | $1,001 - $15,000    |
| 2026-09-08 00:00:00 | House     | Cleo Fields          | Purchase       | $1,001 - $15,000    |
| 2026-09-08 00:00:00 | House     | Kevin Hern           | Sale           | $1,001 - $15,000    |
| 2026-09-08 00:00:00 | House     | Kevin Hern           | Sale           | $1,001 - $15,000    |
| 2026-09-08 00:00:00 | House     | Kevin Hern           | Sale           | $1,001 - $15,000    |
| 2026-09-08 00:00:00 | House     | Kevin Hern           | Sale           | $1,001 - $15,000    |
| 2026-09-08 00:00:00 | House     | Kevin Hern           | Sale           | $1,001 - $15,000    |
| 2026-09-22 00:00:00 | House     | Pete Sessions        | Sale           | $100,001 - $250,000 |
| 2026-10-02 00:00:00 | House     | Ro Khanna            | Purchase       | $15,001 - $50,000   |
| 2026-10-02 00:00:00 | House     | Pete Sessions        | Sale           | $250,001 - $500,000 |
| 2026-10-14 00:00:00 | House     | Harriet Hageman      | Sale           | $1,001 - $15,000    |
| 2026-10-21 00:00:00 | Senate    | Shelley Moore Capito | Sale (Partial) | $1,001 - $15,000    |
| 2026-11-16 00:00:00 | House     | Ed Case              | Purchase       | $1,001 - $15,000    |

---

## get_beneficial_ownership
Get the major shareholders of each company: the investors that own more than 5% of a class of its shares, from their Schedule 13D and 13G filings.

Beneficial ownership filings are the Schedule 13D, or the short Schedule 13G for passive investors such as index funds, that anyone who comes to own more than 5% of a class of a company's voting shares files with the SEC within days (Section 13(d) of the Securities Exchange Act), with an amendment when the holding changes materially. Each filing gives the shares the investor owns, the power to vote and to sell them, alone or shared with others, and its percentage of the class. A new 13D in particular can announce an activist investor, which comes with positive abnormal returns around the filing (Brav, Jiang, Partnoy and Thomas, 2008).

The filings cover the Toolkit's start and end date, by the filing date.

A 13D is filed by an investor with an active intent and a 13G by a passive holder such as an index fund, so the form shows what kind of holder it is. The percentage is the stake on the filing date, which can be months old, so check the date before reading it as current.

**Also known as:** 13D filings, 13G filings, major holders, 5% holders, blockholders, activist stakes.

**References:**

- paper | Brav, A., Jiang, W., Partnoy, F., and Thomas, R. (2008). "Hedge Fund Activism, Corporate Governance, and Firm Performance." The Journal of Finance, 63(4), 1729-1775.
- source | FinancialModelingPrep, [Acquisition Ownership](https://site.financialmodelingprep.com/developer/docs/stable/acquisition-ownership){:target="_blank"} (acquisition-of-beneficial-ownership)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The filings per ticker, indexed by filing date, with the Reporting Person, its Type (such as
IA for an investment adviser), Citizenship or Place of Organization, the Amount Beneficially Owned
(shares), the Percent of Class (a decimal), the Sole and Shared Voting Power and Sole and Shared
Dispositive Power (shares), the Accepted Date, the CUSIP and the URL of the filing.

**Notes:**

A filing names one reporting person per row; a group that files together has a row per member. A
company without filings in the date range returns no data and stays among
the Toolkit's tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2026-11-30",
)

toolkit.get_beneficial_ownership(show_columns=["Reporting Person", "Percent of Class"])
```

Which returns:

| Filing Date         | Reporting Person            |   Percent of Class |
|:--------------------|:----------------------------|-------------------:|
| 2025-07-29 00:00:00 | The Vanguard Group          |             0.0947 |
| 2026-03-26 00:00:00 | The Vanguard Group          |             0      |
| 2026-04-29 00:00:00 | Vanguard Capital Management |             0.0748 |

---

## get_mutual_fund_holders
Get the mutual funds that hold each company: the shares each fund holds, how that changed since its previous disclosure and how much of the fund the company makes up.

Registered funds disclose their portfolio holdings every quarter in Form N-PORT. Where the institutional ownership sums up the 13F filings of every investment manager, the mutual fund holders are the funds themselves, largest holding first, with the change in shares since each fund's previous report showing which funds are buying and which are selling.

The holders are those of each fund's latest disclosure, whatever the Toolkit's dates, so the date of the positions differs between funds.

The change in shares since the previous report shows whether a fund is buying or selling, and the weight is the company's share of the fund, so a large weight means the fund is concentrated in the company and not that it owns much of the company.

**Also known as:** fund holders, mutual fund ownership, N-PORT holdings.

**References:**

- source | FinancialModelingPrep, [Mutual Fund & ETF Disclosure](https://site.financialmodelingprep.com/developer/docs/stable/latest-disclosures){:target="_blank"} (funds/disclosure-holders-latest)

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The holders per ticker, indexed by fund (Holder) with the most shares first, with the Shares
held, the Change in shares since the fund's previous disclosure, the Weight of the company in the fund
(a decimal), the Date Reported and the fund's CIK.

**Notes:**

A company without fund holders returns no data and stays among the Toolkit's
tickers. The ETFs that hold a company come from the ETF holders.

Date Reported is the date of each fund's positions.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2026-01-01",
    end_date="2026-11-30",
)

toolkit.get_mutual_fund_holders().head()
```

Which returns:

| Holder                        |     Shares |   Change |   Weight | Date Reported   |        CIK |
|:------------------------------|-----------:|---------:|---------:|:----------------|-----------:|
| VANGUARD INDEX FUNDS          | 1010329645 | -6668424 |   0.0618 | 2026-09-30      | 0000036405 |
| iSHARES TRUST                 |  334481010 | -8103745 |   0.0277 | 2026-09-30      | 0001100663 |
| FIDELITY CONCORD STREET TRUST |  252647178 |  3579909 |   0.0566 | 2026-08-31      | 0000819118 |
| SPDR S&P 500 ETF TRUST        |  179068000 |  1101954 |   0.0737 | 2026-09-30      | 0000884394 |
| INVESCO QQQ TRUST, SERIES 1   |  110420418 | -2511990 |   0.0733 | 2026-09-30      | 0001067839 |

---

## get_short_volume
Get the daily short sale volume of each company.

Short sale volume is the number of shares sold short during a day. FINRA publishes it in its Reg SHO files, one per trading day from August 2018, for securities listed in the United States. Next to the shares sold short come the short exempt shares among them, the total number of shares reported to FINRA and the short volume ratio, the short volume divided by the total volume as a decimal. The z-score of that ratio, (ratio − mean) / sample standard deviation over the trading days of the window before each day, shows how unusual a day is without the day being part of its own comparison. A ratio well above its usual level means an unusually large share of the day's selling was short selling.

Short sale volume is not short interest, the short positions still open, which FINRA publishes twice a month through api.finra.org. Market makers also sell short to fill buy orders, so short volume is part of ordinary trading. Heavy short selling predicts lower returns in the following weeks (Boehmer, Jones and Zhang, 2008; Diether, Lee and Werner, 2009).

The short volume ratio is the share of the day's volume sold short, as a decimal, so 0.4 is 40%. Its z-score compares the day with the ratio over the earlier days, so it marks an unusual day for that company and is not comparable across companies. Short volume is not short interest, the positions still open, which is read from the short interest data.

**Also known as:** short sale volume, short volume ratio, daily short volume, Reg SHO short volume.

**References:**

- paper | Boehmer, E., Jones, C. M., and Zhang, X. (2008). "Which Shorts Are Informed?" The Journal of Finance, 63(2), 491-527.
- paper | Diether, K. B., Lee, K.-H., and Werner, I. M. (2009). "Short-Sale Strategies and Return Predictability." The Review of Financial Studies, 22(2), 575-607.
- source | FINRA, [Daily Short Sale Volume Files, Consolidated NMS](https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data/daily-short-sale-volume-files){:target="_blank"} (CNMSshvol)

**Args:**

- <u>history_days (int &#124; None):</u> The number of calendar days before the Toolkit's end date to
retrieve, never before its start date. Defaults to 92, about three months. None
retrieves the Toolkit's whole date range (one download per trading day).
- <u>window (int):</u> The number of earlier trading days the z-score compares with.
Defaults to 20, about a month.
- <u>rounding (int &#124; None):</u> The number of decimals to round the results to. Defaults to
None, which uses the rounding of the Toolkit.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Short Volume, Short Exempt Volume, Total Volume, Short Volume
Ratio and Short Volume Ratio Z-Score per ticker (columns) per trading day (index).

**Notes:**

Short Volume Ratio = Short Volume / Total Volume. A ticker FINRA has no data for
is left out with a warning.

The total volume is only the volume reported to FINRA's facilities (the Trade Reporting Facilities, where
off-exchange trades are reported, and the Alternative Display Facility), not the consolidated volume of
all exchanges, so it is lower than the volume of the historical data. The short volume includes the short
exempt volume, and volumes include fractional shares.

A ticker with an exchange suffix (such as ASML.AS) has no data. Each day is a separate download of about
half a megabyte, so only the days of history before the Toolkit's end date are retrieved, by default about
three months (some 65 files, a few seconds). The days are cached per ticker, so a rerun only downloads the
days that are new.

The z-score is empty for the first days of the window.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GME"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2026-09-01",
    end_date="2026-10-30",
)

toolkit.get_short_volume().drop(columns="Short Exempt Volume").tail()
```

Which returns:

| Date       |   Short Volume |   Total Volume |   Short Volume Ratio |   Short Volume Ratio Z-Score |
|:-----------|---------------:|---------------:|---------------------:|-----------------------------:|
| 2026-10-26 |    1.64656e+06 |    3.75988e+06 |               0.4379 |                      -2.0905 |
| 2026-10-27 |    1.34555e+06 |    2.42539e+06 |               0.5548 |                      -0.5315 |
| 2026-10-28 |    1.51079e+06 |    2.53413e+06 |               0.5962 |                       0.0279 |
| 2026-10-29 |    1.34307e+06 |    2.34151e+06 |               0.5736 |                      -0.2147 |
| 2026-10-30 |    2.39821e+06 |    4.14535e+06 |               0.5785 |                      -0.1479 |

---

## get_short_interest
Get the short interest of each company: the shares sold short and not yet bought back, twice a month, with the days to cover and the short interest as a share of the float.

Short interest is the number of shares sold short and not yet bought back. FINRA collects it from its member firms under Rule 4560 for the settlement dates in the middle and at the end of each month, and publishes each settlement date about a week and a half later, so the latest figure lags today. Its history starts at the end of 2017 and covers securities listed in the United States only.

Next to the short interest come the average daily volume over the reporting cycle up to the settlement date, the days to cover (how many days of that volume the short positions amount to) and the short interest to float (the part of the shares available for public trading that is sold short, as a decimal). A high and rising short interest shows that many investors bet on a fall; with many days to cover, buying back the shares takes long and can drive the price up sharply (a short squeeze).

Short interest counts the positions still open at the settlement date, unlike the daily short sale volume of the short volume, which counts every short sale of the day, also those closed again soon after.

The formulas are as follows:

$$
\text{Days to Cover} = \frac{\text{Short Interest}}{\text{Average Daily Volume}}
$$

$$
\text{Short Interest to Float} = \frac{\text{Short Interest}}{\text{Float Shares}}
$$

$$
\text{Float Shares} = \frac{\text{Float Today} \cdot \left(\frac{\text{Shares Outstanding}}{\text{Shares Outstanding Today}}\right)}{\text{Split Ratio}}
$$

The data is published twice a month for each settlement date and only after a delay, so read a change between settlement dates rather than the latest figure as the current position.

**Also known as:** short interest, days to cover, short interest ratio, short float, short interest as a percentage of float, Rule 4560.

**References:**

- paper | Dechow, P. M., Hutton, A. P., Meulbroek, L., and Sloan, R. G. (2001). "Short-Sellers, Fundamental Analysis, and Stock Returns." Journal of Financial Economics, 61(1), 77-106.
- paper | Asquith, P., Pathak, P. A., and Ritter, J. R. (2005). "Short Interest, Institutional Ownership, and Stock Returns." Journal of Financial Economics, 78(2), 243-276.
- paper | Hong, H., Li, W., Ni, S. X., Scheinkman, J. A., and Yan, P. (2015). "Days to Cover and Stock Returns." NBER Working Paper 21166.

**Args:**

- <u>rounding (int &#124; None):</u> The number of decimals to round the results to. Defaults to
None, which uses the rounding of the Toolkit.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Short Interest, Average Daily Volume, Days to Cover and Short
Interest to Float per ticker (columns) per settlement date (index), between the
Toolkit's start and end date.

**Notes:**

- The average daily volume is FINRA's: the consolidated volume of the business days
since the previous settlement date, without trades that are not reported to the
tape, so the days to cover match FINRA's own figure.
- The short interest and the volume are in the shares of each settlement date, so they jump at a stock split:
after a 4-for-1 split, four times as many shares are sold short.
- The float has no history, so that of an earlier settlement date is estimated from today's, with the
weighted average shares of the financial statements and the stock splits since (not the spin-offs). The part of the shares
that insiders and other long-term owners hold is taken to be the same as today. Without an API key, or for a
company the float is unknown for (or reported as less than 1% of the shares, an error in the source), the
Short Interest to Float is NaN.
- A ticker FINRA has no short interest for is left out with a warning.
- A ticker with an exchange suffix (such as ASML.AS) has no data.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GME"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2026-08-01",
    end_date="2026-11-27",
)

toolkit.get_short_interest()
```

Which returns:

| Date       |   Short Interest |   Average Daily Volume |   Days to Cover |   Short Interest to Float |
|:-----------|-----------------:|-----------------------:|----------------:|--------------------------:|
| 2026-08-14 |      5.40366e+07 |            1.01713e+07 |          5.3126 |                    0.1283 |
| 2026-08-31 |      5.699e+07   |            5.86424e+06 |          9.7182 |                    0.1351 |
| 2026-09-15 |      3.90691e+07 |            9.10597e+06 |          4.2905 |                    0.0926 |
| 2026-09-30 |      4.26737e+07 |            1.07279e+07 |          3.9778 |                    0.1011 |
| 2026-10-15 |      4.80316e+07 |            1.20036e+07 |          4.0014 |                    0.1138 |
| 2026-10-30 |      4.23938e+07 |            8.08133e+06 |          5.2459 |                    0.1005 |
| 2026-11-13 |      4.10544e+07 |            5.97783e+06 |          6.8678 |                    0.0973 |

---

## get_stock_grades
Get the grades analysts gave each company: per date and grading company the previous and the new grade, and whether the grade was upgraded, downgraded or maintained.

Stock grades are the grades analysts give the companies they follow, changed as their view changes. Financial Modeling Prep lists every grade per date and grading company, with the previous and the new grade and whether the grade was upgraded, downgraded or maintained. Following how the grades change over time shows how sentiment among analysts develops. The grades cover the Toolkit's start and end date.

The grades are each firm's own labels, so read the direction in the Action column rather than comparing labels across firms. A period without rows means no grade was published in it, not that the view stayed the same.

**Also known as:** analyst ratings, upgrades and downgrades, analyst grades.

**References:**

- source | FinancialModelingPrep, [Stock Grades](https://site.financialmodelingprep.com/developer/docs/stable/grades){:target="_blank"} (grades)
- source | Yahoo Finance, through yfinance, without a key or plan: the grades of companies listed in the United States.

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The grades per ticker, indexed by date and grading company.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NKE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-10-01",
    end_date="2025-12-31",
)

toolkit.get_stock_grades()
```

Which returns:

|            |                       | Previous Grade   | New Grade      | Action   |
|:-----------|:----------------------|:-----------------|:---------------|:---------|
| 2025-10-01 | Barclays              | Equal Weight     | Equal Weight   | Maintain |
| 2025-10-01 | JP Morgan             | Overweight       | Overweight     | Maintain |
| 2025-10-01 | Morgan Stanley        | Equal Weight     | Equal Weight   | Maintain |
| 2025-10-01 | Needham               | Buy              | Buy            | Maintain |
| 2025-10-01 | Piper Sandler         | Overweight       | Overweight     | Maintain |
| 2025-10-01 | Stifel                | Hold             | Hold           | Maintain |
| 2025-10-01 | Telsey Advisory Group | Market Perform   | Market Perform | Maintain |
| 2025-10-01 | Truist Securities     | Buy              | Buy            | Maintain |
| 2025-10-02 | Keybanc               | Sector Weight    | Overweight     | Upgrade  |
| 2025-11-13 | Wells Fargo           | Equal Weight     | Overweight     | Upgrade  |
| 2025-12-09 | Citigroup             | Neutral          | Neutral        | Maintain |
| 2025-12-10 | Telsey Advisory Group | Market Perform   | Market Perform | Maintain |
| 2025-12-12 | BTIG                  | Buy              | Buy            | Maintain |
| 2025-12-19 | B of A Securities     | Buy              | Buy            | Maintain |
| 2025-12-19 | Barclays              | Equal Weight     | Equal Weight   | Maintain |
| 2025-12-19 | Bernstein             | Outperform       | Outperform     | Maintain |
| 2025-12-19 | Citigroup             | Neutral          | Neutral        | Maintain |
| 2025-12-19 | Goldman Sachs         | Buy              | Buy            | Maintain |
| 2025-12-19 | Guggenheim            | Buy              | Buy            | Maintain |
| 2025-12-19 | Needham               | Buy              | Buy            | Maintain |
| 2025-12-19 | Piper Sandler         | Overweight       | Overweight     | Maintain |
| 2025-12-19 | Stifel                | Hold             | Hold           | Maintain |
| 2025-12-19 | Telsey Advisory Group | Market Perform   | Market Perform | Maintain |
| 2025-12-19 | Truist Securities     | Buy              | Buy            | Maintain |
| 2025-12-19 | UBS                   | Neutral          | Neutral        | Maintain |
| 2025-12-19 | Wells Fargo           | Overweight       | Overweight     | Maintain |

---

## get_price_targets
Get the analysts' price targets of each company and the measures they are read with.

A price target is the share price an analyst expects in about twelve months. The consensus target relative to today's price shows how much upside analysts see, the range of the targets how much they disagree, and the change in the average target whether they have been raising or cutting their targets.

Financial Modeling Prep publishes the current targets, and the measures read from them are:

- Target Consensus, Target Median, Target High and Target Low: the current targets.
- Price: the latest traded share price (the quote).
- Upside: Target Consensus / Price − 1.
- Dispersion: (Target High − Target Low) / Target Consensus. Dispersion in analysts' forecasts is a measure of disagreement, studied for earnings forecasts by Diether, Malloy and Scherbina (2002).
- Revision Momentum: Last Quarter Average / Last Year Average − 1, positive when the targets published over the last quarter are higher than those of the last year.
- Latest Target Date and Days Since Latest Target: the date of the most recent target and the calendar days since. The consensus is made of every analyst's current target, so when no target was published for a while it can be months old; the Last Month and Last Quarter Count and Average are the recent consensus.
- Last Month, Last Quarter, Last Year and All Time Count and Average: the number of targets published in each window and their average.

The targets are today's, whatever the Toolkit's dates. The targets as they were published over time come from the price target history.

Upside is the consensus target over today's price, minus one, so a positive value means analysts expect a gain from today's quote. Dispersion is the range of targets over the consensus, where a wide range means the analysts disagree, and Revision Momentum compares the last quarter's average target with the last year's, so a positive value means targets have been raised. The Latest Target Date shows how old the consensus is, since it can rest on targets that are months old.

**Also known as:** analyst price target, consensus price target, target upside, stale price targets.

**References:**

- paper | Diether, K. B., Malloy, C. J., and Scherbina, A. (2002). "Differences of Opinion and the Cross Section of Stock Returns." The Journal of Finance, 57(5), 2113-2141.
- source | FinancialModelingPrep, [Price Target Consensus](https://site.financialmodelingprep.com/developer/docs/stable/price-target-consensus){:target="_blank"} (price-target-consensus)
- source | FinancialModelingPrep, [Price Target Summary](https://site.financialmodelingprep.com/developer/docs/stable/price-target-summary){:target="_blank"} (price-target-summary)
- source | FinancialModelingPrep, [Price Target News](https://site.financialmodelingprep.com/developer/docs/stable/price-target-news){:target="_blank"} (price-target-news)
- source | FinancialModelingPrep, [Stock Quote](https://site.financialmodelingprep.com/developer/docs/stable/quote){:target="_blank"} (quote)
- source | Yahoo Finance, through yfinance, without a key or plan: the current targets, and for companies listed in the United States the number and average per window.

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The price targets and their measures with a column per ticker.
Upside, Dispersion and Revision Momentum are decimals (0.05 is 5%), the Latest
Target Date is text (YYYY-MM-DD).

**Notes:**

A window without published targets has no average (NaN). The targets are those
of the analysts covered by Financial Modeling Prep, so they can differ from
other data providers' consensus.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "NVDA", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.get_price_targets()
```

Which returns:

|                          | AAPL       | NVDA       | MSFT       |
|:-------------------------|:-----------|:-----------|:-----------|
| Target Consensus         | 341.03     | 252.63     | 617.97     |
| Target Median            | 352.5      | 230.0      | 630.0      |
| Target High              | 400.0      | 465.0      | 750.0      |
| Target Low               | 245.0      | 78.0       | 440.0      |
| Price                    | 354.05     | 129.86     | 476.88     |
| Upside                   | -0.0368    | 0.9454     | 0.2959     |
| Dispersion               | 0.4545     | 1.5319     | 0.5016     |
| Revision Momentum        | 0.0702     | -0.1827    | 0.0795     |
| Latest Target Date       | 2026-11-04 | 2026-12-07 | 2026-12-08 |
| Days Since Latest Target | 35.0       | 2.0        | 1.0        |
| Last Month Count         | 0.0        | 28.0       | 4.0        |
| Last Month Average       |            | 233.71     | 647.5      |
| Last Quarter Count       | 17.0       | 32.0       | 39.0       |
| Last Quarter Average     | 354.29     | 238.41     | 632.64     |
| Last Year Count          | 59.0       | 97.0       | 101.0      |
| Last Year Average        | 331.04     | 291.7      | 586.06     |
| All Time Count           | 277.0      | 371.0      | 310.0      |
| All Time Average         | 240.05     | 159.08     | 472.93     |

---

## get_price_target_history
Get every price target analysts published for each company.

Every price target is a dated forecast of the share price about a year ahead. Financial Modeling Prep lists every target analysts published per date and analyst company: the target (adjusted for stock splits), the share price when it was published and the upside it implied at that moment, and the analyst company's previous target with the change. Following the targets over time shows how analysts revise their expectations, and unlike today's consensus each row only uses what was known on its date.

A previous target is the analyst company's target before this one, when it published one in the year before: a price target looks about a year ahead, so an older one no longer stands. Without one, the target is new coverage (an initiation, or a company returning after more than a year). The target change is the price target over the previous target, minus one.

The targets cover the Toolkit's start and end date; the previous targets are looked up over the year before the start date as well.

The price target history lists every target an analyst published, with the share price on that date and the upside it implied then, so each row is a revision as it happened. A positive target change means the analyst raised its target over its own previous one, and a missing previous target means new coverage rather than an unchanged view, so count those rows separately. Upside is measured against the share price on the publication date, not today's quote, so compare a target with the price it was set against rather than with the current price.

**Also known as:** price target changes, analyst target revisions, price target news.

**References:**

- source | FinancialModelingPrep, [Price Target News](https://site.financialmodelingprep.com/developer/docs/stable/price-target-news){:target="_blank"} (price-target-news)
- source | Yahoo Finance, through yfinance, without a key or plan: the targets of companies listed in the United States, adjusted for the stock splits since, with the closing price of the trading day before.

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The price targets per ticker, indexed by date and analyst company,
with the Price Target, the Price When Posted, the Implied Upside
(Price Target / Price When Posted − 1, a decimal), the Previous Target, the
Previous Date (text, YYYY-MM-DD) and the Target Change (a decimal).

**Notes:**

The targets come from the news articles that report them. A target reported by
several publishers on the same day is kept once; a change of target that no
article reported is missing, so the previous target can be older than the
company's last change. The news sometimes lists a target under another analyst
company than the article names; such a target is credited to the company the
article's title names, or dropped when the article already lists that company.

Previous Target and Previous Date hold the previous target, and Target Change is Price Target / Previous
Target − 1.

The median of the latest target per company over a window against the same companies' previous targets
follows from these columns, e.g. with history.loc["2026-11-09":].groupby(level="Analyst Company").last().

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-11-01",
    end_date="2025-11-30",
)

toolkit.get_price_target_history(
    show_columns=["Price Target", "Implied Upside", "Previous Target", "Target Change"]
)
```

Which returns:

| Date       | Analyst Company      |   Price Target |   Implied Upside |   Previous Target |   Target Change |
|:-----------|:---------------------|---------------:|-----------------:|------------------:|----------------:|
| 2025-11-03 | Loop Capital Markets |            350 |           0.7285 |               250 |          0.4    |
| 2025-11-14 | Wells Fargo          |            265 |           0.4208 |                   |                 |
| 2025-11-20 | Barclays             |            275 |           0.4163 |               240 |          0.1458 |
| 2025-11-20 | Bernstein            |            275 |           0.4744 |                   |                 |
| 2025-11-20 | Deutsche Bank        |            215 |           0.1527 |               140 |          0.5357 |
| 2025-11-20 | Evercore ISI         |            352 |           0.9067 |               261 |          0.3487 |
| 2025-11-20 | Jefferies            |            250 |           0.2814 |               220 |          0.1364 |
| 2025-11-20 | KeyBanc              |            275 |           0.4477 |               190 |          0.4474 |
| 2025-11-20 | Mizuho Securities    |            245 |           0.3271 |               235 |          0.0426 |
| 2025-11-20 | Morgan Stanley       |            235 |           0.2599 |               210 |          0.119  |
| 2025-11-20 | Raymond James        |            272 |           0.5058 |               150 |          0.8133 |
| 2025-11-20 | Robert W. Baird      |            275 |           0.4744 |               225 |          0.2222 |
| 2025-11-20 | Susquehanna          |            250 |           0.3403 |                   |                 |

---

## get_analyst_recommendations
Get how many analysts recommend each company as a strong buy, buy, hold, sell or strong sell, per month.

Analyst recommendations rate the companies analysts follow as a strong buy, buy, hold, sell or strong sell. Financial Modeling Prep counts these recommendations per company and month, with the number of analysts, the share of them recommending a (strong) buy and the mean recommendation on the conventional scale from 1 (strong buy) to 5 (strong sell), as used by I/B/E/S and Zacks. A falling mean recommendation means analysts are turning more positive; changes in consensus recommendations predict returns (Jegadeesh, Kim, Krische and Lee, 2004).

The counts cover the Toolkit's start and end date.

A falling Mean Recommendation means the average view has become more positive, and the Buy Share is the fraction of analysts rating buy or strong buy. Read a move in the mean against the number of analysts behind it, because a month with few analysts can shift the mean on one rating, and the Buy Share is blank in a month without analysts.

**Also known as:** buy/hold/sell ratings, recommendation trends.

**References:**

- paper | Barber, B., Lehavy, R., McNichols, M., and Trueman, B. (2001). "Can Investors Profit from the Prophets? Security Analyst Recommendations and Stock Returns." Journal of Finance, 56(2), 531-563.
- paper | Jegadeesh, N., Kim, J., Krische, S. D., and Lee, C. M. C. (2004). "Analyzing the Analysts: When Do Recommendations Add Value?" The Journal of Finance, 59(3), 1083-1124.
- source | FinancialModelingPrep, [Historical Stock Grades](https://site.financialmodelingprep.com/developer/docs/stable/historical-grades){:target="_blank"} (grades-historical)
- source | Yahoo Finance, through yfinance, without a key or plan: the latest four months.

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The recommendations per ticker, indexed by month, with the Strong
Buy, Buy, Hold, Sell and Strong Sell counts, the number of Analysts, the Buy
Share (a decimal) and the Mean Recommendation.

**Notes:**

The mean recommendation is (1 × Strong Buy + 2 × Buy + 3 × Hold + 4 × Sell +
5 × Strong Sell) / Analysts. The individual grade changes behind the counts come
from the stock grades.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-07-01",
    end_date="2025-12-31",
)

toolkit.get_analyst_recommendations()
```

Which returns:

|      | Date       |   Strong Buy |   Buy |   Hold |   Sell |   Strong Sell |   Analysts |   Buy Share |   Mean Recommendation |
|:-----|:-----------|-------------:|------:|-------:|-------:|--------------:|-----------:|------------:|----------------------:|
| AAPL | 2025-07-01 |            6 |    23 |     18 |      2 |             1 |         50 |      0.58   |                2.38   |
| AAPL | 2025-08-01 |            5 |    23 |     15 |      1 |             1 |         45 |      0.6222 |                2.3333 |
| AAPL | 2025-09-01 |            5 |    23 |     15 |      1 |             3 |         47 |      0.5957 |                2.4468 |
| AAPL | 2025-10-01 |            6 |    24 |     15 |      2 |             3 |         50 |      0.6    |                2.44   |
| AAPL | 2025-11-01 |            5 |    24 |     15 |      1 |             3 |         48 |      0.6042 |                2.4375 |
| AAPL | 2025-12-01 |            5 |    24 |     15 |      1 |             3 |         48 |      0.6042 |                2.4375 |
| NVDA | 2025-07-01 |           12 |    49 |      7 |      1 |             0 |         69 |      0.8841 |                1.9565 |
| NVDA | 2025-08-01 |           11 |    49 |      6 |      1 |             1 |         68 |      0.8824 |                2      |
| NVDA | 2025-09-01 |           11 |    48 |      6 |      1 |             0 |         66 |      0.8939 |                1.9545 |
| NVDA | 2025-10-01 |           11 |    49 |      5 |      1 |             0 |         66 |      0.9091 |                1.9394 |
| NVDA | 2025-11-01 |           11 |    50 |      4 |      1 |             0 |         66 |      0.9242 |                1.9242 |
| NVDA | 2025-12-01 |           11 |    49 |      3 |      1 |             0 |         64 |      0.9375 |                1.9062 |

---

## get_analyst_consensus
Get how many analysts recommend each company as a strong buy, buy, hold, sell or strong sell today, and the consensus of those recommendations.

The analyst consensus sums up the recommendations of the analysts who follow a company, each a strong buy, buy, hold, sell or strong sell. Next to today's counts come the number of analysts, the share of them recommending a (strong) buy, the mean recommendation on the conventional scale from 1 (strong buy) to 5 (strong sell), as used by I/B/E/S and Zacks, and the consensus Financial Modeling Prep draws from the counts (such as "Buy"). Analysts' recommendations, and the changes in them, predict returns (Womack, 1996; Barber, Lehavy, McNichols and Trueman, 2001).

The consensus is today's, whatever the Toolkit's dates; the analyst recommendations give the counts per month.

The formula is as follows:

$$
\text{Analysts} = \text{Strong Buy} + \text{Buy} + \text{Hold} + \text{Sell} + \text{Strong Sell}
$$

$$
\text{Buy Share} = \frac{\text{Strong Buy} + \text{Buy}}{\text{Analysts}}
$$

$$
\text{Mean Recommendation} = \frac{1 \cdot \text{Strong Buy} + 2 \cdot \text{Buy} + 3 \cdot \text{Hold} + 4 \cdot \text{Sell} + 5 \cdot \text{Strong Sell}}{\text{Analysts}}
$$

The consensus label is FMP's summary of the same counts and not a second, independent opinion, so read it with the counts behind it. Because it is a single snapshot, read it against the monthly counts in the analyst recommendations to see whether the view has moved.

**Also known as:** consensus rating, street consensus.

**References:**

- paper | Womack, K. L. (1996). "Do Brokerage Analysts' Recommendations Have Investment Value?" The Journal of Finance, 51(1), 137-167.
- paper | Barber, B., Lehavy, R., McNichols, M., and Trueman, B. (2001). "Can Investors Profit from the Prophets? Security Analyst Recommendations and Stock Returns." Journal of Finance, 56(2), 531-563.
- source | FinancialModelingPrep, [Stock Grades Summary](https://site.financialmodelingprep.com/developer/docs/stable/grades-summary){:target="_blank"} (grades-consensus)
- source | Yahoo Finance, through yfinance, without a key or plan.

**Args:**

- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Strong Buy, Buy, Hold, Sell and Strong Sell counts, the number of Analysts, the Buy
Share (a decimal), the Mean Recommendation and the Consensus (rows) per ticker (columns).

**Notes:**

The counts are those of the analysts covered by Financial Modeling Prep, so they can differ from other
data providers' counts. A company without analyst coverage returns no data
and stays among the Toolkit's tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "NVDA", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2026-01-01",
    end_date="2026-11-30",
)

toolkit.get_analyst_consensus()
```

Which returns:

|                     | AAPL   | NVDA   | MSFT   |
|:--------------------|:-------|:-------|:-------|
| Strong Buy          | 1.0    | 2.0    | 0.0    |
| Buy                 | 70.0   | 53.0   | 68.0   |
| Hold                | 32.0   | 24.0   | 15.0   |
| Sell                | 9.0    | 3.0    | 0.0    |
| Strong Sell         | 0.0    | 0.0    | 0.0    |
| Analysts            | 112.0  | 82.0   | 83.0   |
| Buy Share           | 0.6339 | 0.6707 | 0.8193 |
| Mean Recommendation | 2.4375 | 2.3415 | 2.1807 |
| Consensus           | Buy    | Buy    | Buy    |

---

## get_earnings_call_transcripts
Get the earnings call transcripts of each company: the full text of the call, with management's prepared remarks followed by the questions of analysts and the answers.

An earnings call transcript is the full text of the call a company holds along with its results, in which management presents the quarter and answers the questions of analysts: management's prepared remarks followed by the questions and the answers. Transcripts explain the numbers in the financial statements in management's own words, and with that are an input for text analysis and AI models, e.g. to track sentiment, guidance or recurring themes over time.

By default only the most recent transcript is retrieved. With a fiscal period (e.g. 2025Q4) it is the call of that fiscal quarter, and beyond the latest it is every transcript between the Toolkit's start and end date.

A transcript is the full text of a call as management and the analysts said it, so it is a record of what was said, not a figure, and a word or theme count is only meaningful against the same company's earlier calls.

**Also known as:** earnings call, conference call transcript, earnings transcript.

**References:**

- source | FinancialModelingPrep, [Search Transcripts](https://site.financialmodelingprep.com/developer/docs/stable/search-transcripts){:target="_blank"} (earning-call-transcript)
- source | FinancialModelingPrep, [Transcripts Dates By Symbol](https://site.financialmodelingprep.com/developer/docs/stable/transcripts-dates-by-symbol){:target="_blank"} (earning-call-transcript-dates)

**Args:**

- <u>latest (bool):</u> Whether to only retrieve the most recent transcript. When False,
every transcript between the start_date and end_date is retrieved. Defaults to True.
- <u>fiscal_period (str &#124; None):</u> The fiscal quarter of the call to retrieve, written as
"2025Q4" (or "2025-Q4", "Q4 2025"). It is the company's own fiscal year, which
differs from the calendar year for e.g. Apple and Microsoft. Takes precedence
over latest. Defaults to None.
- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The date and transcript per ticker, indexed by fiscal period.

**Notes:**

- A transcript is long (often 40,000 to 60,000 characters) and every quarter is a separate request. A
fiscal period without a transcript is logged together with the most recent periods that do have one.
Each transcript is cached on its own, since a published transcript does not change, so a quarter is only
retrieved once.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

transcripts = toolkit.get_earnings_call_transcripts(fiscal_period="2025Q4")

transcripts["Transcript"].str[:80]
```

Which returns:

| Fiscal Period   | Transcript                                                                       |
|:----------------|:---------------------------------------------------------------------------------|
| 2025Q4          | Christa: Good afternoon. My name is Christa, and I will be your conference opera |

---

## get_historical_statistics
Get statistics about each ticker's historical data, such as its currency, exchange and first trading date.

Historical statistics describe where and how a ticker trades: the currency it is denoted in, the exchange it is listed on and its time zone, the type of instrument and the date it was first traded. They help to compare tickers listed on different exchanges and in different currencies.

The historical statistics are listing facts about a ticker, such as its currency, exchange, time zone, instrument type and first trading date, and not measurements of its prices. The currency is the one the prices are quoted in, so it is what the currency conversions of the other data use. Read the first trading date before using a long history, because a ticker that began trading recently has a short record whatever the Toolkit's start date.

**Also known as:** listing details, instrument information, exchange and currency.

**References:**

- source | Yahoo Finance, [history metadata](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_history_metadata.html){:target="_blank"} (`Ticker.get_history_metadata`)
- source | FinancialModelingPrep, [Company Profile Data](https://site.financialmodelingprep.com/developer/docs/stable/profile-symbol){:target="_blank"} (profile)

**Args:**

- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the statistics for each ticker.

**Notes:**

- The rows are: Currency (the currency the instrument is denoted in), Symbol, Exchange Name (the exchange
the instrument is listed on), Instrument Type, First Trade Date (the date the instrument was first
traded), Regular Market Time (the time the instrument is traded), GMT Offset, Timezone (the timezone the
instrument is traded in) and Exchange Timezone Name (the name of that timezone).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["ASML.AS", "ASML"],
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_historical_statistics().loc[
    ["Currency", "Exchange Name", "Instrument Type", "First Trade Date", "Exchange Timezone Name"]
]
```

Which returns:

|                        | ASML.AS          | ASML             |
|:-----------------------|:-----------------|:-----------------|
| Currency               | EUR              | USD              |
| Exchange Name          | AMS              | NMS              |
| Instrument Type        | EQUITY           | EQUITY           |
| First Trade Date       | 1998-07-20       | 1995-03-15       |
| Exchange Timezone Name | Europe/Amsterdam | America/New_York |

---

## get_treasury_data
Retrieve daily, weekly, monthly, quarterly or yearly US Treasury yields for four maturities, 13 weeks, 5 years, 10 years and 30 years, from FinancialModelingPrep or YahooFinance.

US Treasury yields are the interest rates the United States government pays on its debt. Four maturities are covered, 13 weeks, 5 years, 10 years and 30 years, from Financial Modeling Prep or Yahoo Finance. With the default division by 100 the yields are decimals (0.042 is 4.2%).

A week, month, quarter or year holds the first (Open), highest, lowest and last (Close) yield of the period. The risk free rate the Performance, Risk and Models modules use for such a period is instead the average of the daily yields within it, which approximates what a holder earned over the period rather than where the yield happened to close at its end.

A higher yield means new buyers of the debt earn more and that discounting at this rate is higher, and a yield's change is read against the same maturity's earlier values. The periodic rows hold the open, high, low and close yield of each week, month, quarter or year, and the risk free rate the models use is the average of the daily yields in the period, not its close.

**Also known as:** US Treasury yields, Treasury rates.

**References:**

- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>period (str):</u> The interval at which the treasury data should be returned. Options are: "daily"
(daily data), "weekly" (weekly data), "monthly" (monthly data), "quarterly" (quarterly data),
"yearly" (yearly data). Defaults to "daily".
- <u>fill_nan (bool):</u> Defines whether to forward fill NaN values. This defaults
to True to prevent holes in the dataset. This is especially relevant for
technical indicators.
- <u>risk_free_rate (str &#124; None, optional):</u> One maturity to return. Options are: "13w" (13-week
Treasury bill), "5y" (5-year Treasury note), "10y" (10-year Treasury note), "30y" (30-year
Treasury bond). Defaults to None, which returns all four. The Toolkit's own risk free rate
stays the maturity set on the Toolkit either way.
- <u>divide_ohlc_by (int &#124; float &#124; None, optional):</u> A value to divide the yields by. Treasury
yields are published in percent, so this defaults to 100 to return decimals.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding set on the Toolkit.
- <u>show_errors (bool, optional):</u> Whether to report retrieval errors. Defaults to False.
- <u>enforce_source (str &#124; None, optional):</u> Forces this specific call to use a given
source. Options are: "FinancialModelingPrep" (Financial Modeling Prep),
"YahooFinance" (Yahoo Finance). This takes precedence
over the source set on the Toolkit itself. Defaults to None, which falls back to
the Toolkit's own enforce_source.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the treasury data.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.get_treasury_data(period="monthly")["Close"]
```

Which returns:

| Date    |   13 Week |   5 Year |   10 Year |   30 Year |
|:--------|----------:|---------:|----------:|----------:|
| 2025-01 |    0.0419 |   0.0436 |    0.0457 |    0.0481 |
| 2025-02 |    0.0419 |   0.0403 |    0.0423 |    0.0452 |
| 2025-03 |    0.0419 |   0.0398 |    0.0425 |    0.0461 |
| 2025-04 |    0.0419 |   0.0375 |    0.0418 |    0.0468 |
| 2025-05 |    0.0423 |   0.0398 |    0.0442 |    0.0493 |
| 2025-06 |    0.0419 |   0.038  |    0.0423 |    0.0478 |
| 2025-07 |    0.0424 |   0.0396 |    0.0436 |    0.0489 |
| 2025-08 |    0.0404 |   0.037  |    0.0423 |    0.0492 |
| 2025-09 |    0.0385 |   0.0373 |    0.0415 |    0.0473 |
| 2025-10 |    0.0372 |   0.0372 |    0.041  |    0.0467 |
| 2025-11 |    0.037  |   0.036  |    0.0402 |    0.0466 |
| 2025-12 |    0.0355 |   0.0372 |    0.0416 |    0.0484 |

---

## get_exchange_rates
Get the exchange rates that convert the currency of the historical data into the currency of the financial statements.

These exchange rates convert the financial statements of a ticker to the currency of its historical data, as the two can be in different currencies, e.g. the historical data in USD and the financial statements in EUR, and models that use both must adjust for this. In these rates the historical market data is the quote currency and the financial statements are the base currency.

The exchange rates between any two currencies are available as well by supplying the pair as a ticker, such as USDEUR=X for the rate between USD and EUR.

With an API key in the Toolkit, the data comes from Financial Modeling Prep, a more stable source that uses the subscription. Yahoo Finance can be enforced as the source instead, and is used automatically when the collection from Financial Modeling Prep fails.

The rate is the price of one unit of the statements' currency in the market data's currency, so a value of 1.1 for statements in EUR and market data in USD means one euro buys 1.1 dollars, and the statement amounts are multiplied by it. A rise means the statements' currency has strengthened against the market data's currency. Compare a ratio built from the two currencies at one rate per period, since mixing rates from different dates puts a currency move into the ratio.

**Also known as:** currency exchange, FX rates, foreign exchange rates.

**References:**

- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>period (str):</u> The interval at which the exchange rates should be returned. Options are: "daily"
(daily data), "weekly" (weekly data), "monthly" (monthly data), "quarterly" (quarterly data),
"yearly" (yearly data). Defaults to "daily".
- <u>return_column (str):</u> The column to use for the return calculation. Defaults to "Adj Close".
- <u>fill_nan (bool):</u> Defines whether to forward fill NaN values. This defaults
to True to prevent holes in the dataset. This is especially relevant for
technical indicators.
- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the returned data to. Defaults
to None, which uses the rounding of the Toolkit. The rates the financial statements are
translated with are never rounded.
- <u>show_ticker_separation (bool, optional):</u> A boolean representing whether to show which tickers
acquired data from FinancialModelingPrep and which tickers acquired data from YahooFinance. Defaults to True.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If an invalid value is specified for period.

**Returns:**

pandas.DataFrame: The historical exchange rate data.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    "ASML",
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_exchange_rates(period="monthly")
```

Which returns:

| Date    |   Open |   High |    Low |   Close |   Adj Close |      Volume |   Return |   Cumulative Return |
|:--------|-------:|-------:|-------:|--------:|------------:|------------:|---------:|--------------------:|
| 2025-03 | 1.0402 | 1.0954 | 1.0388 |  1.0815 |        1.08 | 1.1265e+07  |   0.0385 |              0.8926 |
| 2025-04 | 1.0815 | 1.1573 | 1.0778 |  1.1328 |        1.13 | 1.3243e+07  |   0.0463 |              0.9339 |
| 2025-05 | 1.1328 | 1.1422 | 1.1065 |  1.1346 |        1.13 | 9.02118e+06 |   0      |              0.9339 |
| 2025-06 | 1.1346 | 1.1788 | 1.1345 |  1.1787 |        1.18 | 8.07454e+06 |   0.0442 |              0.9752 |
| 2025-07 | 1.1787 | 1.183  | 1.1401 |  1.1415 |        1.14 | 7.03696e+06 |  -0.0339 |              0.9421 |
| 2025-08 | 1.1417 | 1.1743 | 1.1392 |  1.1707 |        1.17 | 3.44184e+06 |   0.0263 |              0.9669 |
| 2025-09 | 1.1696 | 1.1919 | 1.1608 |  1.1734 |        1.17 | 3.49176e+06 |   0      |              0.9669 |
| 2025-10 | 1.1736 | 1.1779 | 1.1522 |  1.1536 |        1.15 | 4.08101e+06 |  -0.0171 |              0.9504 |
| 2025-11 | 1.153  | 1.1656 | 1.1469 |  1.1601 |        1.16 | 3.2838e+06  |   0.0087 |              0.9587 |
| 2025-12 | 1.1594 | 1.1808 | 1.1589 |  1.1746 |        1.17 | 2.67505e+06 |   0.0086 |              0.9669 |

---

## get_balance_sheet_statement
Get the balance sheet statements of the tickers: their assets, liabilities and equity.

The balance sheet statement is a financial statement that provides a snapshot of a company's financial position at a specific point in time. It shows the company's assets, liabilities and shareholders' equity in three main sections:

- Assets: resources owned by the company that have economic value and can be used to generate revenue, divided into current and non-current assets.
- Liabilities: obligations the company owes to external parties, also divided into current and non-current liabilities.
- Shareholders' Equity: the company's net worth or book value, the difference between its assets and liabilities.

As a snapshot at a point in time, the balance sheet has no trailing results.

With currency conversion, the statement is converted to the currency of the historical data at the closing rate, the exchange rate at the end of each period (IAS 21.39).

The common-size balance sheet (vertical analysis) shows every line as a share of the total assets at the end of the same period, so the make-up of the balance sheet can be compared across companies of different sizes and across the years of one company. Share counts are left out of it, and a period without positive total assets has no shares. The growth of a share is the growth of a ratio, so the common-size statement has no growth; the change in the shares, in percentage points, is their difference over time.

The formula for the common-size balance sheet is as follows:

$$
\text{Common-Size Line} = \frac{\text{Line}}{\text{Total Assets}}
$$

The balance sheet is a snapshot at each period end, so its amounts are stocks to compare across dates, not flows to add up over a year. With currency conversion each period is translated at its closing rate, so a currency move between two period ends shows in the converted amounts as well as in the business.

**Also known as:** assets, liabilities, shareholders equity, financial position, common-size balance sheet, vertical analysis.

**References:**

- paper | International Accounting Standards Board (2003). IAS 21 "The Effects of Changes in Foreign Exchange Rates", paragraphs 39-40. IFRS Foundation.
- paper | Fridson, M. and Alvarez, F. (2022). "Financial Statement Analysis: A Practitioner's Guide." Wiley, 5th edition.
- source | FinancialModelingPrep, [Balance Sheet Statement](https://site.financialmodelingprep.com/developer/docs/stable/balance-sheet-statement){:target="_blank"} (balance-sheet-statement)
- source | Yahoo Finance, [balance sheet](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_balance_sheet.html){:target="_blank"} (`Ticker.get_balance_sheet`)
- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>enforce_source (str &#124; None, optional):</u> Forces this specific call to use a given
source. Options are: "FinancialModelingPrep" (Financial Modeling Prep),
"YahooFinance" (Yahoo Finance). This takes precedence
over the source set on the Toolkit itself, so one instance can pull historical
data from Yahoo Finance while still using a FinancialModelingPrep
key for the financial statements (or the other way around). Defaults to None,
which falls back to the Toolkit's own enforce_source.
- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool):</u> Defines whether to return the growth of the data. Defaults to False.
- <u>lag (int &#124; list[int]):</u> Defines the number of periods to lag the growth data by.
E.g. 4 with quarterly data gives the growth against the same quarter a year earlier. Defaults to 1.
- <u>compound (bool):</u> Defines whether the growth is the compound annual growth rate over the lag
(e.g. lag=5, or lag=20 with quarterly data, for the five-year CAGR) instead of the total change.
Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>common_size (bool):</u> Defines whether to return the common-size balance sheet: every line as a decimal
share of the total assets at the end of the same period. Can not be combined with growth.
Defaults to False.
- <u>ttm (bool):</u> Defines whether to return only the trailing twelve months (TTM), as one column: the balance
sheet of the latest quarter each ticker has reported. Toolkits with annual data collect the quarterly
statements for it. Can not be combined with growth, transform or calendar_years. Defaults to False.
- <u>calendar_years (bool):</u> Defines whether to build calendar years from the quarterly statements, so that
companies whose fiscal years end in different months cover the same months. Each year is the balance sheet
of its fourth calendar quarter. A quarter counts toward the calendar quarter that holds most of it, so a
year can differ from the calendar by a month. A year without all of its quarters is left empty. Not
available with Yahoo Finance or the FinancialModelingPrep Free plan, which only hold the latest few
quarters; statements you supply yourself work with any plan. Defaults to False.

**Returns:**

pd.DataFrame: A pandas DataFrame with the retrieved balance sheet statement data.

**Raises:**

InvalidArgumentError: If common_size and growth are combined.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NEE", "DUK", "SO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_balance_sheet_statement(show_columns=["Total Debt"])
```

Which returns:

|     |       2021 |       2022 |       2023 |       2024 |       2025 |
|:----|-----------:|-----------:|-----------:|-----------:|-----------:|
| DUK | 6.8263e+10 | 7.4911e+10 | 8.0457e+10 | 8.523e+10  | 9.0869e+10 |
| NEE | 5.4827e+10 | 6.4966e+10 | 7.3211e+10 | 8.2333e+10 | 9.5619e+10 |
| SO  | 5.547e+10  | 5.9135e+10 | 6.349e+10  | 6.6277e+10 | 7.4075e+10 |

---

## get_income_statement
Get the income statements of the tickers: their revenue, expenses and profit.

The income statement is a financial statement that shows a company's revenues and expenses over a specific period, and with that its net income.

As the income statement covers a period, trailing results are available for it: a trailing result sums each item over the window.

With currency conversion, the statement is converted to the currency of the historical data at the average exchange rate of each period, as IAS 21.39-40 does for income and expenses. EPS and EPS Diluted are converted as well; share counts and ratios are not.

From Yahoo Finance, the Operating Income is the operating income as the company reports it (Yahoo Finance's Total Operating Income as Reported, which matches FinancialModelingPrep's) wherever Yahoo Finance has it, and Yahoo Finance's own operating income, which leaves out items it considers unusual such as restructuring, for the periods without it.

The common-size income statement (vertical analysis) shows every line as a share of the revenue of the same period, such as the cost of goods sold and the net income per unit of revenue, so the cost structure and the margins can be compared across companies of different sizes and across periods. With a trailing window, the trailing lines are shares of the trailing revenue. Share counts, per-share figures and tax rates are left out of it, and a period without a positive revenue has no shares. Banks and insurers report their revenue in different ways (gross interest income and premiums, or net of the interest expense and claims), so their shares of revenue are only comparable with companies that report it the same way. The growth of a share is the growth of a ratio, so the common-size statement has no growth; the change in the shares, in percentage points, is their difference over time.

The formula for the common-size income statement is as follows:

$$
\text{Common-Size Line} = \frac{\text{Line}}{\text{Revenue}}
$$

The income statement covers a period, so its amounts are flows and a trailing window adds them across periods. Operating Income changes its basis at the boundary between the sources, so a jump at that boundary can reflect the source rather than the business.

**Also known as:** profit and loss statement, P&L statement, statement of operations, common-size income statement, vertical analysis.

**References:**

- paper | International Accounting Standards Board (2003). IAS 21 "The Effects of Changes in Foreign Exchange Rates", paragraphs 39-40. IFRS Foundation.
- paper | Fridson, M. and Alvarez, F. (2022). "Financial Statement Analysis: A Practitioner's Guide." Wiley, 5th edition.
- source | FinancialModelingPrep, [Income Statement](https://site.financialmodelingprep.com/developer/docs/stable/income-statement){:target="_blank"} (income-statement)
- source | Yahoo Finance, [income statement](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_income_stmt.html){:target="_blank"} (`Ticker.get_income_stmt`)
- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>enforce_source (str &#124; None, optional):</u> Forces this specific call to use a given
source. Options are: "FinancialModelingPrep" (Financial Modeling Prep),
"YahooFinance" (Yahoo Finance). This takes precedence
over the source set on the Toolkit itself, so one instance can pull historical
data from Yahoo Finance while still using a FinancialModelingPrep
key for the financial statements (or the other way around). Defaults to None,
which falls back to the Toolkit's own enforce_source.
- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool):</u> Defines whether to return the growth of the data. Defaults to False.
- <u>lag (int &#124; list[int]):</u> Defines the number of periods to lag the growth data by. Defaults to 1.
- <u>trailing (int):</u> Defines whether to select a trailing period.
E.g. when selecting 4 with quarterly data, the TTM is calculated. The window counts calendar periods, so a
period without a report makes it NaN. Defaults to None, which uses no trailing window.
- <u>compound (bool):</u> Defines whether the growth is the compound annual growth rate over the lag
(e.g. lag=5, or lag=20 with quarterly data, for the five-year CAGR) instead of the total change.
Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>common_size (bool):</u> Defines whether to return the common-size income statement: every line as a decimal
share of the revenue of the same period, or of the trailing revenue with a trailing window. Can not be
combined with growth. Defaults to False.
- <u>ttm (bool):</u> Defines whether to return only the trailing twelve months (TTM), as one column: the latest four
quarters each ticker has reported summed, without a gap, with the share counts and the tax rate at their
latest value. Toolkits with annual data collect the quarterly statements for it. When the tickers' latest
quarters differ, the quarter of each is reported. Can not be combined with growth, transform, calendar_years
or trailing. Defaults to False.
- <u>calendar_years (bool):</u> Defines whether to build calendar years from the quarterly statements, so that
companies whose fiscal years end in different months cover the same months. Each year is its four calendar
quarters summed, with the share counts and the tax rate averaged over them. A quarter counts toward the
calendar quarter that holds most of it, so a year can differ from the calendar by a month. A year without
all of its quarters is left empty. Not available with Yahoo Finance or the FinancialModelingPrep Free plan,
which only hold the latest few quarters; statements you supply yourself work with any plan. Can not be
combined with trailing. Defaults to False.

**Returns:**

pd.DataFrame: A pandas DataFrame with the retrieved income statement data.

**Raises:**

InvalidArgumentError: If trailing is not a whole number of at least one period, or common_size and growth
are combined.

**Notes:**

- A trailing result keeps the value of the latest period for the Weighted Average Shares, Weighted Average
Shares Diluted and Tax Rate for Calcs rows instead of summing them.
- On quarterly data a trailing window of four periods read at the fourth quarter of a year is that calendar
year: January to December for a company whose quarters end in March, June, September and December, and
within a month of it for the others.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NKE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_income_statement(show_columns=["Revenue", "Net Income"])
```

Which returns:

|            |      2021 |       2022 |       2023 |       2024 |       2025 |
|:-----------|----------:|-----------:|-----------:|-----------:|-----------:|
| Revenue    | 4.671e+10 | 5.1217e+10 | 5.1362e+10 | 4.6309e+10 | 4.6398e+10 |
| Net Income | 6.046e+09 | 5.07e+09   | 5.7e+09    | 3.219e+09  | 3.108e+09  |

---

## get_cash_flow_statement
Get the cash flow statements of the tickers: their cash flows from operations, investing and financing.

The cash flow statement is a financial statement that shows how changes in balance sheet accounts and income affect cash and cash equivalents, broken down into operating, investing and financing activities.

As the cash flow statement covers a period, trailing results are available for it: a trailing result sums each cash flow over the window.

With currency conversion, the cash flows are converted to the currency of the historical data at the average exchange rate of each period (IAS 7.25), Cash End of Period at the closing rate of the period and Cash Beginning of Period at the closing rate of the period before, so it equals the Cash End of Period before it. Net Change in Cash is the change in the converted cash and Forex Changes on Cash holds the effect of the exchange rate changes on the cash held (IAS 7.28).

The common-size cash flow statement (vertical analysis) shows every line as a share of the revenue of the same period from the income statement, such as the operating cash flow and the capital expenditure per unit of revenue, so the cash flows can be compared across companies of different sizes and across periods and tie in with the common-size income statement; another convention takes each source or use of cash as a share of the total inflows or outflows. With a trailing window, the trailing lines are shares of the trailing revenue. A period without a positive revenue has no shares, and banks and insurers, which report their revenue in different ways, are only comparable with companies that report it the same way. The growth of a share is the growth of a ratio, so the common-size statement has no growth; the change in the shares, in percentage points, is their difference over time.

The formula for the common-size cash flow statement is as follows:

$$
\text{Common-Size Line} = \frac{\text{Line}}{\text{Revenue}}
$$

The cash flow statement covers a period, so its lines are flows and trailing results add them up. Forex Changes on Cash is the currency effect on the cash balance and not an operating result, so leave it out when judging the cash a business generates.

**Also known as:** operating cash flow, investing activities, financing activities, common-size cash flow statement, vertical analysis.

**References:**

- paper | International Accounting Standards Board. IAS 7 "Statement of Cash Flows", paragraphs 25-28. IFRS Foundation.
- paper | International Accounting Standards Board (2003). IAS 21 "The Effects of Changes in Foreign Exchange Rates", paragraphs 39-40. IFRS Foundation.
- paper | Fridson, M. and Alvarez, F. (2022). "Financial Statement Analysis: A Practitioner's Guide." Wiley, 5th edition.
- source | FinancialModelingPrep, [Cash Flow Statement](https://site.financialmodelingprep.com/developer/docs/stable/cashflow-statement){:target="_blank"} (cash-flow-statement)
- source | Yahoo Finance, [cash flow statement](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_cashflow.html){:target="_blank"} (`Ticker.get_cashflow`)
- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>enforce_source (str &#124; None, optional):</u> Forces this specific call to use a given
source. Options are: "FinancialModelingPrep" (Financial Modeling Prep),
"YahooFinance" (Yahoo Finance). This takes precedence
over the source set on the Toolkit itself, so one instance can pull historical
data from Yahoo Finance while still using a FinancialModelingPrep
key for the financial statements (or the other way around). Defaults to None,
which falls back to the Toolkit's own enforce_source.
- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool):</u> Defines whether to return the growth of the data. Defaults to False.
- <u>lag (int &#124; list[int]):</u> Defines the number of periods to lag the growth data by. Defaults to 1.
- <u>trailing (int):</u> Defines whether to select a trailing period.
E.g. when selecting 4 with quarterly data, the TTM is calculated. The window counts calendar periods, so a
period without a report makes it NaN. Defaults to None, which uses no trailing window.
- <u>compound (bool):</u> Defines whether the growth is the compound annual growth rate over the lag
(e.g. lag=5, or lag=20 with quarterly data, for the five-year CAGR) instead of the total change.
Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>common_size (bool):</u> Defines whether to return the common-size cash flow statement: every line as a
decimal share of the revenue of the same period from the income statement, or of the trailing revenue
with a trailing window. Can not be combined with growth. Defaults to False.
- <u>ttm (bool):</u> Defines whether to return only the trailing twelve months (TTM), as one column: the latest four
quarters each ticker has reported summed, without a gap, with the cash at the beginning of the first and the
end of the last of them. Toolkits with annual data collect the quarterly statements for it. When the
tickers' latest quarters differ, the quarter of each is reported. Can not be combined with growth,
transform, calendar_years or trailing. Defaults to False.
- <u>calendar_years (bool):</u> Defines whether to build calendar years from the quarterly statements, so that
companies whose fiscal years end in different months cover the same months. Each year is its four calendar
quarters summed, with the cash at the beginning of the first and the end of the last of them. A quarter
counts toward the calendar quarter that holds most of it, so a year can differ from the calendar by a month.
A year without all of its quarters is left empty. Not available with Yahoo Finance or the
FinancialModelingPrep Free plan, which only hold the latest few quarters; statements you supply yourself
work with any plan. Can not be combined with trailing. Defaults to False.

**Returns:**

pd.DataFrame: A pandas DataFrame with the retrieved cash flow statement data.

**Raises:**

InvalidArgumentError: If trailing is not a whole number of at least one period, or common_size and growth
are combined.

**Notes:**

- In a trailing result, Cash Beginning of Period is the cash at the beginning of the first period of the
window and Cash End of Period the cash at the end of the last one.
- On quarterly data a trailing window of four periods read at the fourth quarter of a year is that calendar
year: January to December for a company whose quarters end in March, June, September and December, and
within a month of it for the others.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CVX"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_cash_flow_statement(
    show_columns=["Operating Cash Flow", "Capital Expenditure", "Free Cash Flow", "Dividends Paid"]
)
```

Which returns:

|                     |        2021 |        2022 |        2023 |        2024 |        2025 |
|:--------------------|------------:|------------:|------------:|------------:|------------:|
| Operating Cash Flow |  2.9187e+10 |  4.9602e+10 |  3.5609e+10 |  3.1492e+10 |  3.3939e+10 |
| Capital Expenditure | -8.1e+09    | -1.1974e+10 | -1.5829e+10 | -1.6448e+10 | -1.7347e+10 |
| Free Cash Flow      |  2.1087e+10 |  3.7628e+10 |  1.978e+10  |  1.5044e+10 |  1.6592e+10 |
| Dividends Paid      | -1.0179e+10 | -1.0968e+10 | -1.1336e+10 | -1.18e+10   | -1.2751e+10 |

---

## get_statistics_statement
Get the filing details of each financial statement period: the reported currency, the CIK, the filing and acceptance dates, the fiscal period and the links to the filing.

The filing details of a financial statement say what was filed and when, as every financial statement comes from a filing: the reported currency, the company's CIK, the filing and acceptance dates, the fiscal period and the links to the filing. With currency conversion, the Toolkit uses the reported currency to convert the financial statements to the currency of the historical data.

The filing details are metadata for each period rather than financial results: they say which filing a figure comes from, when it was filed and the currency it was reported in. The filing date is the date a point-in-time analysis uses, so a figure filed later was not known earlier. Before comparing amounts across companies, check the reported currency, since the statements are converted from it.

**Also known as:** filing details, reporting metadata, reported currency.

**References:**

- source | FinancialModelingPrep, [Balance Sheet Statement](https://site.financialmodelingprep.com/developer/docs/stable/balance-sheet-statement){:target="_blank"} (balance-sheet-statement)
- source | FinancialModelingPrep, [Income Statement](https://site.financialmodelingprep.com/developer/docs/stable/income-statement){:target="_blank"} (income-statement)
- source | FinancialModelingPrep, [Cash Flow Statement](https://site.financialmodelingprep.com/developer/docs/stable/cashflow-statement){:target="_blank"} (cash-flow-statement)
- source | Yahoo Finance, [balance sheet](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_balance_sheet.html){:target="_blank"} (`Ticker.get_balance_sheet`)
- source | Yahoo Finance, [income statement](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_income_stmt.html){:target="_blank"} (`Ticker.get_income_stmt`)
- source | Yahoo Finance, [cash flow statement](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_cashflow.html){:target="_blank"} (`Ticker.get_cashflow`)

**Args:**

- <u>enforce_source (str &#124; None, optional):</u> Forces this specific call to use a given
source. Options are: "FinancialModelingPrep" (Financial Modeling Prep),
"YahooFinance" (Yahoo Finance). This takes precedence
over the source set on the Toolkit itself, so one instance can pull historical
data from Yahoo Finance while still using a FinancialModelingPrep
key for the financial statements (or the other way around). Defaults to None,
which falls back to the Toolkit's own enforce_source.
- <u>overwrite (bool):</u> Defines whether to overwrite the existing data. Defaults to False.
- <u>rounding (int):</u> Defines the number of decimal places to round the data to. Defaults to None, which uses the
rounding of the Toolkit (4 unless set otherwise).
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A pandas DataFrame with the retrieved statistics statement data.

**Notes:**

- The balance sheet statement is obtained at the same time, as it is the same API call. This reduces the
number of API calls to FinancialModelingPrep.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_statistics_statement(show_columns=["Accepted Date"]).T
```

Which returns:

| date   | KO                  | PEP                 |
|:-------|:--------------------|:--------------------|
| 2021   | 2022-02-22 15:45:48 | 2022-02-09 18:03:39 |
| 2022   | 2023-02-21 16:03:20 | 2023-02-08 18:06:37 |
| 2023   | 2024-02-20 13:21:24 | 2024-02-08 17:58:51 |
| 2024   | 2025-02-20 15:17:12 | 2025-02-03 18:22:47 |
| 2025   | 2026-02-20 09:46:32 | 2026-02-02 18:07:04 |

---

## get_normalization_files
Copy the normalization files, which map the financial statement fields of the data source, to a folder.

The normalization files map the financial statement fields of the data source to the line items of the Finance Toolkit. A copy of them is the starting point for supplying your own datasets, as the [external datasets guide](https://www.jeroenbouma.com/projects/financetoolkit/docs/external-datasets){:target="_blank"} explains.

By default the files are copied to the 'Downloads' folder. They are also available without a Toolkit instance, with `from financetoolkit import get_normalization_files`.

**Args:**

- <u>path (str, optional):</u> The folder to save the files to. Defaults to "", which
saves them to the 'Downloads' folder of your home directory.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

None: The four csv files (balance, income, cash and statistics) are saved to
the chosen folder.

---

## get_cache_contents
Show what the cache currently holds, grouped by source and dataset.

The cache stores data per source, per dataset and per entity (a ticker, a country, a series identifier), which makes it possible to remove part of it rather than all of it. Its contents are the counterpart to `clear_cache`: they show what is there, so that removing something is an informed decision.

The cache is inspected even when this Toolkit was created without cached data, so a cache filled by an earlier session can always be reviewed.

**Args:**

- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per source and dataset combination, with the number
of entities, the number of stored entries and when they were written.
An empty DataFrame when the cache holds nothing.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.get_historical_data()

toolkit.get_cache_contents()
```

Which returns:

|    | source                | dataset                             |   entities |   entries | oldest_write        | newest_write        |
|---:|:----------------------|:------------------------------------|-----------:|----------:|:--------------------|:--------------------|
| 25 | FinancialModelingPrep | earnings_calendar                   |          4 |         4 | 2026-10-24 18:40:06 | 2026-10-24 18:40:06 |
| 26 | FinancialModelingPrep | earnings_call_transcripts           |          2 |         2 | 2026-10-24 18:41:46 | 2026-10-24 18:41:46 |
| 27 | FinancialModelingPrep | earnings_call_transcripts_selection |          2 |         2 | 2026-10-24 18:41:46 | 2026-10-24 18:41:46 |
| 28 | FinancialModelingPrep | employee_count                      |          2 |         2 | 2026-10-24 18:41:06 | 2026-10-24 18:41:06 |
| 29 | FinancialModelingPrep | esg_scores                          |          3 |         3 | 2026-10-24 18:40:40 | 2026-10-24 18:40:40 |

---

## clear_cache
Remove cached data, either all of it or only the part you specify.

The Finance Toolkit never clears the cache on its own. A cache can represent a large amount of downloaded data and a meaningful part of an API quota, so discarding it is always an explicit action. Even a change in the cache's own internal structure only produces a warning pointing at this method rather than removing anything.

Because the cache is stored per source, per dataset and per entity, removal can be narrowed instead of wholesale. Clearing a single stale ticker, or everything retrieved from one provider, leaves the rest of the cache intact.

**Args:**

- <u>source (str &#124; None):</u> Only remove data from this source, for example
"FinancialModelingPrep", "YahooFinance", "OECD", "FRED" or
"GlobalMacroDatabase". These match the names used by enforce_source.
Defaults to None, which matches every source.
- <u>dataset (str &#124; None):</u> Only remove this dataset within the source, for
example "historical", "intraday" or "statements". Defaults to None,
which matches every dataset.
- <u>ticker (str &#124; None):</u> Only remove this entity, for example "AAPL" or a
country code for macroeconomic data. Defaults to None, which matches
every entity.
- <u>confirm (bool):</u> Required to be True when no source, dataset or ticker is
given, since that removes the entire cache. Defaults to False.

**Raises:**

ValueError: If the whole cache would be removed without confirm being set.

**Returns:**

int: The number of stored entries that were removed.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL", "MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY")

# Remove only the price history of a single ticker
toolkit.clear_cache(source="YahooFinance", dataset="historical", ticker="AAPL")

# Remove everything retrieved from the OECD
toolkit.clear_cache(source="OECD")

# Remove the entire cache
toolkit.clear_cache(confirm=True)
```

---

