---
title: Risk
seo_title: "Value at Risk and Risk Metrics in Python | Finance Toolkit"
seo_title_suffix: false
excerpt: The Risk module is meant to calculate important risk metrics such as Value at Risk (VaR), Conditional Value at Risk (cVaR), Maximum Drawdown, Correlations, GARCH, EWMA and more.
description: "Calculate Value at Risk (VaR), Conditional VaR, maximum drawdown, GARCH and EWMA volatility and other risk metrics in Python with the Finance Toolkit."
author_profile: false
permalink: /projects/financetoolkit/docs/risk
classes: wide-sidebar
layout: single
redirect_from:
    - /risk
    - /projects/financetoolkit/risk-notebook
    - /projects/financetoolkit/risk-module
sidebar:
    nav: "financetoolkit-docs-risk"
---

The Risk module measures how much an investment can lose and how strongly its returns move. It calculates [Value at Risk (VaR)](/projects/financetoolkit/docs/risk/value-at-risk-var), [Conditional Value at Risk (CVaR)](/projects/financetoolkit/docs/risk/conditional-value-at-risk-cvar), the [Maximum Drawdown](/projects/financetoolkit/docs/risk/maximum-drawdown-mdd), [volatility](/projects/financetoolkit/docs/risk/volatility) with [GARCH](/projects/financetoolkit/docs/risk/garch-volatility-model) and EWMA models, tail risk and more, for single assets and portfolios.

{% include ft-docs-start.html %}

{% include financetoolkit-getting-started/risk.md %}

## collect_all_metrics
Collect all risk metrics of every asset in one table: its volatility, tail risk, drawdowns and distribution side by side.

A risk overview puts the volatility, tail risk, drawdowns and distribution of every asset in one table, as risk has more than one face. Volatility measures how much the returns of an asset swing around their mean, the value at risk and the conditional value at risk how much it can lose on a bad day, the drawdowns how far it has fallen from an earlier peak and how long it took to recover, and the skewness and kurtosis how far the shape of its returns departs from the normal distribution. Putting these measures next to each other per period shows which kind of risk dominates an asset and how its risk profile changes over time, a starting point for comparing assets and for deciding which risk needs a closer look.

**References:**

- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | FinancialModelingPrep, [Dividend Adjusted Price Chart](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-dividend-adjusted){:target="_blank"} (historical-price-eod/dividend-adjusted)
- source | FinancialModelingPrep, [Dividends Company](https://site.financialmodelingprep.com/developer/docs/stable/dividends-company){:target="_blank"} (dividends)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "quarterly" if the Toolkit is initialised with quarterly=True, otherwise "yearly".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the ratios. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series or pd.DataFrame: Risk metrics calculated based on the specified parameters.

**Notes:**

- The method calculates various risk metrics for each asset in the Toolkit instance.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

metrics = toolkit.risk.collect_all_metrics().xs("AAPL", level=1, axis=1)

metrics[["Value at Risk", "Maximum Drawdown", "Ulcer Index", "Skewness", "Kurtosis"]]
```

Which returns:

|      |   Value at Risk |   Maximum Drawdown |   Ulcer Index |   Skewness |   Kurtosis |
|:-----|----------------:|-------------------:|--------------:|-----------:|-----------:|
| 2021 |         -0.0257 |            -0.186  |        0.0367 |    -0.0744 |     3.3987 |
| 2022 |         -0.0373 |            -0.3035 |        0.0665 |     0.3164 |     4.0532 |
| 2023 |         -0.0175 |            -0.1493 |        0.0324 |    -0.0687 |     4.4794 |
| 2024 |         -0.0217 |            -0.1535 |        0.0343 |     0.4461 |     6.6155 |
| 2025 |         -0.0321 |            -0.3107 |        0.0502 |     1.131  |    17.0835 |

---

## get_factor_analysis
Calculate the factor analysis (predictive power) of the risk metrics: whether the tickers that score high on a metric go on to return more than those that score low.

Factor analysis tests whether a risk metric predicts returns. Its central measure is the information coefficient (IC) of each period: the Spearman rank correlation between the metric of the tickers in the period and their return over the following horizon. An IC of 1 means the metric ranks the later returns perfectly, -1 in reverse and 0 that it says nothing about them. The IC measures skill in Grinold and Kahn's fundamental law of active management, IR ≈ IC × √breadth: a small but consistent IC across many tickers and periods gives a high information ratio.

The summary of a metric and horizon holds the mean IC, its standard deviation, the IC information ratio (mean divided by standard deviation), the t-statistic of the mean with its p-value, the skewness and excess kurtosis of the IC, the share of periods with a positive IC and the number of periods. It adds the top minus bottom spread (the mean forward return of the highest quantile minus that of the lowest), the annualized alpha and the beta of the factor-weighted long-short portfolio against the equally weighted tickers, the mean turnover of the top and bottom quantiles and the mean rank autocorrelation of the metric from one period to the next. A detailed view shows one part of the analysis per period, quantile or group for a single metric.

The formula for the factor analysis is as follows:

$$
\text{IC}_{t} = \text{Spearman}(f_{i,t}, R_{i,t})
$$

$$
w_{i,t} = \frac{f_{i,t} - \bar{f}_{t}}{\sum_{j=1}^{N} \left\lvert f_{j,t} - \bar{f}_{t}\right\rvert}
$$

$$
R_{F,t} = \sum_{i=1}^{N} w_{i,t} \cdot R_{i,t}
$$

$$
R_{F,t} = \alpha + \beta \cdot R_{U,t} + \epsilon_{t}
$$

$$
\text{Annualized Alpha} = (1 + \alpha)^{P/h} - 1
$$

$$
\text{Per Period Return} = (1 + \text{Mean Return})^{1/h} - 1
$$

Where $$f_{i,t}$$ is the factor of ticker i in period t, $$R_{i,t}$$ its forward return over the horizon h from period t, $$\bar{f}_{t}$$ and $$\bar{R}_{t}$$ the means over the N tickers, Spearman the rank correlation over the tickers, P the number of periods per year and T the number of periods. The $$\text{Demeaned Return}_{i,t}$$ is $$R_{i,t} - \bar{R}_{t}$$, with the mean over the group of i. $$w_{i,t}$$ is the weight of the factor portfolio and $$R_{F,t}$$ its return, regressed on the return $$R_{U,t} = \bar{R}_{t}$$ of the equally weighted tickers for its alpha and beta. The Per Period Return turns a mean return over h periods into one period and the Per Period Standard Error divides its standard error by $$\sqrt{h}$$. The standard error of a quantile is the standard deviation of its return over the T periods divided by $$\sqrt{T}$$.

A positive mean IC means that the higher the metric, the higher the later return, and for a risk metric the sign answers whether the riskier tickers returned more or less. A high IC information ratio says the IC is consistent rather than driven by a few periods, so read the t-statistic and its p-value with the mean IC: a large mean IC with a small t-statistic means the periods disagree. The top minus bottom spread and the alpha show what the long-short portfolio earned, so a metric with a small IC can still show a large spread if the extremes differ most. The turnover of the top and bottom quantiles is a cost, and a high value makes the spread harder to capture after trading costs.

**References:**

- library | Shares similar logic as alphalens' [factor_information_coefficient](https://github.com/stefan-jansen/alphalens-reloaded/blob/v0.4.4/src/alphalens/performance.py#L28){:target="_blank"}
- library | Shares similar logic as alphalens' [factor_returns](https://github.com/stefan-jansen/alphalens-reloaded/blob/v0.4.4/src/alphalens/performance.py#L210){:target="_blank"}
- library | Shares similar logic as alphalens' [mean_return_by_quantile](https://github.com/stefan-jansen/alphalens-reloaded/blob/v0.4.4/src/alphalens/performance.py#L461){:target="_blank"}

**Args:**

- <u>metrics (str &#124; list[str], optional):</u> A risk method name with a value per ticker and period,
e.g. "get_volatility", a list of them, or a collection. Options for a collection are:
"anomalies" (the volatility, maximum drawdown, skewness and Amihud illiquidity), "all"
(every risk metric with a value per ticker and period). Defaults to "anomalies". "all" adds the downside deviation, kurtosis, value at risk,
conditional value at risk, tail ratio and Roll spread.
- <u>period (str, optional):</u> The frequency at which the metrics are measured and evaluated.
Options are: "weekly", "monthly", "quarterly", "yearly". Each metric is calculated
within each period from that period's daily returns, so use monthly or longer
for enough returns per period. Defaults to "monthly".
- <u>horizons (list[int] &#124; int &#124; None, optional):</u> The number of periods the forward
returns cover. Defaults to None, which uses about a period, a quarter and a
year ahead (1, 3 and 12 months for monthly).
- <u>quantiles (int, optional):</u> The number of quantiles the tickers are sorted into per
period. Defaults to 5.
- <u>periods_apart (int, optional):</u> The number of periods between the dates the
quantile turnover and the rank autocorrelation compare. Defaults to 1.
- <u>detail (str &#124; None, optional):</u> Returns one part of the analysis of a single metric
instead of the summary. Options are: "information_coefficient" (per period and horizon),
"information_coefficient_by_month" (the mean IC per calendar month),
"information_coefficient_by_year" (the mean IC per calendar year),
"group_information_coefficient" (the IC statistics within each group, needs group),
"quantile_returns" (the mean forward return per quantile and horizon),
"quantile_returns_by_date" (per period), "quantile_return_statistics" (the mean, its
standard error and both per single period), "quantile_statistics" (the range, mean and
count of the factor values in each quantile), "quantile_turnover" (per period and
quantile), "rank_autocorrelation" (per period), "factor_weights" (the weights of the
factor-weighted long-short portfolio per period and ticker), "factor_returns" (its
return per period and horizon), "cumulative_returns" (the growth of 1 in it and in
each quantile), "event_returns" (the mean price path of each quantile from the
longest horizon before to the longest horizon after the periods it is formed).
Defaults to None.
- <u>column (str &#124; None, optional):</u> The output to use of a metric with several.
Defaults to None, which uses the first.
- <u>group (str &#124; dict &#124; None, optional):</u> The group of each ticker for the group options:
"sector" or "industry" (or another company profile item) from the company profiles
of Financial Modeling Prep, or a dictionary of tickers and their groups. Defaults to
None.
- <u>demeaned (bool, optional):</u> Whether to compare the forward returns with the mean of
the tickers in each period, or with group with the mean of the ticker's group:
a group-neutral analysis, in which the IC is group-adjusted and the
factor-weighted portfolio neutral within each group. Without group the IC
stays the same, as subtracting one mean from every ticker keeps their ranks.
Defaults to False.
- <u>binning (str, optional):</u> How the tickers are sorted into quantiles per period. Options are:
"quantile" (equally sized), "equal_width" (bins of equal width between the lowest
and highest value), "zero_aware" (half of the quantiles for the negative and half
for the zero and positive values, for a signal centred on zero; needs an even number
of quantiles), "group" (equally sized within each group, needs group). Defaults to
"quantile".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
**kwargs: Parameters passed to the metrics that take them, e.g. alpha=0.05.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The summary per metric and horizon, or with detail that part of the
analysis of the metric.

**Notes:**

- Each metric is measured within each period (e.g. the volatility of a month's daily
returns) and compared with the returns from the close of the period's last trading day
onwards, using the dividend and split adjusted close, so a metric never overlaps the
returns it is compared with. Each ticker keeps its own history: a ticker without a
value or a return in a period is left out of that period only.
- The IC is reported as measured: the low-volatility anomaly, where the least
volatile stocks go on to return more, shows as a negative IC for the volatility.
Read the sign as the direction of the relationship.
- The cross-section is the tickers of the Toolkit, so use at least ten and
preferably twenty or more for a meaningful rank correlation and quantiles.
- A horizon longer than one period makes consecutive returns overlap, which
inflates the t-statistic; judge those horizons by their mean IC and IC
information ratio.
- The groups from the company profiles are today's sector or industry, applied
to every period.
- The factor-weighted portfolio is long-short: its weights sum to zero and their
absolute values to one. A horizon longer than one period makes its returns
overlap too, so its alpha and beta are averages rather than tests.
- The cumulative returns split the capital over as many portfolios as the horizon
has periods, started on consecutive periods and each rebalanced once per
horizon; a value shows when its holding period ends, so the series starts at 1.
- The IC is that of Grinold, R.C. and Kahn, R.N. (2000). "Active Portfolio
Management." 2nd ed. McGraw-Hill; the factor-weighted portfolio, the demeaned
and group-neutral returns that of Qian, E., Hua, R. and Sorensen, E. (2007).
"Quantitative Equity Portfolio Management." Chapman & Hall/CRC; the alpha that
of Jensen, M.C. (1968). "The Performance of Mutual Funds in the Period
1945-1964." Journal of Finance 23(2); the event returns follow MacKinlay, A.C.
(1997). "Event Studies in Economics and Finance." Journal of Economic Literature
35(1).
- The top minus bottom spread of alphalens (Stefan Jansen's alphalens-reloaded)
is half of the one here (a gross exposure of one rather than two), it
drops a period and ticker without every horizon's return where each horizon
here uses its own, and its event returns average the single-period returns at
each offset where these are the price paths rebased to the period itself.

Also known as: information coefficient analysis, IC analysis.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "GOOGL", "AMZN", "META", "NVDA", "JPM", "JNJ",
     "XOM", "PG", "KO", "WMT", "V", "UNH", "HD", "CVX"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_factor_analysis(horizons=[1, 12])
```

Which returns:

|                        |           |   Mean IC |   IC Standard Deviation |   IC Information Ratio |   t-Statistic |   P-Value |   IC Skewness |   IC Kurtosis |   Positive Share |   Observations |   Top Minus Bottom |   Annualized Alpha |    Beta |   Quantile Turnover |   Rank Autocorrelation |
|:-----------------------|:----------|----------:|------------------------:|-----------------------:|--------------:|----------:|--------------:|--------------:|-----------------:|---------------:|-------------------:|-------------------:|--------:|--------------------:|-----------------------:|
| get_volatility         | 1 Month   |    0.0963 |                  0.3676 |                 0.262  |        2.8586 |    0.005  |       -0.2056 |       -0.405  |           0.6218 |            119 |             0.0185 |             0.0337 |  0.407  |              0.4688 |                 0.5848 |
| get_volatility         | 12 Months |    0.2759 |                  0.3703 |                 0.7451 |        7.7428 |    0      |       -0.7586 |       -0.2658 |           0.7685 |            108 |             0.3154 |            -0.0757 |  1.0993 |              0.4688 |                 0.5848 |
| get_maximum_drawdown   | 1 Month   |   -0.0257 |                  0.3315 |                -0.0774 |       -0.8443 |    0.4002 |       -0.0332 |       -0.4476 |           0.4622 |            119 |            -0.0041 |             0.0118 | -0.3113 |              0.6275 |                 0.2719 |
| get_maximum_drawdown   | 12 Months |   -0.1759 |                  0.3542 |                -0.4965 |       -5.1603 |    0      |        0.496  |       -0.4167 |           0.3241 |            108 |            -0.2094 |             0.0475 | -0.6263 |              0.6275 |                 0.2719 |
| get_skewness           | 1 Month   |    0.0136 |                  0.2943 |                 0.0464 |        0.5056 |    0.6141 |       -0.0773 |        0.1094 |           0.5462 |            119 |            -0.0007 |            -0.0055 |  0.0598 |              0.7521 |                 0.0593 |
| get_skewness           | 12 Months |    0.0081 |                  0.2996 |                 0.0271 |        0.2815 |    0.7789 |        0.1058 |       -0.547  |           0.5093 |            108 |             0.0142 |            -0.0111 |  0.0936 |              0.7521 |                 0.0593 |
| get_amihud_illiquidity | 1 Month   |   -0.0285 |                  0.3896 |                -0.0731 |       -0.7971 |    0.427  |       -0.0875 |       -0.9255 |           0.479  |            119 |            -0.0059 |             0.0216 | -0.1902 |              0.1905 |                 0.8996 |
| get_amihud_illiquidity | 12 Months |   -0.1164 |                  0.3789 |                -0.3072 |       -3.1927 |    0.0019 |        0.68   |       -0.2884 |           0.3611 |            108 |            -0.0796 |             0.1036 | -0.457  |              0.1905 |                 0.8996 |

---

## get_tail_dependence_coefficient
Calculate the Upper and Lower Tail Dependence Coefficients between `ticker_a` and `ticker_b`: how likely one asset is in extreme distress given that the other one already is.

The Tail Dependence Coefficient is the probability that one asset is in extreme distress given that the other one already is. The Upper Tail Dependence Coefficient looks at joint rallies and the Lower Tail Dependence Coefficient at joint crashes. Paired with the market, it tells how likely a company is to be in distress when the market is.

Correlation only captures the average co-movement between two assets. It says nothing about whether they are more likely to crash together than an equivalent gaussian relationship would imply, and that is the question the Tail Dependence Coefficient answers.

The formula for the empirical Tail Dependence Coefficient is as follows:

$$
\text{Upper Tail Dependence} = \frac{N_{\text{AB},U}}{N_{A,U}}
$$

$$
\text{Lower Tail Dependence} = \frac{N_{\text{AB},L}}{N_{A,L}}
$$

Where A and B are the values of the two assets on their common dates and $$Q_{A}$$ and $$Q_{B}$$ their empirical quantiles, $$N_{A,U}$$ the number of dates with $$A > Q_{A}(q)$$, $$N_{\text{AB},U}$$ the number with both $$A > Q_{A}(q)$$ and $$B > Q_{B}(q)$$, $$N_{A,L}$$ the number with $$A \leq Q_{A}(1 - q)$$ and $$N_{\text{AB},L}$$ the number with both $$A \leq Q_{A}(1 - q)$$ and $$B \leq Q_{B}(1 - q)$$. With the gaussian copula both coefficients are 0 (1 only for a correlation of exactly 1), and with the Student-T copula both are $$2 \cdot t_{v+1}\left(-\sqrt{\frac{(v + 1) \cdot (1 - \rho)}{1 + \rho}}\right)$$, with v the degrees of freedom, $$\rho$$ the Pearson correlation and $$t_{v+1}$$ the Student-T distribution function with $$v + 1$$ degrees of freedom.

The empirical estimate at $$q = 0.95$$ rests on the few days on which both assets are in their worst (or best) 5% at the same time, so it needs several years of daily data to be stable. A gaussian dependence of any correlation below 1 implies zero tail dependence, so a Lower Tail Dependence Coefficient well above zero means that diversification between the two assets is weakest exactly when it is needed.

**Also known as:** tail dependence, extremal dependence coefficient.

**References:**

- paper | Embrechts, P., McNeil, A., & Straumann, D. (1999). "Correlation: Pitfalls and Alternatives." RISK Magazine, 12, 69-71.
- paper | Poon, S.H., Rockinger, M., & Tawn, J. (2004). "Extreme Value Dependence in Financial Markets: Diagnostics, Models, and Financial Implications." Review of Financial Studies, 17(2), 581-610.
- library | Shares similar logic as skfolio's [StudentTCopula](https://skfolio.org/generated/skfolio.distribution.StudentTCopula.html){:target="_blank"} (Student-T)

**Args:**

- <u>ticker_a (str &#124; None, optional):</u> The first asset. Defaults to None, which pairs every other ticker
in the Toolkit instance (the benchmark included when `ticker_b` is given) with `ticker_b`.
- <u>ticker_b (str &#124; None, optional):</u> The second asset, the benchmark by its own ticker (SPY) or as
"Benchmark", or a ticker outside the Toolkit, whose returns are retrieved for the same dates
(with column="Return"). Defaults to None, which uses the benchmark.
- <u>period (str, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to "daily", since a dependence estimate needs far more observations than a
lower frequency provides -- at "yearly" a decade of history is only ten
observations.
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return", since
tail dependence between return series is the standard risk management application.
- <u>q (float, optional):</u> The threshold quantile used for the "empirical" method, in (0.5, 1).
Defaults to 0.95.
- <u>method (str, optional):</u> The estimation method. Options are: "empirical" (nonparametric plug-in
estimate), "gaussian" (gaussian copula), "student-t" (Student-T copula). Defaults to "empirical".
- <u>dof (float, optional):</u> The degrees of freedom of the Student-T copula, only used when
method is "student-t". Defaults to 4.0.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If one of the two tickers is missing while the Toolkit has no benchmark.

**Returns:**

pd.Series &#124; pd.DataFrame: The Lower and Upper Tail Dependence Coefficients, the linear (Pearson)
correlation between the two assets, and the number of observations used -- a Series for a given
pair, or a DataFrame with a row per ticker paired with `ticker_b` (or the benchmark) otherwise.

**Notes:**

- Without a pair, every ticker is paired with the benchmark.
- The formula shows the default empirical estimate with a q of 0.95.
- The Student-T copula here takes the Pearson correlation of the returns and the given `dof` (4 by default),
where `get_student_t_copula_parameters` fits the copula: its correlation is $$\sin\left(\frac{\pi \cdot \tau}{2}\right)$$ of Kendall's
$$\tau$$ and its degrees of freedom are fitted by maximum likelihood. Pass those fitted degrees of freedom as
`dof` for the tail dependence of the fitted copula; for elliptical returns the two correlations estimate the
same parameter.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "JPM", "XOM", "^STOXX50E"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_tail_dependence_coefficient()
```

Which returns:

|           |   Lower Tail Dependence |   Upper Tail Dependence |   Correlation |   Observations |
|:----------|------------------------:|------------------------:|--------------:|---------------:|
| AAPL      |                  0.4603 |                  0.4921 |        0.7582 |           1254 |
| JPM       |                  0.3968 |                  0.4127 |        0.6233 |           1254 |
| XOM       |                  0.2063 |                  0.2222 |        0.3425 |           1254 |
| ^STOXX50E |                  0.3387 |                  0.3226 |        0.4509 |           1240 |

---

## get_copula_parameters
Calibrate a bivariate copula between `ticker_a` and `ticker_b`: how their returns move together apart from their own distributions, including how often their crashes or rallies coincide.

A copula separates the dependence structure between two assets from their individual (marginal) return distributions (Sklar's theorem), so the two can be modelled independently. Calibrating a copula shows how the returns of two assets move together apart from their own distributions, including how often their crashes or rallies coincide. Five families are supported, each capturing a different shape of dependence:

- Gaussian: zero tail dependence, so crashes and rallies are no more likely to happen together than the correlation alone implies. It is included mainly as a baseline, as asset returns can show more joint tail risk than this (McNeil, Frey and Embrechts, 2015).
- Student-T: symmetric, nonzero tail dependence in both tails.
- Clayton: nonzero lower tail dependence only, as assets crash together more than they rally together.
- Gumbel: nonzero upper tail dependence only, as assets rally together more than they crash together.
- Frank: zero tail dependence in both tails, but (unlike the gaussian) it can represent negative dependence and is symmetric around independence.

Each copula is fitted on the pseudo-observations (ranks) of the returns: the Clayton, Gumbel and Frank parameters by maximum likelihood, the gaussian correlation from the normal scores, and the Student-T correlation from Kendall's tau with the degrees of freedom by maximum likelihood (Demarta & McNeil, 2005).

The formula for the copula parameters is as follows:

$$
u_{i} = \frac{\text{Rank}(A_{i})}{n + 1}
$$

$$
v_{i} = \frac{\text{Rank}(B_{i})}{n + 1}
$$

$$
\rho_{G} = \operatorname{corr}\left(\Phi_{\text{inv}}(u), \Phi_{\text{inv}}(v)\right)
$$

$$
\rho_{T} = \sin\left(\frac{\pi \cdot \tau}{2}\right)
$$

$$
\theta = \operatorname*{arg\,max}\left(\sum_{i=1}^{n} \ln\left(c(u_{i}, v_{i})\right)\right)
$$

$$
\text{AIC} = 2 \cdot k - 2 \cdot \text{Log Likelihood}
$$

Where A and B are the values of the two assets on their n common dates, Rank the ascending rank, $$\Phi_{\text{inv}}$$ the standard normal quantile, $$\tau$$ the rank correlation of Kendall, $$\rho_{G}$$ and $$\rho_{T}$$ the correlation of the gaussian and the Student-T copula (the Rho of the result), $$\theta$$ the parameter of the Clayton, Gumbel and Frank copulas (the Theta of the result), c the copula density (the Student-T copula maximizes over its Degrees of Freedom too) and k the number of fitted parameters (2 for the Student-T, 1 otherwise). The search bounds are [2.05, 60] for the Degrees of Freedom and, for $$\theta$$, [0.0001, 100] (Clayton), [1, 50] (Gumbel) and [-50, 50] (Frank).

The implied tail dependence is $$2^{-1/\theta}$$ in the lower tail for Clayton, $$2 - 2^{1/\theta}$$ in the upper tail for Gumbel, $$2 \cdot t_{v+1}\left(-\sqrt{\frac{(v + 1) \cdot (1 - \rho_{T})}{1 + \rho_{T}}}\right)$$ in both tails for the Student-T, with $$t_{v+1}$$ the Student-T distribution function with $$v + 1$$ degrees of freedom, and 0 otherwise.

Compare the copula parameters across the families of the same pair, since the AIC is only comparable between families fitted to the same ranks: a lower AIC means the family fits the pair better after counting its parameters. The sign of Rho sets the direction of the dependence for the Gaussian and Student-T copulas, and the sign of Theta does so for Frank, while Clayton and Gumbel describe positive dependence only. A Theta at the independence end of its range means the family finds almost no dependence: the lower end for Clayton and Gumbel, zero for Frank. The implied tail dependence is the chance that one asset is in its worst (or best) tail when the other is, so compare it across pairs rather than reading it as a precise probability.

**Also known as:** copula calibration, copula fit.

**References:**

- paper | Sklar, A. (1959). Publications de l'Institut de Statistique de l'Universite de Paris, 8, 229-231.
- paper | McNeil, A.J., Frey, R., & Embrechts, P. (2015). "Quantitative Risk Management: Concepts, Techniques and Tools." Princeton University Press.
- paper | Demarta, S., & McNeil, A.J. (2005). "The T Copula and Related Copulas." International Statistical Review, 73(1), 111-129.
- library | Shares similar logic as skfolio's [GaussianCopula](https://skfolio.org/generated/skfolio.distribution.GaussianCopula.html){:target="_blank"}
- library | Shares similar logic as skfolio's [StudentTCopula](https://skfolio.org/generated/skfolio.distribution.StudentTCopula.html){:target="_blank"}
- library | Shares similar logic as skfolio's [ClaytonCopula](https://skfolio.org/generated/skfolio.distribution.ClaytonCopula.html){:target="_blank"}
- library | Shares similar logic as skfolio's [GumbelCopula](https://skfolio.org/generated/skfolio.distribution.GumbelCopula.html){:target="_blank"}
- library | Shares similar logic as statsmodels' [FrankCopula](https://www.statsmodels.org/stable/generated/statsmodels.distributions.copula.api.FrankCopula.html){:target="_blank"}

**Args:**

- <u>ticker_a (str, optional):</u> The first asset. Defaults to None, meaning every unique pair of
tickers in the Toolkit instance is calibrated (requires `ticker_b` to also be None).
- <u>ticker_b (str, optional):</u> The second asset. Defaults to None, see `ticker_a`.
- <u>copula (str, optional):</u> The copula family to fit. Options are: "gaussian" (Gaussian copula),
"student-t" (Student-T copula), "clayton" (Clayton copula), "gumbel" (Gumbel copula), "frank" (Frank
copula). Defaults to "gaussian".
- <u>period (str, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to "daily", since a dependence estimate needs far more observations than a
lower frequency provides -- at "yearly" a decade of history is only ten
observations.
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If `copula` is not one of "gaussian", "student-t", "clayton", "gumbel" or "frank",
if only one of `ticker_a`/`ticker_b` is given, if fewer than 2 tickers are available to pair
up when neither is given, or if fewer than 10 paired, non-missing observations are available.

**Returns:**

pd.Series &#124; pd.DataFrame: The fitted copula parameter(s), the Lower and Upper Tail
Dependence implied by them, the Log-Likelihood, the AIC and the number of observations used
-- a Series for a single given pair, or a DataFrame indexed by every (Ticker A, Ticker B)
pair when neither ticker is given.

**Notes:**

- Without a pair, every unique pair among the Toolkit's tickers is calibrated.
- Related measures: `get_best_fitting_copula`, `get_copula_simulation`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GCUSD", "SIUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_copula_parameters("GCUSD", "SIUSD", copula="student-t")
```

Which returns:

|                       |      Value |
|:----------------------|-----------:|
| Rho                   |     0.7498 |
| Degrees of Freedom    |     8.1362 |
| Lower Tail Dependence |     0.2821 |
| Upper Tail Dependence |     0.2821 |
| Log-Likelihood        |   532.413  |
| AIC                   | -1060.83   |
| Observations          |  1300      |

---

## get_copula_simulation
Simulate joint return scenarios of `ticker_a` and `ticker_b` from a bivariate copula: draws that keep how the two move together, including in their tails.

A copula simulation draws joint return scenarios of two assets that keep how the two move together, including in their tails. This is what a copula-based portfolio Monte Carlo simulation needs: draws that preserve the calibrated dependence structure, including the tail dependence of the Student-T, Clayton and Gumbel families, which a plain multivariate gaussian simulation, without tail dependence, does not have.

The copula is calibrated on the ranks of the returns as for the copula parameters, and each draw is mapped back to returns through the empirical distribution of each asset's own history.

The formula for the copula simulation with a gaussian copula and empirical margins is as follows:

$$
U = \Phi(Z_{1})
$$

$$
V = \Phi(Z_{2})
$$

$$
\text{Simulated Return A} = \text{Quantile}(A, U)
$$

$$
\text{Simulated Return B} = \text{Quantile}(B, V)
$$

Where $$Z_{1}$$ and $$Z_{2}$$ are standard normal draws with correlation $$\rho$$, $$\Phi$$ is the standard normal distribution function, $$\rho$$ is fitted as for the copula parameters and Quantile is the empirical quantile (linear interpolation) of each asset's own history. The Student-T copula scales $$Z_{1}$$ and $$Z_{2}$$ by $$\sqrt{\frac{v}{W}}$$, with W drawn from the chi-squared distribution with v degrees of freedom, and maps them with the Student-T distribution function; the Clayton, Gumbel and Frank copulas draw U and T uniformly and solve C(V &#124; U) = T for V.

Read the simulated pairs against the copula parameters rather than the margins alone: when the two simulated returns fall together in the same draws more often than a gaussian simulation with the same correlation would, the family's tail dependence is doing the work. Every simulated return lies between the worst and the best return in that asset's own history, because each draw is mapped through the empirical quantile, so the simulation cannot produce a loss the history never showed.

**Also known as:** copula Monte Carlo.

**References:**

- library | Shares similar logic as skfolio's [GaussianCopula](https://skfolio.org/generated/skfolio.distribution.GaussianCopula.html){:target="_blank"}
- library | Shares similar logic as skfolio's [StudentTCopula](https://skfolio.org/generated/skfolio.distribution.StudentTCopula.html){:target="_blank"}
- library | Shares similar logic as skfolio's [ClaytonCopula](https://skfolio.org/generated/skfolio.distribution.ClaytonCopula.html){:target="_blank"}
- library | Shares similar logic as skfolio's [GumbelCopula](https://skfolio.org/generated/skfolio.distribution.GumbelCopula.html){:target="_blank"}
- library | Shares similar logic as statsmodels' [FrankCopula](https://www.statsmodels.org/stable/generated/statsmodels.distributions.copula.api.FrankCopula.html){:target="_blank"}

**Args:**

- <u>ticker_a (str, optional):</u> The first asset. Defaults to None, meaning every unique pair of
tickers in the Toolkit instance is used (requires `ticker_b` to also be None).
- <u>ticker_b (str, optional):</u> The second asset. Defaults to None, see `ticker_a`.
- <u>copula (str, optional):</u> The copula family to fit and simulate from. Options are: "gaussian" (Gaussian copula),
"student-t" (Student-T copula), "clayton" (Clayton copula), "gumbel" (Gumbel copula), "frank" (Frank
copula). Defaults to "gaussian".
- <u>period (str, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to "daily", since a dependence estimate needs far more observations than a
lower frequency provides -- at "yearly" a decade of history is only ten
observations.
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>simulations (int, optional):</u> The number of joint draws to simulate. Defaults to 10,000.
- <u>seed (int, optional):</u> The seed for the random number generator. Defaults to 0.
- <u>empirical_margins (bool, optional):</u> Whether to map the simulated pseudo-observations back
to realistic returns via each asset's own empirical (historical) quantile function.
Defaults to True. When False, the raw pseudo-observations (each in (0, 1)) are returned
instead.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If `copula` is not one of "gaussian", "student-t", "clayton", "gumbel" or "frank",
if only one of `ticker_a`/`ticker_b` is given, if fewer than 2 tickers are available to pair
up when neither is given, or if fewer than 10 paired, non-missing observations are available.

**Returns:**

pd.DataFrame: `simulations` simulated joint draws, one column per asset (or "U"/"V" without
empirical margins) for a single given pair, or with columns grouped by
(Ticker A, Ticker B) pair when neither ticker is given.

**Notes:**

- Without a pair, every unique pair among the Toolkit's tickers is calibrated and simulated, as columns
grouped under a top-level (Ticker A, Ticker B) column per pair.
- The formula shows the default gaussian copula with empirical margins.
- Related measures: `get_copula_parameters`, `get_best_fitting_copula`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["HD", "LOW"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_copula_simulation("HD", "LOW", simulations=30).head(5)
```

Which returns:

|    |      HD |     LOW |
|---:|--------:|--------:|
|  0 |  0.0001 | -0.0073 |
|  1 | -0.012  | -0.0059 |
|  2 |  0.0332 |  0.0247 |
|  3 |  0.0001 | -0.0019 |
|  4 |  0.0038 | -0.0019 |

---

## get_best_fitting_copula
Calculate which copula family best describes how `ticker_a` and `ticker_b` move together, by comparing all five supported families on their AIC (Akaike Information Criterion).

The best-fitting copula is the family, out of the Gaussian, Student-T, Clayton, Gumbel and Frank copulas, that best describes how two assets move together. A copula separates the dependence between two assets from their own distributions, which Sklar's theorem allows, so the choice of family is a choice about the shape of the dependence: symmetric or not, and with or without joint extremes. That shape matters for risk, as diversification fails exactly when two assets crash together, which a correlation coefficient cannot show.

The families differ in their tails. The Gaussian copula has no tail dependence: extreme moves become independent in the limit. The Student-T copula has equal dependence in both tails, more the fewer its degrees of freedom. The Clayton copula has dependence in the lower tail only (joint crashes), the Gumbel copula in the upper tail only (joint rallies), and the Frank copula in neither, with its dependence in the middle of the distributions. Each family is calibrated as for the copula parameters, on the pseudo-observations, the ranks of the returns divided by their number plus one, the semiparametric approach of Genest, Ghoudi and Rivest (1995).

The families are compared on the Akaike Information Criterion (AIC) of Akaike (1974), which rewards a close fit and penalizes the number of parameters, so a family with an extra parameter has to fit clearly better to win.

The formula for the Akaike Information Criterion is as follows:

$$
\text{AIC} = 2 \cdot k - 2 \cdot \text{Log Likelihood}
$$

Where the Log-Likelihood is that of each family fitted on the ranks of the returns and k the number of fitted parameters (2 for the Student-T copula, 1 for the others). The lower the AIC, the better the fit relative to the number of parameters, so the family with the lowest AIC describes the pair best. A Clayton winner points to assets that fall together more than they rise together, which matters most for a portfolio's downside; a Gaussian winner means the data show no sign of joint extremes beyond what the correlation implies.

The AIC ranks the five candidates; it does not say that the winner fits well in absolute terms, and a pair whose dependence is asymmetric in a way none of the families captures still gets a winner. Differences in AIC of a few points are within the noise of a sample, and tail behaviour rests on few joint extremes, so the choice can change with the date range or the frequency. Clayton and Gumbel only describe positive dependence, so for a negatively related pair they fit poorly by construction. The copula parameters, the tail dependence coefficient and the copula simulation of the risk module build on the same fits.

**Also known as:** copula selection, copula comparison.

**References:**

- paper | Akaike, H. (1974). "A New Look at the Statistical Model Identification." IEEE Transactions on Automatic Control, 19(6), 716-723. [https://doi.org/10.1109/TAC.1974.1100705](https://doi.org/10.1109/TAC.1974.1100705){:target="_blank"}
- paper | Genest, C., Ghoudi, K. and Rivest, L.-P. (1995). "A Semiparametric Estimation Procedure of Dependence Parameters in Multivariate Families of Distributions." Biometrika, 82(3), 543-552. [https://doi.org/10.1093/biomet/82.3.543](https://doi.org/10.1093/biomet/82.3.543){:target="_blank"}
- library | Shares similar logic as skfolio's [GaussianCopula](https://skfolio.org/generated/skfolio.distribution.GaussianCopula.html){:target="_blank"}
- library | Shares similar logic as skfolio's [StudentTCopula](https://skfolio.org/generated/skfolio.distribution.StudentTCopula.html){:target="_blank"}
- library | Shares similar logic as skfolio's [ClaytonCopula](https://skfolio.org/generated/skfolio.distribution.ClaytonCopula.html){:target="_blank"}
- library | Shares similar logic as skfolio's [GumbelCopula](https://skfolio.org/generated/skfolio.distribution.GumbelCopula.html){:target="_blank"}
- library | Shares similar logic as statsmodels' [FrankCopula](https://www.statsmodels.org/stable/generated/statsmodels.distributions.copula.api.FrankCopula.html){:target="_blank"}

**Args:**

- <u>ticker_a (str, optional):</u> The first asset. Defaults to None, meaning every unique pair of
tickers in the Toolkit instance is compared (requires `ticker_b` to also be None).
- <u>ticker_b (str, optional):</u> The second asset. Defaults to None, see `ticker_a`.
- <u>period (str, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to "daily", since a dependence estimate needs far more observations than a
lower frequency provides -- at "yearly" a decade of history is only ten
observations.
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>show_full_results (bool, optional):</u> Only relevant when neither ticker is given. When False
(the default), returns a square ticker-by-ticker grid of just the winning copula family
per pair. When True, returns one row per pair instead, with the winning family's fitted
parameter(s), Lower and Upper Tail Dependence, Log-Likelihood, AIC and the number of
observations used. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If only one of `ticker_a`/`ticker_b` is given, or if fewer than 2 tickers are
available to pair up when neither is given.

**Returns:**

pd.DataFrame: For a single given pair, one row per copula family, sorted by AIC (best fit
first), with each family's fitted parameter(s), Lower and Upper Tail Dependence,
Log-Likelihood, AIC and the number of observations used, indexed by "Copula". When neither
ticker is given, a square ticker-by-ticker grid of the winning copula family per pair (or,
with full results, one row per pair instead, indexed by (Ticker A, Ticker B),
with a "Best Copula" column and that family's fitted stats).

**Notes:**

- Without a pair, every unique pair among the Toolkit's tickers is compared.
- The families are sorted by AIC, so the top row is the best-fitting family.
- Related measures: `get_copula_parameters`, `get_copula_simulation`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["V", "MA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

copulas = toolkit.risk.get_best_fitting_copula("V", "MA")

copulas[["Lower Tail Dependence", "Upper Tail Dependence", "Log-Likelihood", "AIC"]]
```

Which returns:

| Copula    |   Lower Tail Dependence |   Upper Tail Dependence |   Log-Likelihood |      AIC |
|:----------|------------------------:|------------------------:|-----------------:|---------:|
| Student-T |                  0.5596 |                  0.5596 |          946.907 | -1889.81 |
| Gaussian  |                  0      |                  0      |          912.208 | -1822.42 |
| Gumbel    |                  0      |                  0.7388 |          892.134 | -1782.27 |
| Frank     |                  0      |                  0      |          826.803 | -1651.61 |
| Clayton   |                  0.7852 |                  0      |          757.472 | -1512.94 |

---

## get_covar
Calculate the (Delta-)CoVaR of `ticker`: how much worse its Value at Risk gets when `conditioning_ticker` is in its own distress state, the spillover of tail risk.

The CoVaR is the Value at Risk of one asset given that another asset is in distress, at its own Value at Risk. Ordinary Value at Risk treats each asset in isolation, which misses systemic risk: the distress of one asset can spill over and worsen the risk of another. The CoVaR measures that spillover of tail risk, and the Delta-CoVaR isolates the marginal, distress-specific contribution by subtracting the same construction evaluated in the normal (median) state instead.

CoVaR was introduced to measure systemic risk. In its original application the asset is a financial-system index (or a bank's peers) and the conditioning asset a single institution, so the Delta-CoVaR reads as that institution's contribution to system-wide tail risk. Both are estimated with a linear quantile regression of the returns of the asset on those of the conditioning asset at quantile alpha.

The formula for the CoVaR is as follows:

$$
Q_{\alpha}(A) = \text{Intercept} + \text{Slope} \cdot B
$$

$$
\text{CoVaR} = \text{Intercept} + \text{Slope} \cdot \text{VaR}_{B}
$$

$$
\Delta\text{CoVaR} = \text{Slope} \cdot (\text{VaR}_{B} - \text{Median}(B))
$$

Where A are the values of the asset and B those of the conditioning asset on their common dates, $$Q_{\alpha}(A)$$ is the alpha-quantile of A given B, the Intercept and Slope come from a linear quantile regression at quantile alpha (minimizing the check loss) and $$\text{VaR}_{B}$$ is the empirical alpha-quantile of B.

Because the quantile regression is fitted at the alpha quantile, it needs several years of daily data, and the result is a statement about co-movement in the tails, not about causality.

A more negative Delta CoVaR means the tail risk of the asset gets worse when the conditioning asset is in distress, beyond how the two usually move together. Where the two move together (a positive slope), a larger negative value is a larger spillover, and a value near zero says distress in the conditioning asset barely changes the tail of the asset. The figure describes the pair rather than the asset on its own, so compare the same asset against different conditioning assets over the same dates.

**Also known as:** Delta-CoVaR.

**References:**

- paper | Adrian, T., & Brunnermeier, M.K. (2016). "CoVaR." American Economic Review, 106(7), 1705-1741.

**Args:**

- <u>ticker (str &#124; None, optional):</u> The asset whose conditional VaR is being measured (the system),
the benchmark by its own ticker (SPY) or as "Benchmark", or a ticker outside the Toolkit, whose
returns are retrieved for the same dates (with column="Return"). Defaults to None, which uses the
benchmark.
- <u>conditioning_ticker (str &#124; None, optional):</u> The asset whose distress `ticker` is conditioned on.
Defaults to None, which conditions `ticker` on every other ticker in the Toolkit instance in turn
(the benchmark included when `ticker` is given), a row each.
- <u>period (str, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to "daily", since a dependence estimate needs far more observations than a
lower frequency provides -- at "yearly" a decade of history is only ten
observations.
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>alpha (float, optional):</u> The tail probability for both the tail quantile regression and
the VaR of `conditioning_ticker` (e.g., 0.05 for the 95% confidence level). Defaults to 0.05.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If one of the two tickers is missing while the Toolkit has no benchmark.

**Returns:**

pd.Series &#124; pd.DataFrame: The CoVaR, the Delta-CoVaR, the tail (alpha-quantile) Quantile Regression
slope and intercept, and the number of observations used -- a Series for a given pair, or a
DataFrame with a row per conditioning ticker otherwise.

**Notes:**

- Without a pair, it measures how much each ticker's distress adds to the tail risk of the benchmark (the
market as the "system"), as in Adrian & Brunnermeier (2016).
- The formula shows the default alpha of 0.05.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GS", "JPM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_covar()[["CoVaR", "Delta-CoVaR"]]
```

Which returns:

|     |   CoVaR |   Delta-CoVaR |
|:----|--------:|--------------:|
| GS  | -0.0232 |       -0.0104 |
| JPM | -0.0247 |       -0.012  |

---

## get_marginal_expected_shortfall
Calculate the Marginal Expected Shortfall (MES) of each ticker per period: its average return on the days the market (the benchmark) is in its worst `alpha` tail.

The Marginal Expected Shortfall (MES) is the average return of an asset on the days the market is in its worst alpha tail. Acharya, Pedersen, Philippon and Richardson (2017) show that a financial institution's contribution to the Expected Shortfall of the system is its MES, the return it is expected to make when the system as a whole is in its tail.

Measured over a year of daily returns on the 5% worst days of the market, the MES of the financial firms before 2007 predicted which of them lost the most in the crisis. Where the CoVaR asks how much the system suffers when a firm is in distress, the MES asks how much a firm suffers when the system is. It is the market component of SRISK.

The formula for the Marginal Expected Shortfall is as follows:

$$
\text{VaR}_{\alpha} = \text{Quantile}(\text{Market Return}, \alpha)
$$

$$
\text{MES} = \frac{\sum_{t=1}^{n} I_{t} \cdot \text{Return}_{t}}{\sum_{t=1}^{n} I_{t}}
$$

$$
I_{t} = 1 \quad \text{if } \text{Market Return}_{t} \leq \text{VaR}_{\alpha}
$$

$$
I_{t} = 0 \quad \text{if } \text{Market Return}_{t} > \text{VaR}_{\alpha}
$$

Where $$\text{VaR}_{\alpha}$$ is the alpha-quantile of the market returns within the period, interpolated linearly between the two nearest returns, so the MES is the average return on the days the market return is at or below it.

A more negative MES means the asset loses more on the days the market is in its worst alpha tail, so it measures exposure to a market crash rather than to an ordinary day. Compare it with the asset's average return over all periods: an MES well below that average says the asset is more exposed to the market's tail than to ordinary market days. The figures are comparable across tickers because they use the same market days, and at an alpha of 0.05 each one rests on about one day in twenty of the sample.

**Also known as:** MES.

**References:**

- paper | Acharya, V.V., Pedersen, L.H., Philippon, T., & Richardson, M. (2017). "Measuring Systemic Risk." The Review of Financial Studies, 30(1), 2-47.

**Args:**

- <u>ticker (str &#124; None, optional):</u> The ticker whose MES to calculate. Defaults to None, which
uses every ticker except the market and the benchmark.
- <u>market_ticker (str &#124; None, optional):</u> The ticker that represents the - <u>market (the system):</u> the
benchmark by its own ticker (SPY) or as "Benchmark", one of the tickers, or a ticker outside
the Toolkit (such as ^GSPC), whose returns are retrieved for the same dates. Defaults to None,
which uses the benchmark.
- <u>period (str, optional):</u> The period of each estimate. Options are: "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "yearly", as in the paper.
- <u>alpha (float, optional):</u> The tail probability of the market returns. Defaults to 0.05, the
5% worst days of the market.
- <u>rolling (int, optional):</u> Use the daily returns of the last `rolling` periods instead of one
period (e.g. period='monthly' and rolling=12 for a one-year window at every month end).
At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the MES over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If the period is not monthly, quarterly or yearly, or if the Toolkit has no
benchmark and no market_ticker is given.

**Returns:**

pd.DataFrame: The MES as a return, with the periods as the index and the tickers as columns.

**Notes:**

- The returns are the daily returns of the Adjusted Close within the period on the days the ticker and the
market both have a return. With rolling, the days of the last rolling periods are used together.
- The MES is reported as a return, negative for a loss, like the Value at Risk and the Conditional Value at
Risk (the paper reports the loss, -MES).
- The formula shows the default alpha of 0.05.
- Related measures: `get_srisk`, `get_covar`.
- Each ticker is paired with the market on the days both have a return: a market return on a day the
ticker did not trade is compounded into the next shared date, so the other tickers of the Toolkit (e.g.
a cryptocurrency that trades every day) do not change a ticker's MES.
- A period with fewer than $$\frac{1}{\alpha}$$ shared returns (20 at an alpha of 0.05) is NaN, as its tail would hold
less than one day on average.
- The market itself is left out: its MES is the average of its own worst days, its Conditional Value at
Risk.
- Closes on different exchanges are not synchronous (BNP.PA closes hours before SPY), so a market fall
after the ticker's close shows up in its next day and the MES understates the tail dependence; use a
local market index as `market_ticker` for such tickers.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JPM", "BAC", "C", "GS"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_marginal_expected_shortfall()
```

Which returns:

| Date   |     JPM |     BAC |       C |      GS |
|:-------|--------:|--------:|--------:|--------:|
| 2021   | -0.0126 | -0.0134 | -0.0152 | -0.0173 |
| 2022   | -0.0282 | -0.0315 | -0.029  | -0.0284 |
| 2023   | -0.0155 | -0.0205 | -0.0187 | -0.017  |
| 2024   | -0.02   | -0.0196 | -0.0232 | -0.0233 |
| 2025   | -0.029  | -0.0339 | -0.0393 | -0.0394 |

---

## get_srisk
Calculate SRISK, the capital each firm is expected to need in a crisis, per period, with the Long-Run Marginal Expected Shortfall (LRMES) it is based on and each firm's share of the total.

SRISK is the capital a firm is expected to need in a crisis. Brownlees and Engle (2017) define it as the capital shortfall of a firm conditional on a severe market decline: in a crisis the market falls by 40% over six months, the firm's equity falls by its Long-Run Marginal Expected Shortfall (LRMES), and the firm has to hold a prudential share k of its assets (8% for U.S. firms) as equity.

The firms with the largest SRISK contribute most to the undercapitalization of the financial system in a crisis, which NYU Stern's V-Lab publishes as its systemic risk ranking (SRISK%). It is meant for financial firms, whose liabilities are mostly debt; for other firms the liabilities include operating items.

The formula for SRISK is as follows:

$$
\text{Beta} = \frac{\operatorname{cov}\left(\text{Return}, \text{Market Return}\right)}{\operatorname{var}\left(\text{Market Return}\right)}
$$

$$
\text{LRMES} = (1 - \texttt{decline})^{\text{Beta}} - 1
$$

$$
\text{SRISK} = k \cdot \text{Total Liabilities} - (1 - k) \cdot (1 + \text{LRMES}) \cdot \text{Market Cap}
$$

$$
\text{SRISK Share} = \frac{\max\left(\text{SRISK}, 0\right)}{\sum_{i=1}^{N} \max\left(\text{SRISK}_{i}, 0\right)}
$$

Where Beta is the market beta of the firm, decline the fall of the market in the crisis (d), k the capital ratio, Total Liabilities those of the balance sheet, Market Cap the market value of the equity and N the number of tickers. The LRMES is the approximation V-Lab publishes ($$1 - \exp\left(\log\left(1 - d\right) \cdot \text{Beta}\right)$$), and $$1 + \text{LRMES}$$ is the share of the equity left after the crisis.

A positive SRISK is a capital shortfall: the equity the firm would need to raise in the crisis, in the currency of its figures, while a negative SRISK is a surplus. The SRISK share ranks only the firms with a shortfall, so a firm with a surplus shows a share of zero, which is not the same as being safe. The LRMES behind it is the fall in equity in the crisis, and it is more negative for a larger beta, so a high-beta firm carries more of the shortfall for the same liabilities.

**Also known as:** SRISK%, expected capital shortfall.

**References:**

- paper | Brownlees, C., & Engle, R.F. (2017). "SRISK: A Conditional Capital Shortfall Measure of Systemic Risk." The Review of Financial Studies, 30(1), 48-79.
- paper | Acharya, V.V., Engle, R.F., & Richardson, M. (2012). "Capital Shortfall: A New Approach to Ranking and Regulating Systemic Risks." American Economic Review, 102(3), 59-64.
- library | Shares similar logic as empyrical's [beta](https://github.com/quantopian/empyrical/blob/0.5.5/empyrical/stats.py#L1314){:target="_blank"} (Beta)

**Args:**

- <u>ticker (str &#124; None, optional):</u> The ticker whose SRISK to calculate. Defaults to None, which
uses every ticker except the market and the benchmark.
- <u>market_ticker (str &#124; None, optional):</u> The ticker that represents the market: the benchmark by
its own ticker (SPY) or as "Benchmark", one of the tickers, or a ticker outside the Toolkit
(such as ^GSPC), whose returns are retrieved for the same dates. Defaults to None, which uses
the benchmark.
- <u>period (str, optional):</u> The period of each estimate. Options are: "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "yearly".
- <u>decline (float, optional):</u> The fall of the market over six months that defines the crisis, as a
decimal. Defaults to 0.4, as in V-Lab.
- <u>capital_ratio (float, optional):</u> The prudential capital ratio k, the share of the assets a firm
has to hold as equity. Defaults to 0.08, V-Lab's ratio for U.S. firms (5.5% for European
firms, whose IFRS balance sheets report more liabilities).
- <u>rolling (int, optional):</u> Estimate the beta from the daily returns of the last `rolling` periods
instead of one period (e.g. period='monthly' and rolling=12 for a one-year beta at every
month end). At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the results over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If the period is not monthly, quarterly or yearly, or if the Toolkit has no
benchmark and no market_ticker is given.

**Returns:**

pd.DataFrame: The Beta, LRMES, Total Liabilities, Market Cap, SRISK and SRISK Share, with the
periods as the index and (item, ticker) as columns. SRISK, the liabilities and the market cap are
in currency units, the others decimals.

**Notes:**

- The beta is estimated from the daily returns of the Adjusted Close within the period on the days the ticker
and the market (the benchmark) both have a return. With rolling, the beta uses the days of the last rolling
periods.
- The Market Cap is the Close on the ticker's last trading day of the period times the Weighted Average Shares
Diluted.
- The LRMES is reported as a return, negative for a loss, like the Marginal Expected Shortfall.
- The formula shows the default decline of 0.4 and capital ratio of 0.08.
- Related measures: `get_marginal_expected_shortfall`.
- SRISK is positive for a capital shortfall and negative for a surplus. Each firm keeps its signed
SRISK; the SRISK Share (V-Lab's SRISK%) only adds the shortfalls, as a surplus does not offset another
firm's shortfall in a crisis, so a firm with a surplus has a share of 0.
- The liabilities and the share count are those of the last fiscal period that ended on or before the
last calendar day of the period (filed on or before it with `point_in_time`), so a fiscal year that ends
on a weekend still belongs to its own year and a period never uses figures that were not yet reported.
A quarterly Toolkit uses the latest quarter, as V-Lab does. The figures are carried forward for at most a
reporting interval and 120 days, so a period after a company stopped reporting (or after a longer gap in its
statements) is NaN, with the tickers logged, instead of using stale liabilities. The market cap is the traded
(split-adjusted) Close times the diluted share count, which for periods that coincide with the fiscal
periods equals `toolkit.ratios.get_market_cap`.
- The Close is in the currency the ticker trades in, while the statements are in the currency they
are reported in unless the Toolkit converts them to the currency of the prices (currency conversion);
when the two differ without a conversion, a warning is logged.
- V-Lab estimates the beta with a GJR-GARCH volatility and a Dynamic Conditional Correlation (DCC)
model, a beta for every day, while this beta is the ordinary least squares beta over the period's daily
returns, so the figures are of the same order but do not match V-Lab's.
- The beta needs at least 15 shared returns in the window; the market and tickers without financial
statements (such as an index or a cryptocurrency) are left out or NaN.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JPM", "BAC", "C"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
    quarterly=True,
)

toolkit.risk.get_srisk().xs("C", level=1, axis=1)
```

Which returns:

| Date   |   Beta |   LRMES |   Total Liabilities |   Market Cap |       SRISK |   SRISK Share |
|:-------|-------:|--------:|--------------------:|-------------:|------------:|--------------:|
| 2021   | 0.9001 | -0.3686 |         2.08874e+12 |  1.20877e+11 | 9.68806e+10 |        0.832  |
| 2022   | 0.9657 | -0.3894 |         2.21484e+12 |  8.84654e+10 | 1.27491e+11 |        0.544  |
| 2023   | 1.1149 | -0.4342 |         2.20558e+12 |  9.8235e+10  | 1.25313e+11 |        0.5676 |
| 2024   | 1.0891 | -0.4267 |         2.14358e+12 |  1.35923e+11 | 9.97953e+10 |        0.7761 |
| 2025   | 1.2277 | -0.4659 |         2.44338e+12 |  2.17347e+11 | 8.86712e+10 |        0.8611 |

---

## get_absorption_ratio
Calculate the Absorption Ratio of the Toolkit's tickers: the share of their total variance that a few common drivers (the largest eigenvectors) explain, how tightly they move together and so how fragile the market they make up is, with its standardized shift as the early warning signal.

The Absorption Ratio is the share of the total variance of a set of assets that a few common drivers explain. It shows how tightly the assets move together and so how fragile the market they make up is.

Kritzman, Li, Page and Rigobon (2011) take the eigenvectors (principal components) of the covariance matrix of a set of assets, such as the industries of a stock market. When a few eigenvectors absorb most of the variance, the assets are tightly coupled and a shock spreads quickly and broadly; when the variance is spread over many, the market is more resilient. The standardized shift of the ratio serves as the early warning signal.

The formula for the Absorption Ratio is as follows:

$$
\text{Absorption Ratio} = \frac{\sum_{i=1}^{n} \sigma_{E,i}^{2}}{\sum_{j=1}^{N} \sigma_{A,j}^{2}}
$$

$$
n = \max\left(1, \text{Round}(0.2 \cdot N)\right)
$$

$$
\text{Standardized Shift} = \frac{\text{SMA}(\text{AR}, \texttt{short\_window}) - \text{SMA}(\text{AR}, \texttt{long\_window})}{\text{StdDev}(\text{AR}, \texttt{long\_window})}
$$

Where $$\sigma_{E,i}^{2}$$ is the variance of the i-th eigenvector (its eigenvalue, from the largest down), $$\sigma_{A,j}^{2}$$ the variance of ticker j, N the number of tickers, Round the rounding to the nearest whole number and n the number of eigenvectors, about one fifth of the tickers as in the paper. AR is the Absorption Ratio, averaged over the last 15 days (the short window) and the last year of 252 days (the long window).

The level of the ratio matters less than its change: in the paper all of the 1% worst monthly drawdowns of the U.S. stock market followed a rise of the 15-day average of the ratio by more than one standard deviation above its one-year average.

**Also known as:** AR.

**References:**

- paper | Kritzman, M., Li, Y., Page, S. and Rigobon, R. (2011). "Principal Components as a Measure of Systemic Risk." The Journal of Portfolio Management, 37(4), 112-126.

**Args:**

- <u>window (int, optional):</u> The number of daily returns of every covariance matrix. Defaults to 500.
- <u>half_life (float, optional):</u> The number of days after which the weight of a return has halved.
Defaults to 250.
- <u>fraction (float, optional):</u> The share of the number of tickers that sets the number of eigenvectors,
above 0 and at most 1. Defaults to 0.2.
- <u>short_window (int, optional):</u> The number of days of the recent average of the shift. Defaults to 15.
- <u>long_window (int, optional):</u> The number of days of the long average and the standard deviation of
the shift. Defaults to 252.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If the Toolkit has fewer than two tickers besides the benchmark.

**Returns:**

pd.DataFrame: The Absorption Ratio and its Standardized Shift per day.

**Notes:**

- The ratio is one number for the set of tickers, so it is meant for a broad set, such as the sectors or
industries of a market (the paper uses the 51 industries of the MSCI USA index) or the markets of
several countries. The benchmark and a Portfolio are left out.
- Only the days on which every ticker has a return are used, so a cryptocurrency's weekend returns are
left out next to stocks.
- The first value needs 500 daily returns and the shift another year of values, so set `start_date` at
least three years before the dates of interest.
- With fewer than ten tickers one eigenvector is used and the ratio is the share of the first principal
component.
- The covariance matrix of every day is estimated from the last 500 daily returns with exponential weights
that halve every 250 days into the past, and the standard deviation of the shift is that of the ratio over
the last year (with $$n - 1$$ in the denominator).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_absorption_ratio().loc["2025-04-01":"2025-04-11"]
```

Which returns:

| Date       |   Absorption Ratio |   Standardized Shift |
|:-----------|-------------------:|---------------------:|
| 2025-04-01 |             0.6902 |              -1.1174 |
| 2025-04-02 |             0.6906 |              -1.0909 |
| 2025-04-03 |             0.707  |              -1.0332 |
| 2025-04-04 |             0.7373 |              -0.9111 |
| 2025-04-07 |             0.7371 |              -0.7886 |
| 2025-04-08 |             0.7376 |              -0.6628 |
| 2025-04-09 |             0.7798 |              -0.4358 |
| 2025-04-10 |             0.7827 |              -0.2009 |
| 2025-04-11 |             0.784  |               0.0348 |

---

## get_financial_turbulence
Calculate the Financial Turbulence of the Toolkit's tickers: how unusual their returns of a day are given their history, in the size of the moves and in how they move together, split into the Magnitude Surprise and the Correlation Surprise.

Financial Turbulence measures how unusual the returns of a set of assets are on a day given their history, in the size of the moves and in how the assets move together. Kritzman and Li (2010) measure it as the Mahalanobis distance of the day's returns from their historical mean, which uses the historical covariance matrix: a day is turbulent when the returns are large given the volatilities, or when assets that usually move together move apart (or the other way around). Turbulent days cluster, and the returns of risk premia are lower while they last.

Kinlaw and Turkington (2014) split the turbulence into a Magnitude Surprise, the same distance without the correlations, and a Correlation Surprise, the ratio of the two. Periods of high Correlation Surprise were followed by higher volatility and lower returns than periods with the same Magnitude Surprise and usual correlations.

The formula for the Financial Turbulence is as follows:

$$
\text{Turbulence} = \frac{d' \cdot \Sigma^{-1} \cdot d}{N}
$$

$$
\text{Magnitude Surprise} = \frac{d' \cdot D^{-1} \cdot d}{N}
$$

$$
\text{Correlation Surprise} = \frac{\text{Turbulence}}{\text{Magnitude Surprise}}
$$

$$
d = y - \mu
$$

Where y are the returns of the N tickers on the day, $$\mu$$ and $$\Sigma$$ the mean and the sample covariance matrix (with n - 1 in the denominator) of their returns before that day and D the diagonal of Σ (the variances, without the correlations).

The division by N follows Kinlaw and Turkington, so the Turbulence and the Magnitude Surprise average about 1, and above 1 the day is more unusual than an average day. A Correlation Surprise above 1 means the tickers moved against their usual correlations.

**Also known as:** turbulence index, Mahalanobis distance of returns.

**References:**

- paper | Kritzman, M. and Li, Y. (2010). "Skulls, Financial Turbulence, and Risk Management." Financial Analysts Journal, 66(5), 30-41.
- paper | Kinlaw, W. and Turkington, D. (2014). "Correlation Surprise." Journal of Asset Management, 14(6), 385-399.
- paper | Chow, G., Jacquier, E., Kritzman, M. and Lowry, K. (1999). "Optimal Portfolios in Good Times and Bad." Financial Analysts Journal, 55(3), 65-73.
- library | Shares similar logic as scipy's [mahalanobis](https://github.com/scipy/scipy/blob/v1.18.0/scipy/spatial/distance.py#L994){:target="_blank"}

**Args:**

- <u>window (int, optional):</u> The largest number of earlier daily returns the mean and covariance matrix
are estimated from. Defaults to 2520 (10 years).
- <u>minimum_periods (int, optional):</u> The fewest earlier daily returns a day needs, at most `window`.
Defaults to 756 (3 years).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

ValueError: If the Toolkit has fewer than two tickers besides the benchmark.

**Returns:**

pd.DataFrame: The Turbulence, Magnitude Surprise and Correlation Surprise per day.

**Notes:**

- The measure is one number for the set of tickers, meant for a broad set such as the sectors of a
market, asset classes or currencies. The benchmark and a Portfolio are left out.
- Only the days on which every ticker has a return are used, so a cryptocurrency's weekend returns are
left out next to stocks.
- The first value needs 756 daily returns before it, so set `start_date` at least three years before the
dates of interest. Kinlaw and Turkington aggregate the days of a month into a monthly signal; a moving
average through `transform` (such as "sma:21") does the same.
- The day itself is not part of its history, so every value is out of sample.
- The history starts with 756 daily returns (3 years) and grows to the last 2520 (10 years), as in Kinlaw and
Turkington.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2018-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_financial_turbulence().loc["2025-04-01":"2025-04-11"]
```

Which returns:

| Date       |   Turbulence |   Magnitude Surprise |   Correlation Surprise |
|:-----------|-------------:|---------------------:|-----------------------:|
| 2025-04-01 |       1.5094 |               0.4249 |                 3.5526 |
| 2025-04-02 |       0.6355 |               0.3603 |                 1.7638 |
| 2025-04-03 |       5.4493 |               9.8018 |                 0.5559 |
| 2025-04-04 |       4.2223 |              19.2694 |                 0.2191 |
| 2025-04-07 |       1.1018 |               0.6193 |                 1.7792 |
| 2025-04-08 |       2.3511 |               1.6243 |                 1.4474 |
| 2025-04-09 |       8.6975 |              30.3416 |                 0.2867 |
| 2025-04-10 |       3.0123 |               4.8691 |                 0.6187 |
| 2025-04-11 |       0.9086 |               1.5493 |                 0.5864 |

---

## get_tail_ratio
Calculate the Tail Ratio: how large the best returns of an investment portfolio or asset are compared with its worst returns.

The Tail Ratio compares the right (gain) tail of the return distribution with the left (loss) tail: how large the best returns are compared with the worst returns at the same distance from the centre. It answers whether the good days of an asset are bigger than its bad days, a question the volatility cannot answer, as it treats both tails alike.

The formula for the Tail Ratio is as follows:

$$
\text{Tail Ratio} = \frac{\left\lvert \text{Quantile}(\text{Returns}, 1 - \alpha)\right\rvert}{\left\lvert \text{Quantile}(\text{Returns}, \alpha)\right\rvert}
$$

Where $$\alpha$$ is the share of returns in each tail, 0.05 by default, so Quantile(Returns, $$1 - \alpha$$) is the return that the best $$\alpha$$ share of the returns lies above (the 95th percentile) and $$\text{Quantile}(\text{Returns}, \alpha)$$ the one that the worst $$\alpha$$ share lies below (the 5th percentile). The quantiles interpolate linearly between the two nearest returns. By default the ratio runs over all daily returns in the date range; it can also be taken within each period or over a rolling window of the chosen period's returns.

A Tail Ratio above 1 indicates that best-case gains outsize worst-case losses, below 1 that the losses in the tail are the larger. Cont (2001) lists a gain/loss asymmetry among the stylized facts of stock prices and indices, large drawdowns but not equally large upward movements, which pulls the ratio below 1. A strategy that buys options tends to score above 1 and one that sells them below 1. Compare it with the skewness, which weighs every return, and with the Rachev ratio, which compares the averages beyond the two quantiles rather than the quantiles themselves.

The ratio measures where the tails start, not how far they reach: the 5th percentile is the same whether the worst day beyond it was a loss of 5% or of 20%, so a crash barely moves it, which the Conditional Value at Risk and the worst realization pick up. Taking absolute values makes the ratio meaningless when both quantiles have the same sign, as for an asset whose returns are almost all positive, where the 5th percentile is a small gain. A drift in the returns shifts both quantiles: a strong positive mean raises the ratio even with symmetric swings around it. It depends on the frequency and on alpha, so compare ratios at the same settings over the same dates. The ratio is defined in the performance libraries (empyrical, quantstats) rather than in a paper.

**References:**

- paper | Cont, R. (2001). "Empirical Properties of Asset Returns: Stylized Facts and Statistical Issues." Quantitative Finance, 1(2), 223-236. [https://doi.org/10.1080/713665670](https://doi.org/10.1080/713665670){:target="_blank"}
- library | Shares similar logic as empyrical's [tail_ratio](https://github.com/quantopian/empyrical/blob/0.5.5/empyrical/stats.py#L1501){:target="_blank"}
- library | Shares similar logic as quantstats' [tail_ratio](https://github.com/ranaroussi/quantstats/blob/v0.0.86/quantstats/stats.py#L2192){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>alpha (float, optional):</u> The percentile used to define each tail (e.g., 0.05 uses the 5th and
95th percentile). Defaults to 0.05.
- <u>within_period (bool, optional):</u> Whether to calculate the Tail Ratio within the specified period or
for the entire period. Thus whether to look at the Tail Ratio within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Tail
Ratio is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Tail Ratio values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Tail Ratio values with time as the index.

**Notes:**

- The quantiles interpolate linearly, and a left-tail quantile of 0 gives NaN.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "TLT", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_tail_ratio(period="yearly", within_period=True)
```

Which returns:

|      |    QQQ |    TLT |    GLD |   Benchmark |
|:-----|-------:|-------:|-------:|------------:|
| 2021 | 0.9646 | 1.0836 | 0.7734 |      1.1304 |
| 2022 | 0.9109 | 0.8904 | 1.0385 |      0.9524 |
| 2023 | 1.2227 | 1.1695 | 1.1281 |      1.0466 |
| 2024 | 0.9029 | 0.8128 | 1.072  |      0.9091 |
| 2025 | 0.8622 | 1.104  | 1.2495 |      0.93   |

---

## get_skewness
Calculate the skewness: how asymmetric the returns of an investment portfolio or asset are, negative when the large deviations from the mean are losses.

Skewness measures the asymmetry of the distribution of returns: whether the returns are skewed towards the positive or the negative side of the mean. A negative skewness means that the large deviations from the mean are losses, a positive one that they are gains. It shows the part of the risk that the volatility leaves out, the shape of the tails and the potential outliers, and so answers whether an asset tends to surprise on the downside or on the upside.

The formula for the skewness is as follows:

$$
\text{Skewness} = \frac{n}{(n - 1) \cdot (n - 2)} \cdot \sum_{t=1}^{n} \left(\frac{\text{Return}_{t} - \text{Mean}}{\text{Std}}\right)^{3}
$$

Where n is the number of returns, Mean their average and Std the sample standard deviation (with $$n - 1$$ in the denominator). This is the bias-adjusted sample skewness (G1), one of the three estimators Joanes and Gill (1998) compare. By default it runs over all daily returns in the date range; it can also be taken within each period or over a rolling window of the chosen period's returns (at least 3).

A normal distribution has a skewness of 0. Cont (2001) lists negatively skewed returns of stock indices among the stylized facts of asset returns, the gain/loss asymmetry of crashes without equally large rallies, while an option buyer or a trend follower tends to show positive skewness. Investors care about it: Kraus and Litzenberger (1976) and Harvey and Siddique (2000) find that assets which make a portfolio more negatively skewed have to offer a higher expected return, so skewness is priced. Two assets with the same mean and volatility are not equally risky if one has a strongly negative skewness.

The skewness rests on the cube of the deviations, so a single extreme return can set its sign: one crash day turns a year of otherwise symmetric returns strongly negative, and the estimate from a year of daily returns has a wide margin of error. The skewness of daily returns can differ in size and even sign from that of monthly returns of the same asset, so compare it at the same frequency. It does not say how large the tail losses are in return terms, which the Conditional Value at Risk does. The kurtosis, the Skewness-Kurtosis ratio, the Cornish-Fisher Value at Risk and the Adjusted Sharpe ratio build on it, and the idiosyncratic skewness takes the skewness of the part of the returns the market does not explain.

**Also known as:** third standardized moment.

**References:**

- paper | Joanes, D.N. and Gill, C.A. (1998). "Comparing Measures of Sample Skewness and Kurtosis." Journal of the Royal Statistical Society: Series D (The Statistician), 47(1), 183-189. [https://doi.org/10.1111/1467-9884.00122](https://doi.org/10.1111/1467-9884.00122){:target="_blank"}
- paper | Kraus, A. and Litzenberger, R.H. (1976). "Skewness Preference and the Valuation of Risk Assets." The Journal of Finance, 31(4), 1085-1100. [https://doi.org/10.1111/j.1540-6261.1976.tb01961.x](https://doi.org/10.1111/j.1540-6261.1976.tb01961.x){:target="_blank"}
- paper | Harvey, C.R. and Siddique, A. (2000). "Conditional Skewness in Asset Pricing Tests." The Journal of Finance, 55(3), 1263-1295. [https://doi.org/10.1111/0022-1082.00247](https://doi.org/10.1111/0022-1082.00247){:target="_blank"}
- paper | Cont, R. (2001). "Empirical Properties of Asset Returns: Stylized Facts and Statistical Issues." Quantitative Finance, 1(2), 223-236. [https://doi.org/10.1080/713665670](https://doi.org/10.1080/713665670){:target="_blank"}
- library | Shares similar logic as scipy's [skew](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.skew.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the skewness within the specified period or for the
entire period. Thus whether to look at the skewness within a specific year (if period = 'yearly') or look
at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, skewness is
calculated over a rolling window of this many periods across the full return history instead of
per `period`. At least 3. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the skewness values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Skewness values with time as the index.

**Notes:**

- Returns that do not vary (a constant price, such as a suspended stock) have no skewness and give NaN.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NFLX", "DIS", "WBD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_skewness(period="yearly", within_period=True)
```

Which returns:

|      |    NFLX |     DIS |     WBD |   Benchmark |
|:-----|--------:|--------:|--------:|------------:|
| 2021 |  1.8966 |  0.2848 | -2.1536 |     -0.3334 |
| 2022 | -2.1029 | -0.5086 | -0.0126 |      0.0454 |
| 2023 |  1.5636 | -0.2155 | -0.42   |     -0.0206 |
| 2024 |  0.872  |  0.7012 |  0.6324 |     -0.5242 |
| 2025 | -0.2855 |  0.6672 |  1.9711 |      1.5069 |

---

## get_kurtosis
Calculate the kurtosis: how heavy the tails of the returns of an investment portfolio or asset are, how likely extreme returns are compared with a normal distribution.

Kurtosis measures the tailedness of the distribution of returns: whether the returns have fatter or thinner tails than a normal distribution. A high kurtosis reveals extreme outliers or heavy tails in the returns, the potential for rare but significant events that the volatility alone does not show.

Pearson's kurtosis is 3 for a normal distribution. Fisher's definition subtracts the 3 and gives the excess kurtosis, which is 0 for a normal distribution.

The formula for the kurtosis is as follows:

$$
\text{Kurtosis} = \text{Excess Kurtosis} + 3
$$

$$
\text{Excess Kurtosis} = \frac{n \cdot (n + 1)}{(n - 1) \cdot (n - 2) \cdot (n - 3)} \cdot \sum_{t=1}^{n} z_{t}^{4} - \frac{3 \cdot (n - 1)^{2}}{(n - 2) \cdot (n - 3)}
$$

$$
z_{t} = \frac{\text{Return}_{t} - \text{Mean}}{\text{Std}}
$$

Where n is the number of returns, Mean their average and Std the sample standard deviation (with $$n - 1$$ in the denominator). This is the bias-adjusted sample excess kurtosis (G2).

Within a single year one exceptional day (an earnings shock, a market-wide gap) can push the kurtosis of daily returns far up, so a high value can reflect one event rather than a persistently fat-tailed distribution.

**Also known as:** excess kurtosis.

**References:**

- library | Shares similar logic as scipy's [kurtosis](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kurtosis.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the kurtosis within the specified period or for the
entire period. Thus whether to look at the kurtosis within a specific year (if period = 'yearly') or look
at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>fisher (bool, optional):</u> Whether to use Fisher's definition of kurtosis (kurtosis = 0.0
for a normal distribution). Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, kurtosis is
calculated over a rolling window of this many periods across the full return history instead of
per `period`. At least 4. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the kurtosis values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Kurtosis values with time as the index.

**Notes:**

- Returns that do not vary (a constant price, such as a suspended stock) have no kurtosis and give NaN.
- By default the result is Pearson's kurtosis; Fisher's definition returns the Excess Kurtosis.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BTCUSD", "ETHUSD", "SOLUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_kurtosis(period="yearly", within_period=True, fisher=True)
```

Which returns:

|      |   BTCUSD |   ETHUSD |   SOLUSD |   Benchmark |
|:-----|---------:|---------:|---------:|------------:|
| 2021 |   1.6215 |   3.5555 |   2.46   |      2.5374 |
| 2022 |   4.0666 |   2.545  |   6.8965 |      2.359  |
| 2023 |   3.2756 |   2.4865 |   5.3817 |      1.416  |
| 2024 |   1.9522 |   4.0366 |   0.2918 |      3.8134 |
| 2025 |   2.3709 |   4.0428 |   4.1957 |     45.0722 |

---

## get_hill_estimator
Calculate the Hill Estimator of the tail index of returns: how heavy the tail of each asset's return distribution is, smaller for a heavier tail.

Hill's estimator measures how heavy the tail of a return distribution is through the tail index, and the Pickands and Moment Estimators do the same in other ways. The tail index is how fast the probability of an extreme return falls as the return gets more extreme. Financial returns have fat tails: crashes and spikes occur far more often than the normal distribution allows, and the sample skewness and kurtosis say little about how fat, as a handful of observations dominate them and the population values need not even exist. Extreme value theory describes the tail with a power law instead, in which the probability of a loss larger than x falls as x to the power minus alpha, the tail index. Its reciprocal $$\xi = \frac{1}{\alpha}$$ is the shape of the tail, the extreme value index: a positive shape is a heavy, power-law tail (as in the Student-t distribution), a shape of 0 a thin tail that falls exponentially (as in the normal distribution) and a negative shape a tail with an end point. The estimators use only the k largest losses, the order statistics of the tail, so they describe the tail without assuming a distribution for the rest of the returns.

The smaller the tail index, the heavier the tail: every moment of an order at or above the tail index is infinite, so with a tail index below 4 the kurtosis does not exist and below 2 not even the variance. For daily stock returns the tail index typically lies between about 2 and 5 (Cont, 2001), while the normal distribution has an infinite tail index. Every estimate depends on k: a small k is noisy and a large k pulls in returns from the centre of the distribution, so the estimate is plotted against a range of k (a Hill plot) and read where it is stable.

The Hill Estimator, introduced by Bruce Hill in 1975, is the maximum likelihood estimator of the shape of a power-law tail: the average log distance of the k largest losses from the threshold where the tail starts. For a heavy tail it is more precise than the Pickands and Moment Estimators, but it assumes a positive shape and changes when all returns are shifted by a constant.

The formula for the Hill Estimator starts from the shape of the tail, the average log ratio of the k largest losses $$X_{1}$$ to $$X_{k}$$, from the largest down, to the threshold $$X_{k+1}$$, the next largest loss:

$$
\text{Hill Shape} = \frac{\sum_{i=1}^{k} \left(\ln\left(X_{i}\right) - \ln\left(X_{k+1}\right)\right)}{k}
$$

The tail index is the reciprocal of the shape, and its large-sample standard error falls with the square root of the number of losses k:

$$
\text{Hill Tail Index} = \frac{1}{\text{Hill Shape}}
$$

$$
\text{Standard Error} = \frac{\text{Hill Tail Index}}{\sqrt{k}}
$$

Where $$X_{i}$$ is the i-th largest strictly positive loss (the negated return, or the return itself for the right tail). A lower Hill Tail Index than that of another asset means more frequent extreme losses for the same k. For a tail that is not a power law (a shape of 0 or below) the Hill Estimator still reports a positive shape, which the Moment Estimator avoids.

The Pickands Estimator, introduced by James Pickands in 1975, estimates the shape of the tail from three order statistics only, the k-th, 2k-th and 4k-th largest losses, by how fast the gaps between them shrink. It holds for every type of tail, also for a thin tail and a tail with an end point, and it does not change when the losses are shifted or rescaled.

The formula for the Pickands Estimator compares the gap between the k-th and the 2k-th largest loss with the gap between the 2k-th and the 4k-th largest, with $$X_{i}$$ the i-th largest strictly positive loss (the negated return, or the return itself for the right tail):

$$
\text{Pickands Shape} = \frac{\ln\left(\frac{X_{k} - X_{2k}}{X_{2k} - X_{4k}}\right)}{\ln\left(2\right)}
$$

For a positive shape $$\xi$$ the tail index is its reciprocal, and the large-sample standard error of the shape falls with the square root of k:

$$
\text{Tail Index} = \frac{1}{\xi} \quad \text{if } \xi > 0
$$

$$
\text{Pickands Standard Error} = \frac{\left\lvert \xi\right\rvert \cdot \sqrt{2^{2 \cdot \xi + 1} + 1}}{2 \cdot \left\lvert 2^{\xi} - 1\right\rvert \cdot \ln\left(2\right) \cdot \sqrt{k}}
$$

It needs at least 4k losses and rests on three of them, so it is much noisier than the Hill Estimator; it is mostly of use to check the type of tail, a heavy tail for a positive shape and a thin or bounded one for a shape of 0 or below.

The Moment Estimator of Dekkers, Einmahl and de Haan (1989) extends the Hill Estimator with the second moment of the same log ratios, which corrects it for tails that are not heavy: it holds for every sign of the shape while keeping much of the precision of the Hill Estimator.

The formula for the Moment Estimator starts from the first two moments $$M_{j}$$ ($$j = 1$$, 2) of the log ratios of the k largest losses $$X_{1}$$ to $$X_{k}$$, from the largest down, to the threshold $$X_{k+1}$$, the next largest loss, with the losses the strictly positive negated returns (or the returns themselves for the right tail):

$$
M_{j} = \frac{\sum_{i=1}^{k} \left(\ln\left(X_{i}\right) - \ln\left(X_{k+1}\right)\right)^{j}}{k}
$$

The first moment $$M_{1}$$ is the Hill shape, and the second term corrects it with the ratio of the squared first moment to the second:

$$
\text{Moment Shape} = M_{1} + 1 - \frac{0.5}{1 - \frac{M_{1}^{2}}{M_{2}}}
$$

For a positive shape $$\xi$$ the tail index is its reciprocal, and the large-sample standard error of the shape falls with the square root of k:

$$
\text{Tail Index} = \frac{1}{\xi} \quad \text{if } \xi > 0
$$

$$
\text{Moment Standard Error} = \frac{\sqrt{1 + \xi^{2}}}{\sqrt{k}} \quad \text{if } \xi > 0
$$

For a heavy tail it lies close to the Hill Estimator; a shape around 0 or below, where the Hill Estimator still reports a positive one, points to a tail that is not a power law.

**Also known as:**

- Hill Estimator: Hill tail index estimator, Hill's estimator
- Pickands Estimator: Pickands' estimator, Pickands tail estimator
- Moment Estimator: Dekkers-Einmahl-de Haan estimator, DEdH estimator, moment tail estimator

**References:**

- paper | Hill Estimator: Hill, B.M. (1975). "A Simple General Approach to Inference About the Tail of a Distribution." The Annals of Statistics, 3(5), 1163-1174.
- paper | Pickands Estimator: Pickands, J. (1975). "Statistical Inference Using Extreme Order Statistics." The Annals of Statistics, 3(1), 119-131.
- paper | Moment Estimator: Dekkers, A.L.M., Einmahl, J.H.J. and de Haan, L. (1989). "A Moment Estimator for the Index of an Extreme-Value Distribution." The Annals of Statistics, 17(4), 1833-1855.
- paper | Pickands Estimator, Moment Estimator: de Haan, L. and Ferreira, A. (2006). "Extreme Value Theory: An Introduction." Springer, chapter 3.
- paper | Hill Estimator: Cont, R. (2001). "Empirical Properties of Asset Returns: Stylized Facts and Statistical Issues." Quantitative Finance, 1(2), 223-236.

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the estimator within the specified period
or for the entire period. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>k (int &#124; float, optional):</u> The number of upper order statistics to use. If a float in (0, 1)
it is interpreted as the fraction of the strictly positive observations to use. A period
without such observations reports NaN with 0 observations used. Defaults to 0.1 (the top 10%).
- <u>tail (str, optional):</u> Which tail to estimate. Options are: "left" (the loss tail), "right" (the
gain tail). Defaults to "left".
- <u>method (str, optional):</u> The estimator. Options are: "hill" (Hill Estimator), "pickands" (Pickands
Estimator), "moment" (Moment Estimator, of Dekkers, Einmahl and de Haan). Defaults to "hill".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The tail index, the shape parameter, the Standard Error and the number of
order statistics used, per asset, with the rows named after the estimator.

**Notes:**

- The losses X are the negated returns for tail="left" and the returns for tail="right", and only the
strictly positive ones count, so for the left tail only days with a loss contribute. The number of order
statistics k is `k` when it is an integer, or that fraction of the strictly positive values, rounded down
with a minimum of 1.
- The Standard Error is that of the tail index for the Hill Estimator and that of the shape for the
Pickands and Moment Estimators. The tail index is NaN for a shape of 0 or below, and the Pickands
Estimator is NaN with fewer than 4k strictly positive values.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BTCUSD", "^GSPC", "GCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_hill_estimator(k=60)
```

Which returns:

|                       |   BTCUSD |   ^GSPC |   GCUSD |   Benchmark |
|:----------------------|---------:|--------:|--------:|------------:|
| Hill Tail Index       |   3.4392 |  2.9068 |  3.0565 |      2.7613 |
| Hill Shape (xi)       |   0.2908 |  0.344  |  0.3272 |      0.3621 |
| Standard Error        |   0.444  |  0.3753 |  0.3946 |      0.3565 |
| Observations Used (k) |  60      | 60      | 60      |     60      |

---

## get_return_distribution
Calculate the Return Distribution: how many of each asset's returns fall in each bin of equal width, the table behind a histogram of the returns.

The return distribution counts how many of an asset's returns fall in each bin of equal width, the table behind a histogram of the returns. It shows the shape that the summary statistics (Volatility, Skewness, Kurtosis) condense into single numbers: whether the returns cluster around zero, lean to one side or have a few far out in the tails. Mandelbrot (1963) and Fama (1965) first showed with such frequency distributions that price changes have far more mass in the centre and in the tails than a normal distribution allows.

The bins are centred on multiples of the width, so with a width of 0.02 (two percentage points) they are centred on ..., -0.02, 0, 0.02, ..., each running from half a width below its centre to half a width above it. Every bin between the lowest and the highest return is listed, also when it is empty, so the table plots directly as a histogram.

The formula for the Return Distribution is as follows:

$$
\text{Bin} = \left\lfloor \frac{\text{Return}}{\text{Bin Width}} + 0.5\right\rfloor
$$

$$
\text{Bin Center} = \text{Bin} \cdot \text{Bin Width}
$$

$$
\text{Relative Count} = \frac{\text{Count}}{n}
$$

Where Bin is the bin of a return, Bin Width the width of a bin (0.01 by default), Count the number of returns in the bin and n the asset's number of returns. The counts run over all returns of the chosen frequency (daily by default) in the date range, and the relative counts are each bin's share of the asset's returns, which compares assets with histories of different length.

Read the table from the centre out: a tall, narrow centre with long tails on both sides is the fat-tailed, peaked shape Cont (2001) describes as a stylized fact of asset returns, and more mass in the far left bins than in the far right ones is negative skewness. For assets with different volatility, the relative counts at the same width compare their spread directly: a calm bond fund puts almost all its returns in the bins around zero, a volatile stock spreads them wide.

The bin width shapes what the table shows: too wide and the tails merge with the centre, too narrow and a year of daily returns leaves most bins nearly empty and the shape becomes noise. A single crash day shows as one isolated count far out, easy to miss in a table but the most important row for risk. The table pools all returns, so it hides when they happened: two assets can have the same distribution while one had its losses spread out and the other all in one month. The skewness, kurtosis, Value at Risk and normality tests summarize the same distribution.

**Also known as:** return histogram, frequency distribution of returns.

**References:**

- paper | Mandelbrot, B. (1963). "The Variation of Certain Speculative Prices." The Journal of Business, 36(4), 394-419. [https://doi.org/10.1086/294632](https://doi.org/10.1086/294632){:target="_blank"}
- paper | Fama, E.F. (1965). "The Behavior of Stock-Market Prices." The Journal of Business, 38(1), 34-105. [https://doi.org/10.1086/294743](https://doi.org/10.1086/294743){:target="_blank"}
- paper | Cont, R. (2001). "Empirical Properties of Asset Returns: Stylized Facts and Statistical Issues." Quantitative Finance, 1(2), 223-236. [https://doi.org/10.1080/713665670](https://doi.org/10.1080/713665670){:target="_blank"}
- library | Referenced against scipy's [binned_statistic](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binned_statistic.html){:target="_blank"} (statistic="count")

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>bin_width (float, optional):</u> The width of each bin as a return, e.g. 0.02 for two percentage
points. Defaults to 0.01.
- <u>relative (bool, optional):</u> Whether to give each bin's share of the asset's returns instead of the
count. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None,
which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The count (or share) of returns per bin centre (rows) and asset (columns),
from the bin of the lowest return to that of the highest, empty bins between them included.

**Notes:**

- With relative, the result is the Relative Count.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["VTI", "BND"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_return_distribution(period="weekly", bin_width=0.02)
```

Which returns:

|   Bin Center |   VTI |   BND |   Benchmark |
|-------------:|------:|------:|------------:|
|        -0.1  |     1 |     0 |           1 |
|        -0.08 |     0 |     0 |           0 |
|        -0.06 |     4 |     0 |           3 |
|        -0.04 |    11 |     0 |          13 |
|        -0.02 |    59 |    27 |          53 |
|         0    |    90 |   210 |          93 |
|         0.02 |    70 |    23 |          76 |
|         0.04 |    16 |     0 |          14 |
|         0.06 |     9 |     0 |           7 |

---

## get_variance
Calculate the variance: how widely the daily returns of an investment portfolio or asset spread around their mean in each period.

Variance measures the spread or dispersion of returns around their mean, the average squared deviation. It is the risk measure of Markowitz's portfolio theory (1952): the variance of a portfolio follows from the variances of its holdings and their covariances, which is what makes diversification something that can be calculated.

The formula for the variance is as follows:

$$
\text{Variance} = \operatorname{var}\left(\text{Daily Return}\right) \cdot \text{Trading Days per Period}
$$

Where var is the sample variance (with $$n - 1$$ in the denominator) of the daily returns within the period, scaled to the length of the period by the number of trading days per period. So the yearly variance is the variance of the daily returns within the year times the number of trading days in it. With a rolling window it is the variance of the last returns of the chosen period instead, such as the last twelve monthly returns, without scaling.

A higher variance indicates more variability in the returns, a lower variance returns closer to the mean. The square root of the variance is the volatility, which is in the same unit as the returns and easier to read: a yearly variance of 0.04 is a volatility of 0.2, or 20%. The variance is the one that adds up: the variances of independent returns sum, which is why scaling to a longer period multiplies the variance by the number of days, and why portfolio variance is a weighted sum of variances and covariances.

Scaling the daily variance with the number of days assumes independent returns with a constant variance. Volatility clusters, so a period with a turbulent month has a higher variance than its calm days suggest, and serially correlated returns make the scaled figure too low (positive correlation) or too high (negative correlation). Squaring the deviations makes the variance very sensitive to a few large returns, and it treats gains above the mean as risk just like losses, which the downside deviation and the semi-variance of the risk module avoid. The covariance matrix of the performance module holds the variances of all assets on its diagonal, and the mean absolute deviation measures the spread without squaring.

**References:**

- paper | Markowitz, H. (1952). "Portfolio Selection." The Journal of Finance, 7(1), 77-91.

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "weekly", "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "quarterly" if the Toolkit is
initialised with quarterly=True, otherwise "yearly".
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set,
Variance is calculated over a rolling window of this many periods (e.g. period='monthly'
and rolling=6 gives the rolling 6-month variance) instead of one value per `period`.
At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the variance values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Variance values with time as the index.

**Notes:**

- The method retrieves the daily historical return data and calculates the variance for
the specified `period` for each asset in the Toolkit instance.
- The trading days per period are 252 / 52 (weekly), 252 / 12 (monthly), 252 / 4 (quarterly) or 252 (yearly). A
ticker with returns on weekends, such as a cryptocurrency, has a return on every calendar day and uses 365 days
a year instead (365 / 52 weekly).
- With rolling, the result is the sample variance of the last rolling returns of the chosen period itself,
without scaling.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["WMT", "TGT", "COST"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_variance(period="yearly")
```

Which returns:

| Date   |    WMT |    TGT |   COST |   Benchmark |
|:-------|-------:|-------:|-------:|------------:|
| 2021   | 0.0278 | 0.0559 | 0.0359 |      0.0167 |
| 2022   | 0.0714 | 0.2131 | 0.0984 |      0.0588 |
| 2023   | 0.0245 | 0.0965 | 0.0365 |      0.0171 |
| 2024   | 0.0313 | 0.1377 | 0.0355 |      0.0158 |
| 2025   | 0.063  | 0.1166 | 0.0467 |      0.038  |

---

## get_mean_absolute_deviation
Calculate the Mean Absolute Deviation (MAD): how far the daily returns of an investment portfolio or asset lie from their mean on average in each period.

The Mean Absolute Deviation (MAD) is the average absolute distance of the returns from their mean. Unlike the variance and volatility, it does not square the deviations, which makes it less sensitive to outliers. Konno and Yamazaki (1991) use it in place of the variance in their portfolio optimization model, which turns the quadratic program of Markowitz into a linear one that can be solved for many assets without a covariance matrix.

The formula for the Mean Absolute Deviation is as follows:

$$
\text{Mean Absolute Deviation} = \frac{\sum_{t=1}^{n} \left\lvert \text{Return}_{t} - \text{Mean}\right\rvert}{n}
$$

Where $$\text{Return}_{t}$$ are the n daily returns within the period (each year or quarter, or each week or month) and Mean their average. The figure is per daily return and not scaled to the length of the period, unlike the variance and the volatility of the same module. With a rolling window it runs over the last returns of the chosen period instead, such as the last twelve monthly returns.

A higher MAD means returns that lie further from their average, a riskier asset in the same sense as a higher volatility. For normally distributed returns the MAD is about 0.8 times the standard deviation (the square root of 2 divided by pi), so a ratio of the MAD to the volatility (both per daily return) well below that points to fat tails: a few large deviations that the standard deviation squares and the MAD does not. Konno and Yamazaki show that for normally distributed returns minimizing the MAD is equivalent to minimizing the variance, which is why it can stand in for the variance.

Because it weighs every deviation linearly, the MAD understates the risk of an asset whose danger lies in rare large losses: a crash day counts as one large deviation rather than a squared one. It is symmetric, so it counts gains above the mean as risk just like losses, which the downside deviation and the semi-deviation do not. It does not scale with the square root of time the way the volatility does under independent returns, so daily figures do not convert to yearly ones by a simple factor. The Gini mean difference, the average absolute difference between every pair of returns, is a close relative that does not depend on the mean.

**References:**

- paper | Konno, H. and Yamazaki, H. (1991). "Mean-Absolute Deviation Portfolio Optimization Model and Its Applications to Tokyo Stock Market." Management Science, 37(5), 519-531.
- library | Referenced against Riskfolio-Lib's [MAD](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.MAD){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [MeanAbsoluteDeviation](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/MeanAbsoluteDeviation.R#L29){:target="_blank"}
- library | Shares similar logic as skfolio's [mean_absolute_deviation](https://skfolio.org/generated/skfolio.measures.mean_absolute_deviation.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "weekly", "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "quarterly" if the Toolkit is
initialised with quarterly=True, otherwise "yearly".
- <u>rolling (int &#124; None, optional):</u> The rolling window size to use for the calculation. If set, the
Mean Absolute Deviation is calculated over a rolling window of this many periods across the
full return history instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the MAD values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Mean Absolute Deviation values with time as the index.

**Notes:**

- The method retrieves the daily historical return data and calculates the MAD for
the specified `period` for each asset in the Toolkit instance.
- The returns are the daily returns within each period, without scaling to the period length.
- With rolling, period sets the frequency of the returns themselves and the measure is computed over a
rolling window of that many such returns, rather than from the daily returns within each period.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP", "MDLZ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_mean_absolute_deviation(period="yearly")
```

Which returns:

| Date   |     KO |    PEP |   MDLZ |   Benchmark |
|:-------|-------:|-------:|-------:|------------:|
| 2021   | 0.007  | 0.0069 | 0.0073 |      0.0061 |
| 2022   | 0.0091 | 0.009  | 0.0098 |      0.0119 |
| 2023   | 0.0063 | 0.007  | 0.008  |      0.0064 |
| 2024   | 0.0061 | 0.0076 | 0.0082 |      0.0058 |
| 2025   | 0.0083 | 0.0104 | 0.0104 |      0.0074 |

---

## get_coefficient_of_variation
Calculate the Coefficient of Variation (CV): how large the spread of the daily returns of an investment portfolio or asset is relative to their mean in each period.

The Coefficient of Variation (CV) is the ratio of the standard deviation to the mean of the returns, which normalizes the dispersion relative to the average return. This makes it useful for comparing the relative volatility of assets with different average returns, which a raw standard deviation cannot do.

The formula for the Coefficient of Variation is as follows:

$$
\text{Coefficient of Variation} = \frac{\text{Std}(\text{Daily Returns})}{\text{Mean}(\text{Daily Returns})}
$$

Where Std is the sample standard deviation (with $$n - 1$$ in the denominator) and Mean the average, both of the daily returns within each period.

The Coefficient of Variation is only meaningful when the mean return is clearly positive. In a period with an average daily return close to zero it explodes, and in a down period it turns negative, so for returns it is best read over periods with a positive mean, or replaced by a Sharpe ratio, which is its inverse with the risk-free rate subtracted.

**Also known as:** relative standard deviation.

**References:**

- paper | Pearson, K. (1896). "Mathematical Contributions to the Theory of Evolution. III. Regression, Heredity, and Panmixia." Philosophical Transactions of the Royal Society of London. Series A, 187, 253-318.
- library | Referenced against scipy's [variation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.variation.html){:target="_blank"} (ddof=1)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "weekly", "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "quarterly" if the Toolkit is
initialised with quarterly=True, otherwise "yearly".
- <u>rolling (int &#124; None, optional):</u> The rolling window size to use for the calculation. If set, the
Coefficient of Variation is calculated over a rolling window of this many periods across the
full return history instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the CV values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Coefficient of Variation values with time as the index.

**Notes:**

- The method retrieves the daily historical return data and calculates the CV for
the specified `period` for each asset in the Toolkit instance.
- The returns are the daily returns within each period, without scaling to the period length.
- With rolling, period sets the frequency of the returns themselves and the measure is computed over a
rolling window of that many such returns, rather than from the daily returns within each period.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["MSFT", "ORCL", "IBM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2023-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_coefficient_of_variation(period="yearly")
```

Which returns:

| Date   |    MSFT |    ORCL |     IBM |   Benchmark |
|:-------|--------:|--------:|--------:|------------:|
| 2023   |  8.0237 | 16.2298 | 12.0942 |      8.3745 |
| 2024   | 22.4294 |  9.8256 | 10.3503 |      8.6564 |
| 2025   | 21.9925 | 28.2432 | 12.934  |     16.8499 |

---

## get_autocorrelation
Calculate the Autocorrelation Function (ACF) of each asset's daily returns: how strongly a return is related to the returns before it, for a range of lags.

The Autocorrelation Function (ACF) measures the correlation between a return series and a lagged version of itself, for a range of lags. A significant autocorrelation at a given lag indicates that returns are not fully independent over time, which is relevant for assessing return predictability, for the scaling of risk over time and for the choice of a time series model.

The formula for the Autocorrelation Function is as follows:

$$
\text{ACF}(k) = \frac{\sum_{t=1}^{n - k} (r_{t} - \text{Mean}) \cdot (r_{t+k} - \text{Mean})}{\sum_{t=1}^{n} (r_{t} - \text{Mean})^{2}}
$$

Where $$r_{t}$$ are the n daily returns over the date range, Mean their average and k the lag, from 1 up to the number of lags (10 by default). The numerator runs over $$t = 1$$, ..., $$n - k$$ and the denominator over all n returns, the estimator of Box and Jenkins (1970), which keeps the values between -1 and 1 and shrinks the higher lags slightly towards zero.

An autocorrelation near zero at every lag is what a random walk implies. Under that hypothesis the autocorrelations of n returns are approximately normal with a standard error of one over the square root of n, so with 2,500 daily returns (about ten years) a value beyond about 0.04 in either direction stands out at the 95% level. Cont (2001) lists the absence of autocorrelation in returns, except at very short intraday horizons, among the stylized facts of asset returns, while the autocorrelation of absolute or squared returns stays positive for many lags: volatility clusters. Lo and MacKinlay (1988) found positive autocorrelation in weekly returns of portfolios of small stocks, which reject the random walk.

A positive autocorrelation means a return tends to be followed by one of the same sign (momentum or stale prices), a negative one by one of the opposite sign (mean reversion or bid-ask bounce). Prices of illiquid assets are often stale, which shows as positive autocorrelation and makes the volatility of daily returns understate the risk over longer horizons; the smart Sharpe ratio and the Lo annualized Sharpe ratio correct for it. Looking at ten lags at once means one of them will cross the 95% band by chance in about two cases out of five, so a joint test such as the Ljung-Box test of the econometrics module is the better check. The ACF is linear: it misses dependence in the size of the returns, which it shows only when applied to squared returns.

**References:**

- paper | Box, G.E.P. and Jenkins, G.M. (1970). "Time Series Analysis: Forecasting and Control." Holden-Day.
- paper | Lo, A.W. and MacKinlay, A.C. (1988). "Stock Market Prices Do Not Follow Random Walks: Evidence from a Simple Specification Test." Review of Financial Studies, 1(1), 41-66. [https://doi.org/10.1093/rfs/1.1.41](https://doi.org/10.1093/rfs/1.1.41){:target="_blank"}
- paper | Cont, R. (2001). "Empirical Properties of Asset Returns: Stylized Facts and Statistical Issues." Quantitative Finance, 1(2), 223-236. [https://doi.org/10.1080/713665670](https://doi.org/10.1080/713665670){:target="_blank"}
- library | Referenced against statsmodels' [acf](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.acf.html){:target="_blank"}

**Args:**

- <u>lags (int, optional):</u> The number of lags to calculate the ACF for. Defaults to 10.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The ACF value for each lag (rows) and each asset (columns).

**Notes:**

- Missing returns are dropped, the number of lags is 10 by default, and a lag of n or more has no pairs of
returns and is NaN.
- The ACF serves to assess the risk in the returns rather than as a trading signal, which is why it is part
of the risk measures rather than the technical indicators.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SPY", "QQQ", "IWM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
    benchmark_ticker=None,
)

toolkit.risk.get_autocorrelation()
```

Which returns:

|   Lag |     SPY |     QQQ |     IWM |
|------:|--------:|--------:|--------:|
|     1 | -0.031  | -0.0387 | -0.0092 |
|     2 | -0.0069 | -0.001  | -0.0254 |
|     3 | -0.0626 | -0.0629 | -0.0055 |
|     4 | -0.0344 | -0.0216 | -0.0437 |
|     5 | -0.0075 | -0.0071 | -0.016  |
|     6 | -0.0104 |  0      | -0.0112 |
|     7 | -0.0109 |  0.0031 | -0.013  |
|     8 | -0.0063 | -0.0118 | -0.0168 |
|     9 |  0.0399 |  0.0505 |  0.0285 |
|    10 | -0.0111 | -0.0214 | -0.0059 |

---

## get_hurst_exponent
Calculate the Hurst Exponent of each asset: its long-term memory, which shows whether the price is mean-reverting, trending, or a random walk.

The Hurst Exponent (H) measures the long-term memory of a series: whether a move tends to be followed by a move in the same direction or by a reversal. Hurst (1951) found it in the yearly floods of the Nile, whose wet and dry years cluster more than independent years would, and Peters (1994) applied it to prices. The Hurst Exponent is interpreted as follows:

- H < 0.5: the series is mean-reverting (anti-persistent).
- H = 0.5: the series is a random walk (no memory).
- H > 0.5: the series is trending (persistent).

From daily data over short horizons it describes short-term behaviour only. Lo (1991) found little evidence of long memory in stock returns once short-term dependence is allowed for, and a value slightly away from 0.5 over a few years can be estimation noise rather than evidence of a tradable pattern, so the exponent is mostly of use to compare assets with each other or a rolling estimate over time.

The Generalized Hurst Exponent of Di Matteo, Aste and Dacorogna (2005) measures how the q-th moment of the price changes grows with the horizon over which they are measured. With $$q = 2$$ it is the scaling of the standard deviation of the changes, the classic Hurst exponent; other orders show whether small and large moves scale alike. It uses every overlapping change, so it needs less data than a method that splits the returns into windows.

The formula for the Generalized Hurst Exponent starts from the change $$d_{t}$$ of the log prices $$X = \ln\left(P\right)$$ over $$\tau$$ periods, taken at every period t:

$$
d_{t} = X_{t+\tau} - X_{t}
$$

The q-th absolute moment of these changes around their mean measures how far the price typically travels in $$\tau$$ periods:

$$
K_{q}(\tau) = \operatorname{mean}\left(\left\lvert d_{t} - \operatorname{mean}\left(d_{t}\right)\right\rvert^{q}\right)
$$

The exponent $$H(q)$$ is the rate at which that moment grows with the horizon: the slope of a least squares line through the logarithms over $$\tau = 2$$, ..., m, with c the intercept and m the largest lag:

$$
\ln\left(K_{q}(\tau)\right) = c + q \cdot H(q) \cdot \ln\left(\tau\right)
$$

For a random walk the changes spread with the square root of the horizon, which gives $$H(q) = 0.5$$; $$H(2)$$ above 0.5 is a trending and below 0.5 a mean-reverting price. For fat-tailed returns $$H(1)$$ above $$H(2)$$ points to multifractality: small and large moves scale differently (Di Matteo, 2007).

The Rescaled Range Analysis (R/S analysis) is the original method of Hurst (1951), studied further by Mandelbrot and Wallis (1969) and applied to prices by Peters (1994). It measures how far the cumulative sum of the returns wanders from its trend within a window, in units of the standard deviation of the window, and how that range grows with the length of the window: for returns without memory it grows with the square root of the window length, which gives $$H = 0.5$$.

The formula for the Rescaled Range Analysis starts from the profile of a window of n log returns x: the cumulative sum of their deviations from the window mean, for $$k = 1$$, ..., n:

$$
Y_{k} = \sum_{i=1}^{k} \left(x_{i} - \operatorname{mean}\left(x\right)\right)
$$

The rescaled range of the window is the range of that profile divided by S, the standard deviation of the returns in the window (with n in the denominator):

$$
\text{RS} = \frac{\max\left(Y\right) - \min\left(Y\right)}{S}
$$

Average $$\text{RS}(n)$$ is the average of RS over the $$\left\lfloor \frac{N}{n}\right\rfloor$$ windows of n returns that fit in the N returns. The exponent H is the slope of its logarithm on that of the window length, with $$\text{Slope}(y, x)$$ the least squares slope of y on x over the window lengths n:

$$
H = \text{Slope}\left(\ln\left(\text{Average RS}(n)\right), \ln\left(n\right)\right)
$$

In short windows the rescaled range of independent returns grows faster than the square root of n, which pushes H above 0.5. The correction of Anis and Lloyd (1976), as modified by Peters (1994), subtracts the expected rescaled range of independent normal returns and adds 0.5, with $$\Gamma$$ the gamma function and pi the circle constant:

$$
\text{Expected RS}(n) = \frac{\left(\frac{n - 0.5}{n}\right) \cdot \Gamma\left(\frac{n - 1}{2}\right)}{\sqrt{\pi} \cdot \Gamma\left(\frac{n}{2}\right)} \cdot \sum_{i=1}^{n - 1} \sqrt{\frac{n - i}{i}}
$$

$$
\text{Corrected H} = 0.5 + \text{Slope}\left(\ln\left(\text{Average RS}(n)\right) - \ln\left(\text{Expected RS}(n)\right), \ln\left(n\right)\right)
$$

A Corrected H above 0.5 is a trending and below 0.5 a mean-reverting price. The rescaled range also responds to short-term autocorrelation, so a value above 0.5 does not by itself prove long memory (Lo, 1991).

The Detrended Fluctuation Analysis (DFA) of Peng et al. (1994), introduced for the long-range correlations in DNA sequences, estimates the Hurst exponent from how the fluctuations of the cumulative returns around a local trend grow with the window length. Removing the trend in every window keeps slow drifts in the level from passing for long memory.

The formula for the Detrended Fluctuation Analysis starts from the profile of the N log returns x, the cumulative sum of their deviations from the mean, for $$k = 1$$, ..., N:

$$
Y_{k} = \sum_{i=1}^{k} \left(x_{i} - \operatorname{mean}\left(x\right)\right)
$$

The profile is cut into windows of n periods, and in every window a polynomial trend $$Y_{n}(k)$$ (a straight line by default) is fitted by least squares. The fluctuation $$F(n)$$ is the root mean square of the profile around those trends, the mean running over the points of all windows:

$$
F(n) = \sqrt{\operatorname{mean}\left((Y_{k} - Y_{n}(k))^{2}\right)}
$$

The exponent H, the scaling exponent alpha of the paper, is the slope of the logarithm of the fluctuation on that of the window length, with $$\text{Slope}(y, x)$$ the least squares slope of y on x over the window lengths n:

$$
H = \text{Slope}\left(\ln\left(F(n)\right), \ln\left(n\right)\right)
$$

For returns without memory the fluctuation grows with the square root of n ($$H = 0.5$$); a higher H is a trending and a lower H a mean-reverting price.

**Also known as:**

- Generalized Hurst Exponent: GHE, multifractal Hurst exponent
- Rescaled Range Analysis: R/S analysis, rescaled range, R/S Hurst exponent, classic Hurst exponent
- Detrended Fluctuation Analysis: DFA, DFA exponent, detrended fluctuation

**References:**

- paper | Generalized Hurst Exponent: Di Matteo, T., Aste, T., & Dacorogna, M.M. (2005). "Long-Term Memories of Developed and Emerging Markets: Using the Scaling Analysis to Characterize Their Stage of Development." Journal of Banking & Finance, 29(4), 827-851.
- paper | Generalized Hurst Exponent: Di Matteo, T. (2007). "Multi-scaling in finance." Quantitative Finance, 7(1), 21-36.
- paper | Rescaled Range Analysis: Hurst, H.E. (1951). "Long-term storage capacity of reservoirs." Transactions of the American Society of Civil Engineers, 116, 770-799.
- paper | Rescaled Range Analysis: Mandelbrot, B.B. and Wallis, J.R. (1969). "Robustness of the Rescaled Range R/S in the Measurement of Noncyclic Long Run Statistical Dependence." Water Resources Research, 5(5), 967-988.
- paper | Rescaled Range Analysis: Anis, A.A. & Lloyd, E.H. (1976). "The expected value of the adjusted rescaled Hurst range of independent normal summands." Biometrika, 63(1), 111-116.
- paper | Rescaled Range Analysis: Peters, E.E. (1994). "Fractal Market Analysis." Wiley.
- paper | Rescaled Range Analysis: Lo, A.W. (1991). "Long-Term Memory in Stock Market Prices." Econometrica, 59(5), 1279-1313.
- paper | Detrended Fluctuation Analysis: Peng, C.-K., Buldyrev, S.V., Havlin, S., Simons, M., Stanley, H.E. & Goldberger, A.L. (1994). "Mosaic organization of DNA nucleotides." Physical Review E, 49(2), 1685-1689.
- library | Referenced against nolds' [hurst_rs](https://github.com/CSchoel/nolds/blob/0.6.3/nolds/measures.py#L1203){:target="_blank"} (Rescaled Range Analysis)
- library | Referenced against nolds' [dfa](https://github.com/CSchoel/nolds/blob/0.6.3/nolds/measures.py#L1997){:target="_blank"} (Detrended Fluctuation Analysis)
- library | Shares similar logic as nolds' [mfhurst_dm](https://github.com/CSchoel/nolds/blob/0.6.3/nolds/measures.py#L1695){:target="_blank"} (Generalized Hurst Exponent)
- library | Shares similar logic as antropy's [detrended_fluctuation](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/fractal.py#L369){:target="_blank"} (Detrended Fluctuation Analysis)

**Args:**

- <u>max_lag (int, optional):</u> The maximum lag of the generalized method, included: the
regression runs over the lags 2 up to and including `max_lag`. Defaults to 20.
- <u>method (str, optional):</u> The estimation method. Options are: "generalized" (Generalized Hurst
Exponent), "rescaled_range" (Rescaled Range Analysis), "detrended_fluctuation" (Detrended
Fluctuation Analysis). Defaults to "generalized".
- <u>period (str &#124; None, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to None, which uses "daily".
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window, at least the
shortest window with a value: 5 for "generalized", and for the other methods the second
smallest window size, 120 with the default window sizes. Defaults to None, which
calculates one value over the full history of every asset.
- <u>q (float &#124; list[float], optional):</u> The order of the moment of the generalized method,
or a list of orders for a column per order. Defaults to 2.0.
- <u>window_sizes (list[int] &#124; None, optional):</u> The window sizes of the rescaled range and
the detrended fluctuation. Defaults to None, which uses 10 up to a tenth of the
observations, growing by 20%.
- <u>corrected (bool, optional):</u> Whether to apply the Anis-Lloyd-Peters correction to the
rescaled range. Defaults to True.
- <u>order (int, optional):</u> The degree of the polynomial removed from every window of the
detrended fluctuation. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series &#124; pd.DataFrame: The Hurst Exponent per asset, with `rolling` per date (a
column per asset), and with a list of q a column "H(q)" per order.

**Notes:**

- The generalized method works on the log prices: their lagged differences are log returns
over the lag, whose dispersion does not depend on the price level. The rescaled range
and the detrended fluctuation work on the log returns, the differences of the log prices.
- The rescaled range equals nolds' `hurst_rs` without its unbiased standard deviation and with a polynomial fit,
and the detrended fluctuation nolds' dfa without overlapping windows and with a polynomial fit, for the same
window sizes. nolds' `mfhurst_dm` samples the differences without overlap, detrends the series and averages
over the largest lags 5 to 19, so it differs by about 0.01 to 0.03.
- The largest lag m of the Generalized Hurst Exponent is `max_lag` and its order q is `q`. The
Rescaled Range Analysis applies the Anis-Lloyd-Peters correction with `corrected` (the default), and
the polynomial trend of the Detrended Fluctuation Analysis has degree `order`.
- The window sizes n of the Rescaled Range Analysis and the Detrended Fluctuation Analysis grow by 20%
from 10 up to a tenth of the observations, so every size has at least ten windows, unless
`window_sizes` gives them.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["EURUSD", "GCUSD", "BTCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_hurst_exponent()
```

Which returns:

|           |   Value |
|:----------|--------:|
| EURUSD    |  0.4718 |
| GCUSD     |  0.4617 |
| BTCUSD    |  0.5057 |
| Benchmark |  0.4396 |

---

## get_fractal_dimension
Calculate the Fractal Dimension of each asset's log price path: how rough the path is, between 1 for a straight line and 2 for a path that fills the plane.

The fractal dimension measures how rough a path is: how much of the plane it fills rather than how far it travels. A straight line has a dimension of 1 and a path so jagged that it fills the plane a dimension of 2; a price path lies in between. For a self-affine path the dimension is $$2 - H$$, with H the Hurst exponent, so a random walk has a dimension of 1.5, a trending path a lower and a mean-reverting path a higher one. The measures come from the analysis of irregular time series and waveforms (Katz and Petrosian from EEG and other physiological signals) and work on the log prices of N periods. The dimensions are mostly of use to compare assets with each other or a rolling estimate over time.

The Higuchi Fractal Dimension (HFD), introduced by Tomoyuki Higuchi in 1988 for irregular time series, measures how the length of the path grows as it is measured with a finer step. Halving the step leaves the length of a straight line unchanged, while a rough path reveals more wiggles with every finer step: the faster its length grows, the higher the dimension. Of the three dimensions it is the one that estimates the $$2 - H$$ of a self-affine path; the Katz and Petrosian dimensions measure the same roughness on scales of their own.

The formula for the Higuchi Fractal Dimension starts from the length $$L_{m}(k)$$ of the path of the N log prices x measured with a step of k periods from the starting point m, normalised for the number of steps that fit, with floor rounding down and $$x_{m+\text{ik}}$$ the log price of period $$m + i \cdot k$$:

$$
L_{m}(k) = \frac{\frac{\sum_{i=1}^{\left\lfloor \frac{N - m}{k}\right\rfloor} \left\lvert x_{m+\text{ik}} - x_{m+\text{ik}-k}\right\rvert \cdot (N - 1)}{\left\lfloor \frac{N - m}{k}\right\rfloor \cdot k}}{k}
$$

The length at step k averages these over the starting points $$m = 1$$, ..., k:

$$
L(k) = \operatorname{mean}\left(L_{m}(k)\right)
$$

The length of a fractal path grows as k to the power minus its dimension, so the dimension is minus the slope of the log length on the log step, with $$\text{Slope}(y, x)$$ the least squares slope of y on x over the steps $$k = 1$$, ..., K:

$$
\text{FD} = -\text{Slope}\left(\ln\left(L(k)\right), \ln\left(k\right)\right)
$$

A random walk has a Higuchi Fractal Dimension of 1.5; a lower value is a smoother, trending path and a higher value a rougher, mean-reverting one.

The Katz Fractal Dimension (KFD), from Michael Katz's 1988 analysis of waveforms, compares the total length of the path with how far it gets from its start: a straight path covers its whole length in distance, while a rough path travels far and stays close to where it began.

The formula for the Katz Fractal Dimension starts from the length L of the path of the N log prices x, the sum of its absolute steps:

$$
L = \sum_{i=1}^{N - 1} \left\lvert x_{i+1} - x_{i}\right\rvert
$$

Its extent d is the largest distance of any log price from the first one, and n the number of steps:

$$
d = \max\left(\left\lvert x_{i} - x_{1}\right\rvert\right)
$$

$$
n = N - 1
$$

The dimension relates the extent to the length, both measured in steps of the average size $$\frac{L}{n}$$:

$$
\text{FD} = \frac{\log\left(n\right)}{\log\left(n\right) + \log\left(\frac{d}{L}\right)}
$$

A straight path gives 1 ($$d = L$$), and the dimension rises as the path folds back on itself. It is quick to calculate, but it depends on the number of observations as well as on the roughness, so compare it only between series of the same length.

The Petrosian Fractal Dimension (PFD), from Arthur Petrosian's 1995 work on EEG recordings, measures roughness by how often the path changes direction: it reduces the series to the signs of its changes and counts how often the sign flips.

The formula for the Petrosian Fractal Dimension takes the number of log prices N and the number of sign changes $$N_{\delta}$$ of the returns, the changes between consecutive log prices:

$$
\text{FD} = \frac{\log\left(N\right)}{\log\left(N\right) + \log\left(\frac{N}{N + 0.4 \cdot N_{\delta}}\right)}
$$

A path that never turns gives 1, and the dimension rises with the number of turns. It looks only at the direction of the moves, not their size, so it is the coarsest measure of roughness.

**Also known as:**

- Higuchi Fractal Dimension: HFD, Higuchi dimension
- Katz Fractal Dimension: KFD, Katz dimension
- Petrosian Fractal Dimension: PFD, Petrosian dimension

**References:**

- paper | Higuchi Fractal Dimension: Higuchi, T. (1988). "Approach to an irregular time series on the basis of the fractal theory." Physica D, 31(2), 277-283.
- paper | Katz Fractal Dimension: Katz, M.J. (1988). "Fractals and the analysis of waveforms." Computers in Biology and Medicine, 18(3), 145-156.
- paper | Petrosian Fractal Dimension: Petrosian, A. (1995). "Kolmogorov complexity of finite sequences and recognition of different preictal EEG patterns." Proceedings of the Eighth IEEE Symposium on Computer-Based Medical Systems, 212-217.
- library | Referenced against antropy's [higuchi_fd](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/fractal.py#L232){:target="_blank"} (Higuchi Fractal Dimension)
- library | Referenced against antropy's [katz_fd](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/fractal.py#L104){:target="_blank"} (Katz Fractal Dimension)
- library | Referenced against antropy's [petrosian_fd](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/fractal.py#L14){:target="_blank"} (Petrosian Fractal Dimension)

**Args:**

- <u>method (str, optional):</u> The fractal dimension. Options are: "higuchi" (Higuchi Fractal Dimension),
"katz" (Katz Fractal Dimension), "petrosian" (Petrosian Fractal Dimension). Defaults to "higuchi".
- <u>period (str &#124; None, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to None, which uses "daily".
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window, at least kmax + 2
for "higuchi" (12 by default) and 3 for the others. Defaults to None, which calculates
one value over the full history of every asset.
- <u>kmax (int, optional):</u> The largest step k of the Higuchi dimension. Defaults to 10.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series &#124; pd.DataFrame: The fractal dimension per asset, or with `rolling` per date
(a column per asset).

**Notes:**

- The dimensions equal antropy's `higuchi_fd`, `katz_fd` and `petrosian_fd` of the log prices.
- The largest step K of the Higuchi Fractal Dimension is `kmax`. A return of 0 interrupts a pair of
the Petrosian Fractal Dimension, so it counts no sign change. The logarithms of the Katz and Petrosian
Fractal Dimensions have base 10 in the sources, which cancels out in the ratios.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["EURUSD", "GCUSD", "BTCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_fractal_dimension()
```

Which returns:

|           |   Value |
|:----------|--------:|
| EURUSD    |  1.515  |
| GCUSD     |  1.4903 |
| BTCUSD    |  1.4827 |
| Benchmark |  1.5085 |

---

## get_correlation_dimension
Calculate the Correlation Dimension of each asset's log returns by the Grassberger-Procaccia algorithm: the dimension of the set that stretches of consecutive returns fill, low for a deterministic process.

The Correlation Dimension is the dimension of the set that stretches of consecutive returns fill. The algorithm of Grassberger and Procaccia (1983) estimates it from the correlation integral, the share of pairs of stretches that lie closer together than a radius, and how fast that share grows with the radius. A deterministic, chaotic process fills a set of a low dimension however many returns a stretch holds; for noise the dimension grows with the embedding dimension (close to it for independent returns).

The formula for the Correlation Dimension is as follows:

$$
C(r) = \frac{2 \cdot N_{r}}{M \cdot (M - 1)}
$$

$$
D_{2} = \text{Slope}\left(\ln\left(C(r)\right), \ln\left(r\right)\right)
$$

Where $$X_{i}$$, with the elements $$x_{i}$$, $$x(i + \tau)$$ up to $$x(i + (m - 1) \cdot \tau)$$, are the M vectors of the delay embedding of the log returns x, with m the embedding dimension and $$\tau$$ the delay, $$N_{r}$$ the number of pairs $$i < j$$ with $$\text{Norm}(X_{i} - X_{j}) < r$$, so $$C(r)$$ is the share of the $$\frac{M \cdot (M - 1)}{2}$$ pairs of vectors closer than r, Norm the Euclidean norm and $$\text{Slope}(y, x)$$ the least squares slope of y on x over the radii.

A value well below the embedding dimension points to a low-dimensional process, and comparing several embedding dimensions shows whether the dimension levels off.

**Also known as:** D2, Grassberger-Procaccia dimension, correlation integral.

**References:**

- paper | Grassberger, P. & Procaccia, I. (1983). "Characterization of strange attractors." Physical Review Letters, 50(5), 346-349.
- library | Shares similar logic as nolds' [corr_dim](https://github.com/CSchoel/nolds/blob/0.6.3/nolds/measures.py#L1848){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to None, which uses "daily".
- <u>embedding (int, optional):</u> The embedding dimension m. Defaults to 10.
- <u>delay (int, optional):</u> The number of periods between the returns of a vector.
Defaults to 1.
- <u>radii (list[float] &#124; None, optional):</u> The radii as multiples of the standard deviation
(with n - 1 in the denominator) of the returns. Defaults to None, which uses the radii at which C(r) lies
between 0.0001 and 0.01.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The correlation dimension per asset.

**Notes:**

- By default the slope runs over radii 3% apart at which $$C(r)$$ lies between 0.0001 and 0.01.
- Every pair of vectors is compared, so the time grows with the square of the number of
returns: about 0.6 seconds for ten years of daily returns.
- With the radii given, it equals a direct count of the pairs closer than every radius. nolds'
`corr_dim` also counts every vector as a pair with itself, which pulls its slope towards
0 where few pairs are close (0 for ten daily returns at its default radii of 0.1 to 0.5
standard deviations, at which there are hardly any pairs).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["EURUSD", "GCUSD", "BTCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_correlation_dimension(embedding=4)
```

Which returns:

|           |   Value |
|:----------|--------:|
| EURUSD    |  4.0576 |
| GCUSD     |  3.6576 |
| BTCUSD    |  3.8436 |
| Benchmark |  3.8736 |

---

## get_lyapunov_exponent
Calculate the Lyapunov Exponent of each asset's log returns: the rate, per period, at which nearby paths of the reconstructed dynamics move apart, positive for a chaotic process.

The Lyapunov exponent measures how fast two nearly identical states of a dynamic system move apart: the average rate, per period, at which a small difference grows (a positive exponent) or dies out (a negative one). It is the defining measure of chaos, a sensitive dependence on the starting point that makes even a deterministic process unpredictable beyond a few periods. A price series shows only one variable of whatever system drives it, so the methods first rebuild the dynamics from a delay embedding: vectors of returns spaced a fixed number of periods apart, which by Takens' theorem trace out a path with the same exponents as the underlying system.

A positive largest exponent points to chaos, a value around 0 or below to a regular process. For noise the estimate is not 0 but depends on the embedding, so the exponent is mostly of use to compare assets or periods with each other rather than as a test for chaos.

The Rosenstein Lyapunov Exponent, from the method of Rosenstein, Collins and De Luca (1993), estimates the largest exponent by following pairs of nearby points of the reconstructed path and measuring how fast they drift apart. It was designed for short and noisy series, for which earlier methods needed far more data.

The formula for the Rosenstein Lyapunov Exponent starts from the delay embedding of the log returns x: every vector $$X_{i}$$ holds E returns spaced $$\tau$$ periods apart, starting at $$x_{i}$$, and its nearest neighbour $$X_{J}$$ is the closest vector by Euclidean distance that lies at least w periods away, so that the pair is not two neighbouring points of the same stretch of the path. The average log distance $$y(k)$$ of the pairs k periods later, with Norm the Euclidean norm and the mean over all pairs, is:

$$
y(k) = \operatorname{mean}\left(\ln\left(\text{Norm}(X_{i+k} - X_{J+k})\right)\right)
$$

Nearby paths of a chaotic process diverge exponentially, so this log distance grows linearly with k at the rate of the largest exponent $$\lambda_{1}$$, the least squares slope $$\text{Slope}(y, x)$$ of y on x over $$k = 0$$, ..., $$K - 1$$:

$$
\lambda_{1} = \text{Slope}(y(k), k)
$$

A positive Rosenstein Lyapunov Exponent means that nearby paths move apart at about $$\lambda_{1}$$ per period, so a small difference grows by a factor $$\exp\left(\lambda_{1}\right)$$ every period. The estimate depends on the embedding dimension E, the delay $$\tau$$ and the number of periods K the pairs are followed.

The Eckmann Lyapunov Exponent, from the method of Eckmann, Kamphorst, Ruelle and Ciliberto (1986), estimates the whole spectrum of exponents rather than only the largest: it approximates the dynamics around every point with a linear map and measures how the product of these maps along the path stretches space in every direction.

The formula for the Eckmann Lyapunov Exponent starts from the spacing m of the returns within a vector, set by the embedding dimension E and the number of exponents d:

$$
m = \frac{E - 1}{d - 1}
$$

Every vector $$X_{i}$$ holds the d log returns $$x_{i}$$, $$x_{i+m}$$, ... spaced m periods apart. A linear map $$T_{i}$$ that takes $$X_{i}$$ to $$X_{i+m}$$ is fitted by least squares on the nearest neighbours of $$X_{i}$$ by the Chebyshev distance (the largest difference of any coordinate). The maps are multiplied along the path with a QR decomposition into an orthogonal matrix $$Q_{i}$$ and an upper triangular matrix $$R_{i}$$, starting from the Q of the step before:

$$
T_{i} \cdot Q_{i-m} = Q_{i} \cdot R_{i}
$$

The diagonal of $$R_{i}$$ holds the stretching in each direction, so the k-th exponent $$\lambda_{k}$$ is the average log of the k-th diagonal element $$R_{i,\text{kk}}$$ along the path, per period:

$$
\lambda_{k} = \frac{\operatorname{mean}\left(\ln\left(\left\lvert R_{i,\text{kk}}\right\rvert\right)\right)}{m}
$$

The exponents run from the largest to the smallest: a positive first exponent points to chaos, as for the Rosenstein Lyapunov Exponent, and the number of positive exponents to the number of directions in which the dynamics stretch.

**Also known as:**

- Rosenstein Lyapunov Exponent: largest Lyapunov exponent, LLE, maximal Lyapunov exponent
- Eckmann Lyapunov Exponent: Lyapunov spectrum, Lyapunov exponents, Eckmann-Ruelle method

**References:**

- paper | Rosenstein Lyapunov Exponent: Rosenstein, M.T., Collins, J.J. & De Luca, C.J. (1993). "A practical method for calculating largest Lyapunov exponents from small data sets." Physica D, 65(1-2), 117-134.
- paper | Eckmann Lyapunov Exponent: Eckmann, J.-P., Kamphorst, S.O., Ruelle, D. & Ciliberto, S. (1986). "Liapunov exponents from time series." Physical Review A, 34(6), 4971-4979.
- paper | Rosenstein Lyapunov Exponent, Eckmann Lyapunov Exponent: Takens, F. (1981). "Detecting Strange Attractors in Turbulence." Lecture Notes in Mathematics, 898, 366-381.
- library | Referenced against nolds' [lyap_r](https://github.com/CSchoel/nolds/blob/0.6.3/nolds/measures.py#L117){:target="_blank"} (Rosenstein Lyapunov Exponent)
- library | Referenced against nolds' [lyap_e](https://github.com/CSchoel/nolds/blob/0.6.3/nolds/measures.py#L400){:target="_blank"} (Eckmann Lyapunov Exponent)

**Args:**

- <u>method (str, optional):</u> The algorithm. Options are: "rosenstein" (Rosenstein Lyapunov Exponent,
the largest exponent), "eckmann" (Eckmann Lyapunov Exponent, the spectrum). Defaults to
"rosenstein".
- <u>period (str &#124; None, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to None, which uses "daily".
- <u>embedding (int, optional):</u> The embedding dimension; for "eckmann", embedding - 1 must be
a multiple of matrix_dimension - 1. Defaults to 10.
- <u>delay (int, optional):</u> The number of periods between the returns of a vector of the
Rosenstein method. Defaults to 1.
- <u>min_separation (int &#124; None, optional):</u> The smallest number of periods between a vector
and its neighbour. Defaults to None, which uses the mean period of the returns
(one over the power-weighted mean frequency of the periodogram, rounded up) for
"rosenstein" and 0 for "eckmann".
- <u>trajectory_length (int, optional):</u> The number of periods the pairs of the Rosenstein
method are followed. Defaults to 20.
- <u>matrix_dimension (int, optional):</u> The number of exponents of the Eckmann method.
Defaults to 4.
- <u>min_neighbors (int &#124; None, optional):</u> The number of neighbours of every vector of the
Eckmann method. Defaults to None, which uses min(2 * matrix_dimension,
matrix_dimension + 4).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series &#124; pd.DataFrame: The largest exponent per asset, or for "eckmann" the
exponents "Exponent 1" to "Exponent d" per asset (a row per asset), per period.

**Notes:**

- The embedding dimension E is `embedding`, the delay $$\tau$$ `delay`, the minimum separation w
`min_separation`, the number of periods K `trajectory_length`, the number of exponents d
`matrix_dimension` and the number of neighbours of the Eckmann Lyapunov Exponent `min_neighbors`.
- Every vector is compared with every other one, so the time grows with the square of the
number of returns: about 1 second for the Rosenstein and 2 seconds for the Eckmann
method on ten years of daily returns.
- The Rosenstein method equals nolds' `lyap_r` with the same delay and minimum separation and a
polynomial fit.
The Eckmann method multiplies the maps along each path i, $$i + m$$, $$i + 2 \cdot m$$ and so on, where
nolds' `lyap_e` multiplies the maps of consecutive vectors; with $$m = 1$$ both are equal, and
on the Hénon map (largest exponent 0.42) the paths here give 0.42 for $$m = 2$$ and 3, where
nolds gives 0.45 and 0.47.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["EURUSD", "GCUSD", "BTCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_lyapunov_exponent()
```

Which returns:

|           |   Value |
|:----------|--------:|
| EURUSD    |  0.0388 |
| GCUSD     |  0.0398 |
| BTCUSD    |  0.0395 |
| Benchmark |  0.0409 |

---

## get_partial_moment
Calculate the Lower (or Upper) Partial Moment: how often and how far the returns of an investment portfolio or asset fall below (or rise above) a minimum acceptable return.

A partial moment measures only one side of the return distribution: the lower partial moment averages the shortfalls below a minimum acceptable return (MAR) raised to a power, the order, and the upper partial moment does the same for the returns above it. The order sets what is measured: order 0 is how often the returns fall below the MAR (the downside frequency), order 1 how far they fall below it on average (the downside potential, the expected shortfall below the target), order 2 the downside variance behind the Sortino Ratio and higher orders the weight of the extreme losses.

Fishburn (1977) puts a lower partial moment in place of the variance for investors who care about losses rather than about deviations in either direction, and the ratio of an upper to a lower partial moment of order 1 is the Omega Ratio. Partial moments are also the building blocks of the Upside Potential Ratio.

The formula for the Lower and Upper Partial Moments is as follows:

$$
\text{Lower Partial Moment} = \frac{\sum_{t=1}^{n} \max\left(\text{MAR} - \text{Return}_{t}, 0\right)^{\texttt{order}}}{n}
$$

$$
\text{Upper Partial Moment} = \frac{\sum_{t=1}^{n} \max\left(\text{Return}_{t} - \text{MAR}, 0\right)^{\texttt{order}}}{n}
$$

Where MAR is the minimum acceptable return, order the power the distances are raised to and n the number of all returns, so the returns on the other side of the MAR count as zero rather than being left out. Of order 0 the moment counts the returns strictly below (or above) the MAR, as a share of all returns. Raised to the power 1 / order (its root), order 2 becomes the Downside Deviation (the lower side) or the Upside Deviation (the upper side). With the mean of each sample as the MAR it gives the semi-moments around the mean (order 2: the semi-variance with n in the denominator).

A higher Lower Partial Moment means more and larger shortfalls below the MAR, and the order decides how much each one counts. Read order 0 as a share of periods below the MAR, and higher orders as giving more weight to the largest losses, so that the worst few returns dominate the figure. Compare figures only at the same order and MAR. The Upper Partial Moment is read the same way for gains: a higher one means larger or more frequent returns above the MAR.

**Also known as:** LPM, UPM, semi-moment.

**References:**

- paper | Bawa, V.S. (1975). "Optimal Rules for Ordering Uncertain Prospects." Journal of Financial Economics, 2(1), 95-121.
- paper | Fishburn, P.C. (1977). "Mean-Risk Analysis with Risk Associated with Below-Target Returns." The American Economic Review, 67(2), 116-126.
- paper | Bacon, C.R. (2008). "Practical Portfolio Performance Measurement and Attribution." John Wiley & Sons, chapter 4 (Downside Potential, Downside and Upside Frequency, Upside Potential).
- library | Referenced against Riskfolio-Lib's [LPM](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.LPM){:target="_blank"}
- library | Referenced against Riskfolio-Lib's [SemiKurtosis](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.SemiKurtosis){:target="_blank"}
- library | Referenced against skfolio's [first_lower_partial_moment](https://skfolio.org/generated/skfolio.measures.first_lower_partial_moment.html){:target="_blank"}
- library | Referenced against skfolio's [fourth_lower_partial_moment](https://skfolio.org/generated/skfolio.measures.fourth_lower_partial_moment.html){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [DownsideFrequency](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/DownsideFrequency.R#L35){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [UpsideFrequency](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/UpsideFrequency.R#L35){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [UpsideRisk](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/UpsideRisk.R#L54){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [DownsidePotential](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/DownsideDeviation.R#L166){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [lpm](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/lpm.R#L23){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>order (float, optional):</u> The order of the moment, 0 or higher: 0 for the frequency, 1 for the
potential, 2 for the variance and higher orders for the extremes. Defaults to 1.
- <u>minimum_acceptable_return (float &#124; str, optional):</u> The minimum acceptable return (MAR) per
observation of the chosen `period` (e.g. per day), or "mean" for the mean of each sample.
Defaults to 0.0.
- <u>side (str, optional):</u> The side of the MAR. Options are: "lower" (the returns below the MAR),
"upper" (the returns above it). Defaults to "lower".
- <u>root (bool, optional):</u> Whether to raise the moment to the power 1 / order, which needs an
order above 0. Defaults to False.
- <u>within_period (bool, optional):</u> Whether to calculate the Partial Moment within the specified period or
for the entire period. Thus whether to look at the Partial Moment within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Partial Moment
is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Partial Moment values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: Partial Moment values, per ticker, or per period (or date) and ticker.

**Notes:**

- The lower partial moment of order 1 agrees with PerformanceAnalytics' DownsidePotential and
Riskfolio-Lib's LPM of order 1, order 0 equals DownsideFrequency (UpsideFrequency on the upper side)
and the upper side of order 1 and 2 equals the potential and the variance of UpsideRisk.
- With the mean as the MAR, order 1 and 4 agree with skfolio's `first_lower_partial_moment` and
`fourth_lower_partial_moment`. Riskfolio-Lib's LPM of order 2 divides by $$n - 1$$ instead of n and
takes the root, and PerformanceAnalytics' lpm divides by the number of returns below the
threshold. Riskfolio-Lib's SemiKurtosis is the square of the root of order 4 around the mean, and
its EvenSemiMoment of p the (order 2p) moment to the power $$\frac{1}{p}$$.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JPM", "GS", "MS"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_partial_moment(period="yearly", within_period=True)
```

Which returns:

|      |    JPM |     GS |     MS |   Benchmark |
|:-----|-------:|-------:|-------:|------------:|
| 2021 | 0.0048 | 0.0055 | 0.0057 |      0.0026 |
| 2022 | 0.0074 | 0.0072 | 0.0081 |      0.0063 |
| 2023 | 0.0041 | 0.0053 | 0.0056 |      0.0028 |
| 2024 | 0.0041 | 0.0046 | 0.0048 |      0.0025 |
| 2025 | 0.0048 | 0.0059 | 0.0057 |      0.0034 |

---

## get_central_moment
Calculate a Central Moment: the average deviation of the returns of an investment portfolio or asset from their mean raised to a power, the spread, asymmetry or tails in the return units raised to that power.

A central moment is the average deviation from the mean return raised to a power, the order. The second central moment is the (population) variance, the third measures the asymmetry of the return distribution in cubed return units (negative when the large deviations are losses) and the fourth the weight of the tails. Unlike the skewness and kurtosis, which divide by a power of the standard deviation, they keep the scale of the returns, so a volatile asset has larger moments, and they are the building blocks of the moment-based risk measures of portfolio optimization, such as the square-root kurtosis.

The formula for the Central Moment is as follows:

$$
\text{Central Moment} = \frac{\sum_{t=1}^{n} (\text{Return}_{t} - \text{Mean})^{\texttt{order}}}{n}
$$

Where Mean is the average return, n the number of returns of the sample and order the power the deviations are raised to (3 by default; the population moment, without a bias adjustment). By default it runs over all daily returns in the date range; it can also be taken within each period or over a rolling window of the chosen period's returns.

The moments are the raw material of the shape statistics: the skewness is the third central moment divided by the second to the power 1.5, and the kurtosis the fourth divided by the square of the second. Keeping the scale is what makes them useful in a portfolio: the fourth moment of a portfolio follows from the co-moments of its holdings (the coskewness and cokurtosis of the performance module), and the square root of the fourth central moment is a risk measure in the unit of the variance that an optimizer can minimize to avoid fat tails. Odd moments carry the sign of the asymmetry, even moments are always positive.

Because they are not standardized, central moments of assets with different volatility do not compare directly: a stock with twice the volatility of another has a fourth moment sixteen times as large for the same tail shape, so use the skewness and kurtosis to compare shapes. The higher the order, the more a few extreme returns dominate: the fourth moment of a year of daily returns can rest on a single day, so the estimate is very noisy, and for very fat-tailed returns the higher moments may not even exist, as Mandelbrot (1963) argued for the variance of price changes. The population moments are biased in small samples, unlike the bias-adjusted skewness and kurtosis of the same module. The L-moments of the risk module describe the same shape with less sensitivity to outliers.

**Also known as:** moment about the mean, third central moment, fourth central moment.

**References:**

- paper | Joanes, D.N. and Gill, C.A. (1998). "Comparing Measures of Sample Skewness and Kurtosis." Journal of the Royal Statistical Society: Series D (The Statistician), 47(1), 183-189. [https://doi.org/10.1111/1467-9884.00122](https://doi.org/10.1111/1467-9884.00122){:target="_blank"}
- paper | Mandelbrot, B. (1963). "The Variation of Certain Speculative Prices." The Journal of Business, 36(4), 394-419. [https://doi.org/10.1086/294632](https://doi.org/10.1086/294632){:target="_blank"}
- library | Referenced against skfolio's [third_central_moment](https://skfolio.org/generated/skfolio.measures.third_central_moment.html){:target="_blank"}
- library | Referenced against skfolio's [fourth_central_moment](https://skfolio.org/generated/skfolio.measures.fourth_central_moment.html){:target="_blank"}
- library | Referenced against Riskfolio-Lib's [Kurtosis](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.Kurtosis){:target="_blank"}
- library | Shares similar logic as Riskfolio-Lib's [EvenMoment](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.EvenMoment){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [centeredmoment](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/CoMoments.R#L127){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>order (int, optional):</u> The order of the moment, an integer of 2 or higher. Defaults to 3.
- <u>within_period (bool, optional):</u> Whether to calculate the Central Moment within the specified period or
for the entire period. Thus whether to look at the Central Moment within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Central Moment
is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Central Moment values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: Central Moment values, per ticker, or per period (or date) and ticker.

**Notes:**

- Order 3 and 4 agree with skfolio's `third_central_moment` and `fourth_central_moment` and
PerformanceAnalytics' centeredmoment. Riskfolio-Lib's kurtosis is the square root of order 4 and
its EvenMoment of p the (order 2p) moment to the power 1 / p.
- The moments of daily returns are small numbers (order 4 of a stock is about 1e-7), so use the
rounding parameter to show them.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "CVX", "COP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_central_moment(period="yearly", within_period=True, order=4, rounding=10)
```

Which returns:

|      |       XOM |       CVX |        COP |   Benchmark |
|:-----|----------:|----------:|-----------:|------------:|
| 2021 | 3.194e-07 | 1.706e-07 | 7.526e-07  |   1.61e-08  |
| 2022 | 8.624e-07 | 8.274e-07 | 2.0632e-06 |   1.797e-07 |
| 2023 | 2.417e-07 | 2.375e-07 | 6.268e-07  |   1.29e-08  |
| 2024 | 6.71e-08  | 8.64e-08  | 2.004e-07  |   1.85e-08  |
| 2025 | 2.85e-07  | 5.392e-07 | 1.8409e-06 |   5.877e-07 |

---

## get_worst_realization
Calculate the Worst Realization: the lowest return of an investment portfolio or asset, the loss on the worst day (or week, month) of the sample.

The Worst Realization is the lowest return of the sample, the loss on the worst day (or week, month). It is the most conservative measure of the risk in the left tail: the limit of the Value at Risk and Conditional Value at Risk as their tail probability goes to 0, and the risk measure of Young's (1998) minimax portfolio, which minimizes the worst loss rather than the variance. It answers the plainest risk question there is: what was the worst that happened?

The formula for the Worst Realization is as follows:

$$
\text{Worst Realization} = \min\left(\text{Return}_{t}\right)
$$

Where $$\text{Return}_{t}$$ are the returns of the sample, by default all daily returns in the date range; it can also be taken within each period or over a rolling window of the chosen period's returns. It is a return, negative for a loss, so a Worst Realization of -0.12 is a loss of 12% on the worst day.

Young chose it because it needs no assumption about the distribution of the returns and turns portfolio selection into a linear program, and because it suits an investor who is averse to the worst outcome rather than to variation in general. Compare it with the Value at Risk and the Conditional Value at Risk at a small tail probability: when the Worst Realization is far below them, the worst day was an outlier even within the tail. A daily Worst Realization compared with the volatility of the daily returns shows how many standard deviations the worst day was, which for many stocks is far more than the normal distribution allows in a sample of that size.

As it rests on a single observation, the Worst Realization moves in jumps and depends on the length of the sample: a longer history can only add worse days, so assets compare only over the same dates and frequency. It says nothing about how often large losses occur or how they follow each other: a single crash day and a slow slide of many small losses can have very different Worst Realizations and the same drawdown, which the Maximum Drawdown captures. An asset that has not lived through a crisis looks safe on it simply because its worst day has not come yet. The best counterpart on the upside is the maximum daily return of the performance module, which ranks assets by their best day.

**Also known as:** worst return, minimax risk, maximum loss.

**References:**

- paper | Young, M.R. (1998). "A Minimax Portfolio Selection Rule with Linear Programming Solution." Management Science, 44(5), 673-683.
- library | Referenced against Riskfolio-Lib's [WR](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.WR){:target="_blank"}
- library | Referenced against skfolio's [worst_realization](https://skfolio.org/generated/skfolio.measures.worst_realization.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the Worst Realization within the specified period or
for the entire period. Thus whether to look at the Worst Realization within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Worst Realization
is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Worst Realization values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: Worst Realization values, per ticker, or per period (or date) and ticker.

**Notes:**

- Riskfolio-Lib's WR and skfolio's `worst_realization` report the loss as a positive number
(-min(Return)); the Toolkit keeps the sign of the return.
- The result is a return, negative for a loss, as the Value at Risk and Conditional Value at Risk of the
Toolkit are.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA", "AMD", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_worst_realization(period="yearly", within_period=True)
```

Which returns:

|      |    NVDA |     AMD |    INTC |   Benchmark |
|:-----|--------:|--------:|--------:|------------:|
| 2021 | -0.0821 | -0.062  | -0.1168 |     -0.0244 |
| 2022 | -0.0951 | -0.1387 | -0.0856 |     -0.0435 |
| 2023 | -0.0589 | -0.0922 | -0.0641 |     -0.0201 |
| 2024 | -0.1    | -0.1062 | -0.2606 |     -0.0298 |
| 2025 | -0.1697 | -0.089  | -0.115  |     -0.0585 |

---

## get_gini_mean_difference
Calculate the Gini Mean Difference (GMD): how far apart two returns of an investment portfolio or asset lie on average, a measure of dispersion that does not square the deviations.

The Gini Mean Difference is the average absolute difference between two returns drawn from the sample, a measure of dispersion that, unlike the standard deviation, does not square the deviations and needs no mean to measure them from. Yitzhaki (1982) showed that, unlike the variance, it is consistent with second-degree stochastic dominance, which makes it a sound risk measure for returns that are not normally distributed. For a normal distribution it equals 2σ / √π, about 1.13 times the standard deviation.

The formula for the Gini Mean Difference is as follows:

$$
\text{Gini Mean Difference} = \frac{\sum_{i=1}^{n} \sum_{j=1}^{n} \left\lvert \text{Return}_{i} - \text{Return}_{j}\right\rvert}{n \cdot (n - 1)}
$$

Where the double sum runs over every pair of the n returns. It is calculated as an ordered weighted average (OWA) of the returns sorted from low to high, with weight 2 * (2i - 1 - n) / (n * (n - 1)) on the i-th lowest (Cajas 2021), and equals twice the second L-moment.

A higher Gini Mean Difference means the returns lie further apart on average, in the units of the returns. As a mean of absolute differences it weighs every gap equally, while the standard deviation squares the deviations, so a few extreme returns raise the standard deviation more than they raise this figure. A low ratio of the two therefore points to such outliers. Compare the figure across assets over the same window.

**Also known as:** GMD, Gini's mean difference, mean absolute difference.

**References:**

- paper | Yitzhaki, S. (1982). "Stochastic Dominance, Mean Variance, and Gini's Mean Difference." The American Economic Review, 72(1), 178-185.
- paper | Cajas, D. (2021). "OWA Portfolio Optimization: A Disciplined Convex Programming Framework." SSRN Electronic Journal.
- library | Referenced against Riskfolio-Lib's [GMD](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.GMD){:target="_blank"}
- library | Referenced against skfolio's [gini_mean_difference](https://skfolio.org/generated/skfolio.measures.gini_mean_difference.html){:target="_blank"}
- library | Shares similar logic as Riskfolio-Lib's [owa_gmd](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#OwaWeights.owa_gmd){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the Gini Mean Difference within the specified period or
for the entire period. Thus whether to look at the Gini Mean Difference within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Gini Mean Difference
is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Gini Mean Difference values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: Gini Mean Difference values, per ticker, or per period (or date) and ticker.

**Notes:**

- The result agrees with Riskfolio-Lib's GMD and skfolio's `gini_mean_difference`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["MCD", "SBUX", "CMG"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_gini_mean_difference(period="yearly", within_period=True)
```

Which returns:

|      |    MCD |   SBUX |    CMG |   Benchmark |
|:-----|-------:|-------:|-------:|------------:|
| 2021 | 0.0104 | 0.0149 | 0.0174 |      0.009  |
| 2022 | 0.0136 | 0.0244 | 0.0274 |      0.0171 |
| 2023 | 0.0098 | 0.0142 | 0.0158 |      0.0093 |
| 2024 | 0.012  | 0.0189 | 0.0194 |      0.0086 |
| 2025 | 0.0126 | 0.022  | 0.0237 |      0.0112 |

---

## get_tail_gini
Calculate the Tail Gini: the loss in the worst tail of the returns of an investment portfolio or asset, weighing the worst returns within that tail most.

The Tail Gini of Furman, Wang and Zitikis (2017) measures the loss in the worst tail of the returns, the alpha share of the worst returns, together with the variability within that tail. Cajas (2021) writes it as a weighted average of the Conditional Value at Risk at tail probabilities from 0.0001 up to alpha, which puts more weight on the worst returns within the tail than the Conditional Value at Risk at alpha, which weighs every return in the tail equally. It is therefore always at or below the Conditional Value at Risk and above the Worst Realization.

The formula for the Tail Gini is as follows:

$$
\text{Tail Gini} = \sum_{j=1}^{m} c_{j} \cdot \text{CVaR}(\alpha_{j})
$$

$$
c_{1} = \frac{\alpha_{2} \cdot \alpha_{1}}{\alpha^{2}}
$$

$$
c_{j} = \frac{(\alpha_{j+1} - \alpha_{j-1}) \cdot \alpha_{j}}{\alpha^{2}}
$$

$$
c_{m} = \frac{\alpha_{m} - \alpha_{m-1}}{\alpha}
$$

Where $$c_{j}$$ is the weight of the j-th tail probability, the middle one for $$j = 2$$ to $$m - 1$$, $$\alpha_{1}$$ to $$\alpha_{m} = \alpha$$ are m evenly spaced tail probabilities from 0.0001 to alpha (the number of points) and $$\text{CVaR}(\alpha_{j})$$ is the average of the $$\alpha_{j}$$ share of the lowest returns, the return at the boundary counting with its fraction (the ordered weighted average of Cajas 2021).

A more negative Tail Gini means a larger loss in the worst alpha share of the returns, weighted toward the very worst of them. Compare it with the Conditional Value at Risk at the same alpha: because the Tail Gini puts more weight on the worst returns, it is at or below the CVaR, and a figure close to the CVaR means the tail losses are about evenly sized. A larger gap between the two means a few extreme returns carry most of the tail loss.

**Also known as:** TG, Gini shortfall, tail Gini risk.

**References:**

- paper | Furman, E., Wang, R. and Zitikis, R. (2017). "Gini-type Measures of Risk and Variability: Gini Shortfall, Capital Allocations, and Heavy-tailed Risks." Journal of Banking & Finance, 83, 70-84.
- paper | Cajas, D. (2021). "OWA Portfolio Optimization: A Disciplined Convex Programming Framework." SSRN Electronic Journal.
- library | Referenced against Riskfolio-Lib's [TG](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.TG){:target="_blank"}
- library | Shares similar logic as Riskfolio-Lib's [owa_tg](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#OwaWeights.owa_tg){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>alpha (float, optional):</u> The tail probability, between 0.0001 and 1. Defaults to 0.05.
- <u>points (int, optional):</u> The number of tail probabilities the Conditional Value at Risk
is averaged over. Defaults to 100.
- <u>within_period (bool, optional):</u> Whether to calculate the Tail Gini within the specified period or
for the entire period. Thus whether to look at the Tail Gini within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Tail Gini
is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Tail Gini values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: Tail Gini values, per ticker, or per period (or date) and ticker.

**Notes:**

- The result agrees with Riskfolio-Lib's TG with the opposite sign: Riskfolio-Lib reports the loss as
a positive number. Its Conditional Value at Risk is the exact one of Rockafellar and Uryasev
(2002), which can differ slightly from the average of the returns below the interpolated quantile
that `get_conditional_value_at_risk` takes.
- The result is a return, negative for a loss, as the Conditional Value at Risk of the Toolkit is.
- The default alpha is 0.05 with 100 points.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["TSLA", "F", "GM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_tail_gini(period="yearly", within_period=True)
```

Which returns:

|      |    TSLA |       F |      GM |   Benchmark |
|:-----|--------:|--------:|--------:|------------:|
| 2021 | -0.0785 | -0.0558 | -0.056  |     -0.0207 |
| 2022 | -0.1    | -0.0823 | -0.0642 |     -0.0365 |
| 2023 | -0.0832 | -0.0642 | -0.0462 |     -0.0168 |
| 2024 | -0.0902 | -0.0719 | -0.0542 |     -0.0218 |
| 2025 | -0.099  | -0.0526 | -0.0582 |     -0.0348 |

---

## get_risk_range
Calculate a Range measure: how far the gain tail of the returns of an investment portfolio or asset lies from its loss tail.

The Range is the distance between the best and the worst return. Cajas (2021) generalizes it to the tails: the VaR Range is the distance between the $$1 - \beta$$ and the alpha quantile, the CVaR Range between the average return in the best $$\beta$$ share and in the worst $$\alpha$$ share of the returns and the Tail Gini Range between the Tail Gini of the gains and of the losses. The EVaR Range does the same with the historic Entropic Value at Risk, the most severe of these tail measures.

These ranges measure the width of the distribution where it matters most, without the assumption of symmetry behind the standard deviation, and with beta different from alpha they weigh the gains and the losses differently. The VaR Range at alpha = beta = 0.25 is the interquartile range.

The formula for the Range measures is as follows:

$$
\text{Range} = \max\left(\text{Return}\right) - \min\left(\text{Return}\right)
$$

$$
\text{VaR Range} = \text{Quantile}(\text{Return}, 1 - \beta) - \text{Quantile}(\text{Return}, \alpha)
$$

$$
\text{CVaR Range} = -\text{CVaR}(-\text{Return}, \beta) - \text{CVaR}(\text{Return}, \alpha)
$$

$$
\text{Tail Gini Range} = -\text{Tail Gini}(-\text{Return}, \beta) - \text{Tail Gini}(\text{Return}, \alpha)
$$

$$
\text{EVaR Range} = -\text{EVaR}(-\text{Return}, \beta) - \text{EVaR}(\text{Return}, \alpha)
$$

Where $$\alpha$$ is the share of the returns in the loss tail and beta that in the gain tail, the quantiles are interpolated linearly and the CVaR is the average of the returns beyond the quantile (the returns at or below $$\text{Quantile}(\text{Return}, \alpha)$$ for the losses and at or above $$\text{Quantile}(\text{Return}, 1 - \beta)$$ for the gains), as in the historic Value at Risk and Conditional Value at Risk. The Tail Gini is the Tail Gini of the losses and the EVaR the historic Entropic Value at Risk, each a return, negative for a loss, and measured on the negated returns for the gains.

A higher Range means the gain tail lies further from the loss tail, so the distribution is wider where it matters. The tail ranges take alpha and beta, so compare them only at the same alpha and beta. The plain Range is the most sensitive to a single extreme return, so compare it with the VaR Range, which ignores everything beyond the quantiles; a Range much wider than the VaR Range points to extreme returns doing the work.

**Also known as:** return range, VaR range, CVaR range, Tail Gini range, EVaR range.

**References:**

- paper | Cajas, D. (2021). "OWA Portfolio Optimization: A Disciplined Convex Programming Framework." SSRN Electronic Journal.
- library | Referenced against Riskfolio-Lib's [RG](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.RG){:target="_blank"} (Range)
- library | Referenced against Riskfolio-Lib's [TGRG](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.TGRG){:target="_blank"} (Tail Gini Range)
- library | Referenced against Riskfolio-Lib's [EVRG](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.EVRG){:target="_blank"} (EVaR Range)
- library | Shares similar logic as Riskfolio-Lib's [VRG](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.VRG){:target="_blank"} (VaR Range)
- library | Shares similar logic as Riskfolio-Lib's [CVRG](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.CVRG){:target="_blank"} (CVaR Range)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>measure (str, optional):</u> The range to calculate. Options are: "range" (Range), "var" (VaR
Range), "cvar" (CVaR Range), "tail_gini" (Tail Gini Range), "evar" (EVaR Range). Defaults to
"range".
- <u>alpha (float, optional):</u> The tail probability of the losses, between 0 and 1 (between 0.0001
and 1 for the Tail Gini). Defaults to 0.05.
- <u>beta (float &#124; None, optional):</u> The tail probability of the gains. Defaults to None, which uses
alpha.
- <u>points (int, optional):</u> The number of tail probabilities of the Tail Gini Range.
Defaults to 100.
- <u>within_period (bool, optional):</u> Whether to calculate the Risk Range within the specified period or
for the entire period. Thus whether to look at the Risk Range within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Risk Range
is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Risk Range values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: Range values, per ticker, or per period (or date) and ticker.

**Notes:**

- The Range, the Tail Gini Range and the EVaR Range agree with Riskfolio-Lib's RG, TGRG and EVRG.
Riskfolio-Lib's VRG and CVRG take the order statistic at $$\left\lceil \alpha \cdot n\right\rceil$$ instead of the interpolated quantile
and the exact Conditional Value at Risk of Rockafellar and Uryasev (2002), so the VaR Range and CVaR Range differ
slightly from them and equal the difference of the Toolkit's own historic Value at Risk and Conditional Value at
Risk of the gains and the losses instead.
- The result is a positive decimal.
- Related measures: `get_value_at_risk`, `get_conditional_value_at_risk`, `get_tail_gini`,
`get_entropic_value_at_risk`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AMZN", "WMT", "COST"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_risk_range(period="yearly", within_period=True, measure="cvar")
```

Which returns:

|      |   AMZN |    WMT |   COST |   Benchmark |
|:-----|-------:|-------:|-------:|------------:|
| 2021 | 0.065  | 0.0457 | 0.05   |      0.0352 |
| 2022 | 0.1352 | 0.0736 | 0.0879 |      0.0634 |
| 2023 | 0.0913 | 0.0393 | 0.0523 |      0.0332 |
| 2024 | 0.0772 | 0.0485 | 0.0499 |      0.0352 |
| 2025 | 0.0975 | 0.0728 | 0.0631 |      0.0538 |

---

## get_l_moment
Calculate an L-moment, or an L-moment ratio: the location, spread, asymmetry or tails of the returns of an investment portfolio or asset, robust to a few extreme returns.

L-moments (Hosking 1990) describe the location, scale and shape of a distribution as the ordinary moments do, but as linear combinations of the sorted returns rather than powers of the deviations. This makes them far less sensitive to a few extreme returns and well defined whenever the mean is: the L-skewness and L-kurtosis of a sample are bounded and nearly unbiased, where the sample skewness and kurtosis of fat-tailed returns are dominated by the largest move. The first L-moment is the mean, the second a measure of scale (half the Gini Mean Difference), and the ratios of the third and fourth to the second, the L-skewness and L-kurtosis, measure the asymmetry and the tails. For a normal distribution the L-skewness is 0 and the L-kurtosis 0.1226.

The formula for the L-moments is as follows:

$$
\lambda_{k} = \sum_{i=1}^{n} w_{i} \cdot \text{Return}_{i}
$$

$$
w_{i} = \frac{\sum_{j=0}^{k - 1} (-1)^{j} \cdot C(k - 1, j) \cdot C(i - 1, k - 1 - j) \cdot C(n - i, j)}{k \cdot C(n, k)}
$$

$$
\tau_{k} = \frac{\lambda_{k}}{\lambda_{2}} \quad \text{if } k \geq 3
$$

$$
\tau_{2} = \frac{\lambda_{2}}{\lambda_{1}}
$$

Where $$\lambda_{k}$$ is the L-moment, $$\tau_{k}$$ the L-moment ratio ($$\tau_{2}$$ the L-CV), $$\text{Return}_{i}$$ the i-th lowest of the n returns, k the order and C the binomial coefficient. These are Hosking's unbiased sample L-moments, written as an ordered weighted average as in Cajas (2021).

An L-moment of order 1 is the average return, in return units. A positive L-skewness means the returns have a longer right tail of gains, and a negative one a longer left tail of losses, where a normal distribution has an L-skewness of zero. A higher L-kurtosis means fatter tails than the normal distribution's, and the ratios are unitless, so compare them across assets over the same window rather than the scale alone.

**Also known as:** L-moments, L-scale, L-skewness, L-kurtosis, L-CV, linear moments.

**References:**

- paper | Hosking, J.R.M. (1990). "L-moments: Analysis and Estimation of Distributions using Linear Combinations of Order Statistics." Journal of the Royal Statistical Society: Series B, 52(1), 105-124.
- paper | Cajas, D. (2021). "OWA Portfolio Optimization: A Disciplined Convex Programming Framework." SSRN Electronic Journal.
- library | Referenced against Riskfolio-Lib's [L_Moment](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.L_Moment){:target="_blank"}
- library | Referenced against scipy's [lmoment](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.lmoment.html){:target="_blank"}
- library | Shares similar logic as Riskfolio-Lib's [owa_l_moment](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#OwaWeights.owa_l_moment){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>order (int, optional):</u> The order k, an integer of 1 or higher (1 is the mean, 2 the L-scale,
3 with ratio=True the L-skewness and 4 the L-kurtosis). Defaults to 2.
- <u>ratio (bool, optional):</u> Whether to return the L-moment ratio, which needs an order of 2 or
higher. Defaults to False.
- <u>within_period (bool, optional):</u> Whether to calculate the L-moment within the specified period or
for the entire period. Thus whether to look at the L-moment within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the L-moment
is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the L-moment values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: L-moment values, per ticker, or per period (or date) and ticker.

**Notes:**

- The L-moments agree with Riskfolio-Lib's `L_Moment` and scipy's lmoment, and the ratios with the
standardized L-moments of scipy's lmoment.
- A sample needs at least `order` returns, fewer give NaN.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["PFE", "MRK", "JNJ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_l_moment(period="yearly", within_period=True, order=3, ratio=True)
```

Which returns:

|      |     PFE |     MRK |     JNJ |   Benchmark |
|:-----|--------:|--------:|--------:|------------:|
| 2021 |  0.1252 | -0.0172 | -0.0248 |     -0.0386 |
| 2022 |  0.0344 |  0.0321 |  0.0518 |      0.0138 |
| 2023 | -0.0124 | -0.0261 | -0.0389 |     -0.0039 |
| 2024 |  0.0588 | -0.0149 |  0.0183 |     -0.0586 |
| 2025 | -0.0016 | -0.0154 | -0.0189 |     -0.0597 |

---

## get_l_moment_risk_measure
Calculate the L-moment Convex Risk Measure: one risk figure for the spread, skew and tails of the returns of an investment portfolio or asset, robust to outliers.

The L-moment Convex Risk Measure of Cajas (2023) combines the L-moments of order 2 up to a chosen order into one convex risk measure: a weighted sum of the L-scale, minus the L-moment of order 3 (so a negative skew adds risk), plus that of order 4 and so on, with weights that are non-negative, sum to 1 and decrease with the order. It captures the dispersion, the skew and the tails of the returns in one figure that is as robust to outliers as the L-moments themselves.

The weights are chosen so that the ordered weighted average they imply puts at least as much weight on every worse return, which keeps the measure convex and therefore usable in portfolio optimization.

The formula for the L-moment Convex Risk Measure is as follows:

$$
\text{L Moment Convex Risk Measure} = \sum_{k=2}^{\texttt{order}} \phi_{k} \cdot (-1)^{k} \cdot \lambda_{k}
$$

$$
\sum_{k=2}^{\texttt{order}} \phi_{k} = 1
$$

$$
\phi_{k} \geq 0
$$

$$
\phi_{k} \leq \texttt{max\_weight}
$$

$$
\phi_{k} \geq \phi_{k+1}
$$

Where $$\lambda_{k}$$ is the L-moment of order k, order the highest order included and `max_weight` the largest weight of a single order. The weights $$\phi_{k}$$ sum to one, are not negative, stay below the largest weight and do not rise with the order, and follow from the method: the minimum squared differences method minimizes the squared differences between the neighbouring weights of the ordered weighted average, the minimum sum of squares method the sum of its squared weights, and the constant relative risk aversion method sets each weight in proportion to a product that grows with the risk aversion of the investor, after which the ordered weights are made non-decreasing.

A higher L-moment Convex Risk Measure means more risk, in the units of the returns, and it is read at the same order and maximum weight only. The order-2 term is the spread, while a negative skew adds risk through the order-3 term, so two assets with the same spread can carry different risk when one has a longer left tail. Compare the measure across assets computed with the same settings.

**Also known as:** L-moment CRM, L-moment based convex risk measure.

**References:**

- paper | Cajas, D. (2023). "Higher Order Moment Portfolio Optimization with L-Moments." SSRN 4393155.
- paper | Hosking, J.R.M. (1990). "L-moments: Analysis and Estimation of Distributions using Linear Combinations of Order Statistics." Journal of the Royal Statistical Society: Series B, 52(1), 105-124.
- library | Referenced against Riskfolio-Lib's [L_Moment_CRM](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.L_Moment_CRM){:target="_blank"} (constant relative risk aversion)
- library | Shares similar logic as Riskfolio-Lib's [owa_l_moment_crm](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#OwaWeights.owa_l_moment_crm){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>order (int, optional):</u> The highest L-moment order, an integer of 2 or higher. Defaults to 4.
- <u>method (str, optional):</u> How the L-moments are weighted. Options are: "msd" (minimum squared
differences), "mss" (minimum sum of squares), "crra" (constant relative risk aversion).
Defaults to "msd".
- <u>risk_aversion (float, optional):</u> The risk aversion of the constant relative risk aversion
method, between 0 and 1. Defaults to 0.5.
- <u>max_weight (float, optional):</u> The largest weight of one L-moment for "msd" and "mss", between
0 and 1. Defaults to 0.5.
- <u>within_period (bool, optional):</u> Whether to calculate the L-moment Convex Risk Measure within the specified
period or for the entire period. Thus whether to look at the L-moment Convex Risk Measure within a specific
year (if period = 'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the
L-moment Convex Risk Measure is calculated over a rolling window of this many periods across the full return
history instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the L-moment Convex Risk Measure values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: L-moment Convex Risk Measure values, per ticker, or per period (or date) and ticker.

**Notes:**

- The result is a positive decimal.
- Related measures: `get_l_moment`.
- With constant relative risk aversion the result agrees with Riskfolio-Lib's `L_Moment_CRM`. For the
minimum squared differences and minimum sum of squares methods the weights
solve a small convex program over the order - 1 weights with scipy (SLSQP) where Riskfolio-Lib uses
cvxpy with the Clarabel solver; the Toolkit's weights meet the constraints exactly and match a
tightly solved cvxpy program, while Clarabel's default tolerances leave Riskfolio-Lib's weights
slightly off, so the results differ in the fourth significant digit for the minimum squared
differences and the second for the minimum sum of squares. Riskfolio-Lib's maximum entropy method is
left out: the entropy it maximizes is
that of a bound which is the same for every set of weights, so its result depends on the solver.
- With an order of 3 and a maximum weight of 0.5 no weights meet the constraints, which gives an error.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["V", "MA", "PYPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_l_moment_risk_measure(period="yearly", within_period=True)
```

Which returns:

|      |      V |     MA |   PYPL |   Benchmark |
|:-----|-------:|-------:|-------:|------------:|
| 2021 | 0.0044 | 0.0052 | 0.0068 |      0.0024 |
| 2022 | 0.0054 | 0.0058 | 0.0098 |      0.0044 |
| 2023 | 0.0028 | 0.0031 | 0.0067 |      0.0024 |
| 2024 | 0.0031 | 0.0029 | 0.0061 |      0.0024 |
| 2025 | 0.0039 | 0.004  | 0.0069 |      0.0032 |

---

## get_skewness_kurtosis_ratio
Calculate the Skewness-Kurtosis Ratio: how lopsided the returns of an investment portfolio or asset are relative to how heavy their tails are, higher being better.

The Skewness-Kurtosis Ratio (Bacon 2008) divides the skewness by the kurtosis, combining the two shape statistics an investor in fat-tailed assets cares about into one number. A positive skew is attractive and fat tails are not, so a higher ratio is better. It is meant for funds whose returns are far from normal, where the Sharpe Ratio's reliance on the standard deviation misleads, and it answers whether the departure from normality works for or against the investor.

The formula for the Skewness-Kurtosis Ratio is as follows:

$$
\text{Skewness-Kurtosis Ratio} = \frac{\text{Skewness}}{\text{Kurtosis}}
$$

Where the skewness and the kurtosis are the bias-adjusted sample estimates of the returns, with Pearson's kurtosis (3 for a normal distribution) rather than the excess kurtosis, so the denominator is always positive and the sign of the ratio is that of the skewness. By default both run over all daily returns in the date range; they can also be taken within each period or over a rolling window of the chosen period's returns.

A positive ratio means the returns lean towards large gains, a negative one towards large losses, and the fatter the tails, the closer to zero the ratio is pulled for the same skewness. For normal returns the skewness is 0 and the ratio too. The ratio is scale-free, so it compares assets of very different volatility, but it should be read next to the skewness and the kurtosis themselves: a ratio of 0.1 can come from a mild skew with normal tails or a strong skew with very fat tails, and those are different risks.

Both statistics are estimated with large errors, the kurtosis especially, as it rests on the fourth power of the deviations and a single extreme day can double it; a year of daily returns gives a noisy ratio, and a handful of monthly returns gives one that means little. The skewness of daily returns can have the opposite sign of that of monthly returns of the same asset, so compare ratios at the same frequency. Because the kurtosis is in the denominator, a crash raises the kurtosis and so shrinks the negative skewness it causes, which can make a crash year look less bad on this ratio than on the skewness alone. The Adjusted Sharpe ratio and the Cornish-Fisher Value at Risk use the same two statistics to correct a risk measure rather than to rank on their own.

**Also known as:** skewness to kurtosis ratio.

**References:**

- paper | Bacon, C.R. (2008). "Practical Portfolio Performance Measurement and Attribution." John Wiley & Sons, chapter 4.
- paper | Joanes, D.N. and Gill, C.A. (1998). "Comparing Measures of Sample Skewness and Kurtosis." Journal of the Royal Statistical Society: Series D (The Statistician), 47(1), 183-189. [https://doi.org/10.1111/1467-9884.00122](https://doi.org/10.1111/1467-9884.00122){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [SkewnessKurtosisRatio](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/SkewnessKurtosisRatio.R#L31){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the Skewness-Kurtosis Ratio within the specified
period or for the entire period. Thus whether to look at the Skewness-Kurtosis Ratio within a specific
year (if period = 'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the
Skewness-Kurtosis Ratio is calculated over a rolling window of this many periods across the full return
history instead of per `period`. At least 4. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Skewness-Kurtosis Ratio values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: Skewness-Kurtosis Ratio values, per ticker, or per period (or date) and ticker.

**Notes:**

- PerformanceAnalytics' SkewnessKurtosisRatio divides the population (moment) skewness by the
population kurtosis; the Toolkit uses its bias-adjusted sample estimates of both, as in
`get_skewness` and `get_kurtosis`, which differ by about 0.4% of the ratio for three years of daily
returns and more for short samples.
- Related measures: `get_skewness`, `get_kurtosis`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["META", "GOOGL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_skewness_kurtosis_ratio(period="yearly", within_period=True)
```

Which returns:

|      |    META |   GOOGL |    MSFT |   Benchmark |
|:-----|--------:|--------:|--------:|------------:|
| 2021 |  0.0058 |  0.0708 | -0.0057 |     -0.0897 |
| 2022 | -0.0997 |  0.0468 |  0.038  |      0.0132 |
| 2023 |  0.1119 | -0.0405 |  0.0846 |     -0.007  |
| 2024 |  0.0804 |  0.0277 | -0.1715 |     -0.1095 |
| 2025 |  0.0563 |  0.0465 |  0.1    |      0.0567 |

---

## get_conditional_drawdown_at_risk
Calculate the Conditional Drawdown at Risk (CDaR) of an investment portfolio or asset's returns: the average of the deepest drawdowns, those beyond the Drawdown at Risk.

The Conditional Drawdown at Risk (CDaR) of Chekhlov, Uryasev and Zabarankin (2005) extends the Value at Risk and the Conditional Value at Risk of Rockafellar and Uryasev (2002) from the returns to the drawdowns, the declines below the running peak. It is the average of the worst drawdowns, those at or beyond the Drawdown at Risk (DaR), the alpha-quantile of the drawdown distribution, and so shows the depth of the most severe drawdowns an investment portfolio or asset could experience. It answers what an investor who looks at the value of the account, not at single returns, should expect in a bad stretch.

The formula for the Conditional Drawdown at Risk is as follows:

$$
\text{Drawdown}_{t} = \frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1
$$

$$
\text{DaR} = \text{Quantile}(\text{Drawdown}, \alpha)
$$

$$
\text{CDaR} = \frac{\sum_{t=1}^{n} I_{t} \cdot \text{Drawdown}_{t}}{\sum_{t=1}^{n} I_{t}}
$$

Where $$\text{Wealth}_{t}$$ is the value of 1 invested at the start with the returns compounded, $$\text{Peak}_{t}$$ its running high from $$\text{Peak}_{0} = 1$$, $$I_{t}$$ is 1 when $$\text{Drawdown}_{t} \leq \text{DaR}$$ and 0 otherwise, $$\alpha$$ the share of the periods in the tail (0.05 by default) and n the number of periods, so the CDaR is the average of the drawdowns at or below the DaR. It is negative, a decline as a decimal. By default it runs over all daily returns in the date range; it can also be taken within each period or over a rolling window of the chosen period's returns. Without compounding, the wealth is 1 plus the sum of the returns and the drawdown the absolute decline from its peak, the uncompounded CDaR of the original paper.

The CDaR sits between two familiar figures: with alpha at 0 it is the Maximum Drawdown, the single worst decline, and with alpha at 1 it is the average drawdown over all periods. A CDaR of -0.25 at an alpha of 0.05 means that in the worst 5% of the periods the asset stood on average 25% below its high. Chekhlov and others use it as a constraint in portfolio optimization, where it can be handled with linear programming like the Conditional Value at Risk, and unlike the Maximum Drawdown it rests on more than one point of the path.

The drawdowns of consecutive days are strongly dependent, so the periods in the tail mostly come from one or two long drawdowns: in a sample with a single crash the CDaR is largely the depth of that crash. Within one year the peak restarts at the start of the year, which cuts a long drawdown into pieces and lowers the CDaR of the later years. The figure depends on the history length and frequency, so compare assets over the same dates. The Drawdown at Risk, the entropic drawdown at risk and the conditional expected drawdown of the risk module are close relatives, and the Ulcer Index weighs all drawdowns by their square.

**Also known as:** CDaR, conditional drawdown.

**References:**

- paper | Chekhlov, A., Uryasev, S. and Zabarankin, M. (2005). "Drawdown Measure in Portfolio Optimization." International Journal of Theoretical and Applied Finance, 8(1), 13-58. [https://doi.org/10.1142/S0219024905002767](https://doi.org/10.1142/S0219024905002767){:target="_blank"}
- paper | Rockafellar, R.T. and Uryasev, S. (2002). "Conditional Value-at-Risk for General Loss Distributions." Journal of Banking & Finance, 26(7), 1443-1471. [https://doi.org/10.1016/S0378-4266(02)00271-6](https://doi.org/10.1016/S0378-4266(02)00271-6){:target="_blank"}
- library | Shares similar logic as Riskfolio-Lib's [CDaR_Rel](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.CDaR_Rel){:target="_blank"} (compounded)
- library | Shares similar logic as Riskfolio-Lib's [CDaR_Abs](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.CDaR_Abs){:target="_blank"} (uncompounded)
- library | Shares similar logic as skfolio's [cdar](https://skfolio.org/generated/skfolio.measures.cdar.html){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [CDD](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/maxDrawdown.R#L106){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>alpha (float, optional):</u> The tail probability for the CDaR calculation (e.g., 0.05 for the 95%
confidence level). Defaults to 0.05.
- <u>within_period (bool, optional):</u> Whether to calculate CDaR within the specified period or for the entire
period. Thus whether to look at the CDaR within a specific year (if period = 'yearly') or look at the entirety
of all years. Defaults to False. Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, CDaR is
calculated over a rolling window of this many periods across the full return history instead
of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the CDaR values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>compound_returns (bool, optional):</u> Whether to compound the returns into the wealth path the drawdowns are
measured on, or to sum them (absolute drawdowns). Defaults to True.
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

pd.Series: CDaR values with time as the index.

**Notes:**

- Riskfolio-Lib's `CDaR_Rel` and `CDaR_Abs` and skfolio's cdar take the exact tail average of Rockafellar and
Uryasev (2002), which counts the drawdown at the boundary with a fraction, and report the loss as a
positive number; the Toolkit averages the drawdowns up to the interpolated quantile, as its historic
CVaR does, which differs from them by up to 2e-4 on three years of daily returns.
- Every period counts towards the drawdown distribution, including those at a high (a drawdown of 0), the
quantile interpolates linearly, and Wealth starts at 1, so a decline from the start of the window counts.
- Without compounding the drawdowns are measured on the summed returns instead, as an absolute decline from their
peak ($$\text{Drawdown}_{t} = \text{Sum}_{t} - \max\left(0, \max\left(\text{Sum}_{s}\right)\right)$$, the inner maximum over $$s \leq t$$ and $$\text{Sum}_{t}$$ the sum of the
returns up to t), the uncompounded drawdown of Chekhlov, Uryasev and Zabarankin (2005).
- The formula shows the default alpha of 0.05.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^STOXX50E", "^N225", "^GSPC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_conditional_drawdown_at_risk(period="yearly", within_period=True)
```

Which returns:

|      |   ^STOXX50E |   ^N225 |   ^GSPC |   Benchmark |
|:-----|------------:|--------:|--------:|------------:|
| 2021 |     -0.0629 | -0.1002 | -0.0421 |     -0.0414 |
| 2022 |     -0.2395 | -0.131  | -0.2429 |     -0.2341 |
| 2023 |     -0.091  | -0.0816 | -0.0833 |     -0.0805 |
| 2024 |     -0.0826 | -0.1616 | -0.0585 |     -0.0576 |
| 2025 |     -0.1185 | -0.1602 | -0.1445 |     -0.1432 |

---

## get_conditional_expected_drawdown
Calculate the Conditional Expected Drawdown (CED) of an investment portfolio or asset's returns: the average of the worst Maximum Drawdowns over paths of a fixed length.

The Conditional Expected Drawdown (CED) is the average of the worst Maximum Drawdowns over paths of a fixed length. The Maximum Drawdown of the whole history is a single number that depends on how long the history is. Goldberg and Mahmoud (2017) fix the length instead: the Maximum Drawdowns of all paths of the same number of returns form a distribution, and the CED is the tail average of it, as the CVaR is of the returns.

The formula for the Conditional Expected Drawdown is as follows:

$$
\text{Wealth}_{t} = \prod_{u=s}^{t} (1 + \text{Return}_{u})
$$

$$
\text{Peak}_{t} = \max\left(\text{Peak}_{t-1}, \text{Wealth}_{t}\right)
$$

$$
\text{Drawdown}_{t} = \frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1
$$

$$
\text{MDD}_{s} = \min\left(\text{Drawdown}_{t}\right)
$$

$$
\text{CED} = \frac{\sum_{i=1}^{k} D_{i} + (m \cdot \alpha - k) \cdot D_{k+1}}{m \cdot \alpha}
$$

$$
k = \left\lfloor m \cdot \alpha\right\rfloor
$$

Where $$\text{MDD}_{s}$$ is the Maximum Drawdown of the path of w returns (the window) that starts at s, with Wealth and Peak at 1 before its first return and the minimum over the t of the path, $$D_{1}$$ to $$D_{m}$$ are the m Maximum Drawdowns in ascending order and $$\alpha$$ is the share of the paths in the tail. The paths overlap, one starting at every return, so n returns give $$m = n - w + 1$$ paths. The tail average is the exact one of Rockafellar and Uryasev (2002), the average of the deepest m · alpha paths with the one at the boundary counted with its fraction.

A more negative CED means the worst declines within a path of the chosen length are deeper on average, so compare it only between assets over the same window and alpha. With paths of a month of daily returns it reads as how deep the decline within a bad month gets, on average over the worst share of paths set by alpha. It averages whole-path declines rather than single days, so unlike the Maximum Drawdown a single crash moves it less, and it does not grow with the length of the data.

**Also known as:** CED.

**References:**

- paper | Goldberg, L.R. and Mahmoud, O. (2017). "Drawdown: From Practice to Theory and Back Again." Mathematics and Financial Economics, 11(3), 275-297.
- paper | Rockafellar, R.T. and Uryasev, S. (2002). "Conditional Value-at-Risk for General Loss Distributions." Journal of Banking & Finance, 26(7), 1443-1471.
- library | Shares similar logic as RiskLabAI's [conditional_expected_drawdown](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/RiskLabAI/backtest/robust_statistics.py#L88){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>window (int, optional):</u> The length of each path in returns of `period`. Defaults to 21, a month of
trading days.
- <u>alpha (float, optional):</u> The tail probability for the CED calculation (e.g., 0.05 for the worst 5% of
paths). Defaults to 0.05.
- <u>within_period (bool, optional):</u> Whether to calculate the CED within the specified period or for the
entire period. Thus whether to look at the CED within a specific year (if period = 'yearly') or look at
the entirety of all years. Defaults to False. Note that this requires intraday data when period =
'daily', since a single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the CED is
calculated over a rolling window of this many periods across the full return history instead
of per `period`; it needs to be at least `window`. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the CED values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>compound_returns (bool, optional):</u> Whether to compound the returns into the wealth path the drawdowns are
measured on, or to sum them (absolute drawdowns). Defaults to True.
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

pd.Series &#124; pd.DataFrame: CED values, negative (0 without a decline), per ticker, or per period (or
date) and ticker.

**Notes:**

- RiskLabAI's `conditional_expected_drawdown` takes alpha as the confidence level (0.90 for the worst 10%)
and reports the drawdown as a positive number; the Toolkit takes the tail probability, as for the
CDaR, and keeps the sign of a return.
- With fewer than $$\frac{1}{\alpha}$$ paths the tail holds less than one path and the CED is the deepest
Maximum Drawdown of any path.
- Overlapping paths often share their Maximum Drawdown, so a cut at an interpolated quantile, as the Toolkit's
CDaR and historic CVaR make, would take or leave such ties on the last digit of the rounding.
- Without compounding the drawdowns are measured on the summed returns instead, as an absolute decline from
their peak.
- The formula shows the default window of 21 and alpha of 0.05.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^STOXX50E", "^N225", "^GSPC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_conditional_expected_drawdown(period="yearly", within_period=True)
```

Which returns:

|      |   ^STOXX50E |   ^N225 |   ^GSPC |   Benchmark |
|:-----|------------:|--------:|--------:|------------:|
| 2021 |     -0.0769 | -0.1009 | -0.0464 |     -0.0454 |
| 2022 |     -0.1575 | -0.1059 | -0.1269 |     -0.1263 |
| 2023 |     -0.0646 | -0.0886 | -0.066  |     -0.0651 |
| 2024 |     -0.0844 | -0.242  | -0.0799 |     -0.0792 |
| 2025 |     -0.1587 | -0.1812 | -0.1374 |     -0.1372 |

---

## get_drawdown_at_risk
Calculate the Drawdown at Risk (DaR) of an investment portfolio or asset's returns: how deep below its high the asset is in all but the worst $$\alpha$$ share of the periods.

The Drawdown at Risk (DaR) is the Value at Risk of the drawdown series: the depth below the running peak that the asset was at or beyond in only an alpha share of the periods (5% for the default alpha). Chekhlov, Uryasev and Zabarankin (2005) introduced it as a constraint for portfolio optimization: a fund manager whose clients leave after a deep drawdown cares about how often the portfolio is far below its high, not only about its volatility.

The formula for the Drawdown at Risk is as follows:

$$
\text{Wealth}_{t} = \prod_{s=1}^{t} (1 + \text{Return}_{s})
$$

$$
\text{Peak}_{t} = \max\left(\text{Peak}_{t-1}, \text{Wealth}_{t}\right)
$$

$$
\text{Drawdown}_{t} = \frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1
$$

$$
\text{DaR} = \text{Quantile}(\text{Drawdown}, \alpha)
$$

Where $$\text{Wealth}_{t}$$ is the value of 1 invested at the start, $$\text{Peak}_{t}$$ its running high, which starts at that 1, and $$\alpha$$ the share of the periods in the tail.

A more negative DaR means that, in the worst alpha share of the periods, the asset sits further below its high. Where the Maximum Drawdown rests on the single worst moment of the sample, the DaR describes how deep the drawdowns usually get in bad times, and the Conditional Drawdown at Risk averages the drawdowns beyond it. Compare the DaR with the Maximum Drawdown: the gap shows how far the single worst moment reaches beyond the depth the asset reaches in its bad periods.

**Also known as:** DaR, drawdown quantile.

**References:**

- paper | Chekhlov, A., Uryasev, S. and Zabarankin, M. (2005). "Drawdown Measure in Portfolio Optimization." International Journal of Theoretical and Applied Finance, 8(1), 13-58.
- library | Shares similar logic as Riskfolio-Lib's [DaR_Rel](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.DaR_Rel){:target="_blank"} (compounded)
- library | Shares similar logic as Riskfolio-Lib's [DaR_Abs](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.DaR_Abs){:target="_blank"} (uncompounded)
- library | Shares similar logic as skfolio's [drawdown_at_risk](https://skfolio.org/generated/skfolio.measures.drawdown_at_risk.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>alpha (float, optional):</u> The tail probability for the DaR calculation (e.g., 0.05 for the 95%
confidence level). Defaults to 0.05.
- <u>compound_returns (bool, optional):</u> Whether to compound the returns into the wealth path the drawdowns are
measured on, or to sum them (absolute drawdowns). Defaults to True.
- <u>within_period (bool, optional):</u> Whether to calculate the DaR within the specified period or for the
entire period. Thus whether to look at the DaR within a specific year (if period = 'yearly') or look at
the entirety of all years. Defaults to False. Note that this requires intraday data when period =
'daily', since a single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the DaR is
calculated over a rolling window of this many periods across the full return history instead
of per `period`, every window starting from a wealth of 1. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the DaR values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: DaR values, per ticker, or per period (or date) and ticker.

**Notes:**

- Riskfolio-Lib's `DaR_Rel` and `DaR_Abs` and skfolio's `drawdown_at_risk` take the order statistic at
$$\left\lceil \alpha \cdot n\right\rceil$$ of the sorted drawdowns instead of the interpolated quantile and report the drawdown
as a positive number; on three years of daily returns they differ by up to 1e-3.
- Every period counts towards the drawdown distribution, including those at a high (a drawdown of 0), the
quantile interpolates linearly, and Wealth starts at 1, so a decline from the start of the window counts.
- Without compounding the drawdowns are measured on the summed returns instead, as an absolute decline from their
peak ($$\text{Drawdown}_{t} = \text{Sum}_{t} - \max\left(0, \max\left(\text{Sum}_{s}\right)\right)$$, the inner maximum over $$s \leq t$$ and $$\text{Sum}_{t}$$ the sum of the
returns up to t).
- The result is a negative decimal (0 when the asset was at a high in more than $$1 - \alpha$$ of the periods).
- Related measures: `get_conditional_drawdown_at_risk`, `get_maximum_drawdown`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^STOXX50E", "^N225", "^GSPC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_drawdown_at_risk(period="yearly", within_period=True)
```

Which returns:

|      |   ^STOXX50E |   ^N225 |   ^GSPC |   Benchmark |
|:-----|------------:|--------:|--------:|------------:|
| 2021 |     -0.0527 | -0.0947 | -0.0385 |     -0.0375 |
| 2022 |     -0.2303 | -0.1148 | -0.2335 |     -0.2244 |
| 2023 |     -0.0821 | -0.0687 | -0.0715 |     -0.0693 |
| 2024 |     -0.07   | -0.1379 | -0.0445 |     -0.0433 |
| 2025 |     -0.077  | -0.1335 | -0.1164 |     -0.1122 |

---

## get_entropic_drawdown_at_risk
Calculate the Entropic Drawdown at Risk (EDaR) of an investment portfolio or asset's returns: the tightest entropic bound on the deep drawdowns, between the CDaR and the Maximum Drawdown.

The Entropic Drawdown at Risk (EDaR) is the historic Entropic Value at Risk of the drawdown series: the tightest bound on the drawdowns that follows from the Chernoff inequality. As a coherent risk measure it is the drawdown counterpart of the EVaR in Cajas' (2021) entropic portfolio optimization.

The formula for the Entropic Drawdown at Risk is as follows:

$$
\text{Wealth}_{t} = \prod_{s=1}^{t} (1 + \text{Return}_{s})
$$

$$
\text{Peak}_{t} = \max\left(\text{Peak}_{t-1}, \text{Wealth}_{t}\right)
$$

$$
\text{Drawdown}_{t} = \frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1
$$

$$
\text{EDaR} = -\min\left(z \cdot \ln\left(\frac{\operatorname{mean}\left(\exp\left(-\frac{\text{Drawdown}_{t}}{z}\right)\right)}{\alpha}\right)\right)
$$

Where $$\text{Wealth}_{t}$$ is the value of 1 invested at the start, $$\text{Peak}_{t}$$ its running high, which starts at that 1, $$\alpha$$ the share of the periods in the tail and the minimum (the infimum) runs over the risk aversion $$z > 0$$.

The EDaR is at least as severe as the Drawdown at Risk and the Conditional Drawdown at Risk at the same alpha and at most as severe as the Maximum Drawdown. It weighs the deepest drawdowns more than the CDaR does, without resting on the single worst moment as the Maximum Drawdown does.

**Also known as:** EDaR, entropic drawdown.

**References:**

- paper | Cajas, D. (2021). "Entropic Portfolio Optimization: a Disciplined Convex Programming Framework." SSRN Electronic Journal.
- paper | Ahmadi-Javid, A. (2012). "Entropic Value-at-Risk: A New Coherent Risk Measure." Journal of Optimization Theory and Applications, 155(3), 1105-1123.
- library | Referenced against skfolio's [edar](https://skfolio.org/generated/skfolio.measures.edar.html){:target="_blank"}
- library | Referenced against Riskfolio-Lib's [EDaR_Rel](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.EDaR_Rel){:target="_blank"} (compounded)
- library | Referenced against Riskfolio-Lib's [EDaR_Abs](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.EDaR_Abs){:target="_blank"} (uncompounded)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>alpha (float, optional):</u> The tail probability for the EDaR calculation (e.g., 0.05 for the 95%
confidence level). Defaults to 0.05.
- <u>compound_returns (bool, optional):</u> Whether to compound the returns into the wealth path the drawdowns are
measured on, or to sum them (absolute drawdowns). Defaults to True.
- <u>within_period (bool, optional):</u> Whether to calculate the EDaR within the specified period or for the
entire period. Thus whether to look at the EDaR within a specific year (if period = 'yearly') or look
at the entirety of all years. Defaults to False. Note that this requires intraday data when period =
'daily', since a single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the EDaR is
calculated over a rolling window of this many periods across the full return history instead
of per `period`, every window starting from a wealth of 1. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the EDaR values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: EDaR values, per ticker, or per period (or date) and ticker.

**Notes:**

- Equals Riskfolio-Lib's `EDaR_Rel` and `EDaR_Abs` and skfolio's edar, which report the drawdown as a
positive number.
- Every period counts towards the drawdown distribution, including those at a high (a drawdown of 0), and
Wealth starts at 1, so a decline from the start of the window counts.
- The bound is minimized over the risk aversion z numerically (on the logarithm of $$\frac{1}{z}$$, with scipy's
brentq).
- Without compounding the drawdowns are measured on the summed returns instead, as an absolute decline from their
peak ($$\text{Drawdown}_{t} = \text{Sum}_{t} - \max\left(0, \max\left(\text{Sum}_{s}\right)\right)$$, the inner maximum over $$s \leq t$$ and $$\text{Sum}_{t}$$ the sum of the
returns up to t).
- The result is a negative decimal, and the formula shows the default alpha of 0.05.
- Related measures: `get_entropic_value_at_risk`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^STOXX50E", "^N225", "^GSPC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_entropic_drawdown_at_risk(period="yearly", within_period=True)
```

Which returns:

|      |   ^STOXX50E |   ^N225 |   ^GSPC |   Benchmark |
|:-----|------------:|--------:|--------:|------------:|
| 2021 |     -0.0676 | -0.1046 | -0.0453 |     -0.0446 |
| 2022 |     -0.2426 | -0.1427 | -0.2474 |     -0.2382 |
| 2023 |     -0.0947 | -0.0864 | -0.0902 |     -0.0874 |
| 2024 |     -0.0911 | -0.2002 | -0.0702 |     -0.0695 |
| 2025 |     -0.1374 | -0.184  | -0.1606 |     -0.1592 |

---

## get_maximum_drawdown
Calculate the Maximum Drawdown (MDD) of an investment portfolio or asset's returns: the largest decline from a high to a low, the worst loss an investor who bought at the top would have seen.

The Maximum Drawdown (MDD) is the largest decline of an investment portfolio or asset from a high to a later low over a given time horizon, the worst loss an investor who bought at the top would have seen. It sums up the downside risk of an investment in one figure: a Maximum Drawdown of -0.35 means that at the worst point the investment stood 35% below its earlier high, and it would need a gain of about 54% to get back to it. To calculate it, follow the value of the investment over time and keep track of the highest value so far. The drawdown on each date is how far the value stands below that high, in percent, and the Maximum Drawdown is the deepest of them.

The formula for the Maximum Drawdown is as follows:

$$
\text{Wealth}_{t} = \prod_{s=1}^{t} (1 + \text{Return}_{s})
$$

$$
\text{Peak}_{t} = \max\left(\text{Peak}_{t-1}, \text{Wealth}_{t}\right)
$$

$$
\text{Drawdown}_{t} = \frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1
$$

$$
\text{Maximum Drawdown} = \min\left(\text{Drawdown}_{t}\right)
$$

Where $$\text{Wealth}_{t}$$ is the value of 1 invested at the start and $$\text{Peak}_{t}$$ its running high, which starts at that 1, so $$\text{Drawdown}_{t}$$ is the decline from the highest value so far.

The Maximum Drawdown is a single-path statistic: it depends entirely on the window chosen, so a figure over a window that includes a market crash and one over a window that starts after it are not comparable. It says how deep the worst fall was, not how long it lasted, so read it together with the drawdown duration and recovery time. It underlies return-to-risk ratios such as the Calmar ratio and the return over maximum drawdown (RoMaD), which divide the return by it.

**Also known as:** MDD, max drawdown, peak-to-trough decline.

**References:**

- paper | Magdon-Ismail, M. and Atiya, A.F. (2004). "Maximum Drawdown." Risk Magazine, 17(10), 99-102.
- paper | Chekhlov, A., Uryasev, S. and Zabarankin, M. (2005). "Drawdown Measure in Portfolio Optimization." International Journal of Theoretical and Applied Finance, 8(1), 13-58.
- library | Referenced against skfolio's [max_drawdown](https://skfolio.org/generated/skfolio.measures.max_drawdown.html){:target="_blank"}
- library | Referenced against Riskfolio-Lib's [MDD_Rel](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.MDD_Rel){:target="_blank"} (compounded)
- library | Referenced against Riskfolio-Lib's [MDD_Abs](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.MDD_Abs){:target="_blank"} (uncompounded)
- library | Shares similar logic as empyrical's [max_drawdown](https://github.com/quantopian/empyrical/blob/0.5.5/empyrical/stats.py#L352){:target="_blank"}
- library | Shares similar logic as empyrical's [roll_max_drawdown](https://github.com/quantopian/empyrical/blob/0.5.5/empyrical/stats.py#L405){:target="_blank"} (rolling)
- library | Shares similar logic as PerformanceAnalytics (R)'s [maxDrawdown](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/maxDrawdown.R#L44){:target="_blank"}
- library | Shares similar logic as quantstats' [max_drawdown](https://github.com/ranaroussi/quantstats/blob/v0.0.86/quantstats/stats.py#L2677){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the Maximum Drawdown within the specified period
or for the entire period. Thus whether to look at the Maximum Drawdown within a specific year
(if period = 'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Maximum Drawdown values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>compound_returns (bool, optional):</u> Whether to compound the returns into the wealth path the drawdowns are
measured on, or to sum them (absolute drawdowns). Defaults to True.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Maximum
Drawdown is calculated over a rolling window of this many periods across the full return history
instead of per `period` (e.g. the deepest decline of the last 252 days). At least 2. Defaults to None.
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

pd.Series: Maximum Drawdown values with time as the index.

**Notes:**

- Without `within_period`, the drawdown is measured on the returns of the chosen period, so the
yearly period only compares year-end values: it is 0 when every year in the range closed at a
new high, even if prices fell within a year. Use the daily period for the deepest decline, or
the within-period version for the deepest decline within each year.
- Equals empyrical's `max_drawdown` and `roll_max_drawdown`, Riskfolio-Lib's `MDD_Rel` and `MDD_Abs` and skfolio's
`max_drawdown`, which report the decline as a positive number.
- Wealth starts at 1, so a decline from the start of the window counts as well, and the result is a negative
decimal (0 when the value never fell below a previous high).
- Without compounding the drawdowns are measured on the summed returns instead, as an absolute decline from their
peak ($$\text{Drawdown}_{t} = \text{Sum}_{t} - \max\left(0, \max\left(\text{Sum}_{s}\right)\right)$$, the inner maximum over $$s \leq t$$ and $$\text{Sum}_{t}$$ the sum of the
returns up to t), which is the Maximum Drawdown of Chekhlov, Uryasev and Zabarankin (2005) and Riskfolio-Lib's
`MDD_Abs`.
- With rolling, every window starts from a wealth of 1 at its first return, so it is the deepest decline
within the trailing window.
- Related measures: `get_maximum_drawdown_duration`, `get_maximum_drawdown_recovery_time`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["META", "NFLX", "AMZN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_maximum_drawdown(period="yearly", within_period=True)
```

Which returns:

|      |    META |    NFLX |    AMZN |   Benchmark |
|:-----|--------:|--------:|--------:|------------:|
| 2021 | -0.1972 | -0.173  | -0.1456 |     -0.051  |
| 2022 | -0.7372 | -0.7237 | -0.5197 |     -0.245  |
| 2023 | -0.1298 | -0.2752 | -0.1965 |     -0.0999 |
| 2024 | -0.1842 | -0.1345 | -0.1949 |     -0.0841 |
| 2025 | -0.3416 | -0.3073 | -0.3088 |     -0.1877 |

---

## get_maximum_drawdown_duration
Calculate the Maximum Drawdown Duration of an investment portfolio or asset's returns: how many periods the largest drawdown took from its peak to its lowest point.

The Maximum Drawdown Duration is the number of periods between the peak and the lowest point of the largest drawdown. It shows how long the worst loss of value took to unfold, which the depth of the Maximum Drawdown alone does not tell: a fall of 30% within a week and one spread over two years ask different things of an investor and of a risk limit.

The formula for the Maximum Drawdown Duration is as follows:

$$
\text{Maximum Drawdown Duration} = t_{\text{Trough}} - t_{\text{Peak}}
$$

Where $$t_{\text{Trough}}$$ is the period of the lowest Drawdown, the bottom of the Maximum Drawdown, and $$t_{\text{Peak}}$$ the last period at or before it in which Wealth stood at the high that drawdown is measured from. When that high is the starting value of 1, $$t_{\text{Peak}}$$ is the period before the first return. Wealth is the value of 1 invested at the start, compounded with the returns, and the drawdown is its decline from its running high, as defined by Chekhlov, Uryasev and Zabarankin (2005). By default the drawdowns run over all daily returns in the date range, so the duration counts trading days; it can also be taken within each period or over a rolling window of the chosen period's returns.

A short duration with a deep drawdown points to a crash, a long one to a slow bear market or a strategy that bleeds. Read it with the Maximum Drawdown Recovery Time, the climb back from the bottom: together they give the full length of the worst episode, from the old high to the next one. An asset without any drawdown has a duration of zero.

The duration covers only the largest drawdown, chosen by depth, not by length: a second drawdown that is nearly as deep can last much longer and is the one an investor remembers, which the drawdown table and the drawdown statistics of the risk module show by listing every drawdown. Within one year the drawdown is measured only from the high of that year, which cuts a long bear market into pieces. The duration is a count of periods, so daily periods count trading days, and it moves in jumps: a new low a day later in a drawdown that has gone sideways for months adds those months to the duration at once. The average drawdown and the Conditional Drawdown at Risk summarize the depth of many drawdowns rather than the length of one.

**Also known as:** drawdown length.

**References:**

- paper | Chekhlov, A., Uryasev, S. and Zabarankin, M. (2005). "Drawdown Measure in Portfolio Optimization." International Journal of Theoretical and Applied Finance, 8(1), 13-58. [https://doi.org/10.1142/S0219024905002767](https://doi.org/10.1142/S0219024905002767){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [table.Drawdowns](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/table.Drawdowns.R#L54){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the duration within the specified period or
for the entire period. Thus whether to look at the duration within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int &#124; None, optional):</u> The rolling window size to use for the calculation. If set, the
Maximum Drawdown Duration is calculated over a rolling window of this many periods across the
full return history instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the duration values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Maximum Drawdown Duration values, in number of periods, with time as the index.

**Notes:**

- With rolling, period sets the frequency of the returns themselves and the duration is computed over a
rolling window of that many such returns, each window starting from a wealth of 1 at its first return.
- Related measures: `get_maximum_drawdown`, `get_maximum_drawdown_recovery_time`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "^HSI", "^FTSE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_maximum_drawdown_duration(period="yearly", within_period=True)
```

Which returns:

|      |   ^GSPC |   ^HSI |   ^FTSE |   Benchmark |
|:-----|--------:|-------:|--------:|------------:|
| 2021 |      22 |    217 |      15 |          22 |
| 2022 |     201 |    200 |     173 |         201 |
| 2023 |      64 |    225 |      98 |          64 |
| 2024 |      14 |     35 |      58 |          14 |
| 2025 |      34 |     13 |      27 |          34 |

---

## get_maximum_drawdown_recovery_time
Calculate the Maximum Drawdown Recovery Time of an investment portfolio or asset's returns: how many periods the asset took to climb back to its high after the bottom of its largest drawdown.

The Maximum Drawdown Recovery Time is the number of periods it takes for the cumulative return to climb back to its previous peak after the lowest point of the largest drawdown. Together with the Maximum Drawdown Duration it shows how long the worst drawdown lasted from start to finish, and so how long an investor who bought at the top had to wait to be even again, which the depth of the drawdown alone does not tell.

The formula for the Maximum Drawdown Recovery Time is as follows:

$$
\text{Maximum Drawdown Recovery Time} = t_{\text{Recovery}} - t_{\text{Trough}}
$$

Where $$t_{\text{Trough}}$$ is the period of the lowest Drawdown, the bottom of the Maximum Drawdown, and $$t_{\text{Recovery}}$$ the first period at or after it in which Wealth is back at or above the high that drawdown is measured from. Wealth is the value of 1 invested at the start, compounded with the returns, and the drawdown is its decline from its running high, as defined by Chekhlov, Uryasev and Zabarankin (2005). By default the drawdowns run over all daily returns in the date range, so the recovery time counts trading days; it can also be taken within each period or over a rolling window of the chosen period's returns.

A long recovery time means the asset took long to make up its largest loss. The arithmetic of losses makes recoveries slow: after a fall of 50% the asset has to double to be back at its high, so the deeper the drawdown, the longer the climb at the same pace. Compare the recovery time with the duration of the fall: an asset that falls fast and recovers slowly behaves differently from one that slides slowly and rebounds sharply, even with the same depth and the same total length.

When the asset has not yet recovered by the end of the sample, there is no recovery time and the value is left empty: a missing value means the worst drawdown is still open, not that it was short. Within one year it is measured only from the high of that year, so a drawdown that started the year before counts from a lower peak. The recovery time is a count of periods: daily periods count trading days, so a calendar figure needs a conversion, and different exchanges have different numbers of trading days. It concerns only the largest drawdown, which a second, nearly as deep but much longer drawdown can make misleading; the drawdown table and the drawdown statistics of the risk module list every drawdown with its depth and lengths.

**Also known as:** time to recovery, drawdown recovery.

**References:**

- paper | Chekhlov, A., Uryasev, S. and Zabarankin, M. (2005). "Drawdown Measure in Portfolio Optimization." International Journal of Theoretical and Applied Finance, 8(1), 13-58. [https://doi.org/10.1142/S0219024905002767](https://doi.org/10.1142/S0219024905002767){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [table.Drawdowns](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/table.Drawdowns.R#L54){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the recovery time within the specified period
or for the entire period. Thus whether to look at the recovery time within a specific year (if
period = 'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int &#124; None, optional):</u> The rolling window size to use for the calculation. If set, the
Recovery Time is calculated over a rolling window of this many periods across the full return
history instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the recovery time values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Maximum Drawdown Recovery Time values, in number of periods, with time as the index.

**Notes:**

- A drawdown that has not been recovered from within the selected period gives NaN.
- With rolling, period sets the frequency of the returns themselves and the recovery time is computed over a
rolling window of that many such returns, each window starting from a wealth of 1 at its first return.
- Related measures: `get_maximum_drawdown`, `get_maximum_drawdown_duration`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["TLT", "IEF", "HYG"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_maximum_drawdown_recovery_time(period="yearly", within_period=True)
```

Which returns:

|      |   TLT |   IEF |   HYG |   Benchmark |
|:-----|------:|------:|------:|------------:|
| 2021 |       |       |    19 |          12 |
| 2022 |       |       |       |             |
| 2023 |       |       |    98 |          23 |
| 2024 |       |       |    14 |          32 |
| 2025 |   100 |    49 |    23 |          54 |

---

## get_drawdown_series
Calculate the drawdown in every period: how far an asset stands below its highest value so far, or the gain it needs to get back there.

The drawdown series, also known as the underwater curve, shows how far an asset stands below its highest value so far in every period: the whole history of losses from a previous high instead of only the worst one. It is 0 at every new high and negative while the value is below one, so its lowest point is the Maximum Drawdown and the stretches below 0 are the drawdowns of the drawdown table.

Losses and gains are not symmetric: after a fall of 20% the asset needs a gain of 25% to be back at its high, after a fall of 50% a gain of 100%. The recovery version of the series shows that gain, the return needed from each period's value to get back to the running peak.

With the Deepest Since dates, every period below the peak also gets the last earlier date with a drawdown at least as deep, the familiar headline ("the deepest drawdown since April"), as the move significance of the Econometrics module gives the "largest since" date of a single move.

The formula for the drawdown series is as follows:

$$
\text{Wealth}_{t} = \prod_{s=1}^{t} (1 + \text{Return}_{s})
$$

$$
\text{Peak}_{t} = \max\left(\text{Peak}_{t-1}, \text{Wealth}_{t}\right)
$$

$$
\text{Drawdown}_{t} = \frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1
$$

$$
\text{Recovery Needed}_{t} = \frac{\text{Peak}_{t}}{\text{Wealth}_{t}} - 1
$$

Where $$\text{Wealth}_{t}$$ is the value of 1 invested at the start and $$\text{Peak}_{t}$$ its running high, which starts at that 1. The Recovery Needed equals $$-\frac{\text{Drawdown}_{t}}{1 + \text{Drawdown}_{t}}$$, and Deepest Since is, for $$\text{Drawdown}_{t} < 0$$, the last date $$s < t$$ with $$\text{Drawdown}_{s} \leq \text{Drawdown}_{t}$$.

A value of -0.30 means the asset stands 30% below its running high, and the recovery version gives the gain needed to get back, which is always larger than that decline. The series is 0 at each new high and never positive, so a flat stretch at 0 means the asset is at its high, not that it gained. The length of each stretch below 0 matters as much as its depth, since it is how long the holder waited, and a Deepest Since date far in the past means the current depth has not been matched since then.

**Also known as:** underwater curve, drawdown curve.

**References:**

- library | Shares similar logic as PerformanceAnalytics (R)'s [Drawdowns](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/Drawdowns.R#L3){:target="_blank"}
- library | Shares similar logic as quantstats' [to_drawdown_series](https://github.com/ranaroussi/quantstats/blob/v0.0.86/quantstats/stats.py#L2729){:target="_blank"}
- library | Shares similar logic as skfolio's [get_drawdowns](https://skfolio.org/generated/skfolio.measures.get_drawdowns.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>recovery (bool, optional):</u> Whether to return the gain needed to get back to the running peak
(Recovery Needed) instead of the drawdown. Defaults to False.
- <u>deepest_since (bool, optional):</u> Whether to add the Deepest Since date of every period below the
peak. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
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

pd.DataFrame: The drawdown per period as a negative decimal or, with recovery, the gain needed
as a positive decimal (0 at a new high), with time as the index. With deepest since, the
columns hold the measures (Drawdown or Recovery Needed, and Deepest Since, the date as text)
and the tickers.

**Notes:**

- Returns are total returns (Adj Close). Wealth starts at 1 at the first close of the window, so a decline
from the start of the window counts as well.
- Related measures: `get_maximum_drawdown`, `get_drawdown_table`, `get_move_significance`.
- Each ticker keeps its own history: a ticker that listed during the window starts at its first close
and is NaN before it.
- A longer period only compares the closes of each period, so a monthly period shows shallower
drawdowns than a daily one.
- Deepest Since is NaN at a high and when no earlier period in the data was as deep, which makes
the drawdown the deepest since the `start_date`. Choose an early `start_date` for a long history.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["META", "NFLX", "AMZN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_drawdown_series(period="quarterly")
```

Which returns:

| Date   |    META |    NFLX |    AMZN |   Benchmark |
|:-------|--------:|--------:|--------:|------------:|
| 2021Q1 |  0      |  0      |  0      |      0      |
| 2021Q2 |  0      |  0      |  0      |      0      |
| 2021Q3 | -0.0239 |  0      | -0.0451 |      0      |
| 2021Q4 | -0.0327 | -0.0129 | -0.0308 |      0      |
| 2022Q1 | -0.3605 | -0.3862 | -0.0524 |     -0.0461 |
| 2022Q2 | -0.5362 | -0.7134 | -0.3825 |     -0.1998 |
| 2022Q3 | -0.6098 | -0.6143 | -0.3431 |     -0.2392 |
| 2022Q4 | -0.6539 | -0.5168 | -0.5116 |     -0.1817 |
| 2023Q1 | -0.3904 | -0.4339 | -0.3995 |     -0.1207 |
| 2023Q2 | -0.1746 | -0.2782 | -0.2421 |     -0.0443 |
| 2023Q3 | -0.1365 | -0.3813 | -0.261  |     -0.0751 |
| 2023Q4 |  0      | -0.2021 | -0.1168 |      0      |
| 2024Q1 |  0      | -0.0048 |  0      |      0      |
| 2024Q2 |  0      |  0      |  0      |      0      |
| 2024Q3 |  0      |  0      | -0.0358 |      0      |
| 2024Q4 |  0      |  0      |  0      |      0      |
| 2025Q1 | -0.0148 |  0      | -0.1328 |     -0.0427 |
| 2025Q2 |  0      |  0      |  0      |      0      |
| 2025Q3 | -0.0043 | -0.1047 |  0      |      0      |
| 2025Q4 | -0.1043 | -0.2998 |  0      |      0      |

---

## get_drawdown_table
List the largest drawdowns of each asset with their peak, trough and recovery dates, depth and length: whether an asset has one bad episode or recurring ones, and how long they took to recover.

The drawdown table lists the largest drawdowns of an asset side by side, where the Maximum Drawdown gives only the single worst decline: when each started (the last high before it), when it bottomed out, when the asset was back at its high and how many periods each phase took. It shows whether an asset has one bad episode or recurring ones, and how long recoveries usually take, which a single figure hides.

The formula for the drawdown table is as follows:

$$
\text{Drawdown}_{t} = \frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1
$$

$$
\text{Recovery Needed} = -\frac{\text{Drawdown}}{1 + \text{Drawdown}}
$$

$$
\text{Recovery Ratio} = \frac{\text{To Recovery}}{\text{To Trough}}
$$

$$
\text{Recovery Return} = \frac{\text{Wealth}_{\text{Recovery}}}{\text{Wealth}_{\text{Trough}}} - 1
$$

Where $$\text{Drawdown}_{t}$$ is the drawdown series, with $$\text{Wealth}_{t}$$ the value of 1 invested at the start and $$\text{Peak}_{t}$$ its running high. A drawdown runs from the Peak (the last period at a high) to the Recovery (the first period back at that high), with its Trough at the lowest Drawdown in between. To Trough, To Recovery and Length are the number of periods from the Peak to the Trough, from the Trough to the Recovery and from the Peak to the Recovery (trading days for daily data). The Days measures count the calendar days between the same dates (the last day of each period for weekly or longer periods), and Length Years is Length Days in years of 365.25 days.

Calendar time compares assets on exchanges with other holidays, and reads as the time an investor waited. The Recovery Needed is the gain needed from the trough to be back at the peak, which is larger than the drawdown itself: a 50% fall needs a 100% gain. The Recovery Ratio compares the way back with the way down: above 1 the recovery took longer than the decline. The Recovery Return is the gain from the trough to the close of the recovery, which can be more than the Recovery Needed when that close lies above the old peak.

**Also known as:** worst drawdowns table, drawdown periods.

**References:**

- library | Shares similar logic as PerformanceAnalytics (R)'s [table.Drawdowns](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/table.Drawdowns.R#L54){:target="_blank"}
- library | Shares similar logic as quantstats' [drawdown_details](https://github.com/ranaroussi/quantstats/blob/v0.0.86/quantstats/stats.py#L3301){:target="_blank"}

**Args:**

- <u>top (int, optional):</u> The number of drawdowns per asset, deepest first. Defaults to 5.
- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per drawdown, indexed by ticker and rank, with the dates of the Peak, Trough
and Recovery, the Drawdown as a negative decimal, the gain needed from the trough back to the peak
(Recovery Needed) as a positive decimal, in periods the time from peak to trough
(To Trough), from trough to recovery (To Recovery) and from peak to recovery (Length), the
Recovery Ratio and the Recovery Return, the same in calendar days (To Trough (Days), To Recovery
(Days), Length (Days)) and Length (Years).

**Notes:**

- A drawdown that has not recovered by the end of the window has no Recovery, To Recovery, Length,
Recovery Ratio or Recovery Return, in periods or calendar time (NaN); `get_drawdown_statistics` gives
the state of that open drawdown. Its Recovery Needed is the gain from its trough; the gain
still needed from the latest value is the last Recovery Needed of `get_drawdown_series`.
- Each ticker keeps its own history: a ticker that listed during the window starts at its first close.
- The table depends on the window: a drawdown that started before the start date is measured from
the first close of the window.
- To Trough Days, To Recovery Days, Length Days and Length Years are the columns To Trough (Days), To Recovery
(Days), Length (Days) and Length (Years).
- Each drawdown is dated by its peak, valley and recovery, so it starts on the peak rather than on the first
period below it. The deepest drawdown matches `get_maximum_drawdown`, `get_maximum_drawdown_duration` (To Trough)
and `get_maximum_drawdown_recovery_time` (To Recovery).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["META", "NFLX"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_drawdown_table(top=3)
```

Which returns:

|           |   | Peak       | Trough     | Recovery   |   Drawdown |   Recovery Needed |   To Trough |   To Recovery |   Length |   Recovery Ratio |   Recovery Return |   To Trough (Days) |   To Recovery (Days) |   Length (Days) |   Length (Years) |
|:----------|:--|:-----------|:-----------|:-----------|-----------:|------------------:|------------:|--------------:|---------:|-----------------:|------------------:|-------------------:|---------------------:|----------------:|-----------------:|
| META      | 1 | 2021-09-07 | 2022-11-03 | 2024-01-19 |    -0.7674 |            3.2985 |         293 |           302 |      595 |           1.0307 |            3.3128 |                422 |                  442 |             864 |           2.3655 |
| META      | 2 | 2025-02-14 | 2025-04-21 | 2025-06-30 |    -0.3415 |            0.5186 |          44 |            48 |       92 |           1.0909 |            0.5241 |                 66 |                   70 |             136 |           0.3723 |
| META      | 3 | 2025-08-12 | 2025-11-20 | NaT        |    -0.2537 |            0.34   |          71 |               |          |                  |                   |                100 |                      |                 |                  |
| NFLX      | 1 | 2021-11-17 | 2022-05-11 | 2024-08-20 |    -0.7594 |            3.1569 |         120 |           571 |      691 |           4.7583 |            3.1977 |                175 |                  832 |            1007 |           2.757  |
| NFLX      | 2 | 2025-06-30 | 2025-12-10 | NaT        |    -0.3077 |            0.4444 |         114 |               |          |                  |                   |                163 |                      |                 |                  |
| NFLX      | 3 | 2025-02-14 | 2025-04-04 | 2025-04-24 |    -0.1915 |            0.2368 |          34 |            13 |       47 |           0.3824 |            0.2816 |                 49 |                   20 |              69 |           0.1889 |
| Benchmark | 1 | 2022-01-03 | 2022-10-12 | 2023-12-13 |    -0.245  |            0.3244 |         195 |           294 |      489 |           1.5077 |            0.3403 |                282 |                  427 |             709 |           1.9411 |
| Benchmark | 2 | 2025-02-19 | 2025-04-08 | 2025-06-26 |    -0.1876 |            0.2308 |          34 |            54 |       88 |           1.5882 |            0.2361 |                 48 |                   79 |             127 |           0.3477 |
| Benchmark | 3 | 2024-07-16 | 2024-08-05 | 2024-09-19 |    -0.0841 |            0.0918 |          14 |            32 |       46 |           2.2857 |            0.1036 |                 20 |                   45 |              65 |           0.178  |

---

## get_drawdown_statistics
Summarize the drawdowns of each asset: how many there were, how deep they were on average, how much their depth varied, how long they took to reach the bottom and to recover, how much of the time the asset spent below its high and where the drawdown that is still open stands.

The drawdown statistics summarize all drawdowns of an asset, where the drawdown table lists the largest ones one by one. Bacon (2008) uses such averages to describe the drawdown risk of a fund: a manager with many shallow drawdowns that recover quickly and one with a few deep, long ones can have the same Maximum Drawdown.

The Coverage is the share of the periods spent below the running high, and the Active measures describe the drawdown the asset is in at the end of the window: how deep it is, how long ago the high was and the bottom was, and how much of the decline has been made good.

The formula for the drawdown statistics is as follows:

$$
\text{Drawdown}_{t} = \frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1
$$

$$
\text{Average Drawdown} = \frac{\sum_{j=1}^{d} \text{Depth}_{j}}{d}
$$

$$
\text{Drawdown Deviation} = \sqrt{\frac{\sum_{j=1}^{d} \text{Depth}_{j}^{2}}{n}}
$$

$$
\text{Average Recovery Ratio} = \frac{\sum_{j=1}^{R} \frac{t_{\text{Recovery},j} - t_{\text{Trough},j}}{t_{\text{Trough},j} - t_{\text{Peak},j}}}{R}
$$

$$
\text{Average Recovery Return} = \frac{\sum_{j=1}^{R} \left(\frac{\text{Wealth}_{\text{Recovery},j}}{\text{Wealth}_{\text{Trough},j}} - 1\right)}{R}
$$

$$
\text{Active Recovery Return} = \frac{1 + \text{Drawdown}_{T}}{1 + \text{Drawdown}_{\text{Trough}}} - 1
$$

$$
\text{Active Recovery} = 1 - \frac{\text{Drawdown}_{T}}{\text{Drawdown}_{\text{Trough}}}
$$

Where $$\text{Drawdown}_{t}$$ is the drawdown series, with $$\text{Wealth}_{t}$$ the value of 1 invested at the start and $$\text{Peak}_{t}$$ its running high, $$\text{Depth}_{j}$$ the depth (the lowest Drawdown) of the j-th of the d drawdowns, with $$t_{\text{Peak},j}$$, $$t_{\text{Trough},j}$$ and $$t_{\text{Recovery},j}$$ its periods, n the number of returns and T the last period. The sums over $$j = 1$$, ..., R run over the R drawdowns that recovered before the end of the window, and $$\text{Drawdown}_{\text{Trough}}$$ is the lowest Drawdown since the last period at the high. The Average To Trough is the average number of periods from the Peak to the Trough over all d drawdowns, and the Average To Recovery and the Average Length the average number of periods from the Trough and from the Peak to the Recovery over the R recovered ones. The Coverage counts the periods with $$\text{Drawdown}_{t} < 0$$ as a share of n, and the Active Duration and the Active Recovery Duration count the periods from the last high and from the lowest Drawdown since to the last period.

The Active Drawdown is the drawdown of the last period, $$\text{Drawdown}_{T}$$. The Active Recovery is the share of the decline from the peak to the trough that has been made good (0 at the trough, 1 back at the peak).

A more negative Average Drawdown means the declines were deeper on average. The Drawdown Deviation is the root mean square of the depths over all periods, so it grows when declines are frequent or deep rather than measuring how much they vary. Read the Coverage with them: a low Coverage with deep drawdowns means rare but severe episodes, while a high Coverage means the asset spends much of its time below its high. The Average Recovery Ratio compares the time to recover with the time to fall, so a value above one means recoveries took longer than the decline. Recovery figures cover only the episodes that recovered, so set them beside each other only over the same window.

**Also known as:** drawdown summary.

**References:**

- paper | Bacon, C.R. (2008). "Practical Portfolio Performance Measurement and Attribution." John Wiley & Sons, 2nd edition.
- library | Shares similar logic as PerformanceAnalytics (R)'s [AverageDrawdown](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/maxDrawdown.R#L178){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [DrawdownDeviation](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/maxDrawdown.R#L147){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [AverageRecovery](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/maxDrawdown.R#L212){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [AverageLength](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/maxDrawdown.R#L240){:target="_blank"}
- library | Shares similar logic as ffn's [PerformanceStats.avg_drawdown](https://github.com/pmorissette/ffn/blob/v1.4.1/ffn/core.py#L377){:target="_blank"}
- library | Shares similar logic as vectorbt's [Drawdowns.active_drawdown](https://github.com/polakowo/vectorbt/blob/v1.2.1/vectorbt/generic/drawdowns.py#L407){:target="_blank"}
- library | Shares similar logic as vectorbt's [Drawdowns.recovery_duration_ratio](https://github.com/polakowo/vectorbt/blob/v1.2.1/vectorbt/generic/drawdowns.py#L392){:target="_blank"}
- library | Shares similar logic as vectorbt's [Drawdowns.recovery_return](https://github.com/polakowo/vectorbt/blob/v1.2.1/vectorbt/generic/drawdowns.py#L328){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per ticker with the number of Drawdowns, the Average Drawdown, the Drawdown
Deviation, the Average To Trough, Average To Recovery and Average Length in periods, the
Average Length (Days) in calendar days, the Average Recovery Ratio and Average Recovery Return,
the Coverage and the Active Drawdown, Active Duration, Active Recovery Duration (in periods),
Active Recovery Return and Active Recovery.

**Notes:**

- Each ticker keeps its own history: a ticker that listed during the window starts at its first close.
- The Average Drawdown and Drawdown Deviation agree with PerformanceAnalytics' AverageDrawdown and
DrawdownDeviation (which report the average as a positive number), and the Average Drawdown equals
ffn's `avg_drawdown`. A drawdown that has not recovered by the end of the window has no recovery, so it
is left out of the Average To Recovery, Average Length and the recovery averages; PerformanceAnalytics'
AverageRecovery and AverageLength count it as recovered one period after the end. ffn's `avg_drawdown_days`
counts calendar days from the first day below the peak, Average Length (Days) from the peak itself.
- The Coverage, the Active measures and the recovery averages equal vectorbt's Drawdowns measures of the
same names on the wealth path (the recovery averages over its recovered drawdowns).
- At a high there is no open drawdown: the Active Drawdown and Active Duration are 0 and the other
Active measures NaN.
- The lengths count periods (trading days for daily data) and Average Length (Days) the calendar days from
peak to recovery. Average Drawdown is negative, Drawdown Deviation positive.
- Related measures: `get_drawdown_table`, `get_drawdown_series`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["META", "NFLX"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_drawdown_statistics().T
```

Which returns:

|                          |    META |     NFLX |   Benchmark |
|:-------------------------|--------:|---------:|------------:|
| Drawdowns                | 39      |  30      |     87      |
| Average Drawdown         | -0.072  |  -0.0735 |     -0.0174 |
| Drawdown Deviation       |  0.0267 |   0.0249 |      0.0101 |
| Average To Trough        | 15.5641 |  15      |      5.977  |
| Average To Recovery      | 15.3684 |  25.931  |      7.3372 |
| Average Length           | 29.4737 |  37.5172 |     13.3372 |
| Average Length (Days)    | 42.7895 |  54.7241 |     19.3605 |
| Average Recovery Ratio   |  1.4327 |   1.3625 |      1.1949 |
| Average Recovery Return  |  0.1628 |   0.1717 |      0.0225 |
| Coverage                 |  0.941  |   0.9466 |      0.8493 |
| Active Drawdown          | -0.1632 |  -0.2998 |     -0.0123 |
| Active Duration          | 98      | 128      |      4      |
| Active Recovery Duration | 27      |  14      |      0      |
| Active Recovery Return   |  0.1213 |   0.0113 |      0      |
| Active Recovery          |  0.3568 |   0.0255 |      0      |

---

## get_ulcer_index
Calculate the Ulcer Index of an investment portfolio or asset's returns: how deep and how long its drawdowns are, the root mean square of the declines from a recent high.

The Ulcer Index, developed by Peter Martin in the 1980s, measures the downside risk of an investment portfolio or asset as the root mean square of its declines from a recent high. It differs from traditional volatility measures like the standard deviation or variance because it focuses on the depth and duration of drawdowns rather than the dispersion of returns.

The formula for the Ulcer Index is as follows:

$$
\text{Ulcer Index} = \sqrt{\frac{\sum_{t=1}^{n} \left(\frac{\text{Wealth}_{t} - \text{Highest High}_{t}}{\text{Highest High}_{t}}\right)^{2}}{n}}
$$

Where $$\text{Wealth}_{t}$$ compounds the daily returns within each period from a starting value of 1, $$\text{Highest High}_{t}$$ is the highest Wealth over the trailing window of observations (the starting value of 1 included while fewer are available) and n is the number of daily returns in the period.

The Ulcer Index punishes both the depth and the length of drawdowns, so an asset that falls 10% and stays there for months scores worse than one that drops 10% and recovers within a week, which a volatility figure would not show. It is the risk measure behind the Martin ratio (excess return divided by the Ulcer Index) and is read best relative to peers over the same window, since the default 14-period lookback gives lower values than a since-inception high-water mark.

**Also known as:** UI, Martin's ulcer index.

**References:**

- paper | Martin, P.G. and McCann, B.B. (1989). "The Investor's Guide to Fidelity Funds." John Wiley & Sons.
- library | Referenced against Riskfolio-Lib's [UCI_Rel](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.UCI_Rel){:target="_blank"} (compounded, no window)
- library | Referenced against Riskfolio-Lib's [UCI_Abs](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.UCI_Abs){:target="_blank"} (uncompounded, no window)
- library | Shares similar logic as PerformanceAnalytics (R)'s [UlcerIndex](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/UlcerIndex.R#L31){:target="_blank"}
- library | Shares similar logic as quantstats' [ulcer_index](https://github.com/ranaroussi/quantstats/blob/v0.0.86/quantstats/stats.py#L1829){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "quarterly" for a
quarterly Toolkit, otherwise "yearly".
- <u>rolling (int &#124; None, optional):</u> The rolling window size to use for the calculation. If set, the
Ulcer Index is calculated over a rolling window of this many periods across the full return
history instead of per `period`. At least 2. Defaults to None.
- <u>window (int &#124; None, optional):</u> The trailing lookback window used as the high-water
mark reference for each day's drawdown. Pass None for an expanding
(since-inception) high-water mark instead -- Martin's "Highest High"; a fixed
int window is the common trailing-high variant (e.g. a 14-day trailing high).
Defaults to 14.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the UI values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>compound_returns (bool, optional):</u> Whether to compound the returns into the wealth path the drawdowns
are measured on, or to sum them (absolute drawdowns). Defaults to True.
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

pd.Series: UI values with time as the index.

**Notes:**

- Martin measures every drawdown from the highest value so far (no window); the default trailing 14-period
high is the variant StockCharts popularised. While fewer than window observations are available, the high is
taken over the observations so far, so periods shorter than the window still have a value.
- The result is a decimal (0.05 is a root mean squared drawdown of 5%), where Martin quotes percentages.
- Martin averages the squared drawdowns over the n observations; quantstats' `ulcer_index` divides by n - 1, which
gives a slightly larger value.
- Without compounding the drawdowns are the absolute declines of 1 plus the summed returns from their high,
$$\text{Wealth}_{t} - \text{Highest High}_{t}$$, with $$\text{Wealth}_{t}$$ 1 plus the sum of the returns up to t, instead of the relative
ones.
- With rolling, period sets the frequency of the returns themselves and the index is computed over a rolling
window of that many such returns, each window starting from a wealth of 1 at its first return. The drawdowns
are still measured from the high of the last window returns within it.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BA", "AIR.PA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_ulcer_index()
```

Which returns:

|      |     BA |   AIR.PA |   Benchmark |
|:-----|-------:|---------:|------------:|
| 2021 | 0.0564 |   0.041  |      0.0131 |
| 2022 | 0.0917 |   0.0606 |      0.0481 |
| 2023 | 0.0442 |   0.0289 |      0.0198 |
| 2024 | 0.0696 |   0.0426 |      0.0164 |
| 2025 | 0.0642 |   0.0503 |      0.027  |

---

## get_pain_index
Calculate the Pain Index of an investment portfolio or asset's returns: the average depth below its high over every day of a period, the area under water per day.

The Pain Index, developed by Zephyr Associates and described by Bacon (2013), measures the downside risk of an investment portfolio or asset as the average depth of its drawdowns over every day of a period, the days at a new high counting as a drawdown of 0: the area under water per day.

The formula for the Pain Index is as follows:

$$
\text{Wealth}_{t} = \prod_{s=1}^{t} (1 + \text{Return}_{s})
$$

$$
\text{Peak}_{t} = \max\left(\text{Peak}_{t-1}, \text{Wealth}_{t}\right)
$$

$$
\text{Drawdown}_{t} = \frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1
$$

$$
\text{Pain Index} = \frac{\sum_{t=1}^{n} \left\lvert \text{Drawdown}_{t}\right\rvert}{n}
$$

Where $$\text{Wealth}_{t}$$ compounds the daily returns within each period from a starting value of 1, so a loss on the first day of the period is a drawdown as well, $$\text{Peak}_{t}$$ is the highest wealth since the start of the period, starting at 1, and n is the number of daily returns in the period.

Like the Ulcer Index it grows with both the depth and the duration of the drawdowns, so an asset that falls 10% and stays there for months scores worse than one that drops 10% and recovers within a week. Where the Ulcer Index takes the root mean square of the drawdowns, which makes the deepest ones dominate, the Pain Index takes their plain average: the area under water divided by the number of days. It is the risk measure behind the Pain Ratio (excess return divided by the Pain Index).

**Also known as:** Zephyr Pain Index.

**References:**

- paper | Bacon, C.R. (2013). "Practical Risk-Adjusted Performance Measurement." John Wiley & Sons, chapter 5 (the Pain Index of Zephyr Associates).
- library | Shares similar logic as PerformanceAnalytics (R)'s [PainIndex](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/PainIndex.R#L38){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "quarterly" for a
quarterly Toolkit, otherwise "yearly".
- <u>rolling (int &#124; None, optional):</u> The rolling window size to use for the calculation. If set, the
Pain Index is calculated over a rolling window of this many periods across the full return
history instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Pain Index values over time. Defaults
to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame: Pain Index values with the periods as index and the tickers as columns.

**Notes:**

- The method retrieves the daily returns within each `period` and calculates the Pain Index for each
asset in the Toolkit instance.
- The result is a positive decimal (0.05 is an average drawdown of 5%).
- Each ticker is measured over its own trading days, and the days before its first or after its last return
(a later listing, a delisting) are no observations of it.
- With rolling, period sets the frequency of the returns themselves and the index is computed over a rolling
window of that many such returns, each window starting from a wealth of 1 at its first return.
- Related measures: `get_ulcer_index`, `toolkit.performance.get_pain_ratio`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BA", "AIR.PA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_pain_index()
```

Which returns:

|      |     BA |   AIR.PA |   Benchmark |
|:-----|-------:|---------:|------------:|
| 2021 | 0.1321 |   0.0404 |      0.009  |
| 2022 | 0.2629 |   0.1135 |      0.139  |
| 2023 | 0.0702 |   0.031  |      0.0223 |
| 2024 | 0.3182 |   0.1124 |      0.0113 |
| 2025 | 0.0715 |   0.0422 |      0.0278 |

---

## get_average_drawdown
Calculate the Average Drawdown of an investment portfolio or asset's returns: how deep a typical setback is, or how far below its high the asset typically was.

The Average Drawdown has two common definitions. Bacon (2008) averages the depth of the drawdown episodes: every decline from a high until the asset is back at it counts once, with its deepest point. Chekhlov, Uryasev and Zabarankin (2005) average the drawdown of every period instead, the periods at a high counting as 0, which weighs a drawdown by how long it lasted. The Pain Index is this observation average of the daily drawdowns within each year (or quarter), as a positive number.

The formula for the episode average, the default, is as follows:

$$
\text{Wealth}_{t} = \prod_{s=1}^{t} (1 + \text{Return}_{s})
$$

$$
\text{Peak}_{t} = \max\left(\text{Peak}_{t-1}, \text{Wealth}_{t}\right)
$$

$$
\text{Drawdown}_{t} = \frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1
$$

$$
\text{Average Drawdown} = \frac{\sum_{j=1}^{d} \text{Trough}_{j}}{d}
$$

Where $$\text{Wealth}_{t}$$ is the value of 1 invested at the start, $$\text{Peak}_{t}$$ its running high, which starts at that 1, and $$\text{Trough}_{j}$$ the lowest Drawdown of the j-th of the d episodes below a high (one that has not recovered by the end of the window included).

The formula for the observation average is as follows:

$$
\text{Average Drawdown} = \frac{\sum_{t=1}^{n} \text{Drawdown}_{t}}{n}
$$

Where n is the number of returns.

The average below the high leaves the periods at a high out of the observation average:

$$
\text{Average Drawdown} = \frac{\sum_{t=1}^{n} \text{Drawdown}_{t}}{m}
$$

Where m is the number of periods with a Drawdown below 0.

The episode average says how deep a typical setback is, the period average how far below its high the asset typically was. Both are less dominated by a single crash than the Maximum Drawdown.

**Also known as:** ADD, average drawdown depth, mean drawdown.

**References:**

- paper | Bacon, C.R. (2008). "Practical Portfolio Performance Measurement and Attribution." John Wiley & Sons, 2nd edition.
- paper | Chekhlov, A., Uryasev, S. and Zabarankin, M. (2005). "Drawdown Measure in Portfolio Optimization." International Journal of Theoretical and Applied Finance, 8(1), 13-58.
- library | Referenced against skfolio's [average_drawdown](https://skfolio.org/generated/skfolio.measures.average_drawdown.html){:target="_blank"} (observation)
- library | Referenced against Riskfolio-Lib's [ADD_Rel](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.ADD_Rel){:target="_blank"} (observation, compounded)
- library | Referenced against Riskfolio-Lib's [ADD_Abs](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.ADD_Abs){:target="_blank"} (observation, uncompounded)
- library | Shares similar logic as PerformanceAnalytics (R)'s [AverageDrawdown](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/maxDrawdown.R#L178){:target="_blank"} (episode)
- library | Shares similar logic as ffn's [PerformanceStats.avg_drawdown](https://github.com/pmorissette/ffn/blob/v1.4.1/ffn/core.py#L377){:target="_blank"} (episode)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>method (str, optional):</u> The average. Options are: "episode" (the average depth of the drawdown
episodes), "observation" (the average drawdown of every period), "below_peak" (the average drawdown of
the periods below a high). Defaults to "episode".
- <u>compound_returns (bool, optional):</u> Whether to compound the returns into the wealth path the drawdowns are
measured on, or to sum them (absolute drawdowns). Defaults to True.
- <u>within_period (bool, optional):</u> Whether to calculate the Average Drawdown within the specified period
or for the entire period. Thus whether to look at the Average Drawdown within a specific year (if
period = 'yearly') or look at the entirety of all years. Defaults to False. Note that this requires
intraday data when period = 'daily', since a single day only nests observations when intraday data
was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Average
Drawdown is calculated over a rolling window of this many periods across the full return history
instead of per `period`, every window starting from a wealth of 1. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Average Drawdown values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: Average Drawdown values, per ticker, or per period (or date) and ticker.

**Notes:**

- The episode average agrees with PerformanceAnalytics' AverageDrawdown and ffn's `avg_drawdown`, the
observation average with Riskfolio-Lib's `ADD_Rel` and `ADD_Abs` and skfolio's `average_drawdown`;
PerformanceAnalytics and the Python libraries other than ffn report the drawdown as a positive number.
PerformanceAnalytics' arithmetic version divides the decline of 1 + the summed returns by its peak, where the uncompounded drawdown here
(and in Riskfolio-Lib and skfolio) takes the absolute decline.
- The Sterling Ratio of `toolkit.performance` averages the depths of the 3 deepest episodes only (Bacon's
Average Largest Drawdown); with at least as many as there are episodes it is the episode average.
- Wealth starts at 1, so a decline from the start of the window counts.
- Without compounding the drawdowns are measured on the summed returns instead, as an absolute decline from their
peak ($$\text{Drawdown}_{t} = \text{Sum}_{t} - \max\left(0, \max\left(\text{Sum}_{s}\right)\right)$$, the inner maximum over $$s \leq t$$ and $$\text{Sum}_{t}$$ the sum of the
returns up to t).
- The result is a negative decimal (0 when the value never fell below a previous high).
- Related measures: `get_pain_index`, `get_maximum_drawdown`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["TSLA", "GM", "F"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_average_drawdown(period="yearly", within_period=True)
```

Which returns:

|      |    TSLA |      GM |       F |   Benchmark |
|:-----|--------:|--------:|--------:|------------:|
| 2021 | -0.1491 | -0.0916 | -0.0589 |     -0.0128 |
| 2022 | -0.7272 | -0.5304 | -0.2025 |     -0.245  |
| 2023 | -0.1077 | -0.0943 | -0.13   |     -0.0164 |
| 2024 | -0.1443 | -0.0581 | -0.0914 |     -0.0129 |
| 2025 | -0.1155 | -0.0296 | -0.0561 |     -0.0195 |

---

## get_amihud_illiquidity
Calculate the Amihud (2002) Illiquidity ratio per asset: how much the price moves per dollar traded, high for an illiquid asset.

The Amihud (2002) Illiquidity ratio measures the average price impact of trading: how much the price moves per dollar of trading volume. A high value means that even a small amount of trading moves the price a lot (the asset is illiquid), while a low value means the asset can absorb a large amount of trading with little price impact (the asset is liquid).

The formula for the Amihud Illiquidity ratio is as follows:

$$
\text{Amihud Illiquidity} = \operatorname{mean}\left(\frac{\left\lvert \text{Return}_{t}\right\rvert}{\text{Close}_{t} \cdot \text{Volume}_{t}}\right) \cdot \texttt{scale}
$$

Where $$\text{Return}_{t}$$, $$\text{Close}_{t}$$ and $$\text{Volume}_{t}$$ are the return, closing price and volume of period t, the mean runs over the periods of the chosen frequency and scale is a constant that makes the small ratios readable.

Brennan, Huh and Subrahmanyam (2013) split the ratio into the days the price rose and those it fell, and find that only the illiquidity of the down days is priced: investors pay for the ability to sell without moving the price. The up and down ratios take the mean over the returns above and below zero only.

The Amihud ratio is mainly a cross-sectional measure: it ranks stocks by how much a given dollar volume moves the price and is used as a liquidity factor in asset pricing. Its level depends on the scale, the frequency and the price level of the market, so compare stocks within the same market and period.

**Also known as:** Amihud illiquidity ratio, ILLIQ, price impact ratio.

**References:**

- paper | Amihud, Y. (2002). "Illiquidity and Stock Returns: Cross-Section and Time-Series Effects." Journal of Financial Markets, 5(1), 31-56.
- paper | Brennan, M. J., Huh, S.-W. and Subrahmanyam, A. (2013). "An Analysis of the Amihud Illiquidity Premium." The Review of Asset Pricing Studies, 3(1), 133-176.

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the ratio within the specified period or
for the entire period. Defaults to False. Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int &#124; None, optional):</u> The rolling window size to use for the calculation. If set, the
Amihud Illiquidity is calculated over a rolling window of this many periods across the full
return history instead of per `period`. At least 2. Defaults to None.
- <u>method (str, optional):</u> The returns the mean runs over. Options are: "all" (every return), "up"
(the returns above zero), "down" (the returns below zero). With `rolling`, the window counts
the returns of that direction. Defaults to "all".
- <u>scale (float, optional):</u> A multiplier applied to the resulting ratio purely for readability: the
price move per `scale` dollars of volume. Defaults to 1,000,000,000 (per billion dollars).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Amihud Illiquidity values over
time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Amihud Illiquidity values with time as the index.

**Notes:**

- With `within_period`, the mean runs over the days within each period, and periods without dollar volume are
skipped. The formula shows the default scale of 1,000,000,000.
- With rolling, period sets the frequency of the returns themselves and the ratio is computed over a rolling
window of that many such returns: the average over the window of each return's size per dollar traded.

- The scale sets the dollar volume the price move is measured per. Amihud (2002) uses 1,000,000, the move
per million dollars of volume; the default of 1,000,000,000 gives the move per billion dollars, so that large
caps, which trade so much dollar volume relative to their typical daily price move, do not round to 0.0 at the
default precision. It is the same scale as `get_price_impact` with the Amihud method.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SNAP", "ETSY", "LYFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_amihud_illiquidity()
```

Which returns:

|           |   Value |
|:----------|--------:|
| SNAP      |  0.0634 |
| ETSY      |  0.0768 |
| LYFT      |  0.1277 |
| Benchmark |  0.0002 |

---

## get_price_impact
Calculate the price impact of trading per asset and period: how much the price moves per unit traded, with Kyle's, Amihud's or Hasbrouck's lambda as the regression slopes of López de Prado (2018, chapter 19.4) or with the Roll Impact (section 19.3.2).

Price impact is the move of the price that trading itself causes: buying pushes the price up and selling pushes it down, and the less liquid the market, the larger the move per unit traded. It is the side of liquidity that matters for larger orders, beyond the bid-ask spread a small order pays, and market microstructure theory explains it, from the model of Kyle (1985) onwards, as the protection of market makers against better-informed traders. Without trade and quote data the impact is estimated from daily prices and volume: most measures relate the size of the daily price moves to the amount traded on those days, over the days within a period.

The measures are mostly used to compare assets and periods: a rising price impact is a market that has become thinner. Their level depends on the size of the asset and the amount it trades, so compare assets of a similar size or look at the changes over time.

The Kyle Lambda is the price impact of the model of Kyle (1985), in which market makers cannot tell informed from uninformed orders and move the price by $$\lambda$$ per share of net order flow, so $$\lambda$$ measures the depth of the market. López de Prado (2018, section 19.4.1) estimates it from bars, signing the volume with the tick rule.

The formula for the Kyle Lambda starts from the sign $$b_{t}$$ of each day t, which the tick rule takes from the change of the close $$\Delta P_{t}$$: a rise is buying and a fall selling, and a day without a change keeps the sign of the day before:

$$
b_{t} = \operatorname{sign}\left(\Delta P_{t}\right) \quad \text{if } \Delta P_{t} \neq 0
$$

$$
b_{t} = b_{t-1} \quad \text{if } \Delta P_{t} = 0
$$

The price change of a day is regressed without an intercept on its volume $$V_{t}$$ signed with $$b_{t}$$, with $$\epsilon_{t}$$ the error of the day:

$$
\Delta P_{t} = \lambda \cdot b_{t} \cdot V_{t} + \epsilon_{t}
$$

The Kyle Lambda is the least squares slope of that regression over the n days within the period:

$$
\text{Kyle Lambda} = \frac{\sum_{t=1}^{n} \Delta P_{t} \cdot b_{t} \cdot V_{t}}{\sum_{t=1}^{n} (b_{t} \cdot V_{t})^{2}}
$$

A high Kyle Lambda is an illiquid asset, in which net buying moves the price a lot. It is in price units per share, so it is larger for a stock with a high price and few shares and compares assets best through its changes over time.

The Amihud Lambda is the regression form of the illiquidity ratio of Amihud (2002), the absolute return per dollar traded, as López de Prado (2018, section 19.4.2) estimates it. Where the ratio averages the daily ratios, the regression weighs the days by their dollar volume, so a quiet day with a large move does not dominate it.

The formula for the Amihud Lambda regresses, without an intercept, the absolute log return $$\left\lvert r_{t}\right\rvert$$ of each day t on its dollar volume $$\text{DV}_{t}$$, the close times the volume, with $$\epsilon_{t}$$ the error of the day:

$$
\left\lvert r_{t}\right\rvert = \lambda \cdot \text{DV}_{t} + \epsilon_{t}
$$

The Amihud Lambda is the least squares slope of that regression over the n days within the period:

$$
\text{Amihud Lambda} = \frac{\sum_{t=1}^{n} \left\lvert r_{t}\right\rvert \cdot \text{DV}_{t}}{\sum_{t=1}^{n} \text{DV}_{t}^{2}}
$$

A high Amihud Lambda is an illiquid asset, whose price moves a lot per dollar traded. Unlike the Kyle Lambda it ignores the direction of the trading and is a return per dollar, so it compares assets with different prices.

The Hasbrouck Lambda is the price impact that Hasbrouck (2009) estimates from daily data, with the impact growing with the square root of the dollar volume, as the impact of an order grows less than proportionally with its size. López de Prado (2018, section 19.4.3) estimates it from bars with the tick rule.

The formula for the Hasbrouck Lambda starts from the sign $$b_{t}$$ of each day t, which the tick rule takes from its log return $$r_{t}$$: a rise is buying and a fall selling, and a day without a change keeps the sign of the day before:

$$
b_{t} = \operatorname{sign}\left(r_{t}\right) \quad \text{if } r_{t} \neq 0
$$

$$
b_{t} = b_{t-1} \quad \text{if } r_{t} = 0
$$

The log return of a day is regressed without an intercept on the square root of its dollar volume $$\text{DV}_{t}$$ (the close times the volume), signed with $$b_{t}$$, with $$\epsilon_{t}$$ the error of the day:

$$
r_{t} = \lambda \cdot b_{t} \cdot \sqrt{\text{DV}_{t}} + \epsilon_{t}
$$

The Hasbrouck Lambda is the least squares slope of that regression over the n days within the period:

$$
\text{Hasbrouck Lambda} = \frac{\sum_{t=1}^{n} r_{t} \cdot b_{t} \cdot \sqrt{\text{DV}_{t}}}{\sum_{t=1}^{n} \text{DV}_{t}}
$$

A high Hasbrouck Lambda is an illiquid asset. The square root makes it less sensitive than the Amihud Lambda to the days with the largest volume.

The Roll Impact divides the bid-ask spread of Roll (1984) by the dollar volume, as López de Prado (2018, section 19.3.2) proposes: the spread paid per dollar traded, which relates the cost of trading an asset to how much of it trades.

The formula for the Roll Impact starts from the Roll spread, which backs out the spread from the negative autocovariance that the bounce between the bid and the ask causes in the changes of the close $$\Delta P_{t}$$, with cov the sample autocovariance (with $$n - 1$$ in the denominator) of consecutive changes within the period:

$$
\text{Roll Spread} = 2 \cdot \sqrt{-\operatorname{cov}\left(\Delta P_{t}, \Delta P_{t-1}\right)}
$$

It is then divided by the mean dollar volume $$\text{DV}_{t}$$, the close times the volume, of the days within the period:

$$
\text{Roll Impact} = \frac{\text{Roll Spread}}{\operatorname{mean}\left(\text{DV}_{t}\right)}
$$

A high Roll Impact is an asset that is expensive to trade for the amount that trades in it. A period with an autocovariance of zero or above has no Roll spread, so the Roll Impact has gaps.

The Pastor-Stambaugh Liquidity of Pastor and Stambaugh (2003) measures how much of the order flow of a day reverses the next day. In an illiquid asset a day of heavy buying pushes the price above its value and it falls back, so the next day's return moves against the order flow of the day before. Their market-wide average is the liquidity factor of asset pricing.

The formula for the Pastor-Stambaugh Liquidity starts from the excess return of each day t, the return $$R_{t}$$ of the asset over the return $$R_{m,t}$$ of the market:

$$
\text{Excess R}_{t} = R_{t} - R_{m,t}
$$

The next day's excess return is regressed on the return of the day and on its dollar volume $$\text{DV}_{t}$$ (the close times the volume), signed with the sign of the excess return, over the pairs of consecutive trading days within the period, with $$\theta$$ the intercept, $$\phi$$ the coefficient of the return and $$\epsilon_{t+1}$$ the error:

$$
\text{Excess R}_{t+1} = \theta + \phi \cdot R_{t} + \gamma \cdot \operatorname{sign}\left(\text{Excess R}_{t}\right) \cdot \text{DV}_{t} + \epsilon_{t+1}
$$

The liquidity is the coefficient of the signed dollar volume:

$$
\text{Pastor Stambaugh Liquidity} = \gamma
$$

Gamma is negative for an asset whose order flow reverses, and more so the less liquid the asset; a value close to 0 is a liquid asset. For a single asset over a month the estimate is noisy; Pastor and Stambaugh use the average over many stocks.

The Amivest Liquidity Ratio of Cooper, Groth and Avera (1985) is the dollar volume traded per unit of absolute return, the older relative of the Amihud illiquidity ratio. It measures how much trading an asset absorbs for a given price move.

The formula for the Amivest Liquidity Ratio divides the total dollar volume $$\text{DV}_{t}$$ (the close times the volume) by the total absolute return $$\left\lvert R_{t}\right\rvert$$ over the n days within the period:

$$
\text{Amivest Liquidity} = \frac{\sum_{t=1}^{n} \text{DV}_{t}}{\sum_{t=1}^{n} \left\lvert R_{t}\right\rvert}
$$

A high Amivest Liquidity Ratio marks a liquid asset, unlike an illiquidity measure such as the Amihud ratio, where a high value marks an illiquid one. It is undefined for a period without a price move.

The Return-to-Turnover Ratio of Florackis, Gregoriou and Kostakis (2011) is the Amihud illiquidity ratio with the turnover of the day in place of its dollar volume. The dollar volume is larger for a larger company by construction, so the Amihud ratio partly measures size; the turnover, the share of the company that trades, does not.

The formula for the Return-to-Turnover Ratio starts from the turnover $$\text{TO}_{t}$$ of each day t, its volume $$V_{t}$$ over the weighted average shares outstanding $$S_{t}$$:

$$
\text{TO}_{t} = \frac{V_{t}}{S_{t}}
$$

The ratio is the mean over the days within the period of the absolute return per unit of turnover:

$$
\text{Return to Turnover} = \operatorname{mean}\left(\frac{\left\lvert R_{t}\right\rvert}{\text{TO}_{t}}\right)
$$

A high Return-to-Turnover Ratio is an illiquid asset, whose price moves a lot for the share of the company that trades.

The Invariance Illiquidity is the illiquidity that market microstructure invariance implies (Kyle and Obizhaeva, 2016): the cost of trading grows with the volatility and falls with the dollar volume, in the proportion that makes the risk transferred per bet the same in every asset.

The formula for the Invariance Illiquidity takes the standard deviation $$\sigma$$ of the daily returns of the period (with $$n - 1$$ in the denominator) and the mean dollar volume $$\text{DV}_{t}$$ (the close times the volume) of its days:

$$
\text{Invariance Illiquidity} = \left(\frac{\frac{\sigma^{2}}{\operatorname{mean}\left(\text{DV}_{t}\right)} \cdot 40000000}{0.02^{2}}\right)^{1/3}
$$

A high Invariance Illiquidity is an asset that is expensive to trade: volatile for the amount that trades in it. The factor $$\frac{40000000}{0.02^{2}}$$ makes it 1 for the benchmark stock of Kyle and Obizhaeva, with a daily volatility of 2% and 40 million dollars of volume a day, so it reads as a multiple of that stock's illiquidity (Apple is about 0.14); the formula shows the default scale of about 4,641.6.

The Martin Liquidity Index of Martin (1975) sums the squared daily price changes per share traded: the larger the moves for the volume, the less liquid the asset.

The formula for the Martin Liquidity Index sums, over the n days within the period, the squared change of the close $$\Delta P_{t}$$ divided by the volume $$V_{t}$$ of the day:

$$
\text{Martin Index} = \sum_{t=1}^{n} \frac{\Delta P_{t}^{2}}{V_{t}}
$$

A high Martin Liquidity Index is an illiquid asset. As it is in squared price units per share, it compares best between assets of a similar price.

The Hui-Heubel Liquidity Ratio of Hui and Heubel (1984) relates the price range of a period to its turnover: an illiquid asset swings widely for the shares that change hands. Hui and Heubel measure it over five trading days.

The formula for the Hui-Heubel Liquidity Ratio divides the range of the period, its highest High over its lowest Low, by its turnover: the dollar volume $$P_{t} \cdot V_{t}$$ of the n days, with $$P_{t}$$ the close and $$V_{t}$$ the volume, relative to the market value from the mean shares outstanding $$S_{t}$$ and the mean close:

$$
\text{Hui Heubel Ratio} = \frac{\frac{\max\left(\text{High}_{t}\right)}{\min\left(\text{Low}_{t}\right)} - 1}{\frac{\sum_{t=1}^{n} P_{t} \cdot V_{t}}{\operatorname{mean}\left(S_{t}\right) \cdot \operatorname{mean}\left(P_{t}\right)}}
$$

A high Hui-Heubel Liquidity Ratio is an illiquid asset. A volatile period raises it even without any change in liquidity, as the range holds the volatility as well.

**Also known as:**

- Kyle Lambda: Kyle's lambda, price impact coefficient, market depth
- Amihud Lambda: Amihud's lambda, Amihud price impact
- Hasbrouck Lambda: Hasbrouck's lambda, square-root price impact
- Roll Impact: Roll price impact
- Pastor-Stambaugh Liquidity: Pastor-Stambaugh gamma, return reversal, liquidity factor
- Amivest Liquidity Ratio: Amivest ratio
- Return-to-Turnover Ratio: return-to-turnover, Florackis price impact ratio
- Invariance Illiquidity: market microstructure invariance, invariance illiquidity measure
- Martin Liquidity Index: Martin index
- Hui-Heubel Liquidity Ratio: Hui-Heubel ratio, Hui-Heubel liquidity measure

**References:**

- paper | Kyle Lambda: Kyle, A. S. (1985). "Continuous Auctions and Insider Trading." Econometrica, 53(6), 1315-1335.
- paper | Amihud Lambda: Amihud, Y. (2002). "Illiquidity and Stock Returns: Cross-Section and Time-Series Effects." Journal of Financial Markets, 5(1), 31-56.
- paper | Hasbrouck Lambda: Hasbrouck, J. (2009). "Trading Costs and Returns for U.S. Equities: Estimating Effective Costs from Daily Data." The Journal of Finance, 64(3), 1445-1477.
- paper | Roll Impact: Roll, R. (1984). "A Simple Implicit Measure of the Effective Bid-Ask Spread in an Efficient Market." The Journal of Finance, 39(4), 1127-1139.
- paper | Kyle Lambda, Amihud Lambda, Hasbrouck Lambda, Roll Impact: López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, sections 19.3.2 and 19.4.
- paper | Pastor-Stambaugh Liquidity: Pastor, L. and Stambaugh, R. F. (2003). "Liquidity Risk and Expected Stock Returns." Journal of Political Economy, 111(3), 642-685.
- paper | Amivest Liquidity Ratio: Cooper, S. K., Groth, J. C. and Avera, W. E. (1985). "Liquidity, Exchange Listing, and Common Stock Performance." Journal of Economics and Business, 37(1), 19-33.
- paper | Return-to-Turnover Ratio: Florackis, C., Gregoriou, A. and Kostakis, A. (2011). "Trading Frequency and Asset Pricing on the London Stock Exchange: Evidence from a New Price Impact Ratio." Journal of Banking & Finance, 35(12), 3335-3350.
- paper | Invariance Illiquidity: Kyle, A. S. and Obizhaeva, A. A. (2016). "Market Microstructure Invariance: Empirical Hypotheses." Econometrica, 84(4), 1345-1404.
- paper | Martin Liquidity Index: Martin, P. (1975). "Analysis of the Impact of Competitive Rates on the Liquidity of NYSE Stocks." Economic Staff Paper 75-3, Securities and Exchange Commission.
- paper | Hui-Heubel Liquidity Ratio: Hui, B. and Heubel, B. (1984). "Comparative Liquidity Advantages Among Major U.S. Stock Markets." DRI Financial Information Group Study Series 84081.

**Args:**

- <u>period (str, optional):</u> The period each regression runs within. Options are: "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "monthly".
- <u>rolling (int, optional):</u> Regress on the days of the last `rolling` periods together instead of one
period (e.g. period='monthly' and rolling=3 for a three-month lambda at every month end).
At least 2. Defaults to None.
- <u>method (str, optional):</u> The measure. Options are: "kyle" (Kyle Lambda), "amihud" (Amihud Lambda),
"hasbrouck" (Hasbrouck Lambda), "roll" (Roll Impact), "pastor_stambaugh" (Pastor-Stambaugh
Liquidity, γ), "amivest" (Amivest Liquidity Ratio, high for a liquid asset), "return_to_turnover"
(Return-to-Turnover Ratio), "invariance" (Invariance Illiquidity), "martin" (Martin Liquidity
Index), "hui_heubel" (Hui-Heubel Liquidity Ratio, without `rolling`). Defaults to "kyle".
- <u>scale (float &#124; None, optional):</u> A multiplier applied to the measure for readability, and for
"pastor_stambaugh" the dollar volume unit. Defaults to None, which uses 1,000,000 for
"kyle", "hasbrouck" and "martin", 1,000,000,000 for "amihud", "roll" and "pastor_stambaugh" (γ
per billion dollars; the paper measures the dollar volume in millions, scale=1,000,000), 0.000001
for "amivest" (millions of dollars), (40,000,000 / 0.02^2)^(1 / 3), about 4,641.6, for "invariance"
(1 for the benchmark stock of Kyle and Obizhaeva, 2016) and 1 otherwise.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the measure over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame: The price impact with the periods as the index and the assets as columns.

**Notes:**

- The method uses the daily prices of each asset on its own trading days; the price change and log
return of a day are those since the asset's previous trading day.
- $$\Delta P_{t}$$ is the change of the Close, $$V_{t}$$ the Volume, $$\text{DV}_{t} = \text{Close}_{t} \cdot V_{t}$$ the dollar volume,
$$r_{t}$$ the log return of the Adjusted Close (continuously compounded), $$R_{t}$$ its simple return, $$R_{m,t}$$
that of the benchmark and $$S_{t}$$ the Weighted Average Shares; the sums, the covariance and the mean run over the
days within the period (or the last `rolling` periods).
- Every measure is multiplied by `scale` for readability, and for `"pastor_stambaugh"` the dollar volume
is measured in units of `scale` dollars. The defaults make the measures of stocks readable: the Kyle
$$\Lambda$$ is the change of the price per million shares of net buying, the Amihud Lambda the absolute log
return per billion dollars traded (as `get_amihud_illiquidity` is shown), the Hasbrouck Lambda the log
return per square root of a dollar times 1,000,000, the Roll Impact the spread in price units per
billion dollars traded a day, the Pastor-Stambaugh γ per billion dollars, the Amivest Liquidity Ratio in
millions of dollars, the Invariance Illiquidity relative to the benchmark stock of Kyle and Obizhaeva and the
Martin Liquidity Index per million shares.
- The Pastor-Stambaugh Liquidity needs at least 15 pairs of consecutive trading days within the period.
- A day without a price change keeps the sign of the last change (the tick rule), as in the book.
- A period with fewer than two days, or for the Roll Impact with fewer than three pairs of consecutive
price changes within the period or an autocovariance of zero or above (no Roll spread), is NaN.
- Pastor and Stambaugh take the excess return over the value-weighted market; here it is the return
over the benchmark, and the benchmark itself has no γ. The return-to-turnover and Hui-Heubel ratios
need the shares outstanding, so assets without statements (the benchmark) are NaN.
- Kyle and Obizhaeva's 1/L multiplies the invariance illiquidity by calibration constants that are the
same for every asset, so the ranking of assets and periods is theirs.
- The lambdas are the regression slopes of the book, not the means of the ratios ($$\frac{\Delta P_{t}}{b_{t} \cdot V_{t}}$$
and the like), which would weigh every day equally however little traded on it. For the Roll impact a
positive autocovariance is NaN, as in `get_roll_spread`, and the spread is divided by the mean dollar
volume of the period.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SNAP", "ETSY", "LYFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-06-30",
)

toolkit.risk.get_price_impact()
```

Which returns:

| Date    |   SNAP |   ETSY |   LYFT |   Benchmark |
|:--------|-------:|-------:|-------:|------------:|
| 2025-01 | 0.0121 | 0.3753 | 0.018  |      0.091  |
| 2025-02 | 0.008  | 0.2696 | 0.0139 |      0.089  |
| 2025-03 | 0.008  | 0.2065 | 0.0151 |      0.0879 |
| 2025-04 | 0.0079 | 0.2512 | 0.0307 |      0.1089 |
| 2025-05 | 0.006  | 0.2008 | 0.0263 |      0.0672 |
| 2025-06 | 0.0061 | 0.1986 | 0.0166 |      0.0462 |

---

## get_roll_spread
Calculate the Roll (1984) implied bid-ask spread per asset: the cost of a round trip implied by the bounce of the price between the bid and the ask.

The Roll (1984) implied bid-ask spread is the cost of a round trip implied by the bounce of the price between the bid and the ask. Roll's model shows that, under a stylized microstructure in which the true (efficient) price follows a random walk and observed trade prices randomly bounce between the bid and the ask, the effective spread can be backed out purely from the serial covariance of consecutive price changes, without needing any quote data.

The formula for the Roll Spread is as follows:

$$
\text{Roll Spread} = 2 \cdot \sqrt{-\operatorname{cov}\left(\Delta P_{t}, \Delta P_{t-1}\right)}
$$

$$
\text{Relative Roll Spread} = \frac{\text{Roll Spread}}{\operatorname{mean}\left(P\right)}
$$

$$
\Delta P_{t} = P_{t} - P_{t-1}
$$

Where P is the Close price and cov the sample autocovariance (with $$n - 1$$ in the denominator) of consecutive price changes. The Relative Roll Spread expresses the spread as a share of the mean price.

The Roll measure needs no quote data, so it suits markets and periods without quotes. Where the spread is small relative to the daily price changes, it picks up price noise more than the bid-ask bounce, and in trending periods the autocovariance is positive and no estimate exists, so treat it as a rough, relative measure.

**Also known as:** Roll's implied spread, Roll measure.

**References:**

- paper | Roll, R. (1984). "A Simple Implicit Measure of the Effective Bid-Ask Spread in an Efficient Market." The Journal of Finance, 39(4), 1127-1139.

**Args:**

- <u>period (str, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the spread within the specified period or
for the entire period. Defaults to False. Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Roll Spread (in price units), the Relative Roll Spread (the Roll Spread divided
by the mean price, as a decimal), the underlying lag-1 autocovariance, and whether that
autocovariance was negative (i.e. whether a valid estimate could be backed out), per asset.

**Notes:**

- If the estimated covariance is zero or positive, no valid estimate can be backed out and the result is NaN.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP", "PG"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_roll_spread()
```

Which returns:

|                      |          KO |         PEP |         PG |   Benchmark |
|:---------------------|------------:|------------:|-----------:|------------:|
| Roll Spread          |  0.173128   |  0.72957    |  0.751753  |  1.97906    |
| Relative Roll Spread |  0.0028038  |  0.00449337 |  0.0049553 |  0.00408282 |
| Autocovariance       | -0.00749332 | -0.133068   | -0.141283  | -0.979167   |
| Valid Estimate       |  1          |  1          |  1         |  1          |

---

## get_bid_ask_spread
Calculate the bid-ask spread per asset and period: the cost of a round trip, estimated from daily prices alone, without quote data.

The bid-ask spread is the gap between the price at which a market maker sells (the ask) and the price at which it buys (the bid): the cost of a round trip that every trader pays, and the most direct measure of the liquidity of an asset. Quote data to measure it is expensive and often unavailable, for older periods and smaller markets in particular, so a line of research estimates the spread from daily prices alone. The daily High is almost always a trade at the ask and the daily Low a trade at the bid, while the Open and the Close are trades at either. The range of a day and the distance of the Open and Close to it therefore hold both the volatility and the spread, and each estimator separates the two in its own way.

The estimators are meant for where no quotes are available (historical studies, smaller markets). Where the spread is only a few basis points, it is close to the estimation error and dominated by the volatility within the day, so read it as a relative measure there.

The Efficient Discrete Generalized Estimator (EDGE) of Ardia, Guidotti and Kroencke (2024) uses all four prices of the day. It takes the mid-range, the average of the High and the Low, as a proxy for the efficient price; the returns between it and the Open and the Close bounce with the spread. Four such estimators, two at the open and two at the close (one of them a generalization of the Abdi-Ranaldo Spread), are combined with the weights that minimize the variance of the estimate, and two probabilities correct for days without trades, which repeat the previous Close. It is estimated from all pairs of consecutive trading days of the period at once.

The formula for the Efficient Discrete Generalized Estimator starts from the mid-range $$\eta_{t}$$ of day t, the average of its log High $$h_{t}$$ and log Low $$l_{t}$$:

$$
\eta_{t} = \frac{h_{t} + l_{t}}{2}
$$

Days without trades carry no information about the spread, so two probabilities correct for them. With $$\tau_{t}$$ equal to 1 when $$h_{t}$$ differs from $$l_{t}$$ or $$l_{t}$$ from the previous log Close $$c_{t-1}$$, and 0 otherwise, $$P_{\text{oh}}$$, $$P_{\text{ol}}$$, $$P_{\text{ch}}$$ and $$P_{\text{cl}}$$ are the shares of the pairs with $$\tau_{t} = 1$$ in which the log Open $$o_{t}$$ differs from $$h_{t}$$, $$o_{t}$$ from $$l_{t}$$, $$c_{t-1}$$ from $$h_{t-1}$$ and $$c_{t-1}$$ from $$l_{t-1}$$:

$$
\pi_{o} = -\frac{8}{P_{\text{oh}} + P_{\text{ol}}}
$$

$$
\pi_{c} = -\frac{8}{P_{\text{ch}} + P_{\text{cl}}}
$$

Every pair of consecutive trading days t-1 and t gives two estimates of the squared spread, products of the bounces between the mid-ranges, the Open $$o_{t}$$ and the previous Close $$c_{t-1}$$:

$$
x_{1} = \frac{\pi_{o}}{2} \cdot (\eta_{t} - o_{t}) \cdot (o_{t} - \eta_{t-1}) + \frac{\pi_{c}}{2} \cdot (\eta_{t} - c_{t-1}) \cdot (c_{t-1} - \eta_{t-1})
$$

$$
x_{2} = \frac{\pi_{o}}{2} \cdot (\eta_{t} - o_{t}) \cdot (o_{t} - c_{t-1}) + \frac{\pi_{c}}{2} \cdot (o_{t} - c_{t-1}) \cdot (c_{t-1} - \eta_{t-1})
$$

They are combined with the weights that minimize the variance of the squared spread $$S^{2}$$, with E the mean and var the variance over the pairs within the period, and a negative squared spread is set to 0 (equation 26 of the paper):

$$
S^{2} = \frac{\operatorname{var}\left(x_{2}\right) \cdot \mathbb{E}\left[x_{1}\right] + \operatorname{var}\left(x_{1}\right) \cdot \mathbb{E}\left[x_{2}\right]}{\operatorname{var}\left(x_{1}\right) + \operatorname{var}\left(x_{2}\right)}
$$

$$
\text{EDGE Spread} = \sqrt{\max\left(S^{2}, 0\right)}
$$

The estimate is asymptotically unbiased and, in the simulations and empirical tests of the paper, more precise than the Roll, Corwin-Schultz and Abdi-Ranaldo estimators. A spread of 0.005 is a round-trip cost of 0.5% of the price.

The Corwin-Schultz Spread of Corwin and Schultz (2012) backs out the spread from the daily High and Low only. The volatility part of the range grows with the length of the window while the spread part does not, so comparing the ranges of two single days with the range over both days together separates the two.

The formula for the Corwin-Schultz Spread starts from beta, the sum of the squared log ranges of two consecutive trading days t and t+1, with H and L the daily High and Low:

$$
\beta = \ln\left(\frac{H_{t}}{L_{t}}\right)^{2} + \ln\left(\frac{H_{t+1}}{L_{t+1}}\right)^{2}
$$

The squared log range of the two days together, $$\gamma$$, holds twice the volatility of a day but the same spread:

$$
\gamma = \ln\left(\frac{\max\left(H_{t}, H_{t+1}\right)}{\min\left(L_{t}, L_{t+1}\right)}\right)^{2}
$$

Comparing the two removes the volatility and leaves alpha, the part of the log range due to the spread:

$$
\alpha = \frac{\sqrt{2 \cdot \beta} - \sqrt{\beta}}{3 - 2 \cdot \sqrt{2}} - \sqrt{\frac{\gamma}{3 - 2 \cdot \sqrt{2}}}
$$

That converts into the spread of the two days, with a negative estimate set to 0 (the main convention of the paper), and the spread of the period is the mean of the two-day spreads within it:

$$
\text{Two Day Spread} = \max\left(\frac{2 \cdot \left(\exp\left(\alpha\right) - 1\right)}{1 + \exp\left(\alpha\right)}, 0\right)
$$

$$
\text{Corwin Schultz Spread} = \operatorname{mean}\left(\text{Two Day Spread}\right)
$$

Before beta and gamma are calculated, day t+1 is adjusted for the overnight return as in the paper: when its Low is above the Close of day t, its High and Low are lowered by the difference, and when its High is below that Close, they are raised by it. A spread of 0.005 is a round-trip cost of 0.5% of the price; many two-day estimates of 0 in a period point to a volatility within the day that is large relative to the spread.

The Abdi-Ranaldo Spread of Abdi and Ranaldo (2017) adds the Close to the High and the Low. The distance of the Close to the mid-range of its own day and to that of the next day both hold half the spread, and their product removes the volatility of the efficient price. Unlike the Corwin-Schultz Spread it needs no adjustment for the overnight return (a weekend or a gap at the open).

The formula for the Abdi-Ranaldo Spread starts from the mid-range $$\eta_{t}$$ of day t, the average of the logs of its High $$H_{t}$$ and its Low $$L_{t}$$:

$$
\eta_{t} = \frac{\ln\left(H_{t}\right) + \ln\left(L_{t}\right)}{2}
$$

The product of the distances of the log of the Close $$C_{t}$$ to the mid-range of its own day and of the next day gives the squared spread of each pair of consecutive trading days t and t+1, with a negative estimate set to 0 before the square root, and the spread of the period is the mean of the two-day spreads within it:

$$
\text{Two Day Spread} = \sqrt{\max\left(4 \cdot \left(\ln\left(C_{t}\right) - \eta_{t}\right) \cdot \left(\ln\left(C_{t}\right) - \eta_{t+1}\right), 0\right)}
$$

$$
\text{Abdi Ranaldo Spread} = \operatorname{mean}\left(\text{Two Day Spread}\right)
$$

This is the "two-day corrected" version the paper uses in its empirical analysis (equation 11). A spread of 0.005 is a round-trip cost of 0.5% of the price.

The Fong-Holden-Trzcinka Spread of Fong, Holden and Trzcinka (2017) needs only the daily Close. A price only moves once the change of the value crosses the spread, so the wider the spread for a given volatility, the more days without a price change. Fong, Holden and Trzcinka find it among the best daily proxies of the effective spread across 43 exchanges.

The formula for the Fong-Holden-Trzcinka Spread takes z, the share of the trading days of the period with a return of zero, $$\sigma$$, the standard deviation of the daily returns of the period (with $$n - 1$$ in the denominator), and $$\Phi_{\text{inv}}$$, the inverse of the standard normal distribution function:

$$
\text{FHT Spread} = 2 \cdot \sigma \cdot \Phi_{\text{inv}}\left(\frac{1 + z}{2}\right)
$$

A period without a day unchanged has a spread of 0, so the estimator separates only the assets with unchanged days. A spread of 0.005 is a round-trip cost of 0.5% of the price.

**Also known as:**

- Efficient Discrete Generalized Estimator: EDGE, EDGE spread, EDGE estimator
- Corwin-Schultz Spread: CS spread, high-low spread estimator, HL spread
- Abdi-Ranaldo Spread: AR spread, close-high-low spread estimator, CHL spread
- Fong-Holden-Trzcinka Spread: FHT spread, zero-return spread

**References:**

- paper | Efficient Discrete Generalized Estimator: Ardia, D., Guidotti, E., & Kroencke, T. A. (2024). "Efficient Estimation of Bid-Ask Spreads from Open, High, Low, and Close Prices." Journal of Financial Economics, 161, 103916.
- paper | Corwin-Schultz Spread: Corwin, S. A., & Schultz, P. (2012). "A Simple Way to Estimate Bid-Ask Spreads from Daily High and Low Prices." The Journal of Finance, 67(2), 719-760.
- paper | Abdi-Ranaldo Spread: Abdi, F., & Ranaldo, A. (2017). "A Simple Estimation of Bid-Ask Spreads from Daily Close, High, and Low Prices." The Review of Financial Studies, 30(12), 4437-4480.
- paper | Fong-Holden-Trzcinka Spread: Fong, K. Y. L., Holden, C. W., & Trzcinka, C. A. (2017). "What Are the Best Liquidity Proxies for Global Research?" Review of Finance, 21(4), 1355-1401.
- library | Shares similar logic as RiskLabAI's [edge_estimator](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/microstructural_features/edge.py#L42){:target="_blank"} (Efficient Discrete Generalized Estimator)
- library | Shares similar logic as RiskLabAI's [corwin_schultz_estimator](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/microstructural_features/corwin_schultz.py#L106){:target="_blank"} (Corwin-Schultz Spread)

**Args:**

- <u>period (str, optional):</u> The period to estimate the spread over. Options are: "weekly", "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "monthly", as in the papers.
- <u>rolling (int, optional):</u> Estimate the spread from the pairs of the last `rolling` periods together
(method="edge", "fong_holden_trzcinka"), or average the two-day spreads of the last `rolling` periods
(method="corwin_schultz" and "abdi_ranaldo"), instead of one period (e.g. period='monthly' and
rolling=3 for a three-month spread at every month end). At least 2. Defaults to None.
- <u>method (str, optional):</u> The estimator. Options are: "edge" (Efficient Discrete Generalized Estimator,
from the Open, High, Low and Close), "corwin_schultz" (Corwin-Schultz Spread, from the High and
Low), "abdi_ranaldo" (Abdi-Ranaldo Spread, from the Close, High and Low), "fong_holden_trzcinka"
(Fong-Holden-Trzcinka Spread, from the returns and the days without a price change). Defaults to
"edge".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the spread over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame: The spread as a decimal of the price (0.005 is 0.5%), with the periods as the index
and the assets as columns.

**Notes:**

- The method uses the daily prices (split-adjusted) of each asset on its own trading days: a day on
which only another ticker or the benchmark traded is not part of a pair, so the pair is always two
consecutive trading days of the asset.
- Both days of a pair fall within the period; a pair across two periods is left out, also in a
rolling window.
- A day with a price of 0 or below (a bad bar) is left out.
- For the EDGE spread, a period with fewer than two pairs with a price change, or in which the Open
(or the previous Close) equals both the High and the Low on every pair with a price change (only
single-price days), is NaN. The estimate follows the equations of the authors' `bidask` package
(`edge` on the days of the period, with negative squared spreads set to 0).
- For the EDGE spread, the returns $$\eta_{t} - o_{t}$$, $$\eta_{t} - c_{t-1}$$ and $$o_{t} - c_{t-1}$$ in the first factor of
each product are de-meaned over the pairs with $$\tau_{t} = 1$$, as in the authors' implementation. Setting
the squared spread of the period rather than each two-day estimate to 0 keeps the estimate consistent.
- The Roll spread, which uses the covariance of the close-to-close price changes, is `get_roll_spread`.
- For the Abdi-Ranaldo spread, averaging the square roots of the two-day estimates lowers the level
when the daily volatility is large relative to the spread (in simulations with a 1% spread and a 1%
daily volatility the estimate is about 0.8%). The paper accepts this for the closer correlation
with the effective spread from trade and quote data; the EDGE spread has no such bias.
- Abdi and Ranaldo discard months with fewer than 12 applicable days; no such minimum is applied
here, as for the Corwin-Schultz spread, so a period with a single pair has an estimate.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SNAP", "ETSY", "LYFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-06-30",
)

toolkit.risk.get_bid_ask_spread()
```

Which returns:

| Date    |   SNAP |   ETSY |   LYFT |   Benchmark |
|:--------|-------:|-------:|-------:|------------:|
| 2025-01 | 0      | 0.0032 | 0      |      0.0019 |
| 2025-02 | 0.0121 | 0      | 0.0296 |      0.0045 |
| 2025-03 | 0      | 0      | 0      |      0.003  |
| 2025-04 | 0.0245 | 0.0176 | 0.0219 |      0.0135 |
| 2025-05 | 0.0173 | 0.0134 | 0      |      0.007  |
| 2025-06 | 0      | 0      | 0.0061 |      0.0017 |

---

## get_bekker_parkinson_volatility
Calculate the Bekker-Parkinson Volatility per asset and period: the volatility in the daily High/Low range once the bid-ask spread of Corwin and Schultz (2012) is taken out.

The Bekker-Parkinson Volatility is the volatility in the daily High/Low range once the bid-ask spread is taken out. The daily High is almost always a trade at the ask and the daily Low one at the bid, so the range of a day holds both the volatility and the spread, and a range-based volatility such as Parkinson's overstates the volatility of an asset with a wide spread.

Corwin and Schultz (2012) write the expected squared range of one day and of two days in terms of the spread and the volatility; the spread part does not grow with the length of the window while the volatility part does. Solving the two equations for the spread gives the Corwin-Schultz spread, and solving them for the volatility gives this estimate (López de Prado, 2018, section 19.3.4), the Bekker-Parkinson volatility.

The formula for the Bekker-Parkinson Volatility is as follows:

$$
\beta = \ln\left(\frac{H_{t}}{L_{t}}\right)^{2} + \ln\left(\frac{H_{t+1}}{L_{t+1}}\right)^{2}
$$

$$
\gamma = \ln\left(\frac{\max\left(H_{t}, H_{t+1}\right)}{\min\left(L_{t}, L_{t+1}\right)}\right)^{2}
$$

$$
k_{2} = \sqrt{\frac{8}{\pi}}
$$

$$
\sigma_{t} = \max\left(\frac{\sqrt{\frac{\beta}{2}} - \sqrt{\beta}}{k_{2} \cdot \left(3 - 2 \cdot \sqrt{2}\right)} + \sqrt{\frac{\gamma}{k_{2}^{2} \cdot \left(3 - 2 \cdot \sqrt{2}\right)}}, 0\right)
$$

$$
\text{Bekker Parkinson Volatility} = \operatorname{mean}\left(\sigma_{t}\right) \cdot \sqrt{\text{Trading Days per Period}}
$$

Where H and L are the daily High and Low of two consecutive trading days t and t+1 of the asset, with the overnight adjustment of day t+1 of the Corwin-Schultz spread, and σ_t is the volatility of the log price (continuously compounded) over one day. The mean over the days within the period is scaled to the period by the square root of the trading days per period, as the Parkinson Volatility is.

A higher Bekker-Parkinson Volatility means wider daily ranges once the spread is removed, so it is the volatility the High/Low range would show without the bid-ask spread. It is read in the same units as the Parkinson Volatility and sits below it where the spread is wide, so compare the two over the same period: the gap is the part of the range that the spread explains. A value of zero means the two-day ranges were narrow relative to the single-day ranges, so the spread accounts for the whole range, which says nothing about how calm the asset was.

**Also known as:** Corwin-Schultz volatility, spread-adjusted high-low volatility.

**References:**

- paper | Corwin, S. A., & Schultz, P. (2012). "A Simple Way to Estimate Bid-Ask Spreads from Daily High and Low Prices." The Journal of Finance, 67(2), 719-760.
- paper | López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, section 19.3.4.
- paper | Parkinson, M. (1980). "The Extreme Value Method for Estimating the Variance of the Rate of Return." Journal of Business, 53(1), 61-65.
- library | Shares similar logic as RiskLabAI's [bekker_parkinson_volatility_estimates](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/microstructural_features/bekker_parkinson_volatility_estimator.py#L51){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The period to estimate the volatility over and scale to. Options are: "weekly",
"monthly", "quarterly", "yearly", "all" (one value over the whole date range). Defaults to "monthly", as
for the Corwin-Schultz spread.
- <u>rolling (int, optional):</u> Average the two-day volatilities of the last `rolling` periods instead of
one period (e.g. period='monthly' and rolling=3 for a three-month estimate at every month end).
At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the volatility over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame: The volatility as a decimal, with the periods as the index and the assets as columns.

**Notes:**

- The pairs are those of the Corwin-Schultz spread: consecutive trading days of the asset of which both
fall within the period, without days with a price of 0 or below.
- A two-day volatility below zero (the range over both days is narrow relative to the single days) is
set to 0 before the average is taken, as in López de Prado's snippet 19.2.
- RiskLabAI's `bekker_parkinson_volatility_estimates` averages β over a rolling window of days but takes
γ of the last pair only, and does not adjust for the overnight return. Here σ is taken per pair and
averaged per period, as the Corwin-Schultz spread is; per pair the two use the same formula.
- The trading days per period are 252 / 12 for monthly, or 365 / 12 for a ticker that trades on weekends.
- Related measures: `get_bid_ask_spread`, `get_volatility`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SNAP", "ETSY", "LYFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-06-30",
)

toolkit.risk.get_bekker_parkinson_volatility()
```

Which returns:

| Date    |   SNAP |   ETSY |   LYFT |   Benchmark |
|:--------|-------:|-------:|-------:|------------:|
| 2025-01 | 0.1554 | 0.1103 | 0.1333 |      0.03   |
| 2025-02 | 0.1062 | 0.1188 | 0.1899 |      0.0311 |
| 2025-03 | 0.1375 | 0.1276 | 0.1383 |      0.0458 |
| 2025-04 | 0.1692 | 0.1336 | 0.1422 |      0.0851 |
| 2025-05 | 0.1086 | 0.1143 | 0.1353 |      0.0319 |
| 2025-06 | 0.1184 | 0.1271 | 0.0643 |      0.0236 |

---

## get_share_turnover
Calculate the Share Turnover per asset and period: the number of shares traded relative to the number of shares outstanding, high for a liquid asset.

Share Turnover is the number of shares traded in a period relative to the number of shares outstanding. Datar, Naik and Radcliffe (1998) use it as a liquidity proxy: a share that changes hands often can be traded at a lower cost. They find that stocks with a lower turnover earn higher returns, also after controlling for size, the book-to-market ratio and the market beta.

The formula for the Share Turnover is as follows:

$$
\text{Daily Turnover}_{t} = \frac{\text{Volume}_{t}}{\text{Weighted Average Shares}_{t}}
$$

$$
\text{Share Turnover} = \sum_{t=1}^{n} \text{Daily Turnover}_{t}
$$

Where the sum runs over the n days within the period, $$\text{Volume}_{t}$$ is the number of shares traded on day t and $$\text{Weighted Average Shares}_{t}$$ the number of shares of the last fiscal period that ended on or before day t.

Chordia, Subrahmanyam and Anshuman (2001) find that stocks whose trading activity varies more earn lower returns. The formula for the variability of the turnover is as follows:

$$
\text{Turnover Volatility} = \text{StdDev}(\text{Share Turnover}, \texttt{window})
$$

$$
\text{Turnover Coefficient of Variation} = \frac{\text{Turnover Volatility}}{\text{SMA}(\text{Share Turnover}, \texttt{window})}
$$

Where StdDev and SMA are the sample standard deviation (with $$n - 1$$ in the denominator) and the average over the last window periods.

A turnover of 0.1 means that 10% of the shares outstanding changed hands in the period, and a value above 1 means more shares were traded than there are outstanding. A higher Share Turnover means the stock is traded more actively, and in the Datar, Naik and Radcliffe reading the less liquid stocks, the ones with low turnover, earned higher returns. Turnover is relative to the shares outstanding, so it compares across companies of different size, but it says nothing about how far a trade moves the price. A high Turnover Coefficient of Variation means trading activity is erratic from period to period.

**Also known as:** turnover ratio, share turnover rate, trading turnover, turnover volatility, variability of trading activity, `std_turn`.

**References:**

- paper | Datar, V. T., Naik, N. Y., & Radcliffe, R. (1998). "Liquidity and Stock Returns: An Alternative Test." Journal of Financial Markets, 1(2), 203-219.
- paper | Chordia, T., Subrahmanyam, A. and Anshuman, V.R. (2001). "Trading Activity and Expected Stock Returns." Journal of Financial Economics, 59(1), 3-32.

**Args:**

- <u>period (str, optional):</u> The period to sum the daily turnover over. Options are: "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "monthly", as in the
paper.
- <u>rolling (int, optional):</u> The mean of the turnover of the last `rolling` periods instead of the
turnover per period (e.g. rolling=3 for the paper's three-month average). At least 2. Only for
the turnover itself. Defaults to None.
- <u>method (str, optional):</u> The measure. Options are: "turnover" (the Share Turnover), "volatility"
(its standard deviation over `window` periods), "coefficient_of_variation" (that standard
deviation over the mean). Defaults to "turnover".
- <u>window (int, optional):</u> The number of periods of the volatility and the coefficient of
variation; Chordia et al. use 36 months. Defaults to 36.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the turnover over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame: The Share Turnover as a decimal (or its volatility or coefficient of variation), with
the periods as the index and the assets as columns.

**Notes:**

- The number of shares is the Weighted Average Shares of the income statement, the share count the
Toolkit's market capitalization uses as well. Each period's figure applies from the end of its fiscal
period (from the filing day with a point-in-time Toolkit), so a day never uses a share count that was not yet
reported. The days before the first fiscal period end in the statements have no share count, so a
period with such a day is NaN rather than a partial sum, as is a period with a trading day without a
positive share count.
- The Volume is that of the asset's own trading days. The benchmark and other assets without
financial statements are NaN.
- The share count is not adjusted within a fiscal period, so a stock split during a period changes the
turnover until the statements of the period after the split apply.
- The paper measures the turnover per month and averages it over the three months before the month of the
returns, which a rolling window of 3 gives with the default monthly period. With rolling, the result is the
mean of the Share Turnover of the last rolling periods.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SNAP", "ETSY", "LYFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-06-30",
)

toolkit.risk.get_share_turnover()
```

Which returns:

| Date    |   SNAP |   ETSY |   LYFT |   Benchmark |
|:--------|-------:|-------:|-------:|------------:|
| 2025-01 | 0.3433 | 0.4878 | 0.7121 |             |
| 2025-02 | 0.3536 | 0.6891 | 1.2397 |             |
| 2025-03 | 0.3493 | 0.7956 | 0.905  |             |
| 2025-04 | 0.5942 | 0.9174 | 0.7491 |             |
| 2025-05 | 0.4435 | 0.8986 | 1.1707 |             |
| 2025-06 | 0.4057 | 1.2026 | 0.6827 |             |

---

## get_idiosyncratic_volatility
Calculate the Idiosyncratic Volatility per asset and period: the volatility of the part of the returns the factors do not explain.

Idiosyncratic Volatility is the volatility of the part of the returns that the factors do not explain. Ang, Hodrick, Xing and Zhang (2006) regress the daily excess returns of every stock on the Fama and French three factors within each month and take the standard deviation of the residuals. Stocks with a high idiosyncratic volatility earn strikingly low returns in the following month, the idiosyncratic volatility puzzle: a diversified investor is not exposed to this risk, so it should not be priced at all, let alone negatively.

The factors can also be those of the CAPM, in which the regression is the market model on the excess return of the benchmark, or those of the q-factor model of Hou, Xue and Zhang (2015), the market, size, investment and return on equity factors (the q5 model of Hou, Mo, Xue and Zhang (2021) adds expected growth), the variant of their anomaly replications.

The formula for the Idiosyncratic Volatility with the Fama and French three factors is as follows:

$$
\text{Excess Return}_{t} = \alpha + \beta_{1} \cdot \text{Mkt RF}_{t} + \beta_{2} \cdot \text{SMB}_{t} + \beta_{3} \cdot \text{HML}_{t} + \epsilon_{t}
$$

$$
\text{Idiosyncratic Volatility} = \operatorname{std}\left(\epsilon_{t}\right) \cdot \sqrt{\text{Trading Days per Period}}
$$

The formula of the regression with the CAPM is as follows:

$$
\text{Excess Return}_{t} = \alpha + \beta \cdot \text{Benchmark Excess Return}_{t} + \epsilon_{t}
$$

The formula of the regression with the q-factor model is as follows:

$$
\text{Excess Return}_{t} = \alpha + \beta_{1} \cdot \text{MKT}_{t} + \beta_{2} \cdot \text{ME}_{t} + \beta_{3} \cdot \text{IA}_{t} + \beta_{4} \cdot \text{ROE}_{t} + \epsilon_{t}
$$

Where Mkt RF is the market factor Mkt-RF, SMB and HML the size and value factors, MKT, ME, IA and ROE the market, size, investment and return on equity factors of the q-factor model and $$\epsilon_{t}$$ the residual of day t. The regression runs on the daily returns within the period, and std is the sample standard deviation (with $$n - 1$$ in the denominator) of the residuals, scaled to the period by the trading days per period.

A higher Idiosyncratic Volatility means the stock moves more on its own, beyond what the factors explain, and a lower one means the factors account for more of its moves. In the same window, one minus the squared ratio of the idiosyncratic to the total volatility is roughly the share of variance the factors explain, so a stock with a high total volatility can still have a low idiosyncratic one. The figure depends on the factor model, so compare stocks only on the same model and window.

**Also known as:** IVOL, idiosyncratic risk, residual volatility, specific risk.

**References:**

- paper | Ang, A., Hodrick, R. J., Xing, Y., & Zhang, X. (2006). "The Cross-Section of Volatility and Expected Returns." The Journal of Finance, 61(1), 259-299.
- paper | Hou, K., Xue, C. and Zhang, L. (2015). "Digesting Anomalies: An Investment Approach." Review of Financial Studies, 28(3), 650-705.
- paper | Hou, K., Mo, H., Xue, C. and Zhang, L. (2021). "An Augmented q-Factor Model with Expected Growth." Review of Finance, 25(1), 1-41.

**Args:**

- <u>period (str, optional):</u> The period each regression runs within. Options are: "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "monthly", as in the paper.
- <u>model (str, optional):</u> The factors to regress on. Options are: "fama_french" (the Fama and French
three factors Mkt-RF, SMB and HML), "capm" (the excess return of the benchmark), "q" (the
q-factors MKT, ME, IA and ROE of Hou, Xue and Zhang), "q5" (the q-factors and expected growth
EG). Defaults to "fama_french".
- <u>rolling (int, optional):</u> Regress on the daily returns of the last `rolling` periods instead of one
period (e.g. period='monthly' and rolling=12 for a one-year window at every month end).
At least 2. Defaults to None.
- <u>annualize (bool, optional):</u> Whether to scale the daily standard deviation of the residuals to a
year (√252) instead of to the period. Defaults to False.
- <u>region (str, optional):</u> The region whose Fama and French factors to use with model="fama_french".
Options are: "United States", "Developed", "Developed ex US", "Europe", "Japan", "Asia Pacific
ex Japan", "North America". Every region's factors are U.S. dollar returns. Defaults to
"United States".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Idiosyncratic Volatility over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame: The Idiosyncratic Volatility, with the periods as the index and the assets as
columns.

**Notes:**

- The trading days per period are 252 / 12 (monthly), 252 / 4 (quarterly) or 252 (yearly), the scaling of the
Volatility of the Risk module; annualized it is √252 for every period.
- A period with fewer than 15 daily returns (the paper's minimum) is NaN.
- The returns are the daily returns of the Adjusted Close on the asset's own trading days.
- With the Fama and French factors, the excess return is the return minus the risk-free rate (RF) of the
Fama and French dataset, the one-month Treasury bill the factors are built with, as in the paper.
The dataset is published with a delay of a month or more, so the most recent periods are NaN.
- With the q-factors (US stocks only, from global-q.org), the excess return is the return minus their
risk-free rate, the one-month Treasury bill rate. They are updated once a year, through December of the
year before, so the periods of the current year are NaN.
- With the CAPM, the excess returns are taken over the risk-free rate of the Toolkit, an annually
compounded yield converted to a daily rate with (1 + rate)^(1 / 252) - 1, and the benchmark itself is
left out, as its residuals are 0.
- The regression runs on the days with a return for both the asset and every factor.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "TSLA", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-06-30",
)

toolkit.risk.get_idiosyncratic_volatility()
```

Which returns:

| Date    |   AAPL |   TSLA |     KO |   Benchmark |
|:--------|-------:|-------:|-------:|------------:|
| 2025-01 | 0.077  | 0.1089 | 0.0393 |      0.0015 |
| 2025-02 | 0.0598 | 0.1275 | 0.0602 |      0.0028 |
| 2025-03 | 0.0576 | 0.168  | 0.0413 |      0.0037 |
| 2025-04 | 0.0545 | 0.1187 | 0.053  |      0.011  |
| 2025-05 | 0.0659 | 0.0962 | 0.0457 |      0.0035 |
| 2025-06 | 0.043  | 0.188  | 0.0286 |      0.0023 |

---

## get_idiosyncratic_skewness
Calculate the Idiosyncratic Skewness per asset and period: the skewness of the part of the returns the factors do not explain, positive for a stock with lottery-like jumps up.

Idiosyncratic Skewness is the skewness of the part of the returns that the factors do not explain, positive for a stock with lottery-like jumps up. Total skewness mixes in the skewness of the market and the co-skewness with it; the residuals leave only the asymmetry that belongs to the stock itself.

Bali, Engle and Murray (2016) regress the daily excess returns of every stock on the Fama and French three factors (or the market alone) within each month and take the skewness of the residuals. Stocks with a high idiosyncratic skewness earn lower returns the next month in equal-weighted portfolios: investors who like lottery-like payoffs overpay for them, as Boyer, Mitton and Vorkink (2010) find for expected idiosyncratic skewness.

The formula for the Idiosyncratic Skewness with the Fama and French three factors is as follows:

$$
\text{Excess Return}_{t} = \alpha + \beta_{1} \cdot \text{Mkt RF}_{t} + \beta_{2} \cdot \text{SMB}_{t} + \beta_{3} \cdot \text{HML}_{t} + \epsilon_{t}
$$

$$
\text{Idiosyncratic Skewness} = \frac{n}{(n - 1) \cdot (n - 2)} \cdot \sum_{t=1}^{n} \left(\frac{\epsilon_{t}}{\operatorname{std}\left(\epsilon\right)}\right)^{3}
$$

The formula of the regressions with the CAPM and the q-factor model is as follows:

$$
\text{Excess Return}_{t} = \alpha + \beta \cdot \text{Benchmark Excess Return}_{t} + \epsilon_{t}
$$

$$
\text{Excess Return}_{t} = \alpha + \beta_{1} \cdot \text{MKT}_{t} + \beta_{2} \cdot \text{ME}_{t} + \beta_{3} \cdot \text{IA}_{t} + \beta_{4} \cdot \text{ROE}_{t} + \epsilon_{t}
$$

Where Mkt RF is the market factor Mkt-RF, SMB and HML the size and value factors, MKT, ME, IA and ROE the market, size, investment and return on equity factors of the q-factor model and $$\epsilon_{t}$$ the residual of day t. The regression runs on the daily returns within the period, n is the number of days and std the sample standard deviation (with $$n - 1$$ in the denominator) of the residuals. The formula is the bias-adjusted sample skewness (G1), which the skewness of the Risk module also uses.

A positive Idiosyncratic Skewness means the part of the returns the factors do not explain has a long right tail, a few large gains that the stock's usual moves do not produce, and a negative one a long left tail with occasional large losses. Being standardized, it compares across stocks with different volatility, but a few large residuals move it strongly, so compare stocks over the same long window and factor model.

**Also known as:** ISKEW, idiosyncratic skewness, residual skewness, IdioSkew.

**References:**

- paper | Bali, T. G., Engle, R. F. and Murray, S. (2016). "Empirical Asset Pricing: The Cross Section of Stock Returns." Wiley, Chapter 13 (Skewness).
- paper | Boyer, B., Mitton, T. and Vorkink, K. (2010). "Expected Idiosyncratic Skewness." The Review of Financial Studies, 23(1), 169-202.
- paper | Hou, K., Xue, C. and Zhang, L. (2015). "Digesting Anomalies: An Investment Approach." Review of Financial Studies, 28(3), 650-705.
- library | Shares similar logic as scipy's [skew](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.skew.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The period each regression runs within. Options are: "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "monthly", as in the book.
- <u>model (str, optional):</u> The factors to regress on. Options are: "fama_french" (the Fama and French
three factors Mkt-RF, SMB and HML), "capm" (the excess return of the benchmark), "q" (the
q-factors MKT, ME, IA and ROE of Hou, Xue and Zhang), "q5" (the q-factors and expected growth
EG). Defaults to "fama_french".
- <u>rolling (int, optional):</u> Regress on the daily returns of the last `rolling` periods instead of one
period (e.g. period='monthly' and rolling=12 for a one-year window at every month end).
At least 2. Defaults to None.
- <u>region (str, optional):</u> The region whose Fama and French factors to use with model="fama_french".
Options are: "United States", "Developed", "Developed ex US", "Europe", "Japan", "Asia Pacific
ex Japan", "North America". Every region's factors are U.S. dollar returns. Defaults to
"United States".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Idiosyncratic Skewness over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame: The Idiosyncratic Skewness, with the periods as the index and the assets as
columns.

**Notes:**

- A period with fewer than 15 daily returns is NaN.
- The returns are the daily returns of the Adjusted Close on the asset's own trading days.
- With the Fama and French factors, the excess return is the return minus the risk-free rate (RF) of the
Fama and French dataset. The dataset is published with a delay of a month or more, so the most recent
periods are NaN.
- With the q-factors (US stocks only, from global-q.org), the excess return is the return minus their
risk-free rate, the one-month Treasury bill rate. They are updated once a year, through December of the
year before, so the periods of the current year are NaN.
- With the CAPM, the excess returns are taken over the risk-free rate of the Toolkit, an annually
compounded yield converted to a daily rate with (1 + rate)^(1 / 252) - 1, and the benchmark itself is
left out, as its residuals are 0.
- The regression runs on the days with a return for both the asset and every factor.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "TSLA", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-06-30",
)

toolkit.risk.get_idiosyncratic_skewness()
```

Which returns:

| Date    |    AAPL |    TSLA |      KO |   Benchmark |
|:--------|--------:|--------:|--------:|------------:|
| 2025-01 |  0.7562 |  0.8377 |  0.496  |      0.6898 |
| 2025-02 | -0.1736 | -0.2041 |  1.1184 |      0.3884 |
| 2025-03 | -0.1632 | -0.3836 | -0.4182 |      0.2761 |
| 2025-04 | -0.4433 |  0.3388 | -0.4442 |     -1.0935 |
| 2025-05 | -1.321  |  0.5008 |  1.0094 |      0.4741 |
| 2025-06 |  0.4936 | -0.826  | -0.1474 |      0.6629 |

---

## get_vpin
Calculate the Volume-Synchronized Probability of Informed Trading (VPIN) of Easley, López de Prado and O'Hara (2012) per asset and day, from daily bars: how one-sided, and thus toxic, the order flow is.

The Volume-Synchronized Probability of Informed Trading (VPIN) measures the toxicity of the order flow, the share of the volume that is one-sided: informed traders buy (or sell) persistently, while uninformed trading roughly balances. A high VPIN means a one-sided market in which market makers lose to informed traders and may withdraw; Easley, López de Prado and O'Hara (2012) find that VPIN was at its highest in the hours before the flash crash of 6 May 2010.

The volume is cut into buckets of the same size (a volume clock rather than a time clock), the volume of each bucket is split into buys and sells with the Bulk Volume Classification (a large rise is mostly buying, a day without a change half buying and half selling) and VPIN is the mean order imbalance over the last 50 buckets.

The formula for the VPIN is as follows:

$$
\Delta P_{t} = P_{t} - P_{t-1}
$$

$$
V_{B,t} = V_{t} \cdot Z\left(\frac{\Delta P_{t}}{\sigma_{P}}\right)
$$

$$
V_{S,\tau} = V - V_{B,\tau}
$$

$$
\text{VPIN} = \frac{\sum_{\tau=1}^{n} \left\lvert V_{S,\tau} - V_{B,\tau}\right\rvert}{n \cdot V}
$$

Where P is the Adjusted Close and $$V_{t}$$ the Volume of day t, Z the cumulative distribution function of the standard normal distribution (or of the Student-t distribution), $$\sigma_{P}$$ the sample standard deviation (with $$n - 1$$ in the denominator) of the price changes over a trailing window of days, $$V_{B,\tau}$$ the buy volume of the volume in bucket $$\tau$$, V the volume of a bucket and n the number of buckets the sum runs over.

On daily bars VPIN is a coarse approximation of a measure designed for intraday data. The paper fills 50 buckets a day from one-minute bars, so its VPIN measures the toxicity within a day. On daily bars the finest classification is a whole day, which nets the buying and selling within it, and a bucket holds about a day of volume, so VPIN here is a slow-moving estimate of the one-sidedness of the volume over about 50 trading days. Use it to compare assets and periods, not as the published intraday VPIN or as a warning of an intraday liquidity crash.

**Also known as:** volume-synchronized probability of informed trading, flow toxicity, order flow toxicity.

**References:**

- paper | Easley, D., López de Prado, M., & O'Hara, M. (2012). "Flow Toxicity and Liquidity in a High-Frequency World." The Review of Financial Studies, 25(5), 1457-1493.
- paper | Easley, D., López de Prado, M., & O'Hara, M. (2016). "Discerning Information from Trade Data." Journal of Financial Economics, 120(2), 269-285.
- paper | López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, section 19.5.2.
- library | Shares similar logic as RiskLabAI's [volume_synchronized_pin](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/microstructural_features/order_flow.py#L157){:target="_blank"}

**Args:**

- <u>buckets (int, optional):</u> The number of buckets n VPIN is the mean over. Defaults to 50, as in the
paper.
- <u>window (int, optional):</u> The number of days the standard deviation of the price changes of the
classification is taken over. Defaults to 50.
- <u>degrees_of_freedom (float &#124; None, optional):</u> The degrees of freedom of a Student-t distribution for
the classification, as in Easley, López de Prado and O'Hara (2016), instead of the standard normal
distribution. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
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

pd.DataFrame: VPIN between 0 and 1, with the dates as the index and the assets as columns.

**Notes:**

- The volume of a bucket is the mean daily Volume of the asset over its first `window` days, the days
before the first one classified, so a bucket holds about a day of trading at the start of the data and the
volume clock is fixed in advance, as in the paper. Every VPIN thus uses the data up to its day only; when
the volume grows over the years, the buckets fill faster and VPIN spans fewer days.
- A day that fills more than the rest of a bucket carries its excess volume into the next bucket with its
own buy share, as in the paper, so every bucket holds the same volume.
- VPIN is updated on the day a bucket completes and kept on the days in between; it is NaN until the
first `window` days are classified and `buckets` buckets are complete, so start the Toolkit about half
a year before the first date of interest.
- The days are those the asset traded on; the Adjusted Close keeps a dividend from counting as selling.
- Every bucket holds the same volume V, so the mean imbalance of the buckets is divided by that volume.
- The Student-t distribution is used with `degrees_of_freedom`, $$\sigma_{P}$$ is taken over the last window days and
n is the number of buckets.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SNAP", "ETSY", "LYFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2024-07-01",
    end_date="2025-06-30",
)

toolkit.risk.get_vpin().tail()
```

Which returns:

| Date       |   SNAP |   ETSY |   LYFT |   Benchmark |
|:-----------|-------:|-------:|-------:|------------:|
| 2025-06-24 | 0.2988 | 0.5868 | 0.4158 |      0.2241 |
| 2025-06-25 | 0.3125 | 0.5908 | 0.4132 |      0.2323 |
| 2025-06-26 | 0.3138 | 0.6208 | 0.4149 |      0.2339 |
| 2025-06-27 | 0.3097 | 0.6293 | 0.4178 |      0.2457 |
| 2025-06-30 | 0.3153 | 0.6162 | 0.4109 |      0.2541 |

---

## get_zero_trading_days
Calculate how often an asset does not trade or its price does not move, per period: the share of trading days with a return of zero or without volume, or Liu's (2006) turnover-adjusted measure.

The zero trading days measures count how often an asset does not trade or its price does not move, a trading discontinuity that is a sign of illiquidity: an asset that often does not trade, or whose price does not move while the market does, is costly to trade. A price only moves once the change of its value exceeds the cost of trading on it, so the more often the price stands still, the higher that cost. The measures need nothing but daily prices and volume, which makes them of use for markets and periods without quote data. An asset that trades and moves every day scores 0, so the measures separate only the assets with days without a price change or without volume.

The Zero Return Days measure is the share of the trading days of a period on which the price does not change. Lesmond, Ogden and Trzcinka (1999) estimate the transaction costs of a stock from it: informed traders only trade when the value has moved by more than the cost, so on the other days the price stays put.

The formula for the Zero Return Days counts the number of days $$N_{R}$$ with a return $$R_{t}$$ of zero among the N trading days of the period:

$$
\text{Zero Return Days} = \frac{N_{R}}{N}
$$

A share of 0.05 means one trading day in twenty without a price change. The higher the share, the more costly the asset is to trade; a price that is stale because nobody trades, or that is quoted in large ticks, raises it as well.

The Zero Volume Days measure is the share of the trading days of a period on which the asset does not trade at all, the count that Liu (2006) builds his liquidity measure on.

The formula for the Zero Volume Days counts the number of days $$N_{V}$$ with a volume $$V_{t}$$ of zero among the N trading days of the period:

$$
\text{Zero Volume Days} = \frac{N_{V}}{N}
$$

A higher share is a less liquid asset, which can go days without a trade. For an asset that trades every day the share is 0, so the measure separates only the assets that go days without a trade.

The Liu Liquidity Measure (LM) of Liu (2006) is the number of zero-volume days, standardised to a month of 21 trading days and adjusted by the turnover to break ties between stocks with the same count: of two stocks that both trade every day, the one with the lower turnover is the less liquid. Liu shows that a liquidity-augmented CAPM with this measure explains the size and value premia; the 12-month version, LM12, is the main measure of the paper.

The formula for the Liu Liquidity Measure starts from the turnover $$\text{TO}_{x}$$ over x months, the sum of the daily volume $$V_{t}$$ over the weighted average shares outstanding $$S_{t}$$ across the N trading days of those months:

$$
\text{TO}_{x} = \sum_{t=1}^{N} \frac{V_{t}}{S_{t}}
$$

It adds a small turnover term to the number of zero-volume days $$N_{V}$$, with the Deflator 480,000 for one month and 11,000 for longer (the values of Liu, which keep the turnover term below one zero-volume day), and scales the count to 21 trading days per month:

$$
\text{LM}_{x} = \frac{\left(N_{V} + \frac{\frac{1}{\text{TO}_{x}}}{\text{Deflator}}\right) \cdot 21 \cdot x}{N}
$$

The measure is in days: a higher value is a less liquid stock, and the turnover term only orders stocks with the same number of zero-volume days.

**Also known as:**

- Zero Return Days: zero returns, Lesmond-Ogden-Trzcinka measure, LOT zeros, zero-return proportion, trading discontinuity
- Zero Volume Days: zero volume, non-trading days, no-trade days
- Liu Liquidity Measure: Liu's LM, LM12, Liu liquidity, turnover-adjusted zero volume

**References:**

- paper | Zero Return Days: Lesmond, D. A., Ogden, J. P., & Trzcinka, C. A. (1999). "A New Estimate of Transaction Costs." The Review of Financial Studies, 12(5), 1113-1141.
- paper | Zero Volume Days, Liu Liquidity Measure: Liu, W. (2006). "A Liquidity-Augmented Capital Asset Pricing Model." Journal of Financial Economics, 82(3), 631-671.

**Args:**

- <u>period (str, optional):</u> The period counted over. Options are: "weekly", "monthly", "quarterly", "yearly",
"all" (one value over the whole date range). Defaults to "monthly"; Liu's measure is defined for months.
- <u>rolling (int, optional):</u> Count over the last `rolling` periods together (rolling=12 with a monthly
period gives Liu's LM12). At least 2. Defaults to None.
- <u>method (str, optional):</u> The measure. Options are: "zero_return" (Zero Return Days, the share of days
with a return of zero), "zero_volume" (Zero Volume Days, the share of days without volume), "liu"
(Liu Liquidity Measure, which needs the shares outstanding). Defaults to "zero_return".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the measure over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame: The share of days (a decimal) or Liu's measure (in days), with the periods as the
index and the assets as columns.

**Notes:**

- The trading days are the asset's own: a day on which only another asset or the benchmark traded
is not counted. A day with a price but no volume is a zero-volume day.
- N counts the trading days of the period, or of the last `rolling` periods, and x is the number of
months of the Liu Liquidity Measure: 1, or `rolling` with a monthly period (rolling=12 gives LM12).
$$S_{t}$$ is the Weighted Average Shares.
- Liu's measure needs the shares outstanding of the statements, so assets without them (the
benchmark) and periods before the first fiscal period end are NaN.
- Large caps rarely have a day without a price change, so the measures separate small and
less traded stocks.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SNAP", "ETSY", "LYFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-06-30",
)

toolkit.risk.get_zero_trading_days()
```

Which returns:

| Date    |   SNAP |   ETSY |   LYFT |   Benchmark |
|:--------|-------:|-------:|-------:|------------:|
| 2025-01 |      0 | 0      |   0    |           0 |
| 2025-02 |      0 | 0.0526 |   0    |           0 |
| 2025-03 |      0 | 0      |   0    |           0 |
| 2025-04 |      0 | 0      |   0    |           0 |
| 2025-05 |      0 | 0      |   0    |           0 |
| 2025-06 |      0 | 0      |   0.05 |           0 |

---

## get_price_delay
Calculate the price delay of Hou and Moskowitz (2005) per asset and period: how much of the market's news the price takes up only in the weeks after, a measure of the frictions that slow the spread of information.

The price delay of Hou and Moskowitz (2005) measures how much of the market's news the price of an asset takes up only in the weeks after, a measure of the frictions that slow the spread of information. The weekly returns of the asset are regressed on the benchmark's returns of the same week and of the four weeks before. A price that reacts at once has all of its market sensitivity in the same week; a delayed one has part of it in the lagged returns.

The formula for the price delay is as follows:

$$
r_{t} = \alpha + \beta \cdot r_{m,t} + \sum_{n=1}^{4} \delta_{n} \cdot r_{m,t-n} + \epsilon_{t}
$$

$$
r_{t} = \alpha + \beta \cdot r_{m,t} + \epsilon_{t}
$$

$$
D_{1} = 1 - \frac{R_{R}^{2}}{R_{U}^{2}}
$$

$$
D_{2} = \frac{\sum_{n=1}^{4} n \cdot \delta_{n}}{\beta + \sum_{n=1}^{4} \delta_{n}}
$$

$$
D_{3} = \frac{\sum_{n=1}^{4} \frac{n \cdot \delta_{n}}{\text{SE}(\delta_{n})}}{\frac{\beta}{\text{SE}(\beta)} + \sum_{n=1}^{4} \frac{\delta_{n}}{\text{SE}(\delta_{n})}}
$$

Where the first line is the unrestricted and the second the restricted regression, $$R_{U}^{2}$$ and $$R_{R}^{2}$$ their R-squared, $$r_{t}$$ the weekly return of the asset, $$r_{m,t}$$ that of the benchmark, $$\delta_{n}$$ the coefficient of the benchmark return n weeks before and SE the standard error of a coefficient.

$$D_{2}$$ weighs the lagged coefficients by how late they are, and $$D_{3}$$ does so with the coefficients scaled by their precision. Hou and Moskowitz find that the most delayed firms are small, followed by few analysts and institutions, and earn a large premium that the size, value and liquidity premia do not explain.

D1 runs from 0, when all of the market sensitivity comes in the same week, to 1, when none of it does, so a higher D1 means a more delayed price. D2 and D3 weigh the lagged coefficients by how late they are, and a higher value means the response comes later. The lags are measured against the benchmark, so compare stocks over the same benchmark and weeks rather than across different markets.

**Also known as:** Hou-Moskowitz delay, D1 delay, PriceDelayRsq, PriceDelaySlope, PriceDelayTstat.

**References:**

- paper | Hou, K. and Moskowitz, T. J. (2005). "Market Frictions, Price Delay, and the Cross-Section of Expected Returns." The Review of Financial Studies, 18(3), 981-1020.

**Args:**

- <u>period (str, optional):</u> The period each regression runs over. Options are: "quarterly", "yearly", "all" (one
value over the whole date range). Defaults to "yearly", the year of weekly returns of the paper.
- <u>method (str, optional):</u> The delay measure. Options are: "d1" (the share of the R² of the lags),
"d2" (the lag-weighted coefficients), "d3" (the lag-weighted t-statistics). Defaults to "d1".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the delay over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame: The price delay with the periods as the index and the assets as columns.

**Notes:**

- The weekly returns are those of the Toolkit's weekly data (from the Adjusted Close), and the
regressions need at least 12 weeks with the four lagged benchmark returns, so the first four weeks of
the data only serve as lags.
- Hou and Moskowitz estimate the delay per stock and also of portfolios of stocks sorted by it, as
the individual estimates are noisy; a single stock's D2 and D3 can be far outside [0, 1] when its
coefficients nearly cancel.
- The benchmark has no delay against itself.
- $$D_{1}$$, $$D_{2}$$ and $$D_{3}$$ are the D1, D2 and D3 of the result.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "SNAP", "ETSY"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_price_delay()
```

Which returns:

|      |   AAPL |   SNAP |   ETSY |
|:-----|-------:|-------:|-------:|
| 2020 | 0.0726 | 0.3822 | 0.061  |
| 2021 | 0.0183 | 0.2828 | 0.1785 |
| 2022 | 0.0131 | 0.0863 | 0.1098 |
| 2023 | 0.0748 | 0.1119 | 0.063  |
| 2024 | 0.223  | 0.4481 | 0.7619 |
| 2025 | 0.017  | 0.2671 | 0.2373 |

---

## get_trading_cost
Calculate what buying or selling a given amount of each asset is expected to cost through its own price impact, before the order is traded, and how uncertain that cost is.

A large order moves the price against itself. That price impact is the main cost of trading for anyone who trades a meaningful part of the daily volume, and unlike commissions it is not visible beforehand. This pre-trade estimate relates the size of the order to the average daily volume and the volatility of the asset, which explain most of the differences in impact between stocks.

The model of Almgren, Thum, Hauptmann and Li (2005), estimated from almost 30,000 orders in US stocks, splits the impact in two. The permanent impact is the information the market takes from the order and stays. The temporary impact is the price of trading fast and is gone when the order is done. An order traded at an even pace pays half of the permanent impact, as it builds up along the way, and all of the temporary impact.

The formula for the model of Almgren et al. is as follows:

$$
\text{Permanent Impact} = \frac{0.314 \cdot \sigma \cdot X}{V} \cdot \left(\frac{\Theta}{V}\right)^{1/4}
$$

$$
\text{Temporary Impact} = 0.142 \cdot \sigma \cdot \left(\frac{X}{V \cdot T}\right)^{3/5}
$$

$$
\text{Cost} = \frac{\text{Permanent Impact}}{2} + \text{Temporary Impact}
$$

Where X is the order in shares, V the average daily volume, $$\sigma$$ the daily volatility, $$\Theta$$ the shares outstanding and T the horizon in trading days.

The square root law is the empirical regularity that the impact grows with the square root of the size, in which the pace of trading hardly matters (Tóth et al., 2011). The formula for the square root law is as follows:

$$
\text{Impact} = \sigma \cdot \sqrt{\frac{X}{V}}
$$

$$
\text{Cost} = \frac{2}{3} \cdot \text{Impact}
$$

Where the Impact is that at the end of the order and the Cost the average over its shares.

The formula for the timing risk, for both methods, is as follows:

$$
\text{Timing Risk} = \sigma \cdot \sqrt{\frac{T}{3}}
$$

Read the Cost as the expected difference between the average price of the order and the price before it started, as a fraction of the value: 0.001 on an order of 1,000,000 is 1,000. The Timing Risk is the standard deviation around it from the price moving while the order trades. A longer horizon lowers the temporary impact and raises the timing risk. The Volume Share says how large the order is: most orders behind the estimates of Almgren et al. were a few percent of the daily volume or less, so the cost of a much larger one is an extrapolation.

**Also known as:** market impact cost, pre-trade cost estimate, implementation shortfall estimate, slippage, square root law.

**References:**

- paper | Almgren, R., Thum, C., Hauptmann, E. and Li, H. (2005). "Direct Estimation of Equity Market Impact." Risk, 18(7), 58-62.
- paper | Tóth, B., Lempérière, Y., Deremble, C., de Lataillade, J., Kockelkoren, J. and Bouchaud, J.-P. (2011). "Anomalous Price Impact and the Critical Nature of Liquidity in Financial Markets." Physical Review X, 1(2), 021006.

**Args:**

- <u>order_value (float &#124; list[float], optional):</u> The value of the order in the currency of the asset, buying
or selling. One value for every asset or a list with one per asset. Defaults to 1,000,000.
- <u>horizon (float, optional):</u> The trading days the order is spread over, 0.5 for half a day. Defaults to 1.
- <u>method (str, optional):</u> The model. Options are: "almgren" (Almgren, Thum, Hauptmann and Li, 2005),
"square_root" (the square root law). Defaults to "almgren".
- <u>window (int, optional):</u> The number of trading days up to the end date the average volume and the
volatility are measured over. At least 2. Defaults to 63, about three months.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset the Order Shares, Volume Share (of a day), Permanent Impact and Temporary Impact (or
the Impact of the square root law), the Cost and Timing Risk as fractions of the order value, and the Cost
Value in the currency of the asset.

**Notes:**

- The impact comes on top of commissions, taxes and the bid-ask spread of small orders.
- The coefficients of Almgren et al. are averages over US stocks from December 2001 to June 2003. Markets
have changed since, and small or foreign stocks can differ, so use the cost to compare orders and as an order
of magnitude.
- 4 decimals is 1 basis point, more than a small order in a liquid stock costs, so raise the rounding for those.
- The shares outstanding are the Weighted Average Shares of the income statement, which funds and currencies do
not have. The square root law does without.
- The benchmark is left out, as an index is not traded itself.
- The schedule that balances the cost against the timing risk is that of the execution schedule.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SNAP", "ETSY", "LYFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_trading_cost(order_value=10_000_000)
```

Which returns:

|      |     Order Shares |   Volume Share |   Permanent Impact |   Temporary Impact |   Cost |   Timing Risk |   Cost Value |
|:-----|-----------------:|---------------:|-------------------:|-------------------:|-------:|--------------:|-------------:|
| SNAP |      1.23916e+06 |         0.0238 |             0.0005 |             0.0004 | 0.0007 |        0.0167 |      6925.28 |
| ETSY | 180375           |         0.0469 |             0.001  |             0.0007 | 0.0012 |        0.018  |     12265.5  |
| LYFT | 516262           |         0.0335 |             0.0008 |             0.0006 | 0.001  |        0.0184 |      9699.18 |

---

## get_execution_schedule
Calculate how to spread a large order over several days with the model of Almgren and Chriss (2001): the part of the order to have left after each interval, so that the price impact and the risk of waiting are in balance.

Trading an order at once costs the most price impact, and spreading it out leaves the rest of it exposed to the price in the meantime. For a given aversion to risk one schedule minimizes the expected cost plus the risk aversion times the variance of the cost. Without risk aversion that is an even pace; with it, more is traded at the start. It is the standard model behind execution algorithms that target the arrival price.

The formula is as follows:

$$
\text{Holdings}_{k} = \frac{X \cdot S(T - k \cdot \tau)}{S(T)}
$$

$$
S(u) = \exp\left(\kappa \cdot u\right) - \exp\left(-\kappa \cdot u\right)
$$

$$
\kappa = \frac{\ln\left(1 + w + \sqrt{w \cdot (w + 2)}\right)}{\tau}
$$

$$
w = \frac{\tau^{2} \cdot \lambda \cdot \sigma^{2}}{2 \cdot \eta_{a}}
$$

$$
\eta_{a} = \eta - \frac{\gamma \cdot \tau}{2}
$$

$$
\text{Expected Cost} = \frac{\gamma \cdot X^{2}}{2} + \frac{\eta_{a}}{\tau} \cdot \sum_{k=1}^{N} n_{k}^{2}
$$

$$
\text{Timing Risk} = \sigma \cdot \sqrt{\tau \cdot \sum_{k=1}^{N} \text{Holdings}_{k}^{2}}
$$

Where X is the order in shares, T the horizon in days, $$\tau = \frac{T}{N}$$ the length of each of the N intervals, $$n_{k}$$ the shares traded in interval k, $$\lambda$$ the risk aversion, $$\sigma$$ the daily volatility of the price and $$\gamma$$ and $$\eta$$ the permanent and temporary impact per share.

The two impacts come from the model of Almgren et al. (2005) for an even pace, see the trading cost. Its temporary impact is a power of the pace, whereas the schedule has a closed form for a linear one, so $$\eta$$ is set to give the same cost at the even pace.

Read the schedule as the fraction of the order still open at the end of each interval: 0.4 after day 1 means 60% is traded on the first day. In the summary, compare the Cost and the Timing Risk with those of the even pace: the schedule pays the difference in cost to lower the risk. The Half-Life is the time in which the position falls by a factor e without a deadline. When it is much longer than the horizon the schedule is close to even, and when it is much shorter the order is done well before the deadline.

**Also known as:** Almgren-Chriss model, optimal execution, optimal liquidation, implementation shortfall algorithm, trading trajectory.

**References:**

- paper | Almgren, R. and Chriss, N. (2001). "Optimal Execution of Portfolio Transactions." Journal of Risk, 3(2), 5-39.
- paper | Almgren, R., Thum, C., Hauptmann, E. and Li, H. (2005). "Direct Estimation of Equity Market Impact." Risk, 18(7), 58-62.

**Args:**

- <u>order_value (float &#124; list[float], optional):</u> The value of the order in the currency of the asset, buying
or selling. One value for every asset or a list with one per asset. Defaults to 1,000,000.
- <u>horizon (float, optional):</u> The trading days the order must be done in. Defaults to 5.
- <u>intervals (int, optional):</u> The number of equal intervals the horizon is split into. At least 1. Defaults to
5, one per day.
- <u>risk_aversion (float, optional):</u> The extra expected cost accepted to lower the variance of the cost by one,
per unit of currency. 0 gives an even pace. Defaults to 0.000001, as in the example of the paper.
- <u>output (str, optional):</u> The result. Options are: "schedule" (the part of the order left after each interval),
"summary" (the cost and risk of the schedule next to those of an even pace). Defaults to "schedule".
- <u>window (int, optional):</u> The number of trading days up to the end date the average volume and the
volatility are measured over. At least 2. Defaults to 63, about three months.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The fraction of the order left by Day (rows) and asset (columns), or per asset the Cost, Timing
Risk, Even Cost and Even Timing Risk as fractions of the order value and the Half-Life in days.

**Notes:**

- The risk aversion is per unit of currency, so the same value stands for a lower aversion in yen than in
dollars, and a larger order trades relatively faster at the same risk aversion.
- The linear impact overstates the cost of trading much faster than the even pace, where the power law it is
fitted to is flatter.
- The Timing Risk counts the shares left after each interval, as the paper does, so the risk within an interval
is left out and it is lower than that of the trading cost. More intervals bring the two together.
- The expected price does not drift: a view on the direction of the price is not part of the schedule.
- The shares outstanding the impact needs are the Weighted Average Shares of the income statement, which funds
and currencies do not have.
- The benchmark is left out, as an index is not traded itself.
- For your own estimates of the impact, use `execution_model.get_optimal_execution` and
`execution_model.get_schedule_cost`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SNAP", "ETSY", "LYFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_execution_schedule(order_value=10_000_000, risk_aversion=1e-7)
```

Which returns:

|   Day |   SNAP |   ETSY |   LYFT |
|------:|-------:|-------:|-------:|
|     0 | 1      | 1      | 1      |
|     1 | 0.3804 | 0.4369 | 0.3993 |
|     2 | 0.1444 | 0.19   | 0.159  |
|     3 | 0.0539 | 0.0807 | 0.0622 |
|     4 | 0.0179 | 0.0296 | 0.0214 |
|     5 | 0      | 0      | 0      |

---

## get_value_at_risk
Calculate the Value at Risk (VaR) of an investment portfolio or asset's returns: the return that a period only falls below with a small probability alpha, a bad-case loss.

The Value at Risk (VaR) is the return that a period only falls below with a small probability alpha: a 5% VaR of -0.03 means a loss of more than 3% in about one period out of twenty. It answers how bad a bad period gets, in one number.

Risk managers set limits with it (Jorion, 2006), and the Basel rules of 1996 built banks' market-risk capital on it (their current framework of 2019 uses the Expected Shortfall). The VaR is a return (negative for a loss). It does not say how bad the periods beyond it are, so two assets with the same VaR can have very different tails (see the Conditional Value at Risk for that). Assets compare only over the same period and confidence level, and scaling a daily VaR to a longer horizon with the square root of time assumes independent and identically distributed returns, which volatility clustering breaks. The methods differ in how they estimate the tail, from the plain history to fitted distributions and volatility models.

The Historical VaR is the empirical quantile of the returns: no distribution is assumed, the past returns are the distribution.

The formula for the Historical VaR is as follows:

$$
\text{Historical VaR} = \text{Quantile}(\text{Returns}, \alpha)
$$

Where Returns are the past returns and $$\alpha$$ the tail probability (0.05 for the 95% confidence level). The quantile interpolates linearly between the two nearest returns. The Historical VaR depends heavily on the window: one calm year gives a much smaller figure than a window that includes a crisis, and it can never be worse than the worst return in the window.

The Gaussian VaR, also called the parametric or variance-covariance VaR, assumes normally distributed returns.

The formula for the Gaussian VaR is as follows:

$$
\text{Gaussian VaR} = \text{Mean} + z \cdot \text{Std}
$$

Where Mean and Std are the average and the sample standard deviation of the returns (with $$n - 1$$ in the denominator), z the standard normal quantile at $$\alpha$$ and $$\alpha$$ the tail probability (0.05 for the 95% confidence level). It needs only the mean and the standard deviation.

A more negative Gaussian VaR means a larger loss at the chosen confidence level, and a less negative one a smaller loss. Compare it with the Historical VaR over the same window: when the historic figure is clearly further below zero, the returns have fatter tails than the normal distribution, and the Gaussian VaR understates the loss, more so at small alphas. The figure is the mean plus a multiple of the standard deviation, so from one window to the next it moves mostly with the volatility.

The Cornish-Fisher VaR, also called the modified VaR, corrects the Gaussian VaR for the skewness and excess kurtosis of the returns with the Cornish-Fisher expansion of the quantile.

The formula for the Cornish-Fisher VaR starts from the standard normal quantile z at the tail probability $$\alpha$$ (0.05 for the 95% confidence level) and corrects it for the sample skewness S and the sample excess kurtosis K of the returns:

$$
z_{\text{cf}} = z + \frac{\left(z^{2} - 1\right) \cdot S}{6} + \frac{\left(z^{3} - 3 \cdot z\right) \cdot K}{24} - \frac{\left(2 \cdot z^{3} - 5 \cdot z\right) \cdot S^{2}}{36}
$$

The VaR then takes that corrected quantile in place of z in the Gaussian VaR, with Mean and Std the average and the sample standard deviation of the returns (with $$n - 1$$ in the denominator):

$$
\text{Cornish-Fisher VaR} = \text{Mean} + z_{\text{cf}} \cdot \text{Std}
$$

Negative skewness and fat tails make it worse than the Gaussian VaR; for very skewed or fat-tailed returns the expansion itself becomes unreliable.

The Student-T VaR takes the quantile of a Student-T distribution fitted to the returns, which allows for fatter tails than the normal distribution.

The formula for the Student-T VaR is as follows:

$$
\text{Student-T VaR} = \text{Location} + \text{Scale} \cdot \text{InverseStudentT}(\alpha, v)
$$

Where InverseStudentT is the quantile function of the standard Student-T distribution, $$\alpha$$ the tail probability (0.05 for the 95% confidence level), and the degrees of freedom v, Location and Scale are fitted to the returns by maximum likelihood.

Set it beside the Historical VaR at the same alpha: a close match means the fitted tail has the shape of the returns, and a large gap points to a fit that misses the tail. The Student-T scale is not the standard deviation, so the size of this figure cannot be read against the Gaussian VaR as a measure of tail fatness. A short window pins the degrees of freedom down poorly, so the tail is then less certain.

The EVT VaR uses Extreme Value Theory: it fits a Generalized Pareto Distribution to the losses beyond a high threshold only (peaks over threshold) and takes the VaR from that tail.

The formula for the EVT VaR is as follows:

$$
\text{EVT VaR} = -\left(u + \left(\frac{\text{Scale}_{\text{GPD}}}{\xi}\right) \cdot \left(\left(\frac{\alpha}{p}\right)^{-\xi} - 1\right)\right)
$$

Where u is the loss at a high percentile of the losses (the threshold), $$\xi$$ and $$\text{Scale}_{\text{GPD}}$$ the shape and scale of the Generalized Pareto Distribution fitted to the losses above it, p the fraction of losses above it and $$\alpha$$ the tail probability (0.05 for the 95% confidence level). It models the extreme tail directly and suits small alphas, but rests on few observations, so it needs a long history.

The Kernel VaR is a smoothed Historical VaR: the alpha quantile of a Gaussian kernel density of the returns.

The formula for the Kernel VaR first sets the bandwidth h, how far each return is smoothed out, with Silverman's rule from the sample standard deviation Std of the n returns:

$$
h = \text{Std} \cdot \left(\frac{4}{3 \cdot n}\right)^{1/5}
$$

Each return $$\text{Return}_{i}$$ then becomes a small normal curve of width h around it, and the Kernel VaR is the level below which these curves together hold the tail probability $$\alpha$$ (0.05 for the 95% confidence level), with NormalCDF the standard normal distribution function:

$$
\operatorname{mean}\left(\text{NormalCDF}\left(\frac{\text{Kernel VaR} - \text{Return}_{i}}{h}\right)\right) = \alpha
$$

It keeps the shape of the history but moves less from one window to the next than the Historical VaR.

The GARCH VaR is the conditional VaR of the next period: it scales a quantile with the volatility that a GARCH-family model forecasts from the latest returns.

The formula for the GARCH VaR is as follows:

$$
\text{GARCH VaR} = \text{Mu} + \text{Volatility}_{t+1} \cdot \text{InverseF}(\alpha)
$$

Where Mu is the constant mean and $$\text{Volatility}_{t+1}$$ the one-step volatility forecast of a GARCH-family model fitted by maximum likelihood, InverseF the quantile function of its standardized innovations (normal, Student-t or skewed) and $$\alpha$$ the tail probability (0.05 for the 95% confidence level).

A more negative GARCH VaR means the model expects larger losses in the next period than the returns of the whole window suggest. Volatility clusters: a turbulent day tends to follow a turbulent day, and the GARCH VaR builds that in. Compare it with the Gaussian or Historical VaR over the same window: a GARCH VaR well below them says the latest volatility is high, while one close to them or less negative says the market has calmed. It is a forecast for the next period from the latest returns, so it is not the VaR of an average day in the window.

The Filtered Historical VaR, from filtered historical simulation (FHS), combines the GARCH VaR with the Historical VaR: it takes the empirical quantile of the standardized residuals of the GARCH fit instead of a distribution's quantile.

The formula for the Filtered Historical VaR starts from a GARCH-family model fitted to the returns, with a constant mean Mu and a fitted volatility $$\text{Volatility}_{s}$$ for every period s. Dividing each return $$\text{Return}_{s}$$ by the volatility of its own period filters out the volatility clusters and leaves the standardized residuals $$z_{s}$$:

$$
z_{s} = \frac{\text{Return}_{s} - \text{Mu}}{\text{Volatility}_{s}}
$$

The VaR then takes the empirical quantile of these residuals at the tail probability $$\alpha$$ (0.05 for the 95% confidence level) and scales it back up with the model's volatility forecast for the next period, $$\text{Volatility}_{t+1}$$:

$$
\text{Filtered Historical VaR} = \text{Mu} + \text{Volatility}_{t+1} \cdot \text{Quantile}(z, \alpha)
$$

The tail is that of the history, with its skewness and fat tails, scaled to today's volatility: it keeps the strength of the Historical VaR, no assumed distribution, and adds the GARCH VaR's response to the current market.

The Expectile VaR is the alpha expectile of the returns: the level at which the expected gains above it, weighted by alpha, balance the expected losses below it.

The formula for the Expectile VaR is as follows:

$$
\alpha \cdot \mathbb{E}\left[\max\left(\text{Return} - \text{Expectile VaR}, 0\right)\right] = (1 - \alpha) \cdot \mathbb{E}\left[\max\left(\text{Expectile VaR} - \text{Return}, 0\right)\right]
$$

Where E is the expected value over the returns and $$\alpha$$ the tail probability (0.05 for the 95% confidence level). It weighs how large the losses below it are, not only how often they occur, and for an alpha of at most one half it is coherent and elicitable (Bellini, Klar, Müller and Rosazza Gianin, 2014), the only law-invariant risk measure with both properties (Ziegel, 2016).

A more negative Expectile VaR means the losses below it are larger on average, not only more frequent, because the expectile weighs the size of each loss. It lies closer to the mean than the quantile at the same alpha: for normal returns the 1% quantile matches about the 0.15% expectile. Compare it with the Historical VaR at the same alpha: where the two differ, the size of the losses below the level, rather than how often they occur, is what separates them.

**Also known as:**

- Historical VaR: VaR, historical simulation VaR
- Gaussian VaR: parametric VaR, variance-covariance VaR, delta-normal VaR, normal VaR
- Cornish-Fisher VaR: modified VaR, CF VaR
- Student-T VaR: Student-t VaR, t VaR
- EVT VaR: extreme value VaR, peaks over threshold VaR, POT VaR, GPD VaR
- Kernel VaR: kernel density VaR, smoothed historical VaR
- GARCH VaR: GARCH-based VaR, volatility-adjusted VaR
- Filtered Historical VaR: filtered historical simulation, FHS
- Expectile VaR: expectile, expectile-based VaR

**References:**

- paper | Historical VaR, Gaussian VaR: Jorion, P. (2006). "Value at Risk: The New Benchmark for Managing Financial Risk." 3rd edition, McGraw-Hill.
- paper | Gaussian VaR: J.P. Morgan and Reuters (1996). "RiskMetrics Technical Document." 4th edition.
- paper | Cornish-Fisher VaR: Cornish, E.A. and Fisher, R.A. (1938). "Moments and Cumulants in the Specification of Distributions." Revue de l'Institut International de Statistique, 5(4), 307-320.
- paper | Cornish-Fisher VaR: Favre, L. and Galeano, J.A. (2002). "Mean-Modified Value-at-Risk Optimization with Hedge Funds." Journal of Alternative Investments, 5(2), 21-25.
- paper | Kernel VaR: Gourieroux, C., Laurent, J.P. and Scaillet, O. (2000). "Sensitivity Analysis of Values at Risk." Journal of Empirical Finance, 7(3-4), 225-245.
- paper | Kernel VaR: Silverman, B.W. (1986). "Density Estimation for Statistics and Data Analysis." Chapman and Hall.
- paper | EVT VaR, GARCH VaR: McNeil, A.J. and Frey, R. (2000). "Estimation of Tail-Related Risk Measures for Heteroscedastic Financial Time Series: An Extreme Value Approach." Journal of Empirical Finance, 7(3-4), 271-300.
- paper | Filtered Historical VaR: Barone-Adesi, G., Giannopoulos, K. and Vosper, L. (1999). "VaR without Correlations for Portfolios of Derivative Securities." Journal of Futures Markets, 19(5), 583-602.
- paper | Filtered Historical VaR: Hull, J. and White, A. (1998). "Incorporating Volatility Updating into the Historical Simulation Method for Value-at-Risk." Journal of Risk, 1(1), 5-19.
- paper | Expectile VaR: Newey, W.K. and Powell, J.L. (1987). "Asymmetric Least Squares Estimation and Testing." Econometrica, 55(4), 819-847.
- paper | Expectile VaR: Bellini, F., Klar, B., Müller, A. and Rosazza Gianin, E. (2014). "Generalized Quantiles as Risk Measures." Insurance: Mathematics and Economics, 54, 41-48.
- paper | Expectile VaR: Ziegel, J.F. (2016). "Coherence and Elicitability." Mathematical Finance, 26(4), 901-918.
- paper | Historical VaR: Basel Committee on Banking Supervision (1996). "Amendment to the Capital Accord to Incorporate Market Risks."
- paper | Historical VaR: Basel Committee on Banking Supervision (2019). "Minimum capital requirements for market risk."
- library | Referenced against scipy's [gaussian_kde](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.gaussian_kde.html){:target="_blank"} (Kernel VaR)
- library | Referenced against arch's [GARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.GARCH.html){:target="_blank"} (GARCH VaR)
- library | Shares similar logic as PerformanceAnalytics (R)'s [VaR](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/VaR.R#L329){:target="_blank"} (Historical VaR, Gaussian VaR, Cornish-Fisher VaR)
- library | Shares similar logic as empyrical's [value_at_risk](https://github.com/quantopian/empyrical/blob/0.5.5/empyrical/stats.py#L2095){:target="_blank"} (Historical VaR)
- library | Shares similar logic as quantstats' [value_at_risk](https://github.com/ranaroussi/quantstats/blob/v0.0.86/quantstats/stats.py#L2014){:target="_blank"} (Gaussian VaR)
- library | Shares similar logic as Riskfolio-Lib's [VaR_Hist](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.VaR_Hist){:target="_blank"} (Historical VaR)
- library | Shares similar logic as skfolio's [value_at_risk](https://skfolio.org/generated/skfolio.measures.value_at_risk.html){:target="_blank"} (Historical VaR)
- library | Shares similar logic as empyrical's [gpd_risk_estimates](https://github.com/quantopian/empyrical/blob/0.5.5/empyrical/stats.py#L1675){:target="_blank"} (EVT VaR)
- library | Shares similar logic as rugarch (R)'s [ugarchroll](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L1141){:target="_blank"} (GARCH VaR)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>alpha (float, optional):</u> The tail probability for the VaR calculation (e.g., 0.05 for the 95%
confidence level). Defaults to 0.05.
- <u>within_period (bool, optional):</u> Whether to calculate VaR within the specified period or for the entire
period. Thus whether to look at the VaR within a specific year (if period = 'yearly') or look at the entirety
of all years. Defaults to False. Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, VaR is
calculated over a rolling window of this many periods across the full return history instead
of per `period` (e.g. a rolling 60-day VaR). Only available for the historic, GARCH and filtered
historic methods (the number of returns of every fit, at least 100); see `get_var_backtest` for a rolling, out-of-sample VaR path under the other
parametric distributions. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the VaR values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>method (str, optional):</u> The estimator of the VaR, a distribution or a model. Options are: "historic"
(Historical VaR, the empirical quantile), "gaussian" (Gaussian VaR, a normal distribution),
"cornish-fisher" (Cornish-Fisher VaR, the Cornish-Fisher expansion), "studentt" (Student-T VaR, a
Student-T distribution), "evt" (EVT VaR, Extreme Value Theory), "kernel" (Kernel VaR, a Gaussian kernel
density), "garch" (GARCH VaR, a GARCH-family model), "filtered_historic" (Filtered Historical VaR,
filtered historical simulation), "expectile" (Expectile VaR, the alpha expectile). Defaults to "historic".
The parametric distributions use the sample standard deviation; "cornish-fisher" adjusts the gaussian
quantile for the skewness and excess kurtosis of the returns (see `var_model.get_var_cornish_fisher`),
"studentt" uses the quantile of a Student-T distribution fitted by maximum likelihood and "kernel" the
quantile of a Gaussian kernel density of the returns. "garch" fits a GARCH-family model per ticker (and
per period with `within_period`), which takes one to five seconds per fit and needs at least 100 returns;
a ticker or period with fewer is NaN. "filtered_historic" fits the same model.
- <u>threshold_percentile (float, optional):</u> Only used with the "evt" method. The percentile
of losses above which the Generalized Pareto Distribution is fitted; `alpha` can be at most
the share of the losses above the threshold (about 1 - `threshold_percentile`), and a larger
`alpha` raises an InvalidArgumentError. At alpha = 1 - `threshold_percentile` the EVT VaR is
the threshold itself, the historic VaR, so alpha is taken below it. The fit needs at least 10
losses above the threshold (about 100 returns at 0.90); a period with fewer is NaN, with a
logged warning. Defaults to 0.90.
- <u>refit_every (int, optional):</u> Only used with the GARCH and filtered historic methods and `rolling`.
The number of returns between two fits; the fitted model filters the returns in between. Every refit after the
first starts from the previous fit and takes a fraction of a second. Defaults to 21.
- <u>garch_method (str, optional):</u> Only used with the GARCH and filtered historic methods. The variance
model of `get_garch`.
Options are: "garch" (GARCH), "gjr" (GJR-GARCH), "egarch"
(EGARCH), "igarch" (IGARCH), "aparch" (APARCH), "tgarch" (threshold GARCH), "ngarch" (nonlinear GARCH),
"avgarch" (absolute value GARCH), "nagarch" (nonlinear asymmetric GARCH), "component" (component GARCH),
"figarch" (FIGARCH). Defaults to "garch".
- <u>garch_distribution (str, optional):</u> Only used with the GARCH and filtered historic methods. The
innovation distribution.
Options are: "normal" (normal), "t" (Student-t), "skewt" (Hansen's skewed
Student-t), "skewt_fernandez_steel" (Fernández and Steel's skewed Student-t), "ged" (generalized error
distribution), "johnson_su" (Johnson's SU). Defaults to "normal".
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

pd.Series: VaR values with time as the index.

**Notes:**

- The VaR is calculated over the whole period, per period with `within_period` or over each trailing
window of `rolling` returns. With the GARCH and filtered historical methods and `rolling`, the model is
refitted every `refit_every` returns on the `rolling` returns before it, and the value at each date is
the VaR of the next period given the returns up to that date (McNeil and Frey 2000). Their model is
`garch_method` with innovations `garch_distribution`; for the filtered historical VaR the
distribution only serves the fit. The EVT threshold is `threshold_percentile`.
- At an `alpha` of 1 - `threshold_percentile` the EVT VaR is the threshold itself, the historic VaR, so alpha is
taken below it: the default threshold of 0.90 fits the worst 10% of the losses, as McNeil and Frey (2000) do.
- The kernel VaR equals the quantile of scipy's `gaussian_kde` with Silverman's bandwidth. It differs
from PerformanceAnalytics' kernel VaR, which is the kernel estimator of the component VaR of
Epperlein and Smillie (2006) and is not defined for a single asset.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BTCUSD", "ETHUSD", "^GSPC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_value_at_risk(period="yearly", within_period=True)
```

Which returns:

|      |   BTCUSD |   ETHUSD |   ^GSPC |   Benchmark |
|:-----|---------:|---------:|--------:|------------:|
| 2021 |  -0.0626 |  -0.0838 | -0.013  |     -0.0126 |
| 2022 |  -0.0574 |  -0.0742 | -0.0264 |     -0.0263 |
| 2023 |  -0.0312 |  -0.0374 | -0.0138 |     -0.0138 |
| 2024 |  -0.0407 |  -0.0533 | -0.0134 |     -0.0132 |
| 2025 |  -0.0358 |  -0.0569 | -0.0161 |     -0.0165 |

---

## get_conditional_value_at_risk
Calculate the Conditional Value at Risk (CVaR) of an investment portfolio or asset's returns: the average return in the worst $$\alpha$$ share of the periods, how bad the bad cases are.

The Conditional Value at Risk (CVaR), also called the Expected Shortfall (ES), is the average return in the bad periods, those at or below the Value at Risk (VaR). Where the VaR says where the bad periods begin, the CVaR says how bad they are on average.

The formula for the Conditional Value at Risk, taken from the past returns, is as follows:

$$
\text{CVaR} = \frac{\sum_{t=1}^{n} I_{t} \cdot \text{Return}_{t}}{\sum_{t=1}^{n} I_{t}}
$$

Where the n returns $$\text{Return}_{t}$$ are those of the sample and the indicator $$I_{t}$$ is 1 for a return at or below the VaR and 0 otherwise.

A 5% CVaR of -0.045 means that the worst one in twenty periods lose 4.5% on average. It is a return (negative for a loss), at the same $$\alpha$$ always at least as bad as the VaR, and the gap between the two shows how fat the tail is. It rests on the few returns in the tail (a year of daily returns at the 95% confidence level leaves about 12 days), so a single extreme day can move it a lot. Assets compare only over the same period and confidence level. The methods differ in how they estimate the tail, from the plain history to fitted distributions and volatility models.

The CVaR exists because the VaR has two flaws. Artzner, Delbaen, Eber and Heath (1999) set out the properties a coherent risk measure needs, and the VaR fails one of them, subadditivity: the VaR of a portfolio can exceed the sum of the VaRs of its parts, so it can penalise diversification. The VaR also ignores everything beyond its quantile. The CVaR is coherent (Acerbi and Tasche, 2002), and Rockafellar and Uryasev (2000) showed that it can be minimized as a linear program in portfolio optimization. The Basel Committee's minimum capital requirements for market risk (the Fundamental Review of the Trading Book) replaced the 99% VaR with the 97.5% Expected Shortfall.

The Weighted Conditional Value at Risk (Weighted CVaR) combines several tail probabilities $$\alpha_{1}$$ to $$\alpha_{K}$$: it is the weighted sum of the CVaR at each of them.

The formula for the Weighted Conditional Value at Risk is as follows:

$$
\text{Weighted CVaR} = \sum_{k=1}^{K} \text{Weight}_{k} \cdot \text{CVaR}(\alpha_{k})
$$

Where $$\text{CVaR}(\alpha_{k})$$ is the CVaR at the tail probability $$\alpha_{k}$$ and $$\text{Weight}_{k}$$ its weight. With non-negative weights that sum to 1 this is a spectral risk measure (Acerbi, 2002): it weighs the worst returns more than the CVaR at the largest alpha does, and any weighting of the tail can be built from enough tail probabilities.

The Historical CVaR is the average of the returns at or below the Historical VaR: no distribution is assumed, the past returns are the distribution.

The formula for the Historical CVaR first takes the Historical VaR, the empirical quantile of the n returns at the tail probability $$\alpha$$ (0.05 for the 95% confidence level), interpolated linearly between the two nearest returns:

$$
\text{VaR} = \text{Quantile}(\text{Return}, \alpha)
$$

It then averages the returns $$\text{Return}_{t}$$ at or below that VaR, with the indicator $$I_{t}$$ marking those returns:

$$
I_{t} = 1 \quad \text{if } \text{Return}_{t} \leq \text{VaR}
$$

$$
I_{t} = 0 \quad \text{if } \text{Return}_{t} > \text{VaR}
$$

$$
\text{Historical CVaR} = \frac{\sum_{t=1}^{n} I_{t} \cdot \text{Return}_{t}}{\sum_{t=1}^{n} I_{t}}
$$

On an investment of 100,000, a CVaR of -2.48% means that the worst 5% of days cost 2,480 on average. The Historical CVaR depends heavily on the window: a calm year gives a much smaller figure than a window that includes a crisis, and it can never be worse than the worst return in the window.

The Gaussian CVaR, also called the parametric or variance-covariance CVaR, assumes normally distributed returns, for which the average of the tail has a closed form.

The formula for the Gaussian CVaR is as follows:

$$
\text{Gaussian CVaR} = \text{Mean} - \frac{\text{Std} \cdot \text{NormalPDF}(z)}{\alpha}
$$

Where Mean and Std are the average and the sample standard deviation of the returns (with $$n - 1$$ in the denominator), z the standard normal quantile at alpha, NormalPDF the standard normal density and $$\alpha$$ the tail probability (0.05 for the 95% confidence level). At the 95% confidence level the Gaussian CVaR lies about 2.06 standard deviations below the mean, against 1.645 for the Gaussian VaR. It needs only the mean and the standard deviation.

A more negative Gaussian CVaR means a larger average loss in the worst alpha share of periods, and it is always further below zero than the Gaussian VaR at the same alpha. Set it against the Historical CVaR at the same alpha: where the historic figure lies further below, the average tail loss is heavier than a normal distribution implies. Because it is set by the mean and the standard deviation alone, it changes only as those two move.

The Cornish-Fisher CVaR, also called the modified CVaR or modified Expected Shortfall, corrects the Gaussian CVaR for the skewness and excess kurtosis of the returns. It averages the returns below the Cornish-Fisher quantile under the Edgeworth expansion of their density, the density that belongs to the same skewness and excess kurtosis, which has a closed form (Boudt, Peterson and Croux, 2008).

The formula for the Cornish-Fisher CVaR first corrects the standard normal quantile z at the tail probability $$\alpha$$ (0.05 for the 95% confidence level) for the sample skewness S and the sample excess kurtosis K of the returns with the Cornish-Fisher expansion:

$$
h = z + \frac{\left(z^{2} - 1\right) \cdot S}{6} + \frac{\left(z^{3} - 3 \cdot z\right) \cdot K}{24} - \frac{\left(2 \cdot z^{3} - 5 \cdot z\right) \cdot S^{2}}{36}
$$

The average standardized loss E below h under the Edgeworth density then follows from the standard normal density NormalPDF at h:

$$
E = \frac{\text{NormalPDF}(h) \cdot \left(1 + \frac{h^{3} \cdot S}{6} + \frac{\left(h^{6} - 9 \cdot h^{4} + 9 \cdot h^{2} + 3\right) \cdot S^{2}}{72} + \frac{\left(h^{4} - 2 \cdot h^{2} - 1\right) \cdot K}{24}\right)}{\alpha}
$$

The CVaR scales it with Mean and Std, the average and the sample standard deviation of the returns (with $$n - 1$$ in the denominator), and is never less negative than the Cornish-Fisher VaR (Mean + h * Std):

$$
\text{Cornish-Fisher CVaR} = \text{Mean} - \text{Std} \cdot \max\left(E, -h\right)
$$

Negative skewness and fat tails make it worse than the Gaussian CVaR, and without skewness and excess kurtosis it is the Gaussian CVaR. The expansion is only a valid distribution for moderate skewness and excess kurtosis (Maillard, 2012); beyond that E can fall below the VaR, and the CVaR is then the Cornish-Fisher VaR.

The Student-T CVaR averages the tail of a Student-T distribution fitted to the returns, which allows for fatter tails than the normal distribution.

The formula for the Student-T CVaR first takes the quantile t of the standard Student-T distribution with v degrees of freedom at $$1 - \alpha$$, with $$\alpha$$ the tail probability (0.05 for the 95% confidence level) and InverseStudentT the quantile function of that distribution:

$$
t = \text{InverseStudentT}(1 - \alpha, v)
$$

The average of the tail then follows in closed form from the density StudentTPDF of that distribution at t, shifted and scaled by the fitted Location and Scale:

$$
\text{Student-T CVaR} = \text{Location} - \frac{\frac{\text{Scale} \cdot \left(v + t^{2}\right)}{v - 1} \cdot \text{StudentTPDF}(t, v)}{\alpha}
$$

Where v, Location and Scale are fitted to the returns by maximum likelihood. The tail only has a mean for more than one degree of freedom.

Compare it with the Student-T VaR at the same alpha: the difference between the two is the average loss beyond the level, which the CVaR adds to the VaR. The Student-T scale is not the standard deviation, so read it against the Historical CVaR rather than the Gaussian one. As the fitted degrees of freedom approach one, the tail mean and so the CVaR grow without bound, which is why a fit at one or below gives no value.

The Laplace CVaR assumes a Laplace (double exponential) distribution of the returns, whose tails decay exponentially and so are fatter than those of the normal distribution.

The formula for the Laplace CVaR first sets the scale b of the Laplace distribution so that its variance, $$2 \cdot b^{2}$$, matches the sample variance of the returns, with Std the sample standard deviation (with $$n - 1$$ in the denominator):

$$
b = \frac{\text{Std}}{\sqrt{2}}
$$

The average of the tail then has a closed form for a tail probability $$\alpha$$ (0.05 for the 95% confidence level) of at most one half, with Mean the average return:

$$
\text{Laplace CVaR} = \text{Mean} - b \cdot \left(1 - \ln\left(2 \cdot \alpha\right)\right)
$$

At the 95% confidence level the Laplace CVaR lies about 2.34 standard deviations below the mean, against about 2.06 for the Gaussian CVaR with the same mean and standard deviation.

The Logistic CVaR assumes a logistic distribution of the returns, bell-shaped like the normal distribution but with somewhat fatter tails.

The formula for the Logistic CVaR first sets the scale s of the logistic distribution so that its variance, $$\frac{\pi^{2} \cdot s^{2}}{3}$$, matches the sample variance of the returns, with Std the sample standard deviation (with $$n - 1$$ in the denominator):

$$
s = \frac{\text{Std} \cdot \sqrt{3}}{\pi}
$$

The average of the tail then has a closed form, with Mean the average return and $$\alpha$$ the tail probability (0.05 for the 95% confidence level):

$$
\text{Logistic CVaR} = \text{Mean} - s \cdot \ln\left(\frac{(1 - \alpha)^{1 - 1/\alpha}}{\alpha}\right)
$$

At the 95% confidence level the Logistic CVaR lies about 2.19 standard deviations below the mean, between the Gaussian CVaR (about 2.06) and the Laplace CVaR (about 2.34) with the same mean and standard deviation.

The EVT CVaR uses Extreme Value Theory: it fits a Generalized Pareto Distribution to the losses beyond a high threshold only (peaks over threshold) and averages the tail of that distribution.

The formula for the EVT CVaR starts from the EVT VaR as a positive loss, with u the loss at a high percentile of the losses (the threshold), $$\xi$$ and $$\text{Scale}_{\text{GPD}}$$ the shape and scale of the Generalized Pareto Distribution fitted to the losses above it, p the fraction of losses above it and $$\alpha$$ the tail probability (0.05 for the 95% confidence level):

$$
\text{VaR}_{\text{Loss}} = u + \left(\frac{\text{Scale}_{\text{GPD}}}{\xi}\right) \cdot \left(\left(\frac{\alpha}{p}\right)^{-\xi} - 1\right)
$$

The losses beyond the VaR exceed it on average by the mean excess of the Generalized Pareto Distribution, which rises linearly with the level, and the CVaR is the resulting average loss as a return:

$$
\text{EVT CVaR} = -\frac{\text{VaR}_{\text{Loss}} + \text{Scale}_{\text{GPD}} - \xi \cdot u}{1 - \xi}
$$

It models the extreme tail directly and suits small alphas, but rests on few observations, so it needs a long history. A larger shape $$\xi$$ means a fatter tail; for a shape of 1 or more the tail has no mean and the EVT CVaR does not exist, while the EVT VaR still does.

The Kernel CVaR is a smoothed Historical CVaR: the average return below the Kernel VaR under a Gaussian kernel density of the returns.

The formula for the Kernel CVaR first sets the bandwidth h, how far each return is smoothed out, with Silverman's rule from the sample standard deviation Std of the n returns:

$$
h = \text{Std} \cdot \left(\frac{4}{3 \cdot n}\right)^{1/5}
$$

Each return $$\text{Return}_{i}$$ then becomes a small normal curve of width h around it, and the Kernel VaR is the level below which these curves together hold the tail probability $$\alpha$$ (0.05 for the 95% confidence level), with NormalCDF the standard normal distribution function:

$$
\operatorname{mean}\left(\text{NormalCDF}\left(\frac{\text{Kernel VaR} - \text{Return}_{i}}{h}\right)\right) = \alpha
$$

The Kernel CVaR is the average of the smoothed density below that level, which has a closed form in the distance $$u_{i}$$ of each return to the Kernel VaR, with NormalPDF the standard normal density:

$$
u_{i} = \frac{\text{Kernel VaR} - \text{Return}_{i}}{h}
$$

$$
\text{Kernel CVaR} = \frac{\operatorname{mean}\left(\text{Return}_{i} \cdot \text{NormalCDF}(u_{i}) - h \cdot \text{NormalPDF}(u_{i})\right)}{\alpha}
$$

It keeps the shape of the history but moves less from one window to the next than the Historical CVaR.

The GARCH CVaR is the conditional CVaR of the next period: it scales the average tail of the standardized innovations of a GARCH-family model with the volatility that the model forecasts from the latest returns.

The formula for the GARCH CVaR first takes the expected shortfall $$\text{ES}_{z}$$ of the standardized innovations z of the model (normal, Student-t or skewed), the average of z below its own $$\alpha$$ quantile, with InverseF the quantile function of their distribution, $$\alpha$$ the tail probability (0.05 for the 95% confidence level) and the indicator I marking the tail:

$$
I = 1 \quad \text{if } z \leq \text{InverseF}(\alpha)
$$

$$
I = 0 \quad \text{if } z > \text{InverseF}(\alpha)
$$

$$
\text{ES}_{z} = \frac{\mathbb{E}\left[z \cdot I\right]}{\alpha}
$$

The CVaR then scales it with the forecast of the model, with Mu the constant mean and $$\text{Volatility}_{t+1}$$ the one-step volatility forecast of the GARCH-family model fitted by maximum likelihood:

$$
\text{GARCH CVaR} = \text{Mu} + \text{Volatility}_{t+1} \cdot \text{ES}_{z}
$$

Volatility clusters: a turbulent day tends to follow a turbulent day. The GARCH CVaR builds that in, so it responds to the latest volatility where a CVaR estimated from the returns of the period weighs every return equally: it rises quickly in a turbulent market and falls back as the market calms. That makes it the CVaR of tomorrow given today, rather than the CVaR of an average day of the period.

The Filtered Historical CVaR, from filtered historical simulation (FHS), combines the GARCH CVaR with the Historical CVaR: it averages the empirical tail of the standardized residuals of the GARCH fit instead of the tail of an assumed distribution.

The formula for the Filtered Historical CVaR starts from a GARCH-family model fitted to the n returns, with a constant mean Mu and a fitted volatility $$\text{Volatility}_{s}$$ for every period s. Dividing each return $$\text{Return}_{s}$$ by the volatility of its own period filters out the volatility clusters and leaves the standardized residuals $$z_{s}$$:

$$
z_{s} = \frac{\text{Return}_{s} - \text{Mu}}{\text{Volatility}_{s}}
$$

It then averages the residuals at or below their empirical quantile at the tail probability $$\alpha$$ (0.05 for the 95% confidence level), with the indicator $$I_{s}$$ marking those residuals:

$$
I_{s} = 1 \quad \text{if } z_{s} \leq \text{Quantile}(z, \alpha)
$$

$$
I_{s} = 0 \quad \text{if } z_{s} > \text{Quantile}(z, \alpha)
$$

$$
\text{ES}_{z} = \frac{\sum_{s=1}^{n} I_{s} \cdot z_{s}}{\sum_{s=1}^{n} I_{s}}
$$

The CVaR scales that average back up with the volatility forecast of the model for the next period, $$\text{Volatility}_{t+1}$$:

$$
\text{Filtered Historical CVaR} = \text{Mu} + \text{Volatility}_{t+1} \cdot \text{ES}_{z}
$$

The tail is that of the history, with its skewness and fat tails, scaled to today's volatility: it keeps the strength of the Historical CVaR, no assumed distribution, and adds the GARCH CVaR's response to the current market.

**Also known as:**

- Historical CVaR: CVaR, conditional value at risk, expected shortfall, ES, expected tail loss, ETL, average value at risk, AVaR, historical simulation CVaR
- Gaussian CVaR: parametric CVaR, variance-covariance CVaR, normal CVaR, Gaussian expected shortfall
- Cornish-Fisher CVaR: modified CVaR, modified expected shortfall, mES, CF CVaR
- Student-T CVaR: Student-t CVaR, t CVaR, Student-t expected shortfall
- Laplace CVaR: double exponential CVaR, Laplace expected shortfall
- Logistic CVaR: logistic expected shortfall
- EVT CVaR: extreme value CVaR, peaks over threshold CVaR, POT CVaR, GPD expected shortfall
- Kernel CVaR: kernel density CVaR, kernel expected shortfall, smoothed historical CVaR
- GARCH CVaR: GARCH expected shortfall, conditional expected shortfall, volatility-adjusted CVaR
- Filtered Historical CVaR: filtered historical simulation CVaR, FHS expected shortfall
- Weighted CVaR: WCVaR

**References:**

- paper | Conditional Value at Risk: Artzner, P., Delbaen, F., Eber, J.-M. and Heath, D. (1999). "Coherent Measures of Risk." Mathematical Finance, 9(3), 203-228.
- paper | Historical CVaR: Acerbi, C. and Tasche, D. (2002). "On the Coherence of Expected Shortfall." Journal of Banking & Finance, 26(7), 1487-1503.
- paper | Historical CVaR: Rockafellar, R.T. and Uryasev, S. (2000). "Optimization of Conditional Value-at-Risk." Journal of Risk, 2(3), 21-41.
- paper | Conditional Value at Risk: Basel Committee on Banking Supervision (2019). "Minimum capital requirements for market risk."
- paper | Weighted CVaR: Acerbi, C. (2002). "Spectral Measures of Risk: A Coherent Representation of Subjective Risk Aversion." Journal of Banking & Finance, 26(7), 1505-1518.
- paper | Weighted CVaR: Cajas, D. (2021). "OWA Portfolio Optimization: A Disciplined Convex Programming Framework." SSRN Electronic Journal.
- paper | Cornish-Fisher CVaR: Boudt, K., Peterson, B.G. and Croux, C. (2008). "Estimation and decomposition of downside risk for portfolios with non-normal returns." Journal of Risk, 11(2), 79-103.
- paper | Cornish-Fisher CVaR: Cornish, E.A. and Fisher, R.A. (1938). "Moments and Cumulants in the Specification of Distributions." Revue de l'Institut International de Statistique, 5(4), 307-320.
- paper | Cornish-Fisher CVaR: Maillard, D. (2012). "A User's Guide to the Cornish Fisher Expansion." SSRN Working Paper 1997178.
- paper | EVT CVaR, GARCH CVaR: McNeil, A.J. and Frey, R. (2000). "Estimation of Tail-Related Risk Measures for Heteroscedastic Financial Time Series: An Extreme Value Approach." Journal of Empirical Finance, 7(3-4), 271-300.
- paper | Kernel CVaR: Scaillet, O. (2004). "Nonparametric Estimation and Sensitivity Analysis of Expected Shortfall." Mathematical Finance, 14(1), 115-129.
- paper | Kernel CVaR: Silverman, B.W. (1986). "Density Estimation for Statistics and Data Analysis." Chapman and Hall.
- paper | Filtered Historical CVaR: Barone-Adesi, G., Giannopoulos, K. and Vosper, L. (1999). "VaR without Correlations for Portfolios of Derivative Securities." Journal of Futures Markets, 19(5), 583-602.
- library | Referenced against scipy's [gaussian_kde](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.gaussian_kde.html){:target="_blank"} (Kernel CVaR)
- library | Referenced against PerformanceAnalytics (R)'s [ES](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/PortfolioRisk.R#L156){:target="_blank"} (Cornish-Fisher CVaR)
- library | Shares similar logic as PerformanceAnalytics (R)'s [ES](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/ES.R#L245){:target="_blank"} (Historical CVaR, Gaussian CVaR)
- library | Shares similar logic as empyrical's [conditional_value_at_risk](https://github.com/quantopian/empyrical/blob/0.5.5/empyrical/stats.py#L2115){:target="_blank"} (Historical CVaR)
- library | Shares similar logic as quantstats' [conditional_value_at_risk](https://github.com/ranaroussi/quantstats/blob/v0.0.86/quantstats/stats.py#L2086){:target="_blank"} (Historical CVaR)
- library | Shares similar logic as Riskfolio-Lib's [CVaR_Hist](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.CVaR_Hist){:target="_blank"} (Historical CVaR)
- library | Shares similar logic as skfolio's [cvar](https://skfolio.org/generated/skfolio.measures.cvar.html){:target="_blank"} (Historical CVaR)
- library | Shares similar logic as empyrical's [gpd_risk_estimates](https://github.com/quantopian/empyrical/blob/0.5.5/empyrical/stats.py#L1675){:target="_blank"} (EVT CVaR)
- library | Shares similar logic as Riskfolio-Lib's [owa_wcvar](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#OwaWeights.owa_wcvar){:target="_blank"} (Weighted CVaR)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>alpha (float &#124; list[float], optional):</u> The tail probability for the CVaR calculation (e.g., 0.05 for
the 95% confidence level), or a list of them for the Weighted CVaR. Defaults to 0.05.
- <u>within_period (bool, optional):</u> Whether to calculate CVaR within the specified period or for the entire
period. Thus whether to look at the CVaR within a specific year (if period = 'yearly') or look at the entirety
of all years. Defaults to False. Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, CVaR is
calculated over a rolling window of this many periods across the full return history instead
of per `period` (e.g. a rolling 60-day CVaR). Only available for the historic, GARCH and filtered
historic methods (the number of returns of every fit, at least 100); see `get_acerbi_szekely_test` for a rolling, out-of-sample CVaR path under the
other parametric distributions. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the CVaR values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>method (str, optional):</u> The estimator of the CVaR, a distribution or a model. Options are: "historic"
(Historical CVaR, the empirical tail average), "gaussian" (Gaussian CVaR, a normal distribution),
"cornish-fisher" (Cornish-Fisher CVaR, the Cornish-Fisher expansion), "studentt" (Student-T CVaR, a
Student-T distribution), "laplace" (Laplace CVaR, a Laplace distribution), "logistic" (Logistic CVaR, a
logistic distribution), "evt" (EVT CVaR, Extreme Value Theory), "kernel" (Kernel CVaR, a Gaussian kernel
density), "garch" (GARCH CVaR, a GARCH-family model), "filtered_historic" (Filtered Historical CVaR,
filtered historical simulation). Defaults to "historic". "garch" and
"filtered_historic" fit a GARCH-family model per ticker (and per period with `within_period`), see
`get_value_at_risk`.
- <u>threshold_percentile (float, optional):</u> Only used with the "evt" method. The percentile
of losses above which the Generalized Pareto Distribution is fitted; `alpha` can be at most
the share of the losses above the threshold (about 1 - `threshold_percentile`), and a larger
`alpha` raises an InvalidArgumentError. At alpha = 1 - `threshold_percentile` the EVT VaR is
the threshold itself, the historic VaR, so alpha is taken below it. The fit needs at least 10
losses above the threshold (about 100 returns at 0.90); a period with fewer is NaN, with a
logged warning. Defaults to 0.90.
- <u>alpha_weights (list[float] &#124; None, optional):</u> The weight of the CVaR at each tail probability in `alpha`,
non-negative and summing to 1. Defaults to None, which weighs every tail probability equally.
- <u>refit_every (int, optional):</u> Only used with the GARCH and filtered historic methods and `rolling`.
The number of returns between two fits. Defaults to 21.
- <u>garch_method (str, optional):</u> Only used with the GARCH and filtered historic methods. The variance
model of `get_garch`.
Options are: "garch" (GARCH), "gjr" (GJR-GARCH), "egarch"
(EGARCH), "igarch" (IGARCH), "aparch" (APARCH), "tgarch" (threshold GARCH), "ngarch" (nonlinear GARCH),
"avgarch" (absolute value GARCH), "nagarch" (nonlinear asymmetric GARCH), "component" (component GARCH),
"figarch" (FIGARCH). Defaults to "garch".
- <u>garch_distribution (str, optional):</u> Only used with the GARCH and filtered historic methods. The
innovation distribution.
Options are: "normal" (normal), "t" (Student-t), "skewt" (Hansen's skewed
Student-t), "skewt_fernandez_steel" (Fernández and Steel's skewed Student-t), "ged" (generalized error
distribution), "johnson_su" (Johnson's SU). Defaults to "normal".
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

pd.Series: CVaR values with time as the index.

**Notes:**

- With a list of tail probabilities in `alpha`, the result is the Weighted CVaR with the weights
`alpha_weights` (equal weights by default); each CVaR in it uses the chosen `method`.
- The Student-T CVaR is NaN for $$v \leq 1$$, the Laplace CVaR for an `alpha` above 0.5 and the EVT CVaR for a
shape $$\xi \geq 1$$, each with a logged warning. The EVT threshold is `threshold_percentile`.
- At an `alpha` of 1 - `threshold_percentile` the EVT VaR is the threshold itself, the historic VaR, so alpha is
taken below it: the default threshold of 0.90 fits the worst 10% of the losses, as McNeil and Frey (2000) do.
- PerformanceAnalytics' modified ES computes the Cornish-Fisher CVaR with the moment estimators (the
standard deviation with n in the denominator, skewness and kurtosis from the population moments), where the
Toolkit uses the sample standard deviation and the bias-corrected skewness and excess kurtosis of the
Cornish-Fisher VaR; the two agree as the sample grows.
- The GARCH and filtered historical CVaR use the model `garch_method` with innovations `garch_distribution`
and a constant mean; with `rolling` the model is refitted every `refit_every` returns, as for the GARCH Value
at Risk (McNeil and Frey 2000). For the filtered historical CVaR the distribution
only serves the fit.
- Riskfolio-Lib's Weighted CVaR applies the ordered weighted average weights of its CVaR, the exact
tail average of Rockafellar and Uryasev (2002) that counts the return at the boundary with a fraction,
where the historic CVaR here averages the returns up to the interpolated quantile; the weighted sum is
the same, so the two differ by the difference of the CVaR estimators. Riskfolio-Lib reports the loss
as a positive number, the Toolkit as a return.
- The kernel CVaR equals the mean below the quantile of scipy's `gaussian_kde` with Silverman's
bandwidth. PerformanceAnalytics' kernel ES is defined for the component
Expected Shortfall of a portfolio only.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "CVX", "COP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_conditional_value_at_risk()
```

Which returns:

|           |   Value |
|:----------|--------:|
| XOM       | -0.0359 |
| CVX       | -0.0383 |
| COP       | -0.0532 |
| Benchmark | -0.0275 |

---

## get_generalized_pareto_fit
Fit a Generalized Pareto Distribution to the losses above a threshold (Peak-over-Threshold): how heavy the tail of each asset's losses is, with the shape and scale behind the Extreme Value Theory VaR.

The Generalized Pareto Distribution (GPD) describes the losses above a high threshold. By the Pickands-Balkema-de Haan theorem, these losses follow a GPD for a wide class of return distributions, which is the basis of the Peak-over-Threshold method of Extreme Value Theory. The shape $$\xi$$ says how heavy the tail is: above 0 a power-law tail (as Student-t returns, with tail index $$\frac{1}{\xi}$$), 0 an exponential tail (as normal returns) and below 0 a tail with a finite end point.

The formula for the Generalized Pareto fit is as follows:

$$
\text{Loss}_{i} = -\text{Return}_{i}
$$

$$
y_{i} = \text{Loss}_{i} - u
$$

$$
\ln\left(f(y)\right) = -\ln\left(\beta\right) - \left(1 + \frac{1}{\xi}\right) \cdot \ln\left(1 + \frac{\xi \cdot y}{\beta}\right)
$$

$$
\text{Shape Standard Error} = \frac{1 + \xi}{\sqrt{N_{u}}}
$$

$$
\text{Scale Standard Error} = \beta \cdot \sqrt{\frac{2 \cdot (1 + \xi)}{N_{u}}}
$$

$$
\text{Exceedance Probability} = \frac{N_{u}}{n}
$$

Where $$\text{Return}_{i}$$ are the returns of the asset, u the threshold, $$y_{i}$$ the excesses of every $$\text{Loss}_{i} > u$$, f the density of the GPD, $$N_{u}$$ the number of losses above u and n the number of returns. The shape $$\xi$$ and the scale beta maximize the sum of $$\ln\left(f(y_{i})\right)$$: the Maximum Likelihood fit maximizes the profile likelihood in $$\theta = \frac{\xi}{\beta}$$ (Grimshaw 1993), and the standard errors are the asymptotic ones of Smith (1987), which hold for $$\xi > -0.5$$ (NaN below).

The fitted shape and scale give the Extreme Value Theory VaR and CVaR. The EVT VaR at a tail probability alpha is $$u + \left(\frac{\beta}{\xi}\right) \cdot \left(\left(\frac{\alpha}{p}\right)^{-\xi} - 1\right)$$ as a loss, with p the Exceedance Probability and the exponential limit $$u - \beta \cdot \ln\left(\frac{\alpha}{p}\right)$$ at $$\xi = 0$$. A shape of 1 or more means the tail has no mean, so the EVT CVaR is NaN. The fit depends on the threshold, and the Mean Excess Function helps to choose one.

**Also known as:** GPD fit, peaks over threshold, POT, extreme value theory tail fit.

**References:**

- paper | Smith, R.L. (1987). "Estimating Tails of Probability Distributions." The Annals of Statistics, 15(3), 1174-1207.
- paper | Grimshaw, S.D. (1993). "Computing Maximum Likelihood Estimates for the Generalized Pareto Distribution." Technometrics, 35(2), 185-191.
- paper | McNeil, A.J. and Frey, R. (2000). "Estimation of Tail-Related Risk Measures for Heteroscedastic Financial Time Series: An Extreme Value Approach." Journal of Empirical Finance, 7(3-4), 271-300.
- paper | McNeil, A.J., Frey, R. and Embrechts, P. (2015). "Quantitative Risk Management: Concepts, Techniques and Tools." Revised Edition, Princeton University Press, Section 5.2.
- library | Referenced against scipy's [genpareto](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.genpareto.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>threshold_percentile (float, optional):</u> The percentile of losses above which the GPD is fitted
(e.g. 0.90 fits the GPD on the worst 10% of losses). Defaults to 0.90.
- <u>threshold (float &#124; None, optional):</u> A loss threshold as a positive decimal (0.03 fits the GPD to
the losses beyond 3%), which replaces `threshold_percentile`. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None,
which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The threshold, the number of exceedances, the exceedance probability, the shape,
the scale and their standard errors, per asset. The fit needs at least 10 losses above the
threshold; with fewer the shape, scale and standard errors are NaN.

**Notes:**

- scipy's genpareto.fit with the location fixed at 0 maximizes the same likelihood with a Nelder-Mead
search; the estimates agree to about four significant digits and its log-likelihood is never higher.
- The threshold u is the `threshold_percentile` percentile of the losses (linear interpolation) or the given
threshold.
- Related measures: `get_value_at_risk`, `get_conditional_value_at_risk`, `get_mean_excess_function`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BTCUSD", "^GSPC", "GCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_generalized_pareto_fit()
```

Which returns:

|                        |   BTCUSD |    ^GSPC |    GCUSD |   Benchmark |
|:-----------------------|---------:|---------:|---------:|------------:|
| Threshold              |   0.0315 |   0.0116 |   0.0113 |      0.0118 |
| Exceedances            | 183      | 126      | 130      |    126      |
| Exceedance Probability |   0.1003 |   0.1005 |   0.1006 |      0.1005 |
| Shape (xi)             |   0.0296 |   0.0425 |   0.0415 |      0.0893 |
| Scale (beta)           |   0.022  |   0.0074 |   0.007  |      0.0069 |
| Shape Standard Error   |   0.0761 |   0.0929 |   0.0913 |      0.097  |
| Scale Standard Error   |   0.0023 |   0.001  |   0.0009 |      0.0009 |

---

## get_mean_excess_function
Calculate the Mean Excess Function of the losses: the average amount by which the losses exceed a range of thresholds, the plot used to choose the threshold of a Generalized Pareto fit.

The Mean Excess Function gives, for a range of thresholds, the average amount by which the losses exceed each threshold. Its plot helps to choose the threshold of a Generalized Pareto fit: above a threshold where the losses follow a Generalized Pareto Distribution, the mean excess is a straight line in the threshold with slope $$\frac{\xi}{1 - \xi}$$, rising for a heavy (power-law) tail, flat for an exponential tail and falling for a tail with an end point.

The formula for the Mean Excess Function is as follows:

$$
\text{Loss}_{i} = -\text{Return}_{i}
$$

$$
e(u) = \frac{\sum_{i=1}^{n} \max\left(\text{Loss}_{i} - u, 0\right)}{N_{u}}
$$

Where $$\text{Return}_{i}$$ are the n returns, u the threshold and $$N_{u}$$ the number of losses above u, so $$e(u)$$ is the average excess of those losses.

A good threshold for the Generalized Pareto fit and the Extreme Value Theory VaR is the lowest one above which the line is close to straight; the last points rest on a handful of losses and are noisy.

**Also known as:** mean excess plot, mean residual life plot, ME plot.

**References:**

- paper | Davison, A.C. and Smith, R.L. (1990). "Models for Exceedances over High Thresholds." Journal of the Royal Statistical Society, Series B, 52(3), 393-442.
- paper | McNeil, A.J., Frey, R. and Embrechts, P. (2015). "Quantitative Risk Management: Concepts, Techniques and Tools." Revised Edition, Princeton University Press, Section 5.2.

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>quantiles (list[float] &#124; None, optional):</u> The quantiles of the losses to use as thresholds, each
between 0 and 1. Defaults to None, which uses 0.80, 0.81, ..., 0.99.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None,
which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The threshold, the mean excess and the number of exceedances for each quantile,
with a top-level column per asset.

**Notes:**

- The thresholds u are the quantiles of each asset's losses at each of the given quantiles (linear
interpolation).
- Related measures: `get_generalized_pareto_fit`, `get_value_at_risk`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BTCUSD", "^GSPC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_mean_excess_function(quantiles=[0.9, 0.95, 0.975, 0.99], show_columns="Mean Excess")
```

Which returns:

|   Quantile |   BTCUSD |   ^GSPC |   Benchmark |
|-----------:|---------:|--------:|------------:|
|      0.9   |   0.0227 |  0.0078 |      0.0076 |
|      0.95  |   0.0227 |  0.0083 |      0.0082 |
|      0.975 |   0.0243 |  0.0091 |      0.0093 |
|      0.99  |   0.0252 |  0.0086 |      0.0095 |

---

## get_entropic_value_at_risk
Calculate the Entropic Value at Risk (EVaR) of an investment portfolio or asset's returns: an upper bound on the VaR and CVaR from the Chernoff inequality, the most conservative of the three.

The Entropic Value at Risk (EVaR) of Ahmadi-Javid (2012) is an upper bound on the Value at Risk (VaR) and the Conditional Value at Risk (CVaR) at the same confidence level, obtained from the Chernoff inequality. It is the most conservative of the three and, like the CVaR, a coherent risk measure.

The EVaR can assume normally distributed returns, for which the Chernoff bound has a closed form.

The formula for the Entropic Value at Risk with normally distributed returns is as follows:

$$
\text{EVaR} = \text{Mean} - \text{Std} \cdot \sqrt{-2 \cdot \ln\left(\alpha\right)}
$$

Where Mean is the average return, Std the sample standard deviation (with $$n - 1$$ in the denominator) and alpha the tail probability (0.05 for the 95% confidence level). It is an upper bound of the gaussian VaR and CVaR at the same confidence level.

A more negative Gaussian EVaR means a larger loss at the chosen alpha, and it is the most conservative of the three measures at that alpha, so it sits at or below the Gaussian CVaR and VaR. The gap to the Gaussian CVaR is slack in the Chernoff bound rather than extra risk in the returns, so compare it with the Historic EVaR over the same window as well. Since it uses only the mean and the standard deviation of the returns, it does not reflect their skewness or fat tails, and at high confidence levels it can be less severe than the historical CVaR of an asset with heavy tails.

The Historic Entropic Value at Risk uses the empirical moment generating function of the returns instead of the normal distribution, so it reflects their skewness and fat tails.

The formula for the Historic Entropic Value at Risk is as follows:

$$
\text{EVaR} = -\min\left(z \cdot \ln\left(\frac{\operatorname{mean}\left(\exp\left(-\frac{\text{Return}_{i}}{z}\right)\right)}{\alpha}\right)\right)
$$

Where the minimum (the infimum) runs over $$z > 0$$, the risk aversion of the entropic risk measure, and the mean runs over the n returns. It always lies between the historical CVaR and the worst return: when the worst return holds a share of the returns of at least alpha (for instance fewer than 20 returns at an alpha of 0.05), the EVaR is that worst return.

A more negative Historic EVaR means a larger loss at the chosen alpha. A figure equal to the worst return says the window has too few returns to resolve the tail at that alpha.

**Also known as:** EVaR, entropic VaR.

**References:**

- paper | Ahmadi-Javid, A. (2012). "Entropic Value-at-Risk: A New Coherent Risk Measure." Journal of Optimization Theory and Applications, 155(3), 1105-1123.
- library | Referenced against skfolio's [evar](https://skfolio.org/generated/skfolio.measures.evar.html){:target="_blank"} (Historic Entropic Value at Risk)
- library | Referenced against Riskfolio-Lib's [EVaR_Hist](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.EVaR_Hist){:target="_blank"} (Historic Entropic Value at Risk)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>alpha (float, optional):</u> The tail probability for the EVaR calculation (e.g., 0.05 for the 95%
confidence level). Defaults to 0.05.
- <u>within_period (bool, optional):</u> Whether to calculate EVaR within the specified period or for the entire
period. Thus whether to look at the EVaR within a specific year (if period = 'yearly') or look at the entirety
of all years. Defaults to False. Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the CVaR values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>method (str, optional):</u> The estimator of the EVaR. Options are: "gaussian" (Entropic Value at Risk, the
closed form of normally distributed returns) or "historic" (Historic Entropic Value at Risk, the empirical
moment generating function of the returns). Defaults
to "gaussian".
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, EVaR is
calculated over a rolling window of this many periods across the full return history instead
of per `period`. At least 2. Defaults to None.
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

pd.Series: EVaR values with time as the index.

**Notes:**

- The historic EVaR agrees with Riskfolio-Lib's `EVaR_Hist` and skfolio's evar, which report the loss as a
positive number; the Toolkit keeps the sign of a return, as for the VaR and CVaR.
- The gaussian method is the default. The historic bound is minimized over z numerically (on the logarithm
of $$\frac{1}{z}$$, with scipy's brentq).
- Related measures: `get_entropic_risk_measure`, `get_entropic_drawdown_at_risk`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CLUSD", "NGUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_entropic_value_at_risk(period="yearly", within_period=True)
```

Which returns:

|      |   CLUSD |   NGUSD |   Benchmark |
|:-----|--------:|--------:|------------:|
| 2021 | -0.052  | -0.0837 |     -0.0188 |
| 2022 | -0.0736 | -0.1505 |     -0.0381 |
| 2023 | -0.0513 | -0.1016 |     -0.0192 |
| 2024 | -0.0434 | -0.115  |     -0.0185 |
| 2025 | -0.0471 | -0.1005 |     -0.0293 |

---

## get_entropic_risk_measure
Calculate the Entropic Risk Measure (ERM) of an investment portfolio or asset's returns at a given risk aversion: the entropic bound on the tail loss of an investor with that risk aversion.

The Entropic Risk Measure (ERM) is the certainty equivalent loss of an investor with exponential utility and risk aversion z, shifted by the confidence level: by the Chernoff inequality the loss exceeds it with a probability of at most alpha, whatever the risk aversion. The Entropic Value at Risk is its smallest value over z, so the ERM at any risk aversion is at least as severe as the historic EVaR, and equal to it at the z that minimizes it.

The formula for the Entropic Risk Measure is as follows:

$$
\text{ERM} = -z \cdot \ln\left(\frac{\operatorname{mean}\left(\exp\left(-\frac{\text{Return}_{i}}{z}\right)\right)}{\alpha}\right)
$$

Where z is the risk aversion, $$\alpha$$ the tail probability and the mean runs over the returns $$\text{Return}_{i}$$.

A z close to the size of the returns (about 0.01 for daily returns) gives a value near the EVaR; a large z gives a value dominated by $$z \cdot \ln\left(\frac{1}{\alpha}\right)$$.

**Also known as:** ERM, entropic risk, exponential utility risk measure.

**References:**

- paper | Föllmer, H. and Schied, A. (2002). "Convex Measures of Risk and Trading Constraints." Finance and Stochastics, 6(4), 429-447.
- paper | Ahmadi-Javid, A. (2012). "Entropic Value-at-Risk: A New Coherent Risk Measure." Journal of Optimization Theory and Applications, 155(3), 1105-1123.
- library | Referenced against skfolio's [entropic_risk_measure](https://skfolio.org/generated/skfolio.measures.entropic_risk_measure.html){:target="_blank"}
- library | Referenced against Riskfolio-Lib's [Entropic_RM](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.Entropic_RM){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>risk_aversion (float, optional):</u> The risk aversion z, larger than 0, in the units of the returns.
Defaults to 1, the default of Riskfolio-Lib and skfolio.
- <u>alpha (float, optional):</u> The tail probability (e.g., 0.05 for the 95% confidence level).
Defaults to 0.05.
- <u>within_period (bool, optional):</u> Whether to calculate the ERM within the specified period or for the
entire period. Thus whether to look at the ERM within a specific year (if period = 'yearly') or look at
the entirety of all years. Defaults to False. Note that this requires intraday data when period =
'daily', since a single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the ERM is
calculated over a rolling window of this many periods across the full return history instead
of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the ERM values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: ERM values, per ticker, or per period (or date) and ticker.

**Notes:**

- Equals Riskfolio-Lib's `Entropic_RM` and skfolio's `entropic_risk_measure`, which report the loss as a
positive number; the Toolkit keeps the sign of a return. The exponential average is taken in log
space (logsumexp), so a small risk aversion does not overflow.
- The result is a return, negative for a loss, as the VaR, CVaR and EVaR of the Toolkit are.
- The default risk aversion is 1 with an alpha of 0.05, the defaults of Riskfolio-Lib and skfolio. The risk
aversion z is in the units of the returns: for decimal daily returns, which move about 0.01 to 0.02 a day, a z
of 1 makes $$\exp\left(-\frac{\text{Return}_{i}}{z}\right)$$ almost 1 for every return, so the ERM is close to $$\text{Mean} + z \cdot \ln\left(\alpha\right)$$,
about $$-\ln\left(20\right) = -3.0$$ for every ticker at an alpha of 0.05, and says little about the tail. Pass a z of the
order of the standard deviation of the returns (0.01 for daily returns, a multiple of it for weekly or monthly
ones) to measure the tail, or use `get_entropic_value_at_risk`, which picks the z with the smallest bound.
- Related measures: `get_entropic_value_at_risk`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GLD", "SLV", "USO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_entropic_risk_measure(period="yearly", within_period=True, risk_aversion=0.01)
```

Which returns:

|      |     GLD |     SLV |     USO |   Benchmark |
|:-----|--------:|--------:|--------:|------------:|
| 2021 | -0.0349 | -0.0614 | -0.0871 |     -0.0326 |
| 2022 | -0.0345 | -0.0434 | -0.0922 |     -0.0423 |
| 2023 | -0.0329 | -0.0438 | -0.0502 |     -0.0323 |
| 2024 | -0.0346 | -0.0496 | -0.0448 |     -0.0329 |
| 2025 | -0.0444 | -0.0638 | -0.0612 |     -0.0429 |

---

## get_higher_moment_coherent_risk
Calculate the Higher Moment Coherent Risk (HMCR) of an investment portfolio or asset's returns: a tail loss like the CVaR that weighs the deepest losses more, by default the Coherent Second Moment (CSM).

The Higher Moment Coherent Risk (HMCR) of Krokhmal (2007) is a tail loss like the Conditional Value at Risk that weighs the deepest losses more. The CVaR averages the losses beyond a threshold, so a loss twice as deep counts twice. The HMCR measures those losses with a higher moment instead: of order 2, the Coherent Second Moment (CSM), it takes the root mean square of the losses beyond the threshold, so a loss twice as deep counts four times inside the square, and the measure reacts more to fat tails than the CVaR does.

It stays a coherent risk measure: it scales with the position, shifts with cash, rewards diversification and rises with the losses, which makes it a portfolio objective (the minimum CSM portfolio) that the variance and the VaR are not.

The formula for the Higher Moment Coherent Risk is as follows:

$$
\text{Loss} = -\text{Return}
$$

$$
\text{HMCR} = \min\left(\zeta + \left(\frac{1}{\alpha}\right) \cdot \operatorname{mean}\left(\max\left(\text{Loss} - \zeta, 0\right)^{\texttt{order}}\right)^{\frac{1}{\texttt{order}}}\right)
$$

Where $$\alpha$$ is the tail probability, order the moment, the minimum runs over $$\zeta$$, a threshold, and the mean runs over the n returns. With an order of 1 it is the CVaR in the minimization form of Rockafellar and Uryasev (2002).

A higher order weighs the deepest losses more, so the HMCR rises with the order towards the worst return.

**Also known as:** HMCR, Coherent Second Moment, CSM, higher moment risk, second moment coherent risk.

**References:**

- paper | Krokhmal, P.A. (2007). "Higher Moment Coherent Risk Measures." Quantitative Finance, 7(4), 373-387.
- paper | Rockafellar, R.T. and Uryasev, S. (2002). "Conditional Value-at-Risk for General Loss Distributions." Journal of Banking & Finance, 26(7), 1443-1471.
- library | Shares similar logic as PortfolioAnalytics (R)'s [extract_risk](https://github.com/cran/PortfolioAnalytics/blob/2.1.2/R/extractrisk.R#L22){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>order (float, optional):</u> The order p of the moment, at least 1. Defaults to 2.
- <u>alpha (float, optional):</u> The tail probability (e.g., 0.05 for the 95% confidence level).
Defaults to 0.05.
- <u>within_period (bool, optional):</u> Whether to calculate the HMCR within the specified period or for the
entire period. Thus whether to look at the HMCR within a specific year (if period = 'yearly') or look at
the entirety of all years. Defaults to False. Note that this requires intraday data when period =
'daily', since a single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the HMCR is
calculated over a rolling window of this many periods across the full return history instead
of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the HMCR values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: HMCR values, per ticker, or per period (or date) and ticker.

**Notes:**

- The HMCR of order 1 is the exact tail average of Rockafellar and Uryasev (2002), which counts the
return at the boundary with a fraction; `get_conditional_value_at_risk` averages the returns up to the
interpolated quantile, so the two differ slightly.
- The objective follows Krokhmal (2007), with the moment as a mean over the n returns. PortfolioAnalytics'
CSM objective takes the Euclidean norm of the excess losses without the factor $$\frac{1}{\sqrt{n}}$$, which makes it
grow with the length of the sample until it equals the worst loss; the Toolkit keeps the mean, so the
measure does not depend on the number of returns.
- With n returns the minimum lies at the worst loss whenever n^(-1 / order) >= alpha, the tail then
holding less than one return's worth of the moment (for an order of 1, $$n \leq \frac{1}{\alpha}$$). For an order of 2
and an alpha of 0.05 that is any sample of 400 returns or fewer, so within a year of daily returns the CSM is the
worst day; use the whole history, a rolling window above 400 returns or a larger alpha.
- The minimum is found by bisection on the derivative, which the convexity of the objective makes increasing.
- The result is a return, negative for a loss, as the VaR, CVaR and EVaR of the Toolkit are.
- The default order is 2 with an alpha of 0.05.
- Related measures: `get_conditional_value_at_risk`, `get_expected_quadratic_shortfall`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GLD", "SLV", "USO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_higher_moment_coherent_risk()
```

Which returns:

|           |   Value |
|:----------|--------:|
| GLD       | -0.0511 |
| SLV       | -0.0798 |
| USO       | -0.107  |
| Benchmark | -0.052  |

---

## get_expected_quadratic_shortfall
Calculate the Expected Quadratic Shortfall (EQS) of an investment portfolio or asset's returns: the average squared loss in the worst $$\alpha$$ share of the periods.

The Expected Quadratic Shortfall (EQS) is the average squared loss in the worst $$\alpha$$ share of the periods. Where the Conditional Value at Risk averages the worst $$\alpha$$ share of the returns, the EQS averages the worst alpha share of the squared losses, so a loss twice as deep counts four times. It is the semi-variance restricted to the tail: gains and small losses do not count.

The EQS is convex and rises with the losses, which makes it a portfolio objective that a linear program can minimize, but it is not a coherent risk measure: it is in squared returns, so doubling the position quadruples it, and adding cash does not lower it by that amount. The Coherent Second Moment of the Higher Moment Coherent Risk is a coherent measure that weighs the tail by its second moment.

The formula for the Expected Quadratic Shortfall is as follows:

$$
\text{Squared Loss}_{i} = \max\left(-\text{Return}_{i}, 0\right)^{2}
$$

$$
\text{EQS} = \min\left(\zeta + \frac{\sum_{i=1}^{n} \max\left(\text{Squared Loss}_{i} - \zeta, 0\right)}{n \cdot \alpha}\right)
$$

Where $$\text{Return}_{i}$$ are the n returns, $$\alpha$$ the tail probability and the minimum runs over the threshold $$\zeta$$. The minimum is the average of the $$n \cdot \alpha$$ largest squared losses, the squared loss at the boundary counted with the fraction of it inside the tail (the Conditional Value at Risk of Rockafellar and Uryasev (2002) applied to the squared losses).

A higher EQS means deeper losses in the tail, but it is in squared returns, so the number to read is its square root: the root mean square of the tail losses, on the scale of the returns. Compare that root with the Conditional Value at Risk of the same asset at the same alpha. The root is at or above the CVaR, and equal to it only when all the tail losses are the same size, since squaring gives the deeper losses more weight.

**Also known as:** EQS, expected squared shortfall, tail semi-variance.

**References:**

- paper | Rockafellar, R.T. and Uryasev, S. (2002). "Conditional Value-at-Risk for General Loss Distributions." Journal of Banking & Finance, 26(7), 1443-1471.
- library | Shares similar logic as PortfolioAnalytics (R)'s [extract_risk](https://github.com/cran/PortfolioAnalytics/blob/2.1.2/R/extractrisk.R#L22){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>alpha (float, optional):</u> The tail probability (e.g., 0.05 for the 95% confidence level).
Defaults to 0.05.
- <u>within_period (bool, optional):</u> Whether to calculate the EQS within the specified period or for the
entire period. Thus whether to look at the EQS within a specific year (if period = 'yearly') or look at
the entirety of all years. Defaults to False. Note that this requires intraday data when period =
'daily', since a single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the EQS is
calculated over a rolling window of this many periods across the full return history instead
of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the EQS values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: EQS values, per ticker, or per period (or date) and ticker.

**Notes:**

- The values are small for daily returns (a tail of 3% losses gives about 0.0009), so set `rounding`
to 6 or more decimals, or take the square root.
- PortfolioAnalytics' EQS objective squares the positive part of the portfolio returns, the gains, while
its ES and CSM objectives next to it work on the losses; the Toolkit squares the losses.
- The result is positive, in squared returns. The default alpha is 0.05.
- Related measures: `get_higher_moment_coherent_risk`, `get_conditional_value_at_risk`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GLD", "SLV", "USO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_expected_quadratic_shortfall(period="yearly", within_period=True, rounding=6)
```

Which returns:

|      |      GLD |      SLV |      USO |   Benchmark |
|:-----|---------:|---------:|---------:|------------:|
| 2021 | 0.000533 | 0.00192  | 0.002941 |    0.000356 |
| 2022 | 0.000397 | 0.00117  | 0.004368 |    0.001163 |
| 2023 | 0.000303 | 0.001332 | 0.00198  |    0.000252 |
| 2024 | 0.00053  | 0.001643 | 0.001455 |    0.000389 |
| 2025 | 0.000904 | 0.002514 | 0.002213 |    0.000961 |

---

## get_marginal_value_at_risk
Calculate the Marginal Value at Risk (Marginal VaR) of each asset in a portfolio: how much the portfolio's VaR changes when the weight of that asset rises a little.

The Marginal Value at Risk (Marginal VaR) of an asset is how much the VaR of a portfolio changes for an infinitesimal increase in the weight of that asset. Ordinary VaR treats each asset in isolation; the Marginal VaR measures the sensitivity of the portfolio's risk to each holding, not the risk of the holding on its own.

The formula for the Marginal Value at Risk is as follows:

$$
\text{Portfolio Return} = \sum_{i=1}^{N} w_{i} \cdot \text{Return}_{i}
$$

$$
\text{Beta}_{i} = \frac{\operatorname{cov}\left(\text{Return}_{i}, \text{Portfolio Return}\right)}{\operatorname{var}\left(\text{Portfolio Return}\right)}
$$

$$
\text{Marginal VaR}_{i} = \text{Beta}_{i} \cdot \text{Portfolio VaR}
$$

Where $$w_{i}$$ are the weights of the N assets, normalized to sum to 1, the covariance and variance are sample estimates (with $$n - 1$$ in the denominator) and Portfolio VaR is the VaR of the portfolio return. An asset with $$\text{Beta}_{i} > 1$$ contributes disproportionately to portfolio risk, while $$\text{Beta}_{i} < 1$$ (and especially $$\text{Beta}_{i} < 0$$) indicates a diversifying holding. The beta-based sensitivity is exact for a zero-mean elliptical distribution and an approximation otherwise.

The Gaussian Marginal Value at Risk is how much the Value at Risk of a portfolio changes with a little more weight in one asset when returns are normally distributed. It is the exact derivative of the Gaussian Value at Risk, not a beta-based sensitivity.

The formula for the Gaussian Marginal Value at Risk is as follows:

$$
\text{Gaussian Marginal VaR}_{i} = \text{Mean}_{i} + \frac{z_{\alpha} \cdot \operatorname{cov}\left(\text{Return}_{i}, \text{Portfolio Return}\right)}{\operatorname{std}\left(\text{Portfolio Return}\right)}
$$

Where $$\text{Mean}_{i}$$ is the average return of asset i and $$z_{\alpha}$$ the standard normal quantile at alpha.

A more negative Gaussian Marginal VaR for an asset means that adding a little weight to it moves the portfolio's VaR further below zero, so the figure is the risk that holding adds at the margin. Weighted by the portfolio weights, the marginal figures add up to the portfolio's Gaussian VaR, which makes each holding's share of that total comparable across assets. A positive value means the asset helps: adding weight lifts the portfolio's VaR toward zero.

**Also known as:** Marginal VaR, MVaR.

**References:**

- paper | Garman, M.B. (1997). "Taking VaR to Pieces." Risk, 10(10), 70-71.
- paper | Litterman, R. (1996). "Hot Spots and Hedges." Goldman Sachs Risk Management Series.
- paper | Jorion, P. (2006). "Value at Risk: The New Benchmark for Managing Financial Risk." 3rd ed., McGraw-Hill, Chapter 7.
- library | Shares similar logic as PerformanceAnalytics (R)'s [VaR.Marginal](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/VaR.Marginal.R#L1){:target="_blank"}

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> Portfolio weights
keyed by ticker. Normalized internally to sum to 1. Defaults to None, which
uses equal weights across every ticker in the Toolkit instance (excluding
the "Portfolio" and "Benchmark" pseudo-tickers, if present).
- <u>period (str, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to "daily", since a whole-series estimate needs far more observations than a single
quarter or year holds.
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>alpha (float, optional):</u> The tail probability (e.g., 0.05 for the 95% confidence level).
Defaults to 0.05.
- <u>method (str, optional):</u> The estimator of the underlying portfolio VaR. Options are:
"historic" (historical), "gaussian" (Gaussian Marginal Value at Risk), "cornish-fisher"
(Cornish-Fisher), "studentt" (Student-T). Defaults to "historic".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The Marginal VaR of each asset.

**Notes:**

- The returns are those of the dates all assets have a return (the returns of a date only some of them traded
on are compounded into the next date all of them traded on), and the Portfolio VaR uses the chosen method of
`get_value_at_risk`, the historic method by default.
- Related measures: `get_component_value_at_risk`, `get_value_at_risk`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["VTI", "TLT", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_marginal_value_at_risk(weights={"VTI": 0.6, "TLT": 0.3, "GLD": 0.1})
```

Which returns:

|     |   Marginal VaR |
|:----|---------------:|
| VTI |        -0.0159 |
| TLT |        -0.0078 |
| GLD |        -0.0053 |

---

## get_component_value_at_risk
Calculate the Component Value at Risk (Component VaR) of each asset in a portfolio: the part of the portfolio's VaR that each holding accounts for.

The Component Value at Risk (Component VaR) allocates the VaR of a portfolio across its assets, such that the allocations sum exactly back to the portfolio VaR: an Euler (or fully consistent) risk decomposition. Where the Marginal VaR measures each asset's risk sensitivity, the Component VaR measures its actual contribution in the same units as the portfolio VaR, which makes it directly usable to identify which holdings account for the largest share of portfolio risk.

The formula for the Component Value at Risk is as follows:

$$
\text{Component VaR}_{i} = w_{i} \cdot \text{Marginal VaR}_{i}
$$

$$
\sum_{i=1}^{N} \text{Component VaR}_{i} = \text{Portfolio VaR}
$$

Where $$w_{i}$$ are the weights of the N assets, normalized to sum to 1, and $$\text{Marginal VaR}_{i}$$ is the Marginal Value at Risk of asset i: $$\text{Beta}_{i} \cdot \text{Portfolio VaR}$$ by default, or the exact derivative with the gaussian method.

Component VaR is the basis of risk budgeting: a holding with a 20% weight that accounts for 45% of the portfolio VaR stands out immediately, and a component with the opposite sign of the portfolio VaR marks a holding that hedges the rest. The components always add up to the portfolio VaR, but the beta-based allocation is exact only for normally (elliptically) distributed returns and an approximation for the historical distribution used by default.

**Also known as:** VaR contribution, Euler VaR allocation.

**References:**

- paper | Garman, M.B. (1997). "Taking VaR to Pieces." Risk, 10(10), 70-71.
- paper | Litterman, R. (1996). "Hot Spots and Hedges." Goldman Sachs Risk Management Series.
- paper | Jorion, P. (2006). "Value at Risk: The New Benchmark for Managing Financial Risk." 3rd ed., McGraw-Hill, Chapter 7.
- library | Shares similar logic as PerformanceAnalytics (R)'s [VaR](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/VaR.R#L329){:target="_blank"}
- library | Shares similar logic as Riskfolio-Lib's [Risk_Contribution](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.Risk_Contribution){:target="_blank"}

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> Portfolio weights
keyed by ticker. Normalized internally to sum to 1. Defaults to None, which
uses equal weights across every ticker in the Toolkit instance (excluding
the "Portfolio" and "Benchmark" pseudo-tickers, if present).
- <u>period (str, optional):</u> The data frequency. Options are: "daily", "weekly", "monthly", "quarterly",
"yearly". Defaults to "daily", since a whole-series estimate needs far more observations than a single
quarter or year holds.
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>alpha (float, optional):</u> The tail probability (e.g., 0.05 for the 95% confidence level).
Defaults to 0.05.
- <u>method (str, optional):</u> The estimator of the underlying portfolio VaR. Options are:
"historic" (historical), "gaussian" (gaussian), "cornish-fisher" (Cornish-Fisher), "studentt"
(Student-T). Defaults to "historic".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The Component VaR of each asset, plus a "Portfolio" entry equal to
their sum (the total portfolio VaR), for validation.

**Notes:**

- The Portfolio VaR uses the chosen method of `get_value_at_risk`, the historic method by default.
- Related measures: `get_marginal_value_at_risk`, `get_value_at_risk`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["VTI", "AGG", "GLD", "VNQ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_component_value_at_risk(
    weights={"VTI": 0.5, "AGG": 0.3, "GLD": 0.1, "VNQ": 0.1}
)
```

Which returns:

|           |   Component VaR |
|:----------|----------------:|
| VTI       |         -0.0081 |
| AGG       |         -0.0008 |
| GLD       |         -0.0005 |
| VNQ       |         -0.0015 |
| Portfolio |         -0.0109 |

---

## get_var_backtest
Backtest a Value at Risk model against realized returns: whether its breaches come as often and as independently as they should.

A VaR backtest compares a rolling, out-of-sample VaR path, in which each estimate uses only the returns before it and never the return it is compared against, with the returns that followed. A Value at Risk estimate is only useful if it is well calibrated against reality: its breaches, the periods with a return below the VaR, should come as often as the tail probability says and independently of each other.

Kupiec's Proportion of Failures test checks whether the overall breach rate is consistent with the tail probability alpha. Christoffersen's independence and conditional coverage tests check whether breaches are spread out over time or cluster together, and Christoffersen and Pelletier's duration test whether the time between breaches has no memory. Engle and Manganelli's dynamic quantile test checks whether breaches can be predicted, from the breaches of the four periods before or from the VaR itself. McNeil and Frey's exceedance residual test of the Expected Shortfall checks whether the losses beyond the VaR are as large as the CVaR says, and the tick loss ranks VaR models.

The Basel Committee (1996) backtests VaR on the number of exceptions over the last 250 trading days (the traffic-light approach at 99% confidence), and Kupiec's test formalises the same question. With few exceptions the test has little power, so a model that passes is not necessarily well calibrated. Clustered exceptions, which Christoffersen's and the duration test detect, come from a VaR that does not follow rising volatility, as the historical VaR does not; the GARCH method follows the volatility from day to day.

The formula for the VaR backtest is as follows:

$$
\text{Kupiec Statistic} = -2 \cdot \ln\left(\frac{(1 - \alpha)^{n - x} \cdot \alpha^{x}}{\left(1 - \frac{x}{n}\right)^{n - x} \cdot \left(\frac{x}{n}\right)^{x}}\right)
$$

$$
\text{Christoffersen Statistic} = -2 \cdot \ln\left(\frac{L(\pi)}{L(\pi_{01}, \pi_{11})}\right)
$$

$$
\text{Duration Statistic} = 2 \cdot \left(\ln\left(L(\hat{a}, \hat{b})\right) - \ln\left(L(a_{0}, 1)\right)\right)
$$

$$
\text{Dynamic Quantile Statistic} = \frac{\hat{\beta}' \cdot X' \cdot X \cdot \hat{\beta}}{\alpha \cdot (1 - \alpha)}
$$

$$
\hat{\beta} = \text{Pinv}(X) \cdot \text{Hit}
$$

$$
\text{McNeil Frey Statistic} = \frac{\operatorname{mean}\left(e\right)}{\frac{\operatorname{std}\left(e\right)}{\sqrt{x}}}
$$

$$
e_{t} = \frac{\text{CVaR}_{t} - \text{Return}_{t}}{\text{Volatility}_{t}} \quad \text{if } \text{Breach}_{t} = 1
$$

$$
\text{Tick Loss} = \frac{\sum_{t=1}^{n} (\alpha - \text{Breach}_{t}) \cdot (\text{Return}_{t} - \text{VaR}_{t})}{n}
$$

Where $$\text{VaR}_{t}$$ is the alpha quantile of the returns in the window before t, $$\text{Breach}_{t}$$ is 1 when $$\text{Return}_{t} < \text{VaR}_{t}$$ and 0 otherwise, n is the number of out-of-sample VaR estimates and x the number of breaches, the Breaches, against Expected Breaches of $$\alpha \cdot n$$. The Conditional Coverage Statistic is the sum of the Kupiec and Christoffersen Statistics. $$L(\pi)$$ is the likelihood of the breach sequence with a single breach probability pi, and $$L(\pi_{01}, \pi_{11})$$ that of a first-order Markov chain in which the breach probability depends on whether the previous period was a breach. $$L(a, b)$$ is the Weibull likelihood of the number of periods between breaches, with the periods before the first and after the last breach as censored durations, $$\hat{a}$$ and $$\hat{b}$$ its estimates, $$a_{0}$$ the estimate with $$b = 1$$ and $$b = 1$$ the exponential distribution of a model without memory ($$b_{\text{hat}}$$ below 1 means breaches cluster). Hit holds $$\text{Hit}_{t} = \text{Breach}_{t} - \alpha$$, the row of X for period t a constant, $$\text{Hit}_{t-1}$$ to $$\text{Hit}_{t-4}$$ and $$\text{VaR}_{t}$$, and Pinv is the Moore-Penrose pseudo-inverse. $$\text{CVaR}_{t}$$ is the Conditional Value at Risk of the same window and distribution and $$\text{Volatility}_{t}$$ the standard deviation (with $$n - 1$$ in the denominator) of the window (the volatility forecast with the GARCH method).

The McNeil-Frey p-value is the share of bootstrap resamples of the residuals less their mean whose statistic is at least as large (one-sided). The Kupiec and Christoffersen statistics are compared with a χ² distribution with one degree of freedom and the conditional coverage statistic with two. The duration p-value is a Monte Carlo p-value, as Christoffersen and Pelletier (2004) use: (1 + the number of statistics at least as large) / 1,000 over 999 random orderings of the same breaches, the exact distribution under the null given the number of breaches (the χ² distribution rejects a correct 5% VaR over 1,000 periods about 9% of the time at 5%). The dynamic quantile p-value is a Monte Carlo p-value as well, over 999 sequences of independent breaches with probability alpha (the χ² distribution rejects a correct 1% VaR over 500 periods about 17% of the time at 5%).

With the GARCH method, $$\text{VaR}_{t} = \text{Mu} + \text{Volatility}_{t} \cdot F_{\text{inv}}(\alpha)$$ and $$\text{CVaR}_{t} = \text{Mu} + \text{Volatility}_{t} \cdot E_{\text{tail}}$$ come from a GARCH-family model with constant mean Mu and innovations z with distribution F, refitted at a fixed interval on the window of returns before it, with $$F_{\text{inv}}$$ the quantile function of F and $$E_{\text{tail}}$$ the expected z at or below $$F_{\text{inv}}(\alpha)$$.

**Also known as:** VaR validation.

**References:**

- paper | Kupiec, P.H. (1995). "Techniques for Verifying the Accuracy of Risk Measurement Models." The Journal of Derivatives, 3(2), 73-84.
- paper | Basel Committee on Banking Supervision (1996). "Supervisory Framework for the Use of 'Backtesting' in Conjunction with the Internal Models Approach to Market Risk Capital Requirements."
- paper | Christoffersen, P.F. (1998). "Evaluating Interval Forecasts." International Economic Review, 39(4), 841-862.
- paper | Christoffersen, P.F. and Pelletier, D. (2004). "Backtesting Value-at-Risk: A Duration-Based Approach." Journal of Financial Econometrics, 2(1), 84-108.
- paper | Engle, R.F. and Manganelli, S. (2004). "CAViaR: Conditional Autoregressive Value at Risk by Regression Quantiles." Journal of Business & Economic Statistics, 22(4), 367-381.
- paper | McNeil, A.J. and Frey, R. (2000). "Estimation of Tail-Related Risk Measures for Heteroscedastic Financial Time Series: An Extreme Value Approach." Journal of Empirical Finance, 7(3-4), 271-300.
- paper | González-Rivera, G., Lee, T.H. and Mishra, S. (2004). "Forecasting Volatility: A Reality Check Based on Option Pricing, Utility Function, Value-at-Risk, and Predictive Likelihood." International Journal of Forecasting, 20(4), 629-645.
- library | Shares similar logic as rugarch (R)'s [VaRTest](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L418){:target="_blank"} (Kupiec, Christoffersen, conditional coverage)
- library | Shares similar logic as rugarch (R)'s [VaRDurTest](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L469){:target="_blank"} (duration)
- library | Shares similar logic as rugarch (R)'s [ESTest](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L440){:target="_blank"} (McNeil-Frey)
- library | Shares similar logic as rugarch (R)'s [VaRloss](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L3839){:target="_blank"} (tick loss)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>method (str, optional):</u> The estimator of the rolling VaR. Options are: "historic" (the empirical
quantile), "gaussian" (normal distribution), "studentt" (Student-T distribution), "evt" (Extreme Value
Theory), "garch" (GARCH-family model). Defaults to "historic".
"studentt" and "evt" fit their distribution to every window, which takes minutes for
years of daily data, where "historic" and "gaussian" take well under a second. "garch" takes
one to five seconds for its first fit per ticker and a fraction of a second for every refit.
- <u>alpha (float, optional):</u> The tail probability for the VaR estimates (e.g., 0.05 for the 95%
confidence level). Defaults to 0.05. With "evt" it can be at most the share of the losses above
the `threshold_percentile` percentile in each window (about 1 - `threshold_percentile`); a larger
`alpha` raises an InvalidArgumentError.
- <u>window (int &#124; None, optional):</u> The rolling window (in number of return observations of
`period`) used to estimate each VaR value. Defaults to None, which uses a year of observations
with a minimum of 20 (252 daily, 52 weekly and 20 monthly, quarterly or yearly returns), and two
years with a minimum of 100 for "garch" (504 daily, 104 weekly and 100 otherwise). At least 2;
a window too short to hold an observation in the alpha tail logs a warning.
- <u>test (str &#124; list[str], optional):</u> Which test(s) to run, one or a list of them. Options are: "kupiec"
(Kupiec's test), "christoffersen" (Christoffersen's independence test), "conditional_coverage"
(conditional coverage test), "duration" (duration test), "dynamic_quantile" (dynamic quantile test),
"mcneil_frey" (McNeil-Frey test), "tick_loss" (tick loss), "both" (Kupiec and Christoffersen), "all"
(every test). Defaults to "both".
- <u>refit_every (int, optional):</u> Only used with the "garch" method. The number of returns between
two fits. Defaults to 21.
- <u>garch_method (str, optional):</u> Only used with the GARCH method. The variance model of `get_garch`.
Options are: "garch" (GARCH), "gjr" (GJR-GARCH), "egarch"
(EGARCH), "igarch" (IGARCH), "aparch" (APARCH), "tgarch" (threshold GARCH), "ngarch" (nonlinear GARCH),
"avgarch" (absolute value GARCH), "nagarch" (nonlinear asymmetric GARCH), "component" (component GARCH),
"figarch" (FIGARCH). Defaults to "garch".
- <u>garch_distribution (str, optional):</u> Only used with the GARCH method. The innovation distribution.
Options are: "normal" (normal), "t" (Student-t), "skewt" (Hansen's skewed
Student-t), "skewt_fernandez_steel" (Fernández and Steel's skewed Student-t), "ged" (generalized error
distribution), "johnson_su" (Johnson's SU). Defaults to "normal".
- <u>n_bootstrap (int, optional):</u> The number of bootstrap resamples of the McNeil-Frey test. Defaults
to 1000.
- <u>seed (int, optional):</u> The seed of the McNeil-Frey bootstrap. Defaults to 0.
- <u>threshold_percentile (float, optional):</u> Only used with the "evt" method. The percentile of losses
above which the Generalized Pareto Distribution is fitted in every window. At alpha = 1 -
`threshold_percentile` the EVT VaR is the threshold itself, the historic VaR, so alpha is taken
below it. Defaults to 0.90.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Observations (n), the Breaches (x) and the Expected Breaches (alpha * n), then the
statistic and p-value of every requested test (named after the test), the Weibull Shape of the duration
test and the Tick Loss, per asset.

**Notes:**

- The rolling VaR path is calculated over the full return history, not the `within_period` slices
used elsewhere in this module, since a meaningful rolling window generally needs more history than
a single sub-period provides. Each asset is rolled over its own available returns, so a shorter
history of one asset does not shorten the others.
- The conditional coverage statistic adds Kupiec's statistic over all n estimates and
Christoffersen's over the $$n - 1$$ transitions, as rugarch's VaRTest does.
- rugarch's ESTest tests the unscaled gaps $$\text{CVaR}_{t} - \text{Return}_{t}$$ with a normal p-value; the McNeil-Frey
test here scales them by the volatility forecast and bootstraps the p-value, as in the paper. rugarch's
VaRloss smooths the breach indicator and reports the loss per period in percentage points; the Tick
Loss here is the exact average in decimals.
- The formula shows the default historic method, an alpha of 0.05 and daily returns, for which the window is
252.
- With the GARCH method the model is `garch_method` with innovations `garch_distribution`, refitted every
`refit_every` returns on the window returns before it, as for the GARCH Value at Risk. The McNeil-Frey p-value
uses `n_bootstrap` resamples.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["EURUSD", "USDJPY", "GBPUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_var_backtest(test="kupiec")
```

Which returns:

|                   |    EURUSD |    USDJPY |    GBPUSD |   Benchmark |
|:------------------|----------:|----------:|----------:|------------:|
| Observations      | 1086      | 1099      | 1091      |   1002      |
| Breaches          |   65      |   65      |   56      |     53      |
| Expected Breaches |   54.3    |   54.95   |   54.55   |     50.1    |
| Kupiec Statistic  |    2.0936 |    1.8323 |    0.0402 |      0.1736 |
| P-Value           |    0.1479 |    0.1759 |    0.841  |      0.677  |

---

## get_acerbi_szekely_test
Backtest a Conditional Value at Risk (Expected Shortfall) model against realized returns with the Acerbi-Szekely (2014) Z2 statistic: whether the losses beyond the VaR are as severe as the CVaR predicted.

The Acerbi-Szekely (2014) Z2 test backtests a Conditional Value at Risk (Expected Shortfall) model: whether the losses beyond the VaR are as severe as the CVaR predicted. A VaR backtest only checks how often (and how independently) the VaR threshold is breached, but says nothing about the severity of the losses on those breach days, which is exactly the extra information a CVaR estimate is supposed to add over the VaR. The test builds a rolling, out-of-sample CVaR (and VaR) path and compares the actual loss on each breach day with the CVaR that was supposed to describe the average loss on such days.

The formula for the Acerbi-Szekely test is as follows:

$$
Z_{2} = \frac{\sum_{t=1}^{n} \frac{\text{Return}_{t} \cdot \text{Breach}_{t}}{\text{CVaR}_{t}}}{n \cdot \alpha} - 1
$$

$$
\text{P Value} = 1 - \Phi\left(\frac{Z_{2}}{\text{Standard Error}}\right)
$$

Where Phi is the standard normal distribution, $$\text{VaR}_{t}$$ and $$\text{CVaR}_{t}$$ are estimated from the window of returns before t, $$\text{Breach}_{t}$$ is 1 if $$\text{Return}_{t} < \text{VaR}_{t}$$ and 0 otherwise, $$\alpha$$ is the tail probability, n is the number of estimates and the Standard Error is the sample standard deviation (with $$n - 1$$ in the denominator) of Z2 over paired bootstrap resamples.

Returns and CVaR are both negative, so Z2 is about 0 for a well-calibrated model and positive when the realized tail losses exceed the CVaR (the opposite sign of the paper, which counts losses as positive).

**Also known as:** Acerbi-Szekely test, ES backtest, Z2 test.

**References:**

- paper | Acerbi, C., & Szekely, B. (2014). "Back-Testing Expected Shortfall." RISK Magazine, 27(11), 76-81.

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>method (str, optional):</u> The estimator of the rolling VaR and CVaR. Options are: "historic" (the
empirical quantile), "gaussian" (normal distribution), "studentt" (Student-T distribution), "evt"
(Extreme Value Theory), "garch" (GARCH-family model). Defaults to "historic".
"studentt" and "evt" fit their distribution to every window, which takes minutes for
years of daily data, where "historic" and "gaussian" take well under a second. "garch" refits
a GARCH-family model every `refit_every` returns (see `get_var_backtest`).
- <u>alpha (float, optional):</u> The tail probability for the VaR/CVaR estimates (e.g., 0.05 for the 95%
confidence level). Defaults to 0.05. With "evt" it can be at most the share of the losses above
the `threshold_percentile` percentile in each window (about 1 - `threshold_percentile`); a larger
`alpha` raises an InvalidArgumentError.
- <u>window (int &#124; None, optional):</u> The rolling window (in number of return observations
of `period`) used to estimate each VaR/CVaR value. Defaults to None, which uses a year of
observations with a minimum of 20 (252 daily, 52 weekly and 20 monthly, quarterly or yearly
returns), and two years with a minimum of 100 for "garch". At least 2; a window too short to
hold an observation in the alpha tail logs a warning.
- <u>refit_every (int, optional):</u> Only used with the "garch" method. The number of returns between
two fits. Defaults to 21.
- <u>garch_method (str, optional):</u> Only used with the GARCH method. The variance model of `get_garch`.
Options are: "garch" (GARCH), "gjr" (GJR-GARCH), "egarch"
(EGARCH), "igarch" (IGARCH), "aparch" (APARCH), "tgarch" (threshold GARCH), "ngarch" (nonlinear GARCH),
"avgarch" (absolute value GARCH), "nagarch" (nonlinear asymmetric GARCH), "component" (component GARCH),
"figarch" (FIGARCH). Defaults to "garch".
- <u>garch_distribution (str, optional):</u> Only used with the GARCH method. The innovation distribution.
Options are: "normal" (normal), "t" (Student-t), "skewt" (Hansen's skewed
Student-t), "skewt_fernandez_steel" (Fernández and Steel's skewed Student-t), "ged" (generalized error
distribution), "johnson_su" (Johnson's SU). Defaults to "normal".
- <u>n_bootstrap (int, optional):</u> The number of bootstrap resamples used to estimate the Standard
Error of Z2. Defaults to 1000.
- <u>seed (int, optional):</u> The seed for the bootstrap random number generator. Defaults to 0.
- <u>threshold_percentile (float, optional):</u> Only used with the "evt" method. The percentile of losses
above which the Generalized Pareto Distribution is fitted in every window. At alpha = 1 -
`threshold_percentile` the EVT VaR is the threshold itself, the historic VaR, so alpha is taken
below it. Defaults to 0.90.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Z2 statistic, its bootstrap Standard Error, its one-sided p-value (a low
value means the model underestimates the tail losses), and the number of breaches observed
(returns strictly below the VaR), per asset.

**Notes:**

- The rolling VaR/CVaR path is calculated over the full return history, not the `within_period`
slices used elsewhere in this module, since a meaningful rolling window generally needs more
history than a single sub-period provides. Each asset is rolled over its own available returns.
- The paper simulates the null distribution of Z2 from the model's predictive distributions; a
rolling path does not carry those, so the p-value is approximated with a paired bootstrap of the
observed (return, VaR, CVaR) triples and a normal approximation (see
`backtesting_model.get_acerbi_szekely_test`).
- $$Z_{2}$$ and P Value are the Z2 and P-Value of the result, and the bootstrap uses `n_bootstrap` resamples.
- The formula shows the default historic method, an alpha of 0.05 and daily returns, for which the window is
252.
- Related measures: `get_var_backtest`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BA", "DAL", "CCL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_acerbi_szekely_test().loc[["Acerbi-Szekely Statistic", "P-Value"]]
```

Which returns:

|                          |     BA |    DAL |    CCL |   Benchmark |
|:-------------------------|-------:|-------:|-------:|------------:|
| Acerbi-Szekely Statistic | 0.1548 | 0.2446 | 0.1403 |      0.2268 |
| P-Value                  | 0.1685 | 0.0725 | 0.1939 |      0.0902 |

---

## get_garch
Calculate the conditional variance ($$\sigma_{t}^{2}$$) of the returns with a GARCH model: how volatile each period is expected to be given the shocks before it, as volatility clusters.

The conditional variance of a GARCH model is the variance of a return given everything known before it. Returns themselves are hard to predict, but their size is not: large moves follow large moves and small moves follow small moves, so turbulent and calm periods alternate (volatility clustering). Engle (1982) captured this with the Autoregressive Conditional Heteroskedasticity (ARCH) model, in which the variance of a period depends on the squared shocks of the periods before it, and Bollerslev (1986) generalized it to GARCH by letting the variance also depend on its own past, which describes long clusters with few parameters. The variants change how a shock feeds into the variance: bad news can weigh more than good news, the volatility can be modelled in logs or in another power, and a shock can fade slowly or never.

Every model works with the shock $$e_{t}$$ of a period, the return $$r_{t}$$ less its expected value (the return itself when the mean is zero), and the standardized shock $$z_{t} = \frac{e_{t}}{\sigma_{t}}$$, which the model assumes to be drawn from a fixed distribution with mean 0 and variance 1, such as the normal or the fat-tailed Student-t. The parameters are those that make the observed returns most likely (maximum likelihood), and the model then filters a variance for every period; its square root is the conditional volatility. `get_garch_parameters` gives each parameter under its name, such as Omega for $$\omega$$, Alpha for $$\alpha$$ and Beta for $$\beta$$.

A high conditional variance marks a turbulent period. How fast it returns to its long-run level after a shock, the persistence, sets how long a turbulent period lasts; daily returns typically show a persistence close to one, the observation behind the integrated GARCH (Engle and Bollerslev, 1986). The variance is only as good as the model: when the standardized shocks are not independent draws from the assumed distribution, the model misses part of the dynamics.

The Generalized Autoregressive Conditional Heteroskedasticity Model (GARCH) of Bollerslev (1986) makes the variance of a period a weighted sum of a constant, the last squared shock and the last variance, the GARCH(1, 1).

The formula for the Generalized Autoregressive Conditional Heteroskedasticity Model is as follows:

$$
\sigma_{t}^{2} = \omega + \alpha \cdot e_{t-1}^{2} + \beta \cdot \sigma_{t-1}^{2}
$$

Where $$\sigma_{t}^{2}$$ is the conditional variance of period t, $$e_{t-1}$$ the shock of the period before (the return less its mean), $$\omega$$ a positive constant, $$\alpha$$ the reaction to the last shock and $$\beta$$ the weight of the last variance. With $$\alpha + \beta$$ below 1 the variance reverts to its long-run level $$\frac{\omega}{1 - \alpha - \beta}$$, and $$\alpha + \beta$$ is its persistence. A high $$\alpha$$ makes the variance spike after a large move, a high $$\beta$$ makes it fade slowly. The model is symmetric: a fall and a rise of the same size raise the variance equally, while in equity returns a fall tends to raise it more.

The Glosten-Jagannathan-Runkle GARCH (GJR-GARCH) of Glosten, Jagannathan and Runkle (1993) adds a leverage term to the GARCH: a negative shock (bad news) raises the variance by more than a positive shock of the same size, the asymmetry that equity returns show and the GARCH cannot capture.

The formula for the Glosten-Jagannathan-Runkle GARCH marks the negative shocks $$e_{t}$$ with the indicator $$I_{t}$$:

$$
I_{t} = 1 \quad \text{if } e_{t} < 0
$$

$$
I_{t} = 0 \quad \text{if } e_{t} \geq 0
$$

The variance then adds the leverage term $$\gamma$$ times the squared shock for a negative shock only, with $$\sigma_{t}^{2}$$ the conditional variance of period t, $$e_{t-1}$$ the shock of the period before, $$\omega$$ a positive constant, $$\alpha$$ the reaction to any shock and $$\beta$$ the weight of the last variance:

$$
\sigma_{t}^{2} = \omega + (\alpha + \gamma \cdot I_{t-1}) \cdot e_{t-1}^{2} + \beta \cdot \sigma_{t-1}^{2}
$$

A positive $$\gamma$$ is the leverage effect: a fall raises the variance by $$\alpha + \gamma$$ times its square, a rise by $$\alpha$$. For a symmetric distribution of the shocks the persistence is $$\alpha + \frac{\gamma}{2} + \beta$$.

The Exponential GARCH (EGARCH) of Nelson (1991) models the logarithm of the variance, which keeps the variance positive without constraints on the parameters, and lets the sign of a shock as well as its size move the variance.

The formula for the Exponential GARCH first measures the shock $$e_{t}$$ in units of the conditional volatility $$\sigma_{t}$$, the standardized shock $$z_{t}$$:

$$
z_{t} = \frac{e_{t}}{\sigma_{t}}
$$

The log variance then reacts to the size of the last standardized shock above its expected size for a standard normal shock, $$\sqrt{\frac{2}{\pi}}$$, and to its sign, with $$\omega$$ a constant, $$\alpha$$ the weight of the size, $$\gamma$$ the weight of the sign and $$\beta$$ the weight of the last log variance:

$$
\ln\left(\sigma_{t}^{2}\right) = \omega + \alpha \cdot \left(\left\lvert z_{t-1}\right\rvert - \sqrt{\frac{2}{\pi}}\right) + \gamma \cdot z_{t-1} + \beta \cdot \ln\left(\sigma_{t-1}^{2}\right)
$$

A negative $$\gamma$$ is the leverage effect: a fall raises the variance more than a rise of the same size. $$\beta$$ is the persistence of the log variance. Because a shock enters in standardized units, a large shock moves the variance less than in the GARCH, where it enters squared.

The Integrated GARCH (IGARCH) of Engle and Bollerslev (1986) restricts the weights of the last squared shock and the last variance to sum to 1, so a shock never fades and the variance has no long-run level.

The formula for the Integrated GARCH is as follows:

$$
\sigma_{t}^{2} = \omega + \alpha \cdot e_{t-1}^{2} + (1 - \alpha) \cdot \sigma_{t-1}^{2}
$$

Where $$\sigma_{t}^{2}$$ is the conditional variance of period t, $$e_{t-1}$$ the shock of the period before, $$\omega$$ a constant and $$\alpha$$ the reaction to the last shock. With $$\omega$$ at 0 it is the exponentially weighted moving average of RiskMetrics, which sets $$1 - \alpha$$ to 0.94 for daily returns. Its forecast does not revert to a long-run level: the variance of today is the best guess for every future period (plus $$\omega$$ for every step), which suits returns whose persistence is close to one but overstates long-horizon risk after a turbulent period.

The Asymmetric Power ARCH (APARCH) of Ding, Granger and Engle (1993) models a power $$\delta$$ of the volatility, estimated from the data instead of fixed at 2, with a leverage rotation $$\gamma$$. They found that the absolute returns of stocks remember their past longer than the squared returns, which a free power can capture.

The formula for the Asymmetric Power ARCH is as follows:

$$
\sigma_{t}^{\delta} = \omega + \alpha \cdot \left(\left\lvert e_{t-1}\right\rvert - \gamma \cdot e_{t-1}\right)^{\delta} + \beta \cdot \sigma_{t-1}^{\delta}
$$

Where $$\sigma_{t}$$ is the conditional volatility of period t, $$e_{t-1}$$ the shock of the period before, $$\omega$$ a positive constant, $$\alpha$$ the reaction to the last shock, $$\gamma$$ between -1 and 1 the leverage, $$\beta$$ the weight of the last volatility and $$\delta$$ the positive power. A positive $$\gamma$$ lets a fall raise the volatility more than a rise of the same size. It nests several models: with $$\delta = 2$$ and $$\gamma = 0$$ it is the GARCH, with $$\delta = 1$$ the threshold GARCH and with $$\gamma = 0$$ the nonlinear GARCH.

The fitted delta sets how the size of a shock maps into volatility: above 2 it weighs the largest shocks more than the GARCH does, and below 2 less. Read delta together with gamma, which sets the sign of the asymmetry, and compare the models on the same window rather than their parameters alone.

The Threshold GARCH (TGARCH) of Zakoian (1994) models the conditional volatility rather than the variance, piecewise linear in the last shock with a different slope for falls and rises.

The formula for the Threshold GARCH is as follows:

$$
\sigma_{t} = \omega + \alpha \cdot \left(\left\lvert e_{t-1}\right\rvert - \gamma \cdot e_{t-1}\right) + \beta \cdot \sigma_{t-1}
$$

Where $$\sigma_{t}$$ is the conditional volatility of period t, $$e_{t-1}$$ the shock of the period before, $$\omega$$ a positive constant, $$\alpha$$ the reaction to the last shock, $$\gamma$$ between -1 and 1 the leverage and $$\beta$$ the weight of the last volatility. A fall raises the volatility by $$\alpha \cdot (1 + \gamma)$$ times its size and a rise by $$\alpha \cdot (1 - \gamma)$$, so a positive $$\gamma$$ is the leverage effect.

A large shock moves the TGARCH forecast linearly rather than through its square, so one extreme return moves it less than in the GARCH. Compare the slopes for falls and rises rather than gamma alone, since both also depend on alpha.

The Nonlinear GARCH (NGARCH) of Higgins and Bera (1992) is the symmetric power model: the volatility to a power $$\delta$$, estimated from the data, reacts to the size of the last shock to the same power.

The formula for the Nonlinear GARCH is as follows:

$$
\sigma_{t}^{\delta} = \omega + \alpha \cdot \left\lvert e_{t-1}\right\rvert^{\delta} + \beta \cdot \sigma_{t-1}^{\delta}
$$

Where $$\sigma_{t}$$ is the conditional volatility of period t, $$e_{t-1}$$ the shock of the period before, $$\omega$$ a positive constant, $$\alpha$$ the reaction to the last shock, $$\beta$$ the weight of the last volatility and $$\delta$$ the positive power.

A fitted power below 2 weighs large shocks less than the GARCH does, and a power above 2 weighs them more, so the power is the first thing to read: it sets how the size of a shock maps into the variance. Because the model treats falls and rises alike, it cannot show a leverage effect; for that, compare it with the GJR-GARCH or the APARCH fitted to the same returns.

The Absolute Value GARCH (AVGARCH) is the absolute value model within the family of GARCH models of Hentschel (1995): the volatility reacts to the size of the last standardized shock, which can be shifted as well as rotated, so the smallest reaction need not come from a shock of zero.

The formula for the Absolute Value GARCH first measures the shock $$e_{t}$$ in units of the conditional volatility $$\sigma_{t}$$, the standardized shock $$z_{t}$$:

$$
z_{t} = \frac{e_{t}}{\sigma_{t}}
$$

The volatility then reacts to the distance of the last standardized shock from the Shift, with $$\omega$$ a positive constant, $$\alpha$$ the reaction to the shock, $$\gamma$$ between -1 and 1 the rotation and $$\beta$$ the weight of the last volatility:

$$
\sigma_{t} = \omega + \alpha \cdot \sigma_{t-1} \cdot \left(\left\lvert z_{t-1} - \text{Shift}\right\rvert - \gamma \cdot (z_{t-1} - \text{Shift})\right) + \beta \cdot \sigma_{t-1}
$$

A positive Shift or a positive $$\gamma$$ lets a fall raise the volatility more than a rise of the same size: the Shift moves the point of the smallest reaction to the right, the rotation makes the slope steeper on the left.

The Nonlinear Asymmetric GARCH (NAGARCH) of Engle and Ng (1993) shifts the last shock before squaring it, so that the smallest reaction of the variance comes from a shock of Shift standard deviations rather than zero.

The formula for the Nonlinear Asymmetric GARCH first measures the shock $$e_{t}$$ in units of the conditional volatility $$\sigma_{t}$$, the standardized shock $$z_{t}$$:

$$
z_{t} = \frac{e_{t}}{\sigma_{t}}
$$

The variance then reacts to the squared distance of the last standardized shock from the Shift, with $$\omega$$ a positive constant, $$\alpha$$ the reaction to the shock and $$\beta$$ the weight of the last variance:

$$
\sigma_{t}^{2} = \omega + \alpha \cdot \sigma_{t-1}^{2} \cdot (z_{t-1} - \text{Shift})^{2} + \beta \cdot \sigma_{t-1}^{2}
$$

A positive Shift is the leverage effect: a fall raises the variance more than a rise of the same size. With a Shift of 0 it is the GARCH. Engle and Ng (1993) introduced it with the news impact curve, the response of the variance to the last shock, to compare how the models treat good and bad news.

The Component GARCH (CGARCH) of Engle and Lee (1999) splits the variance into a long-run component that fades slowly and a short-run component that fades quickly, so that a shock can raise the volatility for a few days and the volatility level for months.

The formula for the Component GARCH starts from the long-run component $$q_{t}$$, which drifts with the surprise in the last squared shock $$e_{t-1}^{2}$$ over the last variance $$\sigma_{t-1}^{2}$$, with $$\omega$$ a positive constant, $$\rho$$ the persistence of the long-run component and $$\phi$$ its reaction:

$$
q_{t} = \omega + \rho \cdot q_{t-1} + \phi \cdot \left(e_{t-1}^{2} - \sigma_{t-1}^{2}\right)
$$

The variance $$\sigma_{t}^{2}$$ is then the long-run component plus a short-run component that behaves like a GARCH around it, with $$\alpha$$ the reaction to the last shock and $$\beta$$ the weight of the last variance:

$$
\sigma_{t}^{2} = q_{t} + \alpha \cdot \left(e_{t-1}^{2} - q_{t-1}\right) + \beta \cdot \left(\sigma_{t-1}^{2} - q_{t-1}\right)
$$

The short-run component fades with $$\alpha + \beta$$, the long-run component with $$\rho$$; Engle and Lee require $$\alpha + \beta$$ below $$\rho$$ and $$\rho$$ below 1, so the long-run component is the more persistent. A turbulent spell then shows as a spike of the variance above $$q_{t}$$, and a lasting shift of the risk level as a rise of $$q_{t}$$.

The Fractionally Integrated GARCH (FIGARCH) of Baillie, Bollerslev and Mikkelsen (1996) lets a shock fade hyperbolically rather than by a fixed factor per period, the long memory that squared and absolute returns can show (Ding, Granger and Engle, 1993).

The formula for the Fractionally Integrated GARCH starts from the fractional difference $$(1 - L)^{D}$$ of Granger and Joyeux (1980) and Hosking (1981), with L the lag operator and D between 0 and 1, whose weights $$\pi_{k}$$ start at $$\pi_{0} = 1$$ and decay hyperbolically:

$$
\pi_{k} = \frac{\pi_{k-1} \cdot (k - 1 - D)}{k}
$$

Combined with the ARCH parameter $$\phi$$ and the GARCH parameter $$\beta$$, these weights give the weight $$\lambda_{k}$$ of the squared shock k periods back, through the coefficients $$c_{k}$$ and $$g_{k}$$ (with $$g_{0} = 1$$) of $$\frac{(1 - \phi \cdot L) \cdot (1 - L)^{D}}{1 - \beta \cdot L}$$:

$$
c_{k} = \pi_{k} - \phi \cdot \pi_{k-1}
$$

$$
g_{k} = c_{k} + \beta \cdot g_{k-1}
$$

$$
\lambda_{k} = -g_{k}
$$

The variance is then a constant plus the weighted sum of the last 1,000 squared shocks $$e_{t-k}^{2}$$, with $$\omega$$ a positive constant:

$$
\sigma_{t}^{2} = \frac{\omega}{1 - \beta} + \sum_{k=1}^{1000} \lambda_{k} \cdot e_{t-k}^{2}
$$

The fractional difference D sets how long the volatility remembers a shock: at 0 the model is the GARCH, where a shock fades by a fixed factor per period, and at 1 the integrated GARCH, where it never fades. In between, a shock fades quickly at first and then very slowly.

The Realized GARCH of Hansen, Huang and Shek (2012) adds a second source of information on the volatility, a realized measure $$x_{t}$$ of every period, and models how it relates to the conditional variance; a realized measure reacts to a change in volatility faster than squared returns do.

The formula for the Realized GARCH takes the daily Parkinson (1980) variance of the High and Low prices as the realized measure $$x_{t}$$:

$$
x_{t} = \frac{\ln\left(\frac{\text{High}_{t}}{\text{Low}_{t}}\right)^{2}}{4 \cdot \ln\left(2\right)}
$$

The log variance then follows the last log variance and the last log realized measure, with $$\omega$$ a constant, $$\beta$$ the weight of the last log variance and $$\gamma$$ that of the realized measure:

$$
\ln\left(\sigma_{t}^{2}\right) = \omega + \beta \cdot \ln\left(\sigma_{t-1}^{2}\right) + \gamma \cdot \ln\left(x_{t-1}\right)
$$

A measurement equation ties the realized measure to the conditional variance, with $$\xi$$ and $$\phi$$ its level and slope, $$\tau_{1}$$ and $$\tau_{2}$$ a leverage function of the standardized shock $$z_{t} = \frac{e_{t}}{\sigma_{t}}$$ and $$u_{t}$$ a normal measurement error with mean 0 and variance $$\sigma_{u}^{2}$$:

$$
\ln\left(x_{t}\right) = \xi + \phi \cdot \ln\left(\sigma_{t}^{2}\right) + \tau_{1} \cdot z_{t} + \tau_{2} \cdot \left(z_{t}^{2} - 1\right) + u_{t}
$$

A high $$\gamma$$ means the realized measure drives the variance; the persistence is $$\beta + \gamma \cdot \phi$$. A negative $$\tau_{1}$$ means that a fall raises the realized measure more than a rise of the same size.

**Also known as:**

- Generalized Autoregressive Conditional Heteroskedasticity Model: GARCH, GARCH(1, 1), sGARCH, GARCH-in-mean, ARCH-M, ARMA-GARCH
- Glosten-Jagannathan-Runkle GARCH: GJR-GARCH, GJR
- Exponential GARCH: EGARCH, log-GARCH
- Integrated GARCH: IGARCH, iGARCH
- Asymmetric Power ARCH: APARCH, apARCH, power GARCH
- Threshold GARCH: TGARCH, threshold ARCH, TARCH
- Nonlinear GARCH: NGARCH, nonlinear ARCH, NARCH
- Absolute Value GARCH: AVGARCH, family GARCH, fGARCH
- Nonlinear Asymmetric GARCH: NAGARCH, nonlinear asymmetric GARCH
- Component GARCH: CGARCH, csGARCH, two-component GARCH
- Fractionally Integrated GARCH: FIGARCH, long memory volatility
- Realized GARCH: RealGARCH, realGARCH

**References:**

- paper | Generalized Autoregressive Conditional Heteroskedasticity Model: Engle, R.F. (1982). "Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation." Econometrica, 50(4), 987-1007.
- paper | Generalized Autoregressive Conditional Heteroskedasticity Model: Bollerslev, T. (1986). "Generalized Autoregressive Conditional Heteroskedasticity." Journal of Econometrics, 31(3), 307-327.
- paper | Glosten-Jagannathan-Runkle GARCH: Glosten, L.R., Jagannathan, R. and Runkle, D.E. (1993). "On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks." The Journal of Finance, 48(5), 1779-1801.
- paper | Exponential GARCH: Nelson, D.B. (1991). "Conditional Heteroskedasticity in Asset Returns: A New Approach." Econometrica, 59(2), 347-370.
- paper | Integrated GARCH: Engle, R.F. and Bollerslev, T. (1986). "Modelling the Persistence of Conditional Variances." Econometric Reviews, 5(1), 1-50.
- paper | Integrated GARCH: J.P. Morgan and Reuters (1996). "RiskMetrics Technical Document." 4th edition.
- paper | Asymmetric Power ARCH: Ding, Z., Granger, C.W.J. and Engle, R.F. (1993). "A Long Memory Property of Stock Market Returns and a New Model." Journal of Empirical Finance, 1(1), 83-106.
- paper | Threshold GARCH: Zakoian, J.M. (1994). "Threshold Heteroskedastic Models." Journal of Economic Dynamics and Control, 18(5), 931-955.
- paper | Nonlinear GARCH: Higgins, M.L. and Bera, A.K. (1992). "A Class of Nonlinear ARCH Models." International Economic Review, 33(1), 137-158.
- paper | Absolute Value GARCH, Nonlinear Asymmetric GARCH, Threshold GARCH, Nonlinear GARCH: Hentschel, L. (1995). "All in the Family: Nesting Symmetric and Asymmetric GARCH Models." Journal of Financial Economics, 39(1), 71-104.
- paper | Nonlinear Asymmetric GARCH: Engle, R.F. and Ng, V.K. (1993). "Measuring and Testing the Impact of News on Volatility." The Journal of Finance, 48(5), 1749-1778.
- paper | Component GARCH: Engle, R.F. and Lee, G.G.J. (1999). "A Long-Run and Short-Run Component Model of Stock Return Volatility." In Cointegration, Causality and Forecasting, Oxford University Press, 475-497.
- paper | Fractionally Integrated GARCH: Baillie, R.T., Bollerslev, T. and Mikkelsen, H.O. (1996). "Fractionally Integrated Generalized Autoregressive Conditional Heteroskedasticity." Journal of Econometrics, 74(1), 3-30.
- paper | Fractionally Integrated GARCH: Conrad, C. and Haag, B.R. (2006). "Inequality Constraints in the Fractionally Integrated GARCH Model." Journal of Financial Econometrics, 4(3), 413-449.
- paper | Fractionally Integrated GARCH, ARFIMA mean: Granger, C.W.J. and Joyeux, R. (1980). "An Introduction to Long-Memory Time Series Models and Fractional Differencing." Journal of Time Series Analysis, 1(1), 15-29.
- paper | Fractionally Integrated GARCH, ARFIMA mean: Hosking, J.R.M. (1981). "Fractional Differencing." Biometrika, 68(1), 165-176.
- paper | Realized GARCH: Hansen, P.R., Huang, Z. and Shek, H.H. (2012). "Realized GARCH: A Joint Model for Returns and Realized Measures of Volatility." Journal of Applied Econometrics, 27(6), 877-906.
- paper | Realized GARCH: Parkinson, M. (1980). "The Extreme Value Method for Estimating the Variance of the Rate of Return." Journal of Business, 53(1), 61-65.
- paper | GARCH-in-mean: Engle, R.F., Lilien, D.M. and Robins, R.P. (1987). "Estimating Time Varying Risk Premia in the Term Structure: The ARCH-M Model." Econometrica, 55(2), 391-407.
- library | Referenced against arch's [GARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.GARCH.html){:target="_blank"} (Generalized Autoregressive Conditional Heteroskedasticity Model)
- library | Referenced against arch's [GARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.GARCH.html){:target="_blank"} (Glosten-Jagannathan-Runkle GARCH)
- library | Referenced against arch's [EGARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.EGARCH.html){:target="_blank"} (Exponential GARCH)
- library | Referenced against arch's [APARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.APARCH.html){:target="_blank"} (Asymmetric Power ARCH, Threshold GARCH, Nonlinear GARCH)
- library | Referenced against arch's [FIGARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.FIGARCH.html){:target="_blank"} (Fractionally Integrated GARCH)
- library | Referenced against arch's [ARCHInMean](https://bashtage.github.io/arch/univariate/generated/arch.univariate.ARCHInMean.html){:target="_blank"} (GARCH-in-mean)
- library | Shares similar logic as rugarch (R)'s [ugarchspec](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L21){:target="_blank"} (Generalized Autoregressive Conditional Heteroskedasticity Model, Integrated GARCH, Asymmetric Power ARCH, Threshold GARCH, Nonlinear GARCH, Absolute Value GARCH, Nonlinear Asymmetric GARCH, Component GARCH, Realized GARCH, ARFIMA mean)
- library | Shares similar logic as rugarch (R)'s [ugarchfit](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L1059){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>time_steps (int, optional):</u> Time steps to calculate GARCH for. Defaults to None, which uses the length of the
returns.
- <u>optimization_t (int, optional):</u> Time steps to optimize GARCH for. It is only used if no weights are given.
Defaults to None, which uses the length of the returns.
- <u>within_period (bool, optional):</u> Whether to calculate GARCH within the specified period or for the entire
period. Thus whether to look at the GARCH within a specific year (if period = 'yearly') or look at the
entirety of all years. Defaults to False.
- <u>method (str, optional):</u> The model. Options are: "garch" (Generalized Autoregressive Conditional
Heteroskedasticity Model, GARCH of order 1, 1), "gjr" (Glosten-Jagannathan-Runkle GARCH, GJR-GARCH of
order 1, 1, 1), "egarch" (Exponential GARCH, EGARCH of order 1, 1), "igarch" (Integrated GARCH, IGARCH
of order 1, 1), "aparch" (Asymmetric Power ARCH, APARCH of order 1, 1), "tgarch" (Threshold GARCH,
TGARCH), "ngarch" (Nonlinear GARCH, NGARCH), "avgarch" (Absolute Value GARCH, AVGARCH), "nagarch"
(Nonlinear Asymmetric GARCH, NAGARCH), "component" (Component GARCH, CGARCH), "figarch" (Fractionally
Integrated GARCH, FIGARCH of order 1, d, 1), "realized" (Realized GARCH, of order 1, 1 on the daily
Parkinson variance). Defaults to "garch".
- <u>distribution (str, optional):</u> The distribution of the standardized innovations z_t. Options are: "normal"
(normal), "t" (Student-t, with a Shape v > 2), "skewt" (Hansen's skewed Student-t, with a Shape and a
Skew λ in (-1, 1)), "skewt_fernandez_steel" (Fernández and Steel's skewed Student-t, the same
distribution with a Skew ξ = √((1 + λ) / (1 - λ)), as in R's rugarch), "ged" (generalized error
distribution, with a Shape v, 2 for the normal), "johnson_su" (Johnson's SU, with a Shape and a Skew).
Defaults to "normal".
- <u>mean (str, optional):</u> The mean model. Options are: "zero" (zero mean, the returns themselves are the
shocks), "constant" (constant mean Mu), "arma" (ARMA(1, 1)), "in_mean" (GARCH-in-mean, Mu + Lambda *
sigma_t), "arfima" (ARFIMA(1, d, 1)). Defaults to "zero".
- <u>output (str, optional):</u> What to return. Options are: "variance" (the conditional variance sigma_t^2),
"standardized_residuals" (z_t = e_t / sigma_t, which should look like independent draws from the
chosen distribution when the model fits), "long_run_variance" (the long-run component q_t of the
component GARCH). Defaults to "variance".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the GARCH values over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame &#124; pd.Series: GARCH values: the conditional variance of every period, a variance per
period of the returns (daily for daily returns), not annualized.

**Notes:**

- Every asset is fitted on its own available returns, so an asset with a shorter history (or a gap)
does not shorten the sample of the others; dates without a return for an asset are NaN.
- The EGARCH fit is a deterministic multi-start search that takes far longer than the GARCH and
GJR-GARCH fits, about 45 seconds per ticker of daily returns. The AVGARCH and NAGARCH recursions and the
GARCH-in-mean filter also run step by step and take several times longer than the other models; the
realized GARCH (eight parameters) and the ARFIMA mean (a fractional difference over the whole sample in
every step of the search) take 10 to 15 seconds per ticker of ten years of daily returns, FIGARCH 2 to 5;
the others take one to a few seconds.
- The realized GARCH takes daily returns over the entire period (not within periods): its realized measure is the
daily Parkinson variance, which leaves out the overnight move and so sits below the close-to-close variance;
$$\xi$$ and $$\phi$$ absorb that level. A day without a positive High-Low range takes the expected measure given
its return.
- FIGARCH keeps every ARCH(∞) weight non-negative, the condition of Conrad and Haag (2006) for a
non-negative variance, a wider region than the arch package's bounds ($$\phi$$ from 0 to $$\frac{1 - D}{2}$$ and
$$\beta \leq D + \phi$$); where the fit stays inside the arch bounds both agree.
- Every model other than GARCH, GJR-GARCH and EGARCH with normal innovations and a zero mean is fitted on
the returns divided by their standard deviation, which puts every parameter on a scale of about 1, and the
parameters are converted back (see `get_garch_parameters`).
- Take the square root for the conditional volatility; see `get_garch_forecast` for the variance forecast
beyond the last observation and `get_garch_parameters` for the fitted parameters, their constraints and the
fit diagnostics. The parameters are fitted on the whole sample, so the variance of an early period uses
parameters estimated with later returns.

- The innovations $$z_{t}$$ follow `distribution` and the shocks $$e_{t}$$ the `mean` model. The shock $$e_{t}$$ of each
mean model is, in the order zero, constant, ARMA, GARCH-in-mean and ARFIMA (the last two lines), with $$\text{AR}_{1}$$ and
$$\text{MA}_{1}$$ the AR(1) and MA(1) parameters, $$\lambda$$ the in-mean weight and $$w_{t}$$ the fractionally differenced
returns:

- e_t = r_t
- e_t = r_t - mu
- e_t = r_t - mu - AR_1 * r(t-1) - MA_1 * e(t-1)
- e_t = r_t - mu - lambda * sigma_t
- e_t = w_t - AR_1 * w(t-1) - MA_1 * e(t-1)
- w_t = (1 - L)^D * (r_t - mu)

- The ARMA mean starts from the second return, with $$e_{1} = 0$$ before it. The ARFIMA mean takes the fractional
difference with the lag operator L over the returns from the first, with D its Fractional D.
- Every recursion starts from the Backcast, an exponentially weighted average (decay 0.94) of the first 75
squared shocks of the mean model at its starting values (the returns less their average for a constant or
in-mean mean, the residuals of the least-squares AR(1) for the ARMA and ARFIMA means), as in the arch package.
It stands in for the squared shock and the variance before the sample. The leverage term of GJR-GARCH enters
at its expectation and the shock terms of EGARCH at zero, so the first variance of each model is:

- sigma_1^2 = omega + (alpha + beta) * Backcast
- sigma_1^2 = omega + (alpha + gamma / 2 + beta) * Backcast
- ln(sigma_1^2) = omega + beta * ln(Backcast)
- sigma_1^2 = omega + Backcast
- sigma_1^delta = omega + (alpha + beta) * Backcast^(delta / 2)
- q_1 = omega + rho * Backcast
- sigma_1^2 = q_1

- The lines are the GARCH, GJR-GARCH, EGARCH and IGARCH, the power and family models (APARCH, TGARCH,
NGARCH, AVGARCH and NAGARCH, each with its own power $$\delta$$) and the component GARCH. FIGARCH takes the
Backcast for every squared shock before the first return, and the realized GARCH also starts its realized
measure from a backcast of it.
- The parameters maximize the log-likelihood of the innovation distribution, which for the default normal
distribution means minimizing the sum of $$\ln\left(\sigma_{t}^{2}\right) + \frac{e_{t}^{2}}{\sigma_{t}^{2}}$$; the log variance of EGARCH is
kept within [-20, 20]. EGARCH subtracts $$\sqrt{\frac{2}{\pi}}$$, the expected absolute value of a standard normal shock,
for every innovation distribution.
- FIGARCH is the ARCH(∞) form of
$$(1 - \beta \cdot L) \cdot \sigma_{t}^{2} = \omega + \left(1 - \beta \cdot L - (1 - \phi \cdot L) \cdot (1 - L)^{D}\right) \cdot e_{t}^{2}$$,
truncated at 1,000 lags.
- The realized GARCH takes the daily Parkinson variance of the High and Low prices as its realized measure,
in place of the intraday realized variance of Hansen, Huang and Shek (2012).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BTCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_garch().tail(5)
```

Which returns:

| Date       |   BTCUSD |   Benchmark |
|:-----------|---------:|------------:|
| 2025-12-27 |   0.0004 |             |
| 2025-12-28 |   0.0004 |             |
| 2025-12-29 |   0.0004 |      0.0001 |
| 2025-12-30 |   0.0004 |      0      |
| 2025-12-31 |   0.0004 |      0      |

---

## get_garch_forecast
Calculate the GARCH variance forecast ($$\sigma_{2}$$): the conditional variance a GARCH model expects for each period after the last return, as a volatility shock fades towards its long-run level.

The GARCH volatility forecast is given as a variance, the square of the volatility: the conditional variance that a fitted GARCH model expects for each period after the last return. GARCH (Generalized Autoregressive Conditional Heteroskedasticity) is a stochastic model for time series that captures volatility clusters, used for instance for stock returns and inflation, and generalises the ARCH models. After a shock the forecast fades from the latest variance towards the long-run level of the model, at a speed set by its persistence.

The model is a GARCH(1, 1) or one of its variants: the asymmetric GJR-GARCH(1, 1, 1) and EGARCH(1, 1), IGARCH(1, 1), APARCH(1, 1), the TGARCH, NGARCH, AVGARCH and NAGARCH sub-models of family GARCH, the component GARCH, FIGARCH(1, d, 1) and the realized GARCH, with any of its innovation distributions and mean models.

The formula for the GARCH forecast is as follows:

$$
\sigma_{n+h}^{2} = \sigma_{L}^{2} + \left(\sigma_{n+1}^{2} - \sigma_{L}^{2}\right) \cdot (\alpha + \beta)^{h - 1}
$$

$$
\sigma_{L}^{2} = \frac{\omega}{1 - \alpha - \beta}
$$

The formula for GJR-GARCH is as follows:

$$
\sigma_{n+h}^{2} = \sigma_{L}^{2} + \left(\sigma_{n+1}^{2} - \sigma_{L}^{2}\right) \cdot \left(\alpha + \frac{\gamma}{2} + \beta\right)^{h - 1}
$$

$$
\sigma_{L}^{2} = \frac{\omega}{1 - \alpha - \frac{\gamma}{2} - \beta}
$$

The formula for EGARCH, with L the long-run log variance and Phi the standard normal CDF, is as follows:

$$
L_{h} = L + \beta^{h - 1} \cdot \left(\ln\left(\sigma_{n+1}^{2}\right) - L\right)
$$

$$
L = \frac{\omega}{1 - \beta}
$$

$$
\sigma_{n+h}^{2} = \exp\left(L_{h}\right) \cdot \prod_{k=0}^{h - 2} \exp\left(-a_{k} \cdot \sqrt{\frac{2}{\pi}}\right) \cdot \mathbb{E}\left[\exp\left(a_{k} \cdot \left\lvert z\right\rvert + g_{k} \cdot z\right)\right]
$$

$$
\mathbb{E}\left[\exp\left(a \cdot \left\lvert z\right\rvert + g \cdot z\right)\right] = \exp\left(\frac{(a + g)^{2}}{2}\right) \cdot \Phi(a + g) + \exp\left(\frac{(a - g)^{2}}{2}\right) \cdot \Phi(a - g)
$$

$$
a_{k} = \beta^{k} \cdot \alpha
$$

$$
g_{k} = \beta^{k} \cdot \gamma
$$

The formula for IGARCH is as follows:

$$
\sigma_{n+h}^{2} = \sigma_{n+1}^{2} + (h - 1) \cdot \omega
$$

The formula for APARCH, TGARCH, NGARCH, AVGARCH and NAGARCH is as follows, with $$s_{t} = \sigma_{t}^{d}$$ the power of the volatility, d the power of the model ($$\delta$$, 1 for TGARCH and AVGARCH, 2 for NAGARCH) and P the persistence of the model:

$$
s_{n+h} = \omega + P \cdot s_{n+h-1}
$$

$$
\sigma_{n+h}^{2} = s_{n+h}^{2/d}
$$

The formula for component GARCH is as follows:

$$
\sigma_{n+h}^{2} = q_{n+h} + (\alpha + \beta)^{h - 1} \cdot \left(\sigma_{n+1}^{2} - q_{n+1}\right)
$$

$$
q_{n+h} = \omega + \rho \cdot q_{n+h-1}
$$

The formula for FIGARCH, with the squared residuals up to the last return and the forecast variance $$\sigma_{n+j}^{2}$$ in place of $$e_{n+j}^{2}$$ after it, is as follows:

$$
\sigma_{n+h}^{2} = \frac{\omega}{1 - \beta} + \sum_{k=1}^{1000} \lambda_{k} \cdot \mathbb{E}\left[e_{n+h-k}^{2}\right]
$$

The formula for the realized GARCH, with the expected realized measure in place of the measure, is as follows:

$$
\ln\left(\sigma_{n+h}^{2}\right) = \omega + \gamma \cdot \xi + (\beta + \gamma \cdot \phi) \cdot \ln\left(\sigma_{n+h-1}^{2}\right)
$$

$$
\sigma_{n+h}^{2} = \exp\left(\ln\left(\sigma_{n+h}^{2}\right)\right)
$$

Where n is the last observation, $$h = 1$$, ..., H the forecast step up to the number of forecast steps H, $$\sigma_{n+1}^{2}$$ the one-step-ahead variance of the fitted recursion and $$\sigma_{L}^{2}$$ the long-run variance. The leverage term of GJR-GARCH enters at its expectation, $$\frac{\gamma}{2}$$, as a negative shock is as likely as a positive one. The EGARCH forecast is the expected variance (Nelson, 1991, Theorem 2.1): every future shock multiplies it by the expected exponential of its weighted shock term, in closed form for normal innovations and over the distribution for the generalized error distribution. Under the Student-t, skewed Student-t and Johnson SU distributions that expectation is infinite (their tails are heavier than exponential), so there the EGARCH forecast is the exponential of the expected log variance, with the shock term at $$\alpha \cdot \left(\mathbb{E}\left[\left\lvert z\right\rvert\right] - \sqrt{\frac{2}{\pi}}\right)$$. The other models take the shock terms at their expectation over the innovation distribution, which makes the recursion of the power of the volatility linear; transforming its forecast back understates the expected variance somewhat (Jensen's inequality) when the power is not 2. With a skewed distribution the leverage term of GJR-GARCH enters at $$\gamma \cdot \mathbb{E}\left[\min\left(z, 0\right)^{2}\right]$$ instead of $$\frac{\gamma}{2}$$. The mean model only changes the residuals the recursion runs on. The forecasts are variances per period of the returns, not annualized.

**Also known as:** GARCH volatility forecast.

**References:**

- paper | Finance Compact Plus Band 1, by Yvonne Seler Zimmerman and Heinz Zimmerman; ISBN: 978-3-907291-31-1
- paper | Glosten, L.R., Jagannathan, R., and Runkle, D.E. (1993). "On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks." The Journal of Finance, 48(5), 1779-1801.
- paper | Nelson, D.B. (1991). "Conditional Heteroskedasticity in Asset Returns: A New Approach." Econometrica, 59(2), 347-370.
- paper | Ding, Z., Granger, C.W.J. and Engle, R.F. (1993). "A Long Memory Property of Stock Market Returns and a New Model." Journal of Empirical Finance, 1(1), 83-106.
- paper | Engle, R.F. and Lee, G.G.J. (1999). "A Long-Run and Short-Run Component Model of Stock Return Volatility." In Cointegration, Causality and Forecasting, Oxford University Press, 475-497.
- library | Referenced against arch's [GARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.GARCH.html){:target="_blank"} (GJR-GARCH forecast)
- library | Referenced against arch's [GARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.GARCH.html){:target="_blank"}
- library | Referenced against arch's [GARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.GARCH.html){:target="_blank"} (GJR-GARCH)
- library | Referenced against arch's [EGARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.EGARCH.html){:target="_blank"}
- library | Referenced against arch's [APARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.APARCH.html){:target="_blank"} (APARCH, TGARCH, NGARCH)
- library | Referenced against arch's [FIGARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.FIGARCH.html){:target="_blank"}
- library | Referenced against arch's [ARCHInMean](https://bashtage.github.io/arch/univariate/generated/arch.univariate.ARCHInMean.html){:target="_blank"} (GARCH-in-mean)
- library | Shares similar logic as rugarch (R)'s [ugarchforecast](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L1071){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>forecast_steps (int, optional):</u> Time steps to calculate GARCH and to forecast sigma_2 values for. Defaults to 10.
- <u>within_period (bool, optional):</u> Whether to calculate GARCH within each specified period or all
at once. Thus whether to look at the GARCH within each specific year (if period = 'yearly') or
look at the entirety of all years. Within periods, each period's forecast continues from its own
last return, with a column per ticker and period and the steps ahead (1 to forecast_steps) as rows.
Defaults to False.
- <u>method (str, optional):</u> The model. Options are: "garch" (GARCH(1, 1)), "gjr" (GJR-GARCH(1, 1, 1)),
"egarch" (EGARCH(1, 1)), "igarch" (IGARCH(1, 1)), "aparch" (APARCH(1, 1)), "tgarch" (threshold GARCH),
"ngarch" (nonlinear GARCH), "avgarch" (absolute value GARCH), "nagarch" (nonlinear asymmetric GARCH),
"component" (component GARCH), "figarch" (FIGARCH(1, d, 1)), "realized" (realized GARCH(1, 1) on the
daily Parkinson variance). Defaults to "garch".
- <u>distribution (str, optional):</u> The distribution of the standardized innovations z_t. Options are: "normal"
(normal), "t" (Student-t, with a Shape v > 2), "skewt" (Hansen's skewed Student-t, with a Shape and a
Skew λ in (-1, 1)), "skewt_fernandez_steel" (Fernández and Steel's skewed Student-t, the same
distribution with a Skew ξ = √((1 + λ) / (1 - λ)), as in R's rugarch), "ged" (generalized error
distribution, with a Shape v, 2 for the normal), "johnson_su" (Johnson's SU, with a Shape and a Skew).
Defaults to "normal".
- <u>mean (str, optional):</u> The mean model. Options are: "zero" (zero mean, the returns themselves are the
shocks), "constant" (constant mean Mu), "arma" (ARMA(1, 1)), "in_mean" (GARCH-in-mean, Mu + Lambda *
sigma_t), "arfima" (ARFIMA(1, d, 1)). Defaults to "zero".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the GARCH values over time. Defaults to
False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.DataFrame &#124; pd.Series: sigma_2 forecast values: the expected variance of every period after the
last return, a variance per period of the returns, not annualized.

**Notes:**

- Every asset is fitted on its own available returns, so an asset with a shorter history (or a gap)
does not shorten the sample of the others.
- The EGARCH fit is a deterministic multi-start search that takes far longer than the GARCH and
GJR-GARCH fits, about 45 seconds per ticker of daily returns. The AVGARCH and NAGARCH recursions and the
GARCH-in-mean filter also run step by step and take several times longer than the other models; the
others take one to a few seconds per ticker of ten years of daily returns.
- Every model other than GARCH, GJR-GARCH and EGARCH with normal innovations and a zero mean is fitted on
the returns divided by their standard deviation, which puts every parameter on a scale of about 1, and the
parameters are converted back (see `get_garch_parameters`).
- The number of forecast steps H defaults to 10.
- Related measures: `get_garch`, `get_garch_parameters`, `get_garch_simulation`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_garch_forecast()
```

Which returns:

|            |   ^GSPC |   Benchmark |
|:-----------|--------:|------------:|
| 2026-01-01 |  0.0001 |      0      |
| 2026-01-02 |  0.0001 |      0.0001 |
| 2026-01-05 |  0.0001 |      0.0001 |
| 2026-01-06 |  0.0001 |      0.0001 |
| 2026-01-07 |  0.0001 |      0.0001 |
| 2026-01-08 |  0.0001 |      0.0001 |
| 2026-01-09 |  0.0001 |      0.0001 |
| 2026-01-12 |  0.0001 |      0.0001 |
| 2026-01-13 |  0.0001 |      0.0001 |
| 2026-01-14 |  0.0001 |      0.0001 |

---

## get_garch_parameters
Calculate the parameters of a GARCH model fitted to the returns: how strongly volatility reacts to a shock, how long it lasts and the level it reverts to.

GARCH (Generalized Autoregressive Conditional Heteroskedasticity) is a stochastic model for time series that captures volatility clustering. Its parameters say how strongly volatility reacts to a shock, how long the shock lasts and the level the volatility reverts to. A positive $$\gamma$$ of GJR-GARCH, or a negative $$\gamma$$ of EGARCH, indicates the presence of a leverage effect (negative shocks raise volatility by more than positive ones of the same size), which symmetric GARCH cannot represent.

The model is a GARCH(1, 1), or one of its variants, fitted to the historical returns. Its parameters are $$\omega$$, $$\alpha$$ and $$\beta$$, with the $$\gamma$$ of the leverage effect for GJR-GARCH, EGARCH, APARCH, TGARCH and AVGARCH, the power $$\delta$$ of APARCH and NGARCH, the Shift of AVGARCH and NAGARCH, the $$\rho$$ and $$\phi$$ of the long-run component of component GARCH, the $$\phi$$, D and $$\beta$$ of FIGARCH, the $$\beta$$, $$\gamma$$ and measurement equation ($$\xi$$, $$\phi$$, $$\tau_{1}$$, $$\tau_{2}$$, $$\sigma_{u}$$) of the realized GARCH, the parameters of the mean model ($$\mu$$, AR(1), MA(1), $$\lambda$$, Fractional D) and the Shape and Skew of the innovation distribution. The diagnostics add the persistence, half-life and unconditional variance of the model, the log-likelihood and information criteria, and the standard and robust standard error of every parameter.

The formula for GARCH is as follows:

$$
\sigma_{t}^{2} = \omega + \alpha \cdot e_{t-1}^{2} + \beta \cdot \sigma_{t-1}^{2}
$$

The formula for GJR-GARCH is as follows:

$$
\sigma_{t}^{2} = \omega + (\alpha + \gamma \cdot I_{t-1}) \cdot e_{t-1}^{2} + \beta \cdot \sigma_{t-1}^{2}
$$

The formula for EGARCH is as follows:

$$
\ln\left(\sigma_{t}^{2}\right) = \omega + \alpha \cdot \left(\left\lvert z_{t-1}\right\rvert - \sqrt{\frac{2}{\pi}}\right) + \gamma \cdot z_{t-1} + \beta \cdot \ln\left(\sigma_{t-1}^{2}\right)
$$

The other models follow their own variance recursions. The formula for the log-likelihood is as follows, with $$e_{t}$$ the residuals of the mean model and f the density of the standardized innovation distribution:

$$
\text{Log Likelihood} = \sum_{t=1}^{n} \left(\ln\left(f(z_{t})\right) - \frac{\ln\left(\sigma_{t}^{2}\right)}{2}\right)
$$

$$
z_{t} = \frac{e_{t}}{\sigma_{t}}
$$

$$
\ln\left(f(z)\right) = -\frac{\ln\left(2 \cdot \pi\right) + z^{2}}{2}
$$

The last line is the density of the normal distribution, for which the log-likelihood comes down to $$-\frac{\sum \left(\ln\left(\sigma_{t}^{2}\right) + \frac{e_{t}^{2}}{\sigma_{t}^{2}}\right)}{2}$$ up to a constant.

The persistence is $$\alpha + \beta$$ for GARCH, $$\beta$$ for EGARCH (the persistence of the log variance), 1 for IGARCH, $$\rho$$ for component GARCH, and for FIGARCH 1 when $$D > 0$$ and $$\phi$$ when $$D = 0$$. The formula for the persistence of the other models is as follows, with z a standardized innovation of the chosen distribution:

$$
\text{Persistence} = \alpha + \gamma \cdot \mathbb{E}\left[\min\left(z, 0\right)^{2}\right] + \beta
$$

$$
\text{Persistence} = \alpha \cdot \mathbb{E}\left[\left(\left\lvert z\right\rvert - \gamma \cdot z\right)^{\delta}\right] + \beta
$$

$$
\text{Persistence} = \alpha \cdot \mathbb{E}\left[\left(\left\lvert z - \text{Shift}\right\rvert - \gamma \cdot (z - \text{Shift})\right)^{d}\right] + \beta
$$

$$
\text{Persistence} = \beta + \gamma \cdot \phi
$$

The lines are GJR-GARCH, APARCH with TGARCH and NGARCH, AVGARCH ($$d = 1$$) with NAGARCH ($$d = 2$$) and the realized GARCH (the persistence of the log variance).

The formula for the unconditional variance is as follows, with d the power of the model (2, $$\delta$$, or 1 for TGARCH and AVGARCH):

$$
\text{Unconditional Variance} = \left(\frac{\omega}{1 - \text{Persistence}}\right)^{2/d}
$$

$$
\text{Unconditional Variance} = \frac{\omega}{1 - \rho}
$$

$$
\text{Unconditional Variance} = \exp\left(\frac{\omega}{1 - \beta}\right) \cdot \prod_{k=0}^{K} \mathbb{E}\left[\exp\left(\beta^{k} \cdot \left(\alpha \cdot \left(\left\lvert z\right\rvert - \sqrt{\frac{2}{\pi}}\right) + \gamma \cdot z\right)\right)\right]
$$

$$
\text{Unconditional Variance} = \exp\left(\frac{\omega + \gamma \cdot \xi}{1 - \beta - \gamma \cdot \phi}\right)
$$

The lines are the models with a power, component GARCH, EGARCH (the expected variance, Nelson, 1991, Theorem 2.1, with K the number of factors after which the rest no longer changes the product, with the expectation in closed form for normal innovations; under the Student-t, skewed Student-t and Johnson SU distributions it is infinite and the factors are those of the expected log variance) and the realized GARCH. IGARCH and FIGARCH with $$D > 0$$ have none (NaN).

The formula for the half-life, the information criteria and the standard errors is as follows, with LL the log-likelihood, k the number of estimated parameters, n the number of returns in the likelihood and Diag the diagonal of a matrix:

$$
\text{Half Life} = \frac{\ln\left(0.5\right)}{\ln\left(\text{Persistence}\right)}
$$

$$
\text{AIC} = \frac{-2 \cdot \text{LL} + 2 \cdot k}{n}
$$

$$
\text{BIC} = \frac{-2 \cdot \text{LL} + k \cdot \ln\left(n\right)}{n}
$$

$$
\text{Shibata} = -\frac{2 \cdot \text{LL}}{n} + \ln\left(\frac{n + 2 \cdot k}{n}\right)
$$

$$
\text{Hannan Quinn} = \frac{-2 \cdot \text{LL} + 2 \cdot k \cdot \ln\left(\ln\left(n\right)\right)}{n}
$$

$$
\text{Standard Error} = \sqrt{\text{Diag}\left(H^{-1}\right)}
$$

$$
\text{Robust Standard Error} = \sqrt{\text{Diag}\left(H^{-1} \cdot J \cdot H^{-1}\right)}
$$

Where $$e_{t}$$ is the shock of period t, the return $$r_{t}$$ less the mean of the mean model (the return itself with the default zero mean), $$I_{t-1}$$ is 1 when $$e_{t-1} < 0$$ and 0 otherwise and $$z_{t} = \frac{e_{t}}{\sigma_{t}}$$. The parameters maximize the log-likelihood within the bounds that keep the variance positive and the model stationary, such as $$\omega$$, $$\alpha$$ and $$\beta$$ above 0 and $$\alpha + \beta$$ below 1 for GARCH. The realized GARCH maximizes the joint log-likelihood of the returns and the realized measure (Hansen, Huang and Shek, 2012), so its information criteria do not compare with those of the other models.

The persistence is the factor by which a shock carries over to the next period on average, and the half-life the number of periods until half of it has faded. The information criteria are per observation, so the lowest value marks the preferred model among fits on the same returns. The standard errors come from the Hessian H of the log-likelihood and the robust ones (Bollerslev and Wooldridge, 1992) also from the outer product J of the scores of every observation; the robust ones remain valid when the innovation distribution is misspecified (quasi maximum likelihood).

With $$\alpha + \beta$$ (the persistence) close to 1, a volatility shock of daily returns fades over weeks rather than days. The long-run variance the model reverts to is $$\frac{\omega}{1 - \alpha - \beta}$$.

**Also known as:** GARCH coefficients.

**References:**

- paper | Finance Compact Plus Band 1, by Yvonne Seler Zimmerman and Heinz Zimmerman; ISBN: 978-3-907291-31-1
- paper | Glosten, L.R., Jagannathan, R., and Runkle, D.E. (1993). "On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks." The Journal of Finance, 48(5), 1779-1801.
- paper | Nelson, D.B. (1991). "Conditional Heteroskedasticity in Asset Returns: A New Approach." Econometrica, 59(2), 347-370.
- paper | Ding, Z., Granger, C.W.J. and Engle, R.F. (1993). "A Long Memory Property of Stock Market Returns and a New Model." Journal of Empirical Finance, 1(1), 83-106.
- paper | Hentschel, L. (1995). "All in the Family: Nesting Symmetric and Asymmetric GARCH Models." Journal of Financial Economics, 39(1), 71-104.
- paper | Bollerslev, T. (1987). "A Conditionally Heteroskedastic Time Series Model for Speculative Prices and Rates of Return." The Review of Economics and Statistics, 69(3), 542-547.
- paper | Hansen, B.E. (1994). "Autoregressive Conditional Density Estimation." International Economic Review, 35(3), 705-730.
- paper | Fernández, C. and Steel, M.F.J. (1998). "On Bayesian Modeling of Fat Tails and Skewness." Journal of the American Statistical Association, 93(441), 359-371.
- paper | Johnson, N.L. (1949). "Systems of Frequency Curves Generated by Methods of Translation." Biometrika, 36(1/2), 149-176.
- paper | Bollerslev, T. and Wooldridge, J.M. (1992). "Quasi-Maximum Likelihood Estimation and Inference in Dynamic Models with Time-Varying Covariances." Econometric Reviews, 11(2), 143-172.
- paper | Conrad, C. and Haag, B.R. (2006). "Inequality Constraints in the Fractionally Integrated GARCH Model." Journal of Financial Econometrics, 4(3), 413-449.
- paper | Hansen, P.R., Huang, Z. and Shek, H.H. (2012). "Realized GARCH: A Joint Model for Returns and Realized Measures of Volatility." Journal of Applied Econometrics, 27(6), 877-906.
- library | Referenced against arch's [GARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.GARCH.html){:target="_blank"}
- library | Referenced against arch's [GARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.GARCH.html){:target="_blank"} (GJR-GARCH)
- library | Referenced against arch's [EGARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.EGARCH.html){:target="_blank"}
- library | Referenced against arch's [APARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.APARCH.html){:target="_blank"} (APARCH, TGARCH, NGARCH)
- library | Referenced against arch's [FIGARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.FIGARCH.html){:target="_blank"}
- library | Referenced against arch's [ARCHInMean](https://bashtage.github.io/arch/univariate/generated/arch.univariate.ARCHInMean.html){:target="_blank"} (GARCH-in-mean)
- library | Referenced against arch's [GARCH](https://bashtage.github.io/arch/univariate/generated/arch.univariate.GARCH.html){:target="_blank"} (classic and robust standard errors, information criteria)
- library | Shares similar logic as rugarch (R)'s [ugarchspec](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L21){:target="_blank"} (sGARCH, iGARCH, apARCH, fGARCH, csGARCH, realGARCH, ARFIMA mean)
- library | Shares similar logic as rugarch (R)'s [ugarchfit](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L1059){:target="_blank"}
- library | Shares similar logic as rugarch (R)'s [persistence](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L2529){:target="_blank"}
- library | Shares similar logic as rugarch (R)'s [halflife](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L2490){:target="_blank"}
- library | Shares similar logic as rugarch (R)'s [uncvariance](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L3036){:target="_blank"}
- library | Shares similar logic as rugarch (R)'s [infocriteria](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L2063){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>optimization_t (int, optional):</u> Time steps of the returns series to use for the optimization.
Defaults to the full length of the returns series.
- <u>method (str, optional):</u> The model. Options are: "garch" (GARCH(1, 1)), "gjr" (GJR-GARCH(1, 1, 1)),
"egarch" (EGARCH(1, 1)), "igarch" (IGARCH(1, 1)), "aparch" (APARCH(1, 1)), "tgarch" (threshold GARCH),
"ngarch" (nonlinear GARCH), "avgarch" (absolute value GARCH), "nagarch" (nonlinear asymmetric GARCH),
"component" (component GARCH), "figarch" (FIGARCH(1, d, 1)), "realized" (realized GARCH(1, 1) on the
daily Parkinson variance). Defaults to "garch".
- <u>distribution (str, optional):</u> The distribution of the standardized innovations z_t. Options are: "normal"
(normal), "t" (Student-t, with a Shape v > 2), "skewt" (Hansen's skewed Student-t, with a Shape and a
Skew λ in (-1, 1)), "skewt_fernandez_steel" (Fernández and Steel's skewed Student-t, the same
distribution with a Skew ξ = √((1 + λ) / (1 - λ)), as in R's rugarch), "ged" (generalized error
distribution, with a Shape v, 2 for the normal), "johnson_su" (Johnson's SU, with a Shape and a Skew).
Defaults to "normal".
- <u>mean (str, optional):</u> The mean model. Options are: "zero" (zero mean, the returns themselves are the
shocks), "constant" (constant mean Mu), "arma" (ARMA(1, 1)), "in_mean" (GARCH-in-mean, Mu + Lambda *
sigma_t), "arfima" (ARFIMA(1, d, 1)). Defaults to "zero".
- <u>diagnostics (bool, optional):</u> Whether to add the Persistence, Half-Life (in periods), Unconditional
Variance, Log-Likelihood, AIC, BIC, Shibata and Hannan-Quinn criteria and the Standard Error and Robust
Standard Error of every parameter. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Omega, Alpha and Beta values per asset, with Gamma between Alpha and Beta for
GJR-GARCH and EGARCH, the other parameters of the model as listed above (Beta = 1 - Alpha for
IGARCH) and, with the diagnostics, the diagnostics below them. Omega and the unconditional variance
are per period of the returns, not annualized.

**Notes:**

- Every asset is fitted on its own available returns, so an asset with a shorter history (or a gap)
does not shorten the sample of the others.
- GJR-GARCH nests GARCH ($$\gamma = 0$$), so its fit never ends at a lower log-likelihood than the
GARCH(1, 1) fit: if the search does, the GARCH weights with a $$\gamma$$ of 0 are returned.
- EGARCH's log-variance parameterization is less constrained than plain GARCH, which makes it
prone to unstable, boundary-hugging fits on short return histories, which include quarterly
data over a few years. Prefer daily or weekly returns. Its fit is a deterministic multi-start search
that takes far longer than the others, about 45 seconds per ticker of daily returns.
- The fitted parameters serve directly, for example to seed a separate volatility simulation, where the GARCH
model and the GARCH forecast give the (forecasted) conditional variance path.
- The log-likelihood is maximized with L-BFGS-B from a domain-informed initial guess and 32 points of a Sobol
sequence, finished with Nelder-Mead, on the parameters scaled to their bounds. When the maximum lies on (or
within 1e-3 of) the stationarity constraint, a final SLSQP step with that constraint converges onto it, as the
arch package's fit does, so the parameters are the same on every machine. The models other than GARCH,
GJR-GARCH and EGARCH with normal innovations and no mean are fitted on the returns divided by their standard
deviation, and their parameters converted back. The variance recursion starts from a backcast, an exponentially
weighted average (decay 0.94) of the first 75 squared returns, as the arch package does, so the estimates agree
with it. Besides a persistence below 1, the bounds are $$\delta$$ in [0.05, 4], D in [0, 1], a Shape in [2.05, 100]
for the Student-t distributions, [1.01, 50] for the GED and [0.2, 20] for the Johnson SU, and a Skew in (-1, 1)
for Hansen's, [0.1, 10] for Fernández and Steel's and [-10, 10] for the Johnson SU. The expectations over the
innovation distribution, the Hessian and the scores are evaluated numerically, and the information criteria are
per observation as in rugarch.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["LOW", "SBUX", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_garch_parameters(rounding=6)
```

Which returns:

|       |      LOW |     SBUX |     TSLA |   Benchmark |
|:------|---------:|---------:|---------:|------------:|
| Omega | 2.1e-05  | 0.000102 | 1.6e-05  |    5e-06    |
| Alpha | 0.035851 | 0.057577 | 0.048624 |    0.153925 |
| Beta  | 0.87526  | 0.716127 | 0.940179 |    0.811124 |

---

## get_news_impact_curve
Calculate the news impact curve of Engle and Ng (1993) of a GARCH-family model fitted to the returns of each asset: how a shock of each size moves the next period's volatility, the conditional variance of the next period as a function of this period's shock, with this period's variance at the unconditional (long-run) variance of the model.

The news impact curve of Engle and Ng (1993) shows how a GARCH-family model lets news move volatility: the conditional variance of the next period as a function of this period's shock, with this period's variance at the unconditional (long-run) variance of the model.

The formula for the news impact curve puts the residual $$e_{t} = z \cdot \sigma$$ and the variance $$\sigma_{t}^{2} = \sigma^{2}$$ into the variance recursion of the model:

$$
\text{News Impact}(z) = \sigma_{t+1}^{2}
$$

Where z is the shock in unconditional standard deviations and $$\sigma^{2}$$ the unconditional variance of the model. The long-run component of component GARCH is also set to $$\sigma^{2}$$. IGARCH and FIGARCH (with $$D > 0$$) have no unconditional variance, so their curve is NaN; the curve of EGARCH is taken at $$\exp\left(\frac{\omega}{1 - \beta}\right)$$, the exponential of its long-run log variance.

The formula for the realized GARCH, whose shock moves the next log variance through its measurement equation (Hansen, Huang and Shek, 2012), is as follows:

$$
\text{News Impact}(z) = \exp\left(\ln\left(\sigma^{2}\right) + \gamma \cdot \left(\tau_{1} \cdot z + \tau_{2} \cdot \left(z^{2} - 1\right)\right)\right)
$$

$$
\sigma^{2} = \exp\left(\frac{\omega + \gamma \cdot \xi}{1 - \beta - \gamma \cdot \phi}\right)
$$

A curve that is steeper on the left than on the right means bad news raises the next variance by more than good news of the same size, the leverage effect, and the GJR-GARCH curve has that shape whenever its leverage term is positive. For GARCH it is a parabola that is symmetric around zero, so a fall raises the next variance by as much as a rise of the same size. The curve holds the current variance at its unconditional level, so it shows how the model responds to a shock of each size rather than a forecast of volatility.

**Also known as:** NIC.

**References:**

- paper | Engle, R.F. and Ng, V.K. (1993). "Measuring and Testing the Impact of News on Volatility." The Journal of Finance, 48(5), 1749-1778.
- paper | Hansen, P.R., Huang, Z. and Shek, H.H. (2012). "Realized GARCH: A Joint Model for Returns and Realized Measures of Volatility." Journal of Applied Econometrics, 27(6), 877-906.
- library | Shares similar logic as rugarch (R)'s [newsimpact](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L2287){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>method (str, optional):</u> The model. Options are: "garch" (GARCH(1, 1)), "gjr" (GJR-GARCH(1, 1, 1)),
"egarch" (EGARCH(1, 1)), "igarch" (IGARCH(1, 1)), "aparch" (APARCH(1, 1)), "tgarch" (threshold GARCH),
"ngarch" (nonlinear GARCH), "avgarch" (absolute value GARCH), "nagarch" (nonlinear asymmetric GARCH),
"component" (component GARCH), "figarch" (FIGARCH(1, d, 1)), "realized" (realized GARCH(1, 1) on the
daily Parkinson variance). Defaults to "garch".
- <u>distribution (str, optional):</u> The distribution of the standardized innovations z_t. Options are: "normal"
(normal), "t" (Student-t, with a Shape v > 2), "skewt" (Hansen's skewed Student-t, with a Shape and a
Skew λ in (-1, 1)), "skewt_fernandez_steel" (Fernández and Steel's skewed Student-t, the same
distribution with a Skew ξ = √((1 + λ) / (1 - λ)), as in R's rugarch), "ged" (generalized error
distribution, with a Shape v, 2 for the normal), "johnson_su" (Johnson's SU, with a Shape and a Skew).
Defaults to "normal".
- <u>mean (str, optional):</u> The mean model. Options are: "zero" (zero mean, the returns themselves are the
shocks), "constant" (constant mean Mu), "arma" (ARMA(1, 1)), "in_mean" (GARCH-in-mean, Mu + Lambda *
sigma_t), "arfima" (ARFIMA(1, d, 1)). Defaults to "zero".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The conditional variance of the next period per asset, indexed by the shock z.

**Notes:**

- Every asset is fitted on its own available returns, see `get_garch_parameters`.
- The variance is that of a single period of the chosen `period`, not annualized; its square root is the
volatility.
- A fit with a persistence of at least $$1 - 10^{-6}$$ is treated as integrated, as IGARCH, so its curve is NaN:
its unconditional variance $$\frac{\omega}{1 - P}$$ is unbounded as the persistence P approaches 1.
- The shocks z run from -5 to 5 in steps of 0.5.
- Related measures: `get_garch`, `get_garch_parameters`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_news_impact_curve(method="gjr", rounding=6).iloc[::4]
```

Which returns:

|   Shock |     AAPL |     MSFT |   Benchmark |
|--------:|---------:|---------:|------------:|
|      -5 | 0.002689 | 0.001411 |    0.001215 |
|      -3 | 0.001218 | 0.000689 |    0.000523 |
|      -1 | 0.000483 | 0.000328 |    0.000176 |
|       1 | 0.000398 | 0.000288 |    0.000139 |
|       3 | 0.000452 | 0.000327 |    0.00019  |
|       5 | 0.000559 | 0.000404 |    0.000292 |

---

## get_garch_simulation
Calculate a GARCH simulation of each asset: the spread of the returns (or the conditional volatility) a GARCH-family model fitted to its returns expects for the periods after the last return.

A GARCH simulation draws many paths of the returns (or the conditional volatility) that a GARCH-family model fitted to the returns of an asset expects for the periods after the last return. Unlike the GARCH variance forecast, which gives the expected variance, the simulation shows the whole spread of outcomes the model implies, including the fat tails and skewness of the innovation distribution and the way a large shock raises the volatility of the periods after it. The percentiles of the cumulative return give a GARCH-based Value at Risk over the horizon.

The formula for the GARCH simulation is as follows, for every forecast step h:

$$
e_{n+h} = \sigma_{n+h} \cdot z_{n+h}
$$

$$
r_{n+h} = \text{Mean}_{n+h} + e_{n+h}
$$

Where n is the last return, $$\sigma_{n+1}^{2}$$ the one-step-ahead variance of the fitted model, $$\sigma_{n+h+1}^{2}$$ follows from the variance recursion of the model, z is drawn from the fitted innovation distribution and $$\text{Mean}_{n+h}$$ is 0, $$\mu$$, $$\mu + \text{AR}_{1} \cdot r_{n+h-1} + \text{MA}_{1} \cdot e_{n+h-1}$$ or $$\mu + \lambda \cdot \sigma_{n+h}$$ by the mean model, with $$\text{AR}_{1}$$ and $$\text{MA}_{1}$$ the AR(1) and MA(1) parameters (the last return and residual start the ARMA mean; the ARFIMA mean continues its fractional difference over every return). FIGARCH continues its sum over the squared residuals of the returns, and the realized GARCH draws its realized measure from the measurement equation with a normal error u ~ $$N\left(0, \sigma_{u}^{2}\right)$$. The cumulative return compounds the simulated returns, $$\prod_{k=1}^{h} (1 + r_{n+k}) - 1$$, treating them as simple returns.

With bootstrap fits, the bootstrap forecast density of Pascual, Romo and Ruiz (2006) replaces the fitted innovation distribution with the model's own standardized residuals and adds the uncertainty of the estimated parameters:

- z*_t drawn with replacement from the standardized residuals $$z_{t}$$ of the fit (and, for the realized GARCH, the measurement error of the same day)
- a series r*_1, ..., r*_n as long as the returns simulated from the fitted parameters with those draws, starting after the last return, and the model fitted to it again, once for every bootstrap fit
- every refitted model filters the actual returns to its own $$\sigma_{n+1}^{2}$$ and simulates an equal share of the paths from there with the resampled z*
- no bootstrap fits (0) keeps the fitted parameters and only resamples the residuals (the partial bootstrap)

The spread of the first period's volatility then shows the parameter uncertainty, which a simulation from the fitted parameters does not have.

**Also known as:** GARCH Monte Carlo, GARCH bootstrap.

**References:**

- paper | Pascual, L., Romo, J. and Ruiz, E. (2006). "Bootstrap Prediction for Returns and Volatilities in GARCH Models." Computational Statistics & Data Analysis, 50(9), 2293-2312.
- library | Shares similar logic as rugarch (R)'s [ugarchsim](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L1090){:target="_blank"}
- library | Shares similar logic as rugarch (R)'s [ugarchpath](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L1105){:target="_blank"}
- library | Shares similar logic as rugarch (R)'s [ugarchboot](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-methods.R#L1210){:target="_blank"} (bootstrap forecast density)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>forecast_steps (int, optional):</u> The number of periods to simulate. Defaults to 10.
- <u>simulations (int, optional):</u> The number of simulated paths per asset. Defaults to 10,000.
- <u>seed (int &#124; None, optional):</u> The seed of the random draws, None for a different simulation every
time. Defaults to 0.
- <u>output (str, optional):</u> What to simulate. Options are: "returns" (the return of each period),
"cumulative_returns" (the compounded return from the last return to each period), "volatility" (the
conditional volatility sigma of each period). Defaults to "returns".
- <u>method (str, optional):</u> The model. Options are: "garch" (GARCH(1, 1)), "gjr" (GJR-GARCH(1, 1, 1)),
"egarch" (EGARCH(1, 1)), "igarch" (IGARCH(1, 1)), "aparch" (APARCH(1, 1)), "tgarch" (threshold GARCH),
"ngarch" (nonlinear GARCH), "avgarch" (absolute value GARCH), "nagarch" (nonlinear asymmetric GARCH),
"component" (component GARCH), "figarch" (FIGARCH(1, d, 1)), "realized" (realized GARCH(1, 1) on the
daily Parkinson variance). Defaults to "garch".
- <u>distribution (str, optional):</u> The distribution of the standardized innovations z_t. Options are: "normal"
(normal), "t" (Student-t, with a Shape v > 2), "skewt" (Hansen's skewed Student-t, with a Shape and a
Skew λ in (-1, 1)), "skewt_fernandez_steel" (Fernández and Steel's skewed Student-t, the same
distribution with a Skew ξ = √((1 + λ) / (1 - λ)), as in R's rugarch), "ged" (generalized error
distribution, with a Shape v, 2 for the normal), "johnson_su" (Johnson's SU, with a Shape and a Skew).
Defaults to "normal".
- <u>mean (str, optional):</u> The mean model. Options are: "zero" (zero mean, the returns themselves are the
shocks), "constant" (constant mean Mu), "arma" (ARMA(1, 1)), "in_mean" (GARCH-in-mean, Mu + Lambda *
sigma_t), "arfima" (ARFIMA(1, d, 1)). Defaults to "zero".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>bootstrap_fits (int &#124; None, optional):</u> The number of bootstrap series the model is fitted to again
for the bootstrap forecast density of Pascual, Romo and Ruiz, 0 for the partial bootstrap that only
resamples the residuals. Defaults to None, which draws from the fitted innovation distribution.

**Returns:**

pd.DataFrame: The Mean, 5%, 25%, 50%, 75% and 95% of the simulated values per asset, indexed by the
periods after the last return. Variances and returns are per period of the returns, not annualized.

**Notes:**

- Every asset is fitted on its own available returns, see `get_garch_parameters`.
- The paths of every asset are drawn independently of the other assets.
- Every bootstrap refit is a local search from the fitted parameters (with the multi-start search when it
starts or ends on a bound), about 0.5 seconds for GARCH(1, 1) on ten years of daily returns, several
seconds for FIGARCH, the realized GARCH and the ARFIMA mean.
- The paths are summarized per period: the mean and the 5th, 25th, 50th, 75th and 95th percentiles.
- Related measures: `get_garch_forecast`, `get_garch`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_garch_simulation(
    output="cumulative_returns", distribution="t", show_columns="AAPL"
)
```

Which returns:

|            |    Mean |      5% |     25% |     50% |    75% |    95% |
|:-----------|--------:|--------:|--------:|--------:|-------:|-------:|
| 2026-01-01 |  0      | -0.0155 | -0.0054 | -0.0002 | 0.0053 | 0.0151 |
| 2026-01-02 | -0.0001 | -0.0227 | -0.0084 | -0.0001 | 0.0079 | 0.0225 |
| 2026-01-05 | -0.0002 | -0.0286 | -0.0106 | -0.0003 | 0.0102 | 0.0279 |
| 2026-01-06 | -0.0003 | -0.033  | -0.0126 | -0.0004 | 0.012  | 0.0326 |
| 2026-01-07 | -0.0003 | -0.038  | -0.0144 | -0.0002 | 0.0138 | 0.0372 |
| 2026-01-08 | -0.0002 | -0.0419 | -0.0159 | -0.0005 | 0.0152 | 0.0418 |
| 2026-01-09 | -0.0002 | -0.045  | -0.0176 | -0.0009 | 0.0167 | 0.0456 |
| 2026-01-12 | -0.0001 | -0.0487 | -0.0188 | -0.0004 | 0.0181 | 0.0497 |
| 2026-01-13 | -0.0001 | -0.0532 | -0.0201 | -0.0006 | 0.0193 | 0.0528 |
| 2026-01-14 | -0.0003 | -0.0561 | -0.0214 | -0.0007 | 0.0208 | 0.0561 |

---

## get_volatility
Calculate the Volatility: how much the returns of an investment portfolio or asset fluctuate in each period, from the daily prices.

Volatility measures the amount of dispersion or variability in returns: it is the square root of the variance. The close-to-close volatility uses only the daily closes. The range-based estimators (Parkinson, Garman-Klass, Rogers-Satchell, Yang-Zhang and Garman-Klass Yang-Zhang) use more of the day's price action and are therefore more statistically efficient (they need fewer observations to reach the same precision), at the cost of additional assumptions about how prices move. The compounded volatility scales the daily returns as they compound rather than with the square root of time.

The Close-to-Close Volatility is the standard deviation of the daily returns, scaled to the period.

The formula for the Close-to-Close Volatility is as follows:

$$
\text{Volatility} = \operatorname{std}\left(\text{Daily Return}\right) \cdot \sqrt{\text{Trading Days per Period}}
$$

Where std is the sample standard deviation (with $$n - 1$$ in the denominator) of the daily returns within the period, scaled to the period by the trading days per period.

A higher Volatility means the returns spread more widely around their average, so the outcome of holding the asset is less certain. Compare it with the benchmark and with the asset's own history over periods of the same length. It treats a rise like a fall. Volatility clusters, so calm periods tend to persist but can end abruptly, and a low value is no promise about the next period.

The Parkinson Volatility of Parkinson (1980) uses the daily trading range (High against Low) rather than the close-to-close return, assuming prices follow a continuous geometric Brownian motion with no drift and no overnight jumps.

The formula for the Parkinson Volatility is as follows:

$$
\text{Parkinson Variance} = \frac{\operatorname{mean}\left(\ln\left(\frac{H}{L}\right)^{2}\right)}{4 \cdot \ln\left(2\right)}
$$

$$
\text{Parkinson Volatility} = \sqrt{\text{Parkinson Variance} \cdot \text{Trading Days per Period}}
$$

Where H and L are the daily High and Low and mean the average over the days in the period.

A higher Parkinson Volatility means wider daily ranges. Compare it with the Close-to-Close Volatility: it does not see the moves between one close and the next open, so it reads low for an asset that often gaps overnight.

The Garman-Klass Volatility of Garman and Klass (1980) extends the Parkinson volatility with the Open and Close, which accounts for the move from the open to the close and makes it more efficient still, under the same assumptions of no drift and no overnight jumps.

The formula for the Garman-Klass Volatility is as follows:

$$
\text{Garman Klass Variance} = \operatorname{mean}\left(0.5 \cdot \ln\left(\frac{H}{L}\right)^{2} - \left(2 \cdot \ln\left(2\right) - 1\right) \cdot \ln\left(\frac{C}{O}\right)^{2}\right)
$$

$$
\text{Garman-Klass Volatility} = \sqrt{\text{Garman Klass Variance} \cdot \text{Trading Days per Period}}
$$

Where H, L, O and C are the daily High, Low, Open and Close and mean the average over the days in the period.

A higher Garman-Klass Volatility means larger price moves during the day. Like the Parkinson Volatility it leaves out overnight gaps, so compare it with the Close-to-Close Volatility to see how much they matter.

The Rogers-Satchell Volatility of Rogers and Satchell (1991) is drift-independent: it remains unbiased when the asset has a non-zero expected return over the period, at the cost of still assuming no overnight jumps.

The formula for the Rogers-Satchell Volatility is as follows:

$$
\text{Rogers Satchell Variance} = \operatorname{mean}\left(\ln\left(\frac{H}{C}\right) \cdot \ln\left(\frac{H}{O}\right) + \ln\left(\frac{L}{C}\right) \cdot \ln\left(\frac{L}{O}\right)\right)
$$

$$
\text{Rogers-Satchell Volatility} = \sqrt{\text{Rogers Satchell Variance} \cdot \text{Trading Days per Period}}
$$

Where H, L, O and C are the daily High, Low, Open and Close and mean the average over the days in the period.

A higher Rogers-Satchell Volatility means larger price moves during the day, with a steady trend not counted as risk. It leaves out overnight gaps, so compare it with the Yang-Zhang Volatility, which includes them.

The Yang-Zhang Volatility of Yang and Zhang (2000) is a weighted combination of the overnight (close-to-open) variance, the open-to-close variance and the Rogers-Satchell variance. It is both drift-independent and accounts for overnight jumps, which makes it the most statistically efficient of these range-based estimators.

The formula for the Yang-Zhang Volatility is as follows:

$$
\text{Yang Zhang Variance} = \operatorname{var}\left(\ln\left(\frac{O}{C_{t-1}}\right)\right) + k \cdot \operatorname{var}\left(\ln\left(\frac{C}{O}\right)\right) + (1 - k) \cdot \text{Rogers Satchell Variance}
$$

$$
k = \frac{0.34}{1.34 + \frac{n + 1}{n - 1}}
$$

$$
\text{Yang-Zhang Volatility} = \sqrt{\text{Yang Zhang Variance} \cdot \text{Trading Days per Period}}
$$

Where O and C are the daily Open and Close, $$C_{t-1}$$ the previous Close and var the sample variance (with $$n - 1$$ in the denominator) over the n days in the period.

A higher Yang-Zhang Volatility means larger price moves, overnight and during the day together. It is read like the Close-to-Close Volatility and can be compared with it.

The Garman-Klass Yang-Zhang Volatility is the Garman-Klass volatility with the squared overnight (close-to-open) return of Yang and Zhang (2000) added, so it accounts for overnight jumps while keeping the Garman-Klass term for the session (still assuming no drift).

The formula for the Garman-Klass Yang-Zhang Volatility is as follows:

$$
\text{Garman Klass Yang Zhang Variance} = \operatorname{mean}\left(\ln\left(\frac{O}{C_{t-1}}\right)^{2} + 0.5 \cdot \ln\left(\frac{H}{L}\right)^{2} - \left(2 \cdot \ln\left(2\right) - 1\right) \cdot \ln\left(\frac{C}{O}\right)^{2}\right)
$$

$$
\text{Garman-Klass Yang-Zhang Volatility} = \sqrt{\text{Garman Klass Yang Zhang Variance} \cdot \text{Trading Days per Period}}
$$

Where H, L, O and C are the daily High, Low, Open and Close, $$C_{t-1}$$ the previous Close and mean the average over the days in the period.

A higher Garman-Klass Yang-Zhang Volatility means larger price moves, overnight gaps included. A strong trend can raise it, as it assumes that prices have no drift.

The Compounded Volatility keeps the close-to-close returns but scales them differently: rather than with the square root of time, it gives the standard deviation of the period's return when the daily returns compound, the exact value for independent daily returns with the measured mean and variance.

The formula for the Compounded Volatility is as follows:

$$
\text{Compounded Volatility} = \sqrt{\left(\operatorname{var}\left(r\right) + (1 + g)^{2}\right)^{P} - (1 + g)^{2 \cdot P}}
$$

$$
g = \prod_{i=1}^{n} (1 + r_{i})^{1/n} - 1
$$

Where r are the daily returns, var their sample variance (with $$n - 1$$ in the denominator), g their geometric mean and P the trading days per period.

A higher Compounded Volatility than the Close-to-Close Volatility means the daily returns are large enough that compounding changes the spread, as it does for a cryptocurrency's yearly figure; for small daily returns the two barely differ. Compare them for the same period: a gap shows that scaling with the square root of time is off for these returns, and the compounded figure is exact only for independent daily returns with the measured mean and variance.

**Also known as:**

- Close-to-Close Volatility: historical volatility, standard deviation of returns
- Parkinson Volatility: high-low volatility, Parkinson's range-based volatility
- Garman-Klass Volatility: Garman-Klass estimator
- Rogers-Satchell Volatility: drift-independent volatility
- Yang-Zhang Volatility: Yang-Zhang estimator
- Garman-Klass Yang-Zhang Volatility: GK-YZ volatility

**References:**

- paper | Parkinson, M. (1980). "The Extreme Value Method for Estimating the variance of the Rate of Return." Journal of Business, 53(1), 61-65.
- paper | Garman, M.B., & Klass, M.J. (1980). "On the Estimation of Security Price Volatilities from Historical Data." Journal of Business, 53(1), 67-78.
- paper | Rogers, L.C.G., & Satchell, S.E. (1991). "Estimating variance from High, Low and Closing Prices." Annals of Applied Probability, 1(4), 504-512.
- paper | Yang, D., & Zhang, Q. (2000). "Drift-Independent volatility Estimation Based on High, Low, Open, and Close Prices." Journal of Business, 73(3), 477-492.
- library | Shares similar logic as TTR (R)'s [volatility](https://github.com/joshuaulrich/TTR/blob/v0.24.4/R/volatility.R#L139){:target="_blank"} (Parkinson, Garman-Klass, Rogers-Satchell, Yang-Zhang, Garman-Klass Yang-Zhang)
- library | Shares similar logic as backtesting.py's [compute_stats](https://github.com/kernc/backtesting.py/blob/0.6.4/backtesting/_stats.py#L140){:target="_blank"} (compounded, volatility (Ann.) [%])

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "weekly", "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "quarterly" if the Toolkit is
initialised with quarterly=True, otherwise "yearly".
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set,
Volatility is calculated over a rolling window of this many periods (e.g. period='monthly'
and rolling=6 gives the rolling 6-month volatility) instead of one value per `period`: the
standard deviation of the period's returns, not annualized (multiply by √12 for monthly
returns). Only available for method="close_to_close". At least 2. Defaults to None.
- <u>method (str, optional):</u> The volatility estimator, as described above. Options are: "close_to_close"
(Close-to-Close Volatility), "parkinson" (Parkinson Volatility), "garman_klass" (Garman-Klass
Volatility), "rogers_satchell" (Rogers-Satchell Volatility), "yang_zhang" (Yang-Zhang Volatility),
"garman_klass_yang_zhang" (Garman-Klass Yang-Zhang Volatility), "compounded" (Compounded
Volatility). Defaults to "close_to_close".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the volatility values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Volatility values with time as the index.

**Notes:**

- The method retrieves the daily historical price data and calculates the volatility for
the specified `period` for each asset in the Toolkit instance. The close-to-close estimator
only needs the daily returns, Parkinson needs the High and Low, and the remaining
estimators need the Open, High, Low and Close.
- A range-based estimator leaves out each day on which a price it uses is 0 or below (a bad bar, as some
feeds report for illiquid days), since its logarithm is undefined; the period is measured over the
remaining days. The Yang-Zhang overnight return also needs the previous Close.
- backtesting.py (Zach Lûster) applies the compounded volatility to the daily returns of a whole backtest
with 252 (or 365) days, and TTR scales the range-based estimators by a fixed number of days per year.
- The close-to-close volatility is the default. The trading days per period are 252 / 52 (weekly), 252 / 12
(monthly), 252 / 4 (quarterly) or 252 (yearly). A ticker with returns on weekends, such as a cryptocurrency,
has a return on every calendar day and uses 365 days a year instead (365 / 52 weekly), so its volatility is not
understated against the stocks.
- With rolling, the result is the sample standard deviation of the last rolling returns of the chosen period
itself, without scaling.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["EURUSD", "BTCUSD", "^GSPC", "GCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_volatility(period="yearly")
```

Which returns:

| Date   |   EURUSD |   BTCUSD |   ^GSPC |   GCUSD |   Benchmark |
|:-------|---------:|---------:|--------:|--------:|------------:|
| 2021   |   0.0564 |   0.8133 |  0.1303 |  0.1456 |      0.1293 |
| 2022   |   0.0996 |   0.639  |  0.2417 |  0.1563 |      0.2424 |
| 2023   |   0.0744 |   0.4408 |  0.1309 |  0.136  |      0.1308 |
| 2024   |   0.0588 |   0.5345 |  0.1265 |  0.1521 |      0.1257 |
| 2025   |   0.074  |   0.4194 |  0.1875 |  0.2011 |      0.1949 |

---

## get_har_rv_forecast
Calculate the Corsi (2009) Heterogeneous Autoregressive Realized Volatility (HAR-RV) forecast: the daily Realized Variance each asset is expected to have next, from its daily, weekly and monthly averages.

The Heterogeneous Autoregressive Realized Volatility (HAR-RV) model of Corsi (2009) forecasts the daily Realized Variance of an asset from its daily, weekly and monthly averages. Volatility clustering happens across multiple, overlapping time horizons at once, and HAR-RV captures this cheaply, without the numerical optimization a GARCH-family fit requires, by regressing future daily Realized Variance on trailing daily, weekly and monthly average Realized Variance components.

The daily Realized Variance itself can be constructed in several ways. The simplest is the squared daily return, while the OHLC range-based estimators of the volatility use the daily term behind each of those estimators instead (before it is aggregated over a period), which is more statistically efficient since it uses the daily trading range rather than only the close-to-close move.

The formula for the HAR-RV forecast is as follows:

$$
\text{RV}_{t} = \text{Return}_{t}^{2}
$$

$$
\text{RV}_{W} = \frac{\sum_{k=0}^{4} \text{RV}_{t-k}}{5}
$$

$$
\text{RV}_{M} = \frac{\sum_{k=0}^{21} \text{RV}_{t-k}}{22}
$$

$$
\text{RV Forecast} = b_{0} + b_{d} \cdot \text{RV}_{t} + b_{w} \cdot \text{RV}_{W} + b_{m} \cdot \text{RV}_{M}
$$

Where $$\text{RV}_{t}$$ is the Realized Variance of day t, $$\text{RV}_{W}$$ and $$\text{RV}_{M}$$ are the weekly and monthly averages and $$b_{0}$$, $$b_{d}$$, $$b_{w}$$ and $$b_{m}$$ are estimated by ordinary least squares. The range-based estimators replace $$\text{RV}_{t}$$ with the daily Parkinson, Garman-Klass or Rogers-Satchell variance term.

A higher HAR-RV forecast means the model expects more Realized Variance on the next day, in squared daily returns and not annualized, so take its square root for the daily volatility. The forecast is a fitted mix of today's variance and its weekly and monthly averages, so a forecast above today's value usually means those averages are above today's variance. The coefficients are estimated on the same sample the values are fitted to, so the values show how well the regression tracks past days; the last horizon days are forecasts of days not yet observed, made with those same coefficients.

**Also known as:** HAR-RV model, Corsi's HAR model, Heterogeneous Autoregressive model.

**References:**

- paper | Corsi, F. (2009). "A Simple Approximate Long-Memory Model of Realized Volatility." Journal of Financial Econometrics, 7(2), 174-196.

**Args:**

- <u>estimator (str, optional):</u> How to construct the daily Realized Variance input. Options are:
"squared_return" (the squared daily return), "parkinson" (Parkinson), "garman_klass" (Garman-Klass),
"rogers_satchell" (Rogers-Satchell). Defaults to "squared_return".
- <u>weekly_window (int, optional):</u> The trailing window (in trading days) for the weekly RV
component. Defaults to 5.
- <u>monthly_window (int, optional):</u> The trailing window (in trading days) for the monthly RV
component. Defaults to 22.
- <u>horizon (int, optional):</u> The number of days ahead to forecast. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the HAR-RV forecast values over
time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: The HAR-RV forecast of Realized Variance with time as the index.

**Notes:**

- The method retrieves daily historical price data and calculates the HAR-RV forecast for each
asset in the Toolkit instance.
- The formula shows the squared return, a weekly window of 5 days, a monthly window of 22 days and a horizon of
1 day.
- The coefficients are estimated once over each asset's full history, and the RV Forecast, the forecast of
RV(t+1), is shown at date t.
- Related measures: `get_volatility`, `get_garch`.

In the example below, the last row is the forecast for the first trading day after the end date,
which has not been observed yet.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SPY", "QQQ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
    benchmark_ticker=None,
)

toolkit.risk.get_har_rv_forecast(estimator="squared_return").tail(5)
```

Which returns:

| Date       |    SPY |    QQQ |
|:-----------|-------:|-------:|
| 2025-12-24 | 0.0001 | 0.0001 |
| 2025-12-26 | 0.0001 | 0.0001 |
| 2025-12-29 | 0.0001 | 0.0001 |
| 2025-12-30 | 0.0001 | 0.0001 |
| 2025-12-31 | 0.0001 | 0.0001 |

---

## get_realized_variance
Calculate the Realized Variance of every day from its intraday returns: how much the price moved within the day, split into the upside and downside semivariance and into the continuous part and the jumps.

The realized variance sums the squared intraday returns of a day and converges to its integrated variance plus its squared jumps as the bars get shorter (Andersen, Bollerslev, Diebold and Labys, 2003). It measures each day's volatility on its own, where the close-to-close volatility needs many days.

- Realized Variance and Realized Volatility: the sum of the squared intraday returns and its square root.
- Positive and Negative Semivariance: the part of the realized variance from the rises and from the falls (Barndorff-Nielsen, Kinnebrock and Shephard, 2010). In their study the downside semivariance told most about the volatility to come.
- Bipower Variation: the integrated variance without the jumps, from the products of neighbouring absolute returns, as a single jump only enters next to an ordinary return (Barndorff-Nielsen and Shephard, 2004).
- Jump Variation: the part of the realized variance the bipower variation leaves out. The jump test shows whether it is significant.

The formula for the Realized Variance is as follows, with $$r_{j}$$ the M intraday log returns of a day:

$$
\text{Realized Variance} = \sum_{j=1}^{M} r_{j}^{2}
$$

$$
\text{Positive Semivariance} = \sum_{j=1}^{M} \max\left(r_{j}, 0\right)^{2}
$$

$$
\text{Negative Semivariance} = \sum_{j=1}^{M} \min\left(r_{j}, 0\right)^{2}
$$

$$
\text{Bipower Variation} = \mu_{1}^{-2} \cdot \left(\frac{M}{M - 1}\right) \cdot \sum_{j=2}^{M} \left\lvert r_{j}\right\rvert \cdot \left\lvert r_{j-1}\right\rvert
$$

$$
\text{Jump Variation} = \max\left(\text{Realized Variance} - \text{Bipower Variation}, 0\right)
$$

Where the first return $$r_{1} = \ln\left(\frac{\text{Close}_{1}}{\text{Open}_{1}}\right)$$ runs from the open to the close of the first bar and every later one from the close of the bar before, so the overnight return is left out. The semivariances sum the squares of the positive and the negative returns, $$\mu_{1} = \sqrt{\frac{2}{\pi}}$$ is the mean absolute value of a standard normal and $$\frac{M}{M - 1}$$ the small-sample factor of Huang and Tauchen (2005), which matters for hourly bars with $$M = 7$$.

A higher Realized Variance means the day's price moved more, measured per day and not annualized, and its square root is the Realized Volatility on the scale of the returns. Read it with the semivariances: a Negative Semivariance larger than the Positive one means the day's variance came mostly from falls. A large Jump Variation relative to the Realized Variance means the day's move came from jumps rather than from many small steps, and the jump test says whether that gap is significant.

**Also known as:** RV, realized volatility.

**References:**

- paper | Andersen, T.G., Bollerslev, T., Diebold, F.X. and Labys, P. (2003). "Modeling and Forecasting Realized Volatility." Econometrica, 71(2), 579-625.
- paper | Barndorff-Nielsen, O.E. and Shephard, N. (2004). "Power and Bipower Variation with Stochastic Volatility and Jumps." Journal of Financial Econometrics, 2(1), 1-37.
- paper | Barndorff-Nielsen, O.E., Kinnebrock, S. and Shephard, N. (2010). "Measuring Downside Risk: Realised Semivariance." In Volatility and Time Series Econometrics: Essays in Honor of Robert F. Engle, Oxford University Press, 117-136.
- paper | Huang, X. and Tauchen, G. (2005). "The Relative Contribution of Jumps to Total Price Variance." Journal of Financial Econometrics, 3(4), 456-499.

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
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

pd.DataFrame: The Realized Variance, Realized Volatility, Positive Semivariance, Negative Semivariance,
Bipower Variation, Jump Variation and Observations (M) per day, with a column per measure and ticker, as
daily (not annualized) decimals.

**Notes:**

- The intraday bars are those of the Toolkit's `intraday_period`, so a Toolkit without one raises. Shorter
bars measure more precisely, until the bid-ask bounce of bars of a minute or less biases the realized
variance upwards; five minutes is the usual compromise.
- Each ticker is measured on the bars it traded. A day with a single return has no Bipower Variation and
one with two returns no Tripower Quarticity.
- The measures are per day; multiply the Realized Variance by 252 (and the Realized Volatility by
$$\sqrt{252}$$) for a yearly figure that leaves the overnight moves out. A daily variance is small (1e-4 is a
daily volatility of 1%), so pass a higher rounding to read the variances.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-12-22",
    end_date="2025-12-31",
    intraday_period="5min",
)

toolkit.risk.get_realized_variance()["Realized Volatility"]
```

Which returns:

| Date       |   AAPL |   MSFT |   Benchmark |
|:-----------|-------:|-------:|------------:|
| 2025-12-22 | 0.0068 | 0.0071 |      0.0029 |
| 2025-12-23 | 0.0069 | 0.0039 |      0.0028 |
| 2025-12-24 | 0.0079 | 0.0038 |      0.0014 |
| 2025-12-26 | 0.0057 | 0.0041 |      0.0027 |
| 2025-12-29 | 0.006  | 0.0059 |      0.0029 |
| 2025-12-30 | 0.0044 | 0.0065 |      0.0026 |
| 2025-12-31 | 0.0064 | 0.0055 |      0.0039 |

---

## get_jump_test
Calculate the jump test of every day from its intraday returns: whether the price jumped within the day, from how far its realized variance exceeds its bipower variation.

A jump test asks whether the price of an asset jumped within a day. Without jumps the realized variance and the bipower variation estimate the same integrated variance, and their relative gap is asymptotically normal (Barndorff-Nielsen and Shephard, 2006). The test uses the ratio statistic with the tripower quarticity, bounded below as in the formula, which Huang and Tauchen (2005) found to keep its size best on finite samples. A day with a significant statistic has its jump variation as its jump component (Andersen, Bollerslev and Diebold, 2007), such as the day of an earnings announcement or a macroeconomic release.

The formula for the jump test is as follows, with M the number of intraday returns of the day:

$$
\text{Relative Jump} = \frac{\text{Realized Variance} - \text{Bipower Variation}}{\text{Realized Variance}}
$$

$$
\text{Tripower Quarticity} = M \cdot \mu_{q}^{-3} \cdot \left(\frac{M}{M - 2}\right) \cdot \sum_{j=3}^{M} \left\lvert r_{j}\right\rvert^{4/3} \cdot \left\lvert r_{j-1}\right\rvert^{4/3} \cdot \left\lvert r_{j-2}\right\rvert^{4/3}
$$

$$
\text{Z Statistic} = \frac{\text{Relative Jump}}{\sqrt{\left(\left(\frac{\pi}{2}\right)^{2} + \pi - 5\right) \cdot \left(\frac{1}{M}\right) \cdot \max\left(1, \frac{\text{Tripower Quarticity}}{\text{Bipower Variation}^{2}}\right)}}
$$

$$
\text{P Value} = 1 - \Phi(\text{Z Statistic})
$$

$$
\text{Significant Jump Variation} = \max\left(\text{Realized Variance} - \text{Bipower Variation}, 0\right) \quad \text{if } \text{Z Statistic} > \Phi_{\text{inv}}(1 - \alpha)
$$

$$
\text{Significant Jump Variation} = 0 \quad \text{if } \text{Z Statistic} \leq \Phi_{\text{inv}}(1 - \alpha)
$$

$$
\mu_{q} = \frac{2^{2/3} \cdot \Gamma\left(\frac{7}{6}\right)}{\Gamma\left(\frac{1}{2}\right)}
$$

Where $$r_{j}$$ are the intraday log returns, the Realized Variance and Bipower Variation those of the day, alpha the significance level, $$\Phi$$ the standard normal distribution and $$\Phi_{\text{inv}}$$ its quantile, so the p-value is one-sided, and $$\mu_{q} = \mathbb{E}\left[\left\lvert Z\right\rvert^{4/3}\right]$$ of a standard normal Z. The tripower quarticity estimates the integrated quarticity, which sets the variance of the statistic.

A Z Statistic above the quantile of the significance level, or a P Value below that level, is read as a jump within that day. A day that does not reach it may still hold a small jump hidden by a volatile day, and over many days some are flagged by chance, at about the significance level for days without a jump.

**Also known as:** BNS jump test, Barndorff-Nielsen Shephard jump test, Huang-Tauchen test, ratio jump statistic.

**References:**

- paper | Barndorff-Nielsen, O.E. and Shephard, N. (2006). "Econometrics of Testing for Jumps in Financial Economics Using Bipower Variation." Journal of Financial Econometrics, 4(1), 1-30.
- paper | Huang, X. and Tauchen, G. (2005). "The Relative Contribution of Jumps to Total Price Variance." Journal of Financial Econometrics, 3(4), 456-499.
- paper | Andersen, T.G., Bollerslev, T. and Diebold, F.X. (2007). "Roughing It Up: Including Jump Components in the Measurement, Modeling, and Forecasting of Return Volatility." The Review of Economics and Statistics, 89(4), 701-720.

**Args:**

- <u>alpha (float, optional):</u> The significance level of the one-sided test. Defaults to 0.05.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Relative Jump, z-Statistic, p-Value and Significant Jump Variation per day, with a
column per measure and ticker.

**Notes:**

- The intraday bars are those of the Toolkit's `intraday_period`, so a Toolkit without one raises. The
asymptotics need many returns a day: with hourly bars ($$M = 7$$) the test has little power.
- A day without movement or with fewer than three returns has no statistic.
- Testing many days flags about alpha of the days without a jump by chance; Andersen, Bollerslev and
Diebold (2007) use $$\alpha = 0.001$$ for that reason.
- Z Statistic and P Value are the z-Statistic and p-Value of the result.
- Related measures: `get_realized_variance`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-12-22",
    end_date="2025-12-31",
    intraday_period="5min",
)

toolkit.risk.get_jump_test()["p-Value"]
```

Which returns:

| Date       |   AAPL |   MSFT |   Benchmark |
|:-----------|-------:|-------:|------------:|
| 2025-12-22 | 0.7609 | 0.0001 |      0.3991 |
| 2025-12-23 | 0.8155 | 0.2146 |      0.1185 |
| 2025-12-24 | 0.0321 | 0.7255 |      0.5802 |
| 2025-12-26 | 0.588  | 0.1077 |      0.7052 |
| 2025-12-29 | 0.8087 | 0.2618 |      0.6111 |
| 2025-12-30 | 0.4424 | 0      |      0.0444 |
| 2025-12-31 | 0.2173 | 0.7474 |      0.5194 |

---

## get_excess_volatility
Calculate the Excess Volatility: how much the returns of an investment portfolio or asset above the risk free rate fluctuate in each period.

Excess Volatility is the volatility of the Excess Return, the daily return minus the risk free rate, scaled to the given period in the same way as the volatility. It measures how much the returns above the risk free rate fluctuate, the risk that the Sharpe ratio sets the excess return against: Sharpe (1994) defines the ratio with the standard deviation of the differential return, not of the return itself.

The formula for the Excess Volatility is as follows:

$$
\text{Excess Volatility} = \operatorname{std}\left(\text{Daily Return} - \text{Daily Risk Free Rate}\right) \cdot \sqrt{\text{Trading Days per Period}}
$$

Where std is the sample standard deviation (with $$n - 1$$ in the denominator) over the days within the period, the Daily Risk Free Rate is the annualized risk free rate converted to the rate earned with each return, and Trading Days per Period scales the daily figure to the period, so the yearly figure is the daily one times the square root of the number of trading days in the year. With a rolling window it is the standard deviation of the last excess returns of the chosen period instead, such as the last twelve monthly ones, with the risk free rate compounded over each of those periods.

Read it like the volatility: a higher Excess Volatility means a more uncertain return above cash. For most assets it is almost identical to the volatility, as the risk free rate moves little from day to day compared with the returns; the two differ when rates change quickly, or for assets whose returns are close to the rate themselves, such as short-term bonds and money market funds, where the variation of the rate is a sizeable part of the variation of the return.

The figure inherits the assumptions of the volatility: scaling with the square root of time assumes independent returns with a constant variance, which volatility clustering and serial correlation break. It counts gains and losses alike, which the downside deviation does not. The risk free rate used is a single series for all tickers (by default the 10-year Treasury yield, unless the Toolkit is initialised with another one), so for assets in another currency the excess return is over a rate their investors do not earn. The Sharpe ratio divides the mean excess return by this standard deviation, and the volatility of the same module leaves the risk free rate out.

**References:**

- paper | Sharpe, W.F. (1994). "The Sharpe Ratio." Journal of Portfolio Management, 21(1), 49-58.

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "weekly", "monthly", "quarterly",
"yearly", "all" (one value over the whole date range). Defaults to "quarterly" if the Toolkit is
initialised with quarterly=True, otherwise "yearly".
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set,
Excess Volatility is calculated over a rolling window of this many periods (e.g.
period='monthly' and rolling=6 gives the rolling 6-month Excess Volatility) instead of
one value per `period`: the standard deviation of the period's excess returns, not
annualized (multiply by √12 for monthly returns). At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Excess Volatility values
over time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Excess Volatility values with time as the index.

**Notes:**

- The method retrieves the daily historical return data and calculates the Excess Volatility for
the specified `period` for each asset in the Toolkit instance.
- The risk-free rate is often represented by the return of a risk-free investment, such as a Treasury bond.
- The risk free rate earned with each return is a trading day of it, 1 / 252 of a year, or for a ticker that
trades on weekends the calendar days since its previous return, on 365 days a year. The trading days per
period are 252 / 52 (weekly), 252 / 12 (monthly), 252 / 4 (quarterly) or 252 (yearly), or 365 days a year for
a ticker with returns on weekends.
- With rolling, the result is the sample standard deviation of the last rolling excess returns of the chosen
period itself, without scaling, with the risk free rate compounded over the dates in each period on which the
ticker has a return.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["ADBE", "CRM", "ORCL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_excess_volatility(period="yearly")
```

Which returns:

| Date   |   ADBE |    CRM |   ORCL |   Benchmark |
|:-------|-------:|-------:|-------:|------------:|
| 2021   | 0.2924 | 0.2821 | 0.2927 |      0.1293 |
| 2022   | 0.4506 | 0.4722 | 0.3053 |      0.2424 |
| 2023   | 0.3178 | 0.2958 | 0.302  |      0.1308 |
| 2024   | 0.3663 | 0.3594 | 0.3226 |      0.1257 |
| 2025   | 0.3062 | 0.319  | 0.617  |      0.1949 |

---

## get_downside_deviation
Calculate the Downside Deviation: how widely the returns of an investment portfolio or asset fall below a minimum acceptable return, the volatility of the losses.

The Downside Deviation, also known as semi-deviation, measures the dispersion of the returns below a minimum acceptable return (MAR), isolating the volatility of negative outcomes from the volatility of the overall return distribution. It underlies risk-adjusted return measures such as the Sortino Ratio and the Omega Ratio.

The formula for the Downside Deviation is as follows:

$$
\text{Downside Deviation} = \sqrt{\frac{\sum_{t=1}^{n} \min\left(\text{Return}_{t} - \text{MAR}, 0\right)^{2}}{n}}
$$

Where MAR is the minimum acceptable return and n the number of all returns, so returns above the MAR count as a shortfall of zero rather than being left out.

A higher Downside Deviation means the shortfalls below the MAR are larger or more frequent, in the units of the returns. Returns above the MAR count as zero, so a higher MAR counts more returns as shortfalls and raises the figure, and the value is only comparable at the same MAR. The Sortino Ratio divides the mean excess return by the Downside Deviation at a MAR of zero on the excess returns, so only that setting matches it, and a lower Downside Deviation makes the same excess return look better.

The Semi-Deviation of Markowitz (1959) is the Downside Deviation with the mean as the minimum acceptable return: the dispersion below each sample's own mean.

The formula for the Semi-Deviation is as follows:

$$
\text{Semi Deviation} = \sqrt{\frac{\sum_{t=1}^{n} \min\left(\text{Return}_{t} - \text{Mean}, 0\right)^{2}}{n - 1}}
$$

Where Mean is the average return and the sum is divided by $$n - 1$$, as the sample variance is, since the mean is estimated from the same returns. Its square is the semi-variance.

A higher Semi-Deviation means the returns scatter more below their own average over the window. Because it is measured from the mean rather than from a chosen MAR, it does not depend on that choice, which makes it the one to compare across assets over the same window. Only the returns below the mean enter it, so a long left tail tends to raise it relative to the standard deviation.

**Also known as:** semi-deviation, downside volatility.

**References:**

- paper | Sortino, F.A. and Price, L.N. (1994). "Performance Measurement in a Downside Risk Framework." The Journal of Investing, 3(3), 59-64.
- paper | Semi-Deviation: Markowitz, H.M. (1959). "Portfolio Selection: Efficient Diversification of Investments." John Wiley & Sons, chapter 9 (the semi-variance).
- library | Referenced against Riskfolio-Lib's [SemiDeviation](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.SemiDeviation){:target="_blank"}
- library | Referenced against skfolio's [semi_deviation](https://skfolio.org/generated/skfolio.measures.semi_deviation.html){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [DownsideDeviation](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/DownsideDeviation.R#L104){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [SemiDeviation](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/SemiDeviation.R#L4){:target="_blank"}
- library | Shares similar logic as skfolio's [semi_variance](https://skfolio.org/generated/skfolio.measures.semi_variance.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>minimum_acceptable_return (float &#124; str, optional):</u> The minimum acceptable return (MAR) used as the
threshold below which returns are considered downside, per observation of the chosen `period`, or
"mean" for the Semi-Deviation below the mean. Defaults to 0.0.
- <u>within_period (bool, optional):</u> Whether to calculate the Downside Deviation within the specified
period or for the entire period. Thus whether to look at the Downside Deviation within a specific
year (if period = 'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Downside
Deviation is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Downside Deviation values over
time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Downside Deviation values with time as the index.

**Notes:**

- With the default MAR of 0 the result agrees with PerformanceAnalytics' DownsideDeviation over all
returns. With the mean as the MAR it agrees with Riskfolio-Lib's SemiDeviation and skfolio's
`semi_deviation` (skfolio's `semi_variance` is its square), while PerformanceAnalytics' SemiDeviation
divides by n.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NEE", "DUK", "SO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_downside_deviation()
```

Which returns:

|           |   Value |
|:----------|--------:|
| NEE       |  0.0124 |
| DUK       |  0.0074 |
| SO        |  0.0079 |
| Benchmark |  0.0081 |

---

## get_upside_deviation
Calculate the Upside Deviation: how widely the returns of an investment portfolio or asset rise above a minimum acceptable return, the volatility an investor welcomes.

The Upside Deviation is the mirror image of the Downside Deviation: it measures the dispersion of the returns above a minimum acceptable return (MAR), the volatility an investor welcomes. Next to the Downside Deviation it shows whether an asset's volatility comes from its gains or from its losses, and their ratio is the Variability Skewness. The idea of splitting the risk at a target return goes back to the downside risk framework of Sortino and van der Meer (1991).

The formula for the Upside Deviation is as follows:

$$
\text{Upside Deviation} = \sqrt{\frac{\sum_{t=1}^{n} \max\left(\text{Return}_{t} - \text{MAR}, 0\right)^{2}}{n}}
$$

Where MAR is the minimum acceptable return per return, 0 by default (so with daily returns a daily figure), and n the number of all returns, so returns below the MAR count as zero rather than being left out. Its square is the upside variance, and the upper partial moment of order 1 is the upside potential. By default it runs over all daily returns in the date range, not scaled to a year; it can also be taken within each period or over a rolling window of the chosen period's returns.

A higher Upside Deviation means larger and more frequent returns above the MAR. Read it against the Downside Deviation at the same MAR: an Upside Deviation above the Downside Deviation means the asset's swings lean to the upside, as for a positively skewed return stream, and the reverse means they lean to the downside. Bacon (2008) uses the upside measures in ratios such as the upside potential ratio, which divides the upside potential by the Downside Deviation.

Because the deviations are measured from the MAR rather than from the mean, an asset with a high average return has a high Upside Deviation even when it is steady: a fund that gains 0.1% every day has an Upside Deviation of 0.001 at a MAR of 0 without any variability. Raising the MAR lowers it. Dividing by all returns rather than only those above the MAR keeps it comparable with the Downside Deviation, but makes it depend on how often the asset beats the MAR as much as on by how much. Compare figures at the same MAR, frequency and date range. The partial moments of the risk module give the upper and lower moments of any order, and the volatility skewness gives the ratio of the upside to the downside variance.

**Also known as:** upside volatility, upside semi-deviation.

**References:**

- paper | Bacon, C.R. (2008). "Practical Portfolio Performance Measurement and Attribution." John Wiley & Sons, chapter 4 (upside risk).
- paper | Sortino, F.A. and van der Meer, R. (1991). "Downside Risk." The Journal of Portfolio Management, 17(4), 27-31. [https://doi.org/10.3905/jpm.1991.409343](https://doi.org/10.3905/jpm.1991.409343){:target="_blank"}
- library | Shares similar logic as PerformanceAnalytics (R)'s [UpsideRisk](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/UpsideRisk.R#L54){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>minimum_acceptable_return (float, optional):</u> The minimum acceptable return (MAR) per
observation of the chosen `period` (e.g. per day), above which returns count as upside.
Defaults to 0.0.
- <u>within_period (bool, optional):</u> Whether to calculate the Upside Deviation within the specified period or
for the entire period. Thus whether to look at the Upside Deviation within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Upside Deviation
is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Upside Deviation values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: Upside Deviation values, per ticker, or per period (or date) and ticker.

**Notes:**

- The result agrees with the upside risk of PerformanceAnalytics' UpsideRisk over all returns.
- Related measures: `get_downside_deviation`, `get_volatility_skewness`, `get_partial_moment`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NEE", "DUK", "SO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_upside_deviation(period="yearly", within_period=True)
```

Which returns:

|      |    NEE |    DUK |     SO |   Benchmark |
|:-----|-------:|-------:|-------:|------------:|
| 2021 | 0.0098 | 0.0077 | 0.0072 |      0.0062 |
| 2022 | 0.014  | 0.0091 | 0.0102 |      0.0105 |
| 2023 | 0.0112 | 0.0081 | 0.0085 |      0.0063 |
| 2024 | 0.0109 | 0.0076 | 0.0081 |      0.0058 |
| 2025 | 0.0124 | 0.0076 | 0.0078 |      0.0092 |

---

## get_volatility_skewness
Calculate the Volatility Skewness or Variability Skewness: whether the returns of an investment portfolio or asset spread out more on the gain side than on the loss side of a minimum acceptable return.

The Volatility Skewness (Bacon 2008) divides the upside variance by the downside variance around a minimum acceptable return (MAR). The Variability Skewness is its square root, the Upside Deviation over the Downside Deviation, on the scale of the returns. Both describe the asymmetry of the return distribution without the third moment, which a single extreme return can dominate.

The formula for the Volatility Skewness is as follows:

$$
\text{Volatility Skewness} = \frac{\sum_{t=1}^{n} \max\left(\text{Return}_{t} - \text{MAR}, 0\right)^{2}}{\sum_{t=1}^{n} \max\left(\text{MAR} - \text{Return}_{t}, 0\right)^{2}}
$$

$$
\text{Variability Skewness} = \sqrt{\text{Volatility Skewness}}
$$

Where MAR is the minimum acceptable return and the sums run over all n returns of the sample, so it is the upside variance over the downside variance, both divided by the number of all returns, and the Variability Skewness equals the Upside Deviation over the Downside Deviation.

A Volatility Skewness above 1 means the returns spread out more above the MAR than below it, and below 1 the volatility comes mostly from losses. The Variability Skewness reads the same way on the scale of the returns: a value above 1 means the Upside Deviation exceeds the Downside Deviation. A higher MAR raises the downside variance and lowers the upside one, so the ratio falls as the MAR rises.

**Also known as:** variability skewness, upside to downside variance ratio.

**References:**

- paper | Bacon, C.R. (2008). "Practical Portfolio Performance Measurement and Attribution." John Wiley & Sons, chapter 4.
- library | Shares similar logic as PerformanceAnalytics (R)'s [VolatilitySkewness](https://github.com/braverock/PerformanceAnalytics/blob/v2.0.4/R/VolatilitySkewness.R#L41){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly", "all" (one value over the whole date range). Defaults to "daily".
- <u>minimum_acceptable_return (float, optional):</u> The minimum acceptable return (MAR) per
observation of the chosen `period` (e.g. per day). Defaults to 0.0.
- <u>method (str, optional):</u> The ratio. Options are: "volatility" (Volatility Skewness, the ratio of
the variances), "variability" (Variability Skewness, the ratio of the deviations). Defaults to
"volatility".
- <u>within_period (bool, optional):</u> Whether to calculate the Volatility Skewness within the specified period or
for the entire period. Thus whether to look at the Volatility Skewness within a specific year (if period =
'yearly') or look at the entirety of all years. Defaults to False.
Note that this requires intraday data when period = 'daily', since a
single day only nests observations when intraday data was fetched.
- <u>rolling (int, optional):</u> The rolling window size to use for the calculation. If set, the Volatility Skewness
is calculated over a rolling window of this many periods across the full return history
instead of per `period`. At least 2. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the Volatility Skewness values over time.
Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series &#124; pd.DataFrame: Volatility Skewness values, per ticker, or per period (or date) and ticker.

**Notes:**

- The result agrees with the volatility and variability statistics of PerformanceAnalytics'
VolatilitySkewness.
- A sample without a return below the MAR gives NaN.
- Related measures: `get_upside_deviation`, `get_downside_deviation`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SPY", "QQQ", "IWM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_volatility_skewness(period="yearly", within_period=True)
```

Which returns:

|      |    QQQ |    IWM |   Benchmark |
|:-----|-------:|-------:|------------:|
| 2021 | 1.1361 | 1.1843 |      1.2921 |
| 2022 | 0.8549 | 0.9106 |      0.9091 |
| 2023 | 1.7396 | 1.3442 |      1.4283 |
| 2024 | 1.0406 | 1.1335 |      1.1207 |
| 2025 | 1.2522 | 1.1954 |      1.289  |

---

## get_ewma_volatility
Calculate the exponentially weighted moving average (EWMA) Volatility: how volatile the daily returns of an investment portfolio or asset are now, weighing recent returns most, following RiskMetrics.

The exponentially weighted moving average (EWMA) Volatility of RiskMetrics weighs recent returns more heavily than older ones. Unlike a fixed-window rolling Volatility, it reacts faster to changes in the underlying volatility regime, and it is a simpler, more interpretable alternative to a full GARCH fit. It answers how volatile an asset is now, rather than on average over a window, which is what a Value at Risk for tomorrow or a position size for today needs.

The formula for the EWMA Volatility is as follows:

$$
\text{EWMA Variance} = \lambda \cdot \text{EWMA Variance}_{t-1} + (1 - \lambda) \cdot \text{Return}_{t-1}^{2}
$$

$$
\text{EWMA Volatility} = \sqrt{\text{EWMA Variance}}
$$

Where $$\lambda$$ is the decay factor, 0.94 by default, and Return(t-1) the previous daily return, so the value on a day only uses the returns before it and is a forecast for that day. The recursion starts from the first squared return. As in RiskMetrics the mean return is taken as zero, so the squared returns themselves stand for the variance. The result is the volatility of one daily return, not annualized: multiply by the square root of the number of trading days in a year for a yearly figure.

RiskMetrics sets the decay factor at 0.94 for daily and 0.97 for monthly data in its Technical Document. With 0.94, about 70% of the weight sits on the last 20 trading days, so EWMA Volatility reacts within days to a market shock and falls back almost as quickly. A higher $$\lambda$$ gives a smoother, slower series, a lower one a faster, noisier one. Compare the EWMA Volatility with the volatility of the year: when the EWMA figure is far above it, the market has just turned turbulent.

The EWMA is a GARCH(1,1) without a constant term, so it has no long-run variance to return to: a forecast for many days ahead stays at today's level rather than drifting back to the average, which the GARCH model and its forecasts do. The decay factor is fixed rather than estimated for each asset, so it can be too fast for a slow-moving asset and too slow for a fast one. The first values depend on the starting point and need a few weeks to settle. A single extreme return enters squared and dominates the series for weeks. The GARCH and the GARCH forecast of the risk module estimate the weights from the data, and the realized variance measures the volatility from intraday returns.

**Also known as:** RiskMetrics volatility, exponentially weighted volatility.

**References:**

- paper | J.P. Morgan/Reuters (1996). "RiskMetrics -- Technical Document." 4th edition.
- library | Shares similar logic as arch's [EWMAVariance](https://bashtage.github.io/arch/univariate/generated/arch.univariate.EWMAVariance.html){:target="_blank"}

**Args:**

- <u>lambda_ (float, optional):</u> The decay factor. Higher values weight the past
more heavily (slower to react), lower values weight recent returns more
heavily (faster to react). RiskMetrics uses 0.94 for daily data. Defaults to 0.94.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the EWMA Volatility values over
time. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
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

pd.Series: Daily EWMA Volatility values with time as the index.

**Notes:**

- The method retrieves the daily historical return data and calculates the EWMA Volatility for
each asset in the Toolkit instance.
- arch's EWMAVariance runs the same recursion but starts it from a backcast of the first
returns, while this one starts from the first squared return, so the two differ by
$$\lambda^{t}$$ times the difference of their starting values and agree once that has decayed.
- $$\lambda$$ is 0.94 by default, and the recursion starts from the first squared return.
- The values are daily; multiply them by the square root of 252 (365 for a ticker that trades on weekends) for
an annualized figure comparable with the yearly `get_volatility`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["USDJPY", "EURUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.risk.get_ewma_volatility().tail(5)
```

Which returns:

| Date       |   USDJPY |   EURUSD |   Benchmark |
|:-----------|---------:|---------:|------------:|
| 2025-12-26 |   0.0046 |   0.0021 |      0.0071 |
| 2025-12-28 |   0.0045 |   0.0021 |             |
| 2025-12-29 |   0.0044 |   0.002  |      0.0069 |
| 2025-12-30 |   0.0042 |   0.002  |      0.0067 |
| 2025-12-31 |   0.0041 |   0.002  |      0.0065 |

---

