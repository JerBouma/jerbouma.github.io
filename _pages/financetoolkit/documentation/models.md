---
title: Models
seo_title: "DCF, DuPont and Valuation Models in Python | Finance Toolkit"
seo_title_suffix: false
excerpt: The Models module is meant to execute well-known models such as DUPONT and the Discounted Cash Flow (DCF) model. These models are also directly related to the data retrieved from the Toolkit module.
description: "DuPont analysis, discounted cash flow (DCF), WACC, the Altman Z-Score, the Piotroski F-Score and other valuation models in Python with the Finance Toolkit."
author_profile: false
permalink: /projects/financetoolkit/docs/models
classes: wide-sidebar
layout: single
redirect_from:
    - /models
    - /projects/financetoolkit/models-notebook
    - /projects/financetoolkit/models-module
sidebar:
    nav: "financetoolkit-docs-models"
---

The Models module takes the financial statements of a company and works out what the company is worth, what drives its returns and how close it is to financial distress. It includes the [DuPont analysis](/projects/financetoolkit/docs/models/dupont-analysis), the [Weighted Average Cost of Capital (WACC)](/projects/financetoolkit/docs/models/weighted-average-cost-of-capital-wacc), the Discounted Cash Flow (DCF) model, the [Altman Z-Score](/projects/financetoolkit/docs/models/altman-z-score) and the [Piotroski Score](/projects/financetoolkit/docs/models/piotroski-score).

{% include ft-docs-start.html %}

{% include financetoolkit-getting-started/models.md %}

## get_factor_analysis
Factor analysis (predictive power) of the models.

Factor analysis tests whether a model score says anything about future returns: whether the tickers that score high on a model, such as the Piotroski F-Score or the Altman Z-Score, go on to return more than those that score low. Its central measure is the information coefficient (IC), the Spearman rank correlation in each period between the model scores of the tickers at the end of the period and their returns over the following horizon.

The IC matters because it measures skill in Grinold and Kahn's fundamental law of active management, IR ≈ IC × √breadth: a small but consistent IC across many tickers and periods gives a high information ratio.

Each model and horizon is summarised by the mean IC, its standard deviation, the IC information ratio (mean divided by standard deviation), the t-statistic of the mean with its p-value, the skewness and excess kurtosis of the IC, the share of periods with a positive IC and the number of periods. Next to these come the top minus bottom spread (the mean forward return of the highest quantile minus that of the lowest), the annualized alpha and the beta of the factor-weighted long-short portfolio against the equally weighted tickers, the mean turnover of the top and bottom quantiles and the mean rank autocorrelation of the score from one period to the next.

In the formulas, $$f_{i,t}$$ is the factor of ticker i in period t and $$R_{i,t}$$ its forward return over the horizon h from period t. $$\bar{f}_{t}$$ and $$\bar{R}_{t}$$ are the means over the N tickers (over the group of i for the demeaned return), Spearman is the rank correlation over the tickers, P the number of periods per year and T the number of periods.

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

Where $$w_{i,t}$$ is the weight of the factor portfolio and $$R_{F,t}$$ its return, regressed on the return $$R_{U,t} = \bar{R}_{t}$$ of the equally weighted tickers for its alpha and beta, and the $$\text{Demeaned Return}_{i,t}$$ is $$R_{i,t} - \bar{R}_{t}$$. The Per Period Return turns a mean return over h periods into one period and the Per Period Standard Error divides its standard error by $$\sqrt{h}$$. The standard error of a quantile is the standard deviation of its return over the T periods divided by $$\sqrt{T}$$.

An IC of 1 means the score ranked the later returns perfectly, -1 that it ranked them in reverse and 0 that it said nothing about them, so a mean IC above zero says the score ranks the returns in the right direction. Read the mean IC with its t-statistic, since a mean IC with a small t-statistic over the periods is not evidence of skill. The top minus bottom spread and the alpha of the factor portfolio show the return the score would have earned before costs, the turnover shows the costs that trading it would have raised, and the rank autocorrelation shows how slowly the ranks change.

**References:**

- library | Shares similar logic as alphalens' [factor_information_coefficient](https://github.com/stefan-jansen/alphalens-reloaded/blob/v0.4.4/src/alphalens/performance.py#L28){:target="_blank"}
- library | Shares similar logic as alphalens' [mean_return_by_quantile](https://github.com/stefan-jansen/alphalens-reloaded/blob/v0.4.4/src/alphalens/performance.py#L461){:target="_blank"}
- library | Shares similar logic as alphalens' [factor_weights](https://github.com/stefan-jansen/alphalens-reloaded/blob/v0.4.4/src/alphalens/performance.py#L131){:target="_blank"}
- library | Shares similar logic as alphalens' [factor_returns](https://github.com/stefan-jansen/alphalens-reloaded/blob/v0.4.4/src/alphalens/performance.py#L210){:target="_blank"}
- library | Shares similar logic as alphalens' [quantile_turnover](https://github.com/stefan-jansen/alphalens-reloaded/blob/v0.4.4/src/alphalens/performance.py#L575){:target="_blank"}
- library | Shares similar logic as alphalens' [factor_rank_autocorrelation](https://github.com/stefan-jansen/alphalens-reloaded/blob/v0.4.4/src/alphalens/performance.py#L620){:target="_blank"}
- library | Shares similar logic as alphalens' [average_cumulative_return_by_quantile](https://github.com/stefan-jansen/alphalens-reloaded/blob/v0.4.4/src/alphalens/performance.py#L758){:target="_blank"} (event returns)

**Args:**

- <u>metrics (str &#124; list[str], optional):</u> A model method name with one value per
ticker and period, e.g. "get_piotroski_score", a list of them, or a
collection: "scores" or "all". Defaults to "scores", the Piotroski, Altman Z,
Beneish M, Ohlson O, Zmijewski, Springate, Grover, Fulmer H, Taffler z,
Campbell-Hilscher-Szilagyi, Shumway, Dechow F, Montier C and Mohanram G
scores. "all" adds the accruals ratio, Tobin's Q, the sustainable and internal
growth rates, the magic formula and the Merton distance to default. The
valuation models and the analyses with several components and no score are not
in the collections.
- <u>period (str, optional):</u> The frequency at which the models are evaluated. Options are: "daily", "weekly",
"monthly", "quarterly", "yearly". Defaults to "monthly".
- <u>horizons (list[int] &#124; int &#124; None, optional):</u> The number of periods the forward
returns cover. Defaults to None, which uses about a period, a quarter and a
year ahead (1, 3 and 12 months for monthly).
- <u>quantiles (int, optional):</u> The number of quantiles the tickers are sorted into per
period. Defaults to 5.
- <u>periods_apart (int, optional):</u> The number of periods between the dates the
quantile turnover and the rank autocorrelation compare. Defaults to 1.
- <u>detail (str &#124; None, optional):</u> Returns one part of the analysis of a single model instead of the
summary. Options are: "information_coefficient" (per period and horizon),
"information_coefficient_by_month" (the mean IC per calendar month),
"information_coefficient_by_year" (the mean IC per calendar year), "group_information_coefficient"
(the IC statistics within each group, needs group), "quantile_returns" (the mean forward return per
quantile and horizon), "quantile_returns_by_date" (per period), "quantile_return_statistics" (the
mean, its standard error and both per single period), "quantile_statistics" (the range, mean and
count of the factor values in each quantile), "quantile_turnover" (per period and quantile),
"rank_autocorrelation" (per period), "factor_weights" (the weights of the factor-weighted long-short
portfolio per period and ticker), "factor_returns" (its return per period and horizon),
"cumulative_returns" (the growth of 1 in it and in each quantile), "event_returns" (the mean price
path of each quantile from the longest horizon before to the longest horizon after the periods it is
formed). Defaults to None.
- <u>column (str &#124; None, optional):</u> The component to use of a model, e.g.
"Working Capital to Total Assets" of the Altman Z-Score. Defaults to None,
which uses the model's score (its last row).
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
- <u>binning (str, optional):</u> How the tickers are sorted into quantiles per period. Options are: "quantile"
(equally sized), "equal_width" (bins of equal width between the lowest and highest value),
"zero_aware" (half of the quantiles for the negative and half for the zero and positive values, for
a signal centred on zero; needs an even number of quantiles), "group" (equally sized within each
group, needs group). Defaults to "quantile".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
**kwargs: Parameters passed to the models that take them, e.g. trailing=4 or
diluted=False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The summary per model and horizon, or with detail that part of the
analysis of the model.

**Notes:**

- The models are calculated per statement period and each period's score applies from
the day its figures were filed, whether or not the Toolkit is point in time, so no day
uses figures that were not known yet: the Accepted Date or Filing Date
FinancialModelingPrep reports and, for a period without one (Yahoo Finance data,
supplied statements and companies that do not file with the SEC), the latest common
deadline for filing it, four months after the end of a fiscal year and three months
after a quarter. The figures are the ones reported today, so a later restatement
replaces the figures as first filed. The returns use the dividend
and split adjusted close and start at the close of the period the score belongs to.
Each ticker keeps its own history: a ticker without a score or a return in a period is
left out of that period only.
- The summary has a row per model and horizon. With detail, the result is one part of
the analysis per period, quantile or group for a single model.
- The IC is reported as measured: for a distress score where a higher value means
more risk (Ohlson O, Zmijewski, Beneish M), a negative IC means the riskier
companies went on to return less. Read the sign as the direction of the
relationship.
- Scores that take few values (the Piotroski F-Score from 0 to 9) tie many
tickers; ties are split over adjacent quantiles by the order of the tickers.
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
- Unlike alphalens, whose top minus bottom spread is half of the one here (a gross
exposure of one rather than two), each horizon here uses its own returns where
alphalens drops a period and ticker without every horizon's return, and the event
returns are the price paths rebased to the period itself where alphalens averages
the single-period returns at each offset.

Also known as: predictive power, information coefficient, factor testing, alpha signal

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

toolkit.models.get_factor_analysis(
    ["get_piotroski_score", "get_altman_z_score"], horizons=12
)
```

Which returns:

|                     |           |   Mean IC |   IC Standard Deviation |   IC Information Ratio |   t-Statistic |   P-Value |   IC Skewness |   IC Kurtosis |   Positive Share |   Observations |   Top Minus Bottom |   Annualized Alpha |    Beta |   Quantile Turnover |   Rank Autocorrelation |
|:--------------------|:----------|----------:|------------------------:|-----------------------:|--------------:|----------:|--------------:|--------------:|-----------------:|---------------:|-------------------:|-------------------:|--------:|--------------------:|-----------------------:|
| get_piotroski_score | 12 Months |   -0.1676 |                  0.323  |                -0.5189 |       -5.1631 |    0      |        0.6207 |        0.2244 |           0.2323 |             99 |            -0.188  |             0.011  | -0.3713 |              0.081  |                 0.9331 |
| get_altman_z_score  | 12 Months |    0.1218 |                  0.3919 |                 0.3107 |        3.0918 |    0.0026 |       -0.5604 |       -0.2424 |           0.6465 |             99 |             0.1604 |            -0.1645 |  1.3172 |              0.0256 |                 0.9939 |

---

## get_kaplan_zingales_index
Calculates the Kaplan-Zingales (KZ) index of financial constraints: how hard it is for a firm to fund its investments with external finance.

The Kaplan-Zingales (KZ) index scores how financially constrained a firm is from five accounting ratios. It goes back to Kaplan and Zingales (1997), who read the annual reports of the 49 low-dividend manufacturing firms of Fazzari, Hubbard and Petersen (1988), classified every firm-year from not to undoubtedly financially constrained and related the classes to accounting ratios with an ordered logit.

The index given here is that of Lamont, Polk and Saa-Requejo (2001), who turned Steven Kaplan's re-estimation of that logit on the five ratios available in Compustat into an index.

The formula for the Kaplan-Zingales index is as follows:

$$
\text{Cash Flow to Capital} = \frac{\text{Income Before Extraordinary Items} + \text{Depreciation and Amortization}}{\text{Lagged Net PPE}}
$$

$$
Q = \frac{\text{Total Assets} + \text{Market Value of Equity} - \text{Common Equity} - \text{Deferred Taxes}}{\text{Total Assets}}
$$

$$
\text{Debt to Total Capital} = \frac{\text{Long Term Debt} + \text{Short Term Debt}}{\text{Long Term Debt} + \text{Short Term Debt} + \text{Total Shareholder Equity}}
$$

$$
\text{Dividends to Capital} = \frac{\left\lvert \text{Common Dividends} + \text{Preferred Dividends}\right\rvert}{\text{Lagged Net PPE}}
$$

$$
\text{Cash to Capital} = \frac{\text{Cash and Short Term Investments}}{\text{Lagged Net PPE}}
$$

$$
\text{KZ} = -1.001909 \cdot \text{Cash Flow to Capital} + 0.2826389 \cdot Q + 3.139193 \cdot \text{Debt to Total Capital} - 39.3678 \cdot \text{Dividends to Capital} - 1.314759 \cdot \text{Cash to Capital}
$$

Where Lagged Net PPE is the net property, plant and equipment at the start of the window the flows cover. The variables follow the appendix of Lamont, Polk and Saa-Requejo (Compustat items):

- Income Before Extraordinary Items (item 18): the net income from continuing operations, or the net income where it is not reported.
- Depreciation and Amortization (item 14): that of the cash flow statement.
- Net PP&E (item 8): the net property, plant and equipment at the end of the previous period (on quarterly data, at the start of the trailing window).
- Total Assets (item 6), Common Equity (item 60: the shareholders' equity less the preferred stock), Deferred Taxes (item 74: the deferred tax liabilities), Long-Term Debt (item 9), Short-Term Debt (item 34: the debt in current liabilities), Total Shareholder Equity (item 216: preferred stock included, minority interests excluded), Common and Preferred Dividends (items 21 and 19) and Cash and Short-Term Investments (item 1).
- Market Value of Equity: the close at the end of the fiscal period times the period's weighted average shares (CRSP's December market equity in the paper).

The Kaplan-Zingales index can be interpreted as follows:

- A higher index means a more constrained firm. Lamont, Polk and Saa-Requejo call the top third of firms ranked on the index each year constrained and the bottom third unconstrained; the index has no absolute cut-off.
- Whited and Wu (2006, Table 2) report quartile means of 0.25, 0.77, 1.15 and 1.81 on quarterly Compustat data for 1975-2001, with the cash flow, the dividends, the cash and the long-term debt scaled by total assets instead of capital and total capital, so the levels of this index (ratios to net PP&E) are not comparable to theirs; compare firms by their rank.

**Also known as:** KZ index, Kaplan-Zingales index.

**References:**

- paper | Lamont, Owen, Christopher Polk and Jesus Saa-Requejo. "Financial Constraints and Stock Returns." The Review of Financial Studies, Vol. 14, No. 2, 2001, pp. 529-554.
- paper | Kaplan, Steven N. and Luigi Zingales. "Do Investment-Cash Flow Sensitivities Provide Useful Measures of Financing Constraints?" The Quarterly Journal of Economics, Vol. 112, No. 1, 1997, pp. 169-215.
- paper | Fazzari, Steven M., R. Glenn Hubbard and Bruce C. Petersen. "Financing Constraints and Corporate Investment." Brookings Papers on Economic Activity, Vol. 1988, No. 1, 1988.
- paper | Whited, Toni M. and Guojun Wu. "Financial Constraints Risk." The Review of Financial Studies, Vol. 19, No. 2, 2006, pp. 531-559.
- paper | Hadlock, Charles J. and Joshua R. Pierce. "New Evidence on Measuring Financial Constraints: Moving Beyond the KZ Index." The Review of Financial Studies, Vol. 23, No. 5, 2010, pp. 1909-1940.

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the cash flow and the
dividends are summed over, with the capital they are divided by taken that many
periods earlier; the other balances are those at the end of the period. The
window counts calendar periods, so a period without a report makes it NaN.
Defaults to None, which is 4 on quarterly data (a trailing twelve months), as
the index was estimated on yearly statements.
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

pd.DataFrame: The Kaplan-Zingales index and its five ratios per ticker and period.

**Notes:**

- The dividends count by their size, as cash flow statements report the dividends paid
as a negative amount.
- The first period is NaN because the capital is that of the period before.
- Kaplan and Zingales (1997) estimated the logit on low-dividend manufacturing firms
with growing sales; Lamont, Polk and Saa-Requejo apply it to all manufacturing
firms with growing real sales. For other industries (financial firms in particular,
whose PP&E is small) the ratios to capital become large and the index is only
indicative.
- FinancialModelingPrep's net PP&E of some companies includes the right-of-use assets
of operating leases, which Compustat's item 8 leaves out, and for some only in the
fiscal year-end statements (Apple's, by about $10 billion, so its quarterly index
jumps in every fiscal fourth quarter). The ratios to capital are lower where it does.
- The index has been criticized as a measure of constraints: Whited and Wu (2006) and
Hadlock and Pierce (2010) find that it classifies firms with characteristics of
unconstrained firms as constrained, which the Whited-Wu index and
the size age index address.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "F", "SMP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_kaplan_zingales_index().xs("Kaplan-Zingales Index", level=1)
```

Which returns:

|      |     2020 |     2021 |     2022 |     2023 |    2024 |    2025 |
|:-----|---------:|---------:|---------:|---------:|--------:|--------:|
| AAPL | -15.9535 | -12.4285 | -10.9185 | -10.4628 | -9.5516 | -9.3348 |
| F    |   1.4737 |   1.0274 |   0.4525 |  -1.6085 | -0.2481 |  0.3139 |
| SMP  |  -4.1242 |  -7.6728 |  -6.1412 |  -6.2198 | -3.3562 | -2.8463 |

---

## get_whited_wu_index
Calculates the Whited-Wu (WW) index of financial constraints: how hard it is for a firm to fund its investments with external finance.

The Whited-Wu (WW) index is the shadow value of external funds that Whited and Wu (2006) estimate from the Euler equation of a firm's investment on quarterly Compustat data for 1975-2001. Where the Kaplan-Zingales index comes from a classification of a few firms, this index is the cost of external finance implied by how firms invest.

It also leaves out Tobin's Q, which measures investment opportunities with much error. Sales growth and the industry's sales growth take its place: a constrained firm is one with good investment opportunities (a growing industry) that it cannot fund (it grows less).

The formula for the Whited-Wu index is as follows:

$$
\text{CF} = \frac{\text{Income Before Extraordinary Items} + \text{Depreciation and Amortization}}{\text{Total Assets}}
$$

$$
\text{DIVPOS} = 1 \quad \text{if } \left\lvert \text{Dividends Paid}\right\rvert > 0
$$

$$
\text{DIVPOS} = 0 \quad \text{if } \left\lvert \text{Dividends Paid}\right\rvert = 0
$$

$$
\text{TLTD} = \frac{\text{Long Term Debt}}{\text{Total Assets}}
$$

$$
\text{LNTA} = \ln\left(\frac{\text{Total Assets}}{1000000}\right)
$$

$$
\text{SG} = \frac{\text{Revenue} - \text{Previous Revenue}}{\left\lvert \text{Previous Revenue}\right\rvert}
$$

$$
\text{ISG} = \frac{\sum_{j=1}^{N} \text{SG}_{j}}{N}
$$

$$
\text{WW} = -0.091 \cdot \text{CF} - 0.062 \cdot \text{DIVPOS} + 0.021 \cdot \text{TLTD} - 0.044 \cdot \text{LNTA} + 0.102 \cdot \text{ISG} - 0.035 \cdot \text{SG}
$$

Where DIVPOS is 1 when the firm paid cash dividends (common or preferred) in the period and 0 when it paid none, Previous Revenue is that of the period before on yearly data and of the same quarter a year earlier on quarterly data, ISG is the average SG of the N tickers in the firm's industry and $$\text{SG}_{j}$$ the sales growth of ticker j.

The coefficients are those of equation 13 (column 4 of Table 1) of Whited and Wu (2006). The variables are those of Hennessy and Whited (2007) and Farre-Mensa and Ljungqvist (2016):

- Income Before Extraordinary Items: the net income from continuing operations, or the net income where it is not reported.
- Depreciation and Amortization: that of the cash flow statement.
- Total Assets and Long-Term Debt: at the end of the period.
- The sales growth compares with the period before on yearly data and with the same quarter a year earlier on quarterly data, which leaves out the seasons.

The Whited-Wu index can be interpreted as follows:

- A higher index means a more constrained firm. As with the Kaplan-Zingales index, the top third of firms ranked on it each year can be called constrained and the bottom third unconstrained; the index has no absolute cut-off.
- The size term dominates the level: $$-0.044 \cdot \ln\left(\text{Assets}\right)$$, with the assets in millions, is about -0.20 for a firm with $100 million of assets and -0.51 for one with $100 billion, so the index of most listed firms lies between about -0.6 and -0.1 on yearly data.

**Also known as:** WW index, Whited-Wu index.

**References:**

- paper | Whited, Toni M. and Guojun Wu. "Financial Constraints Risk." The Review of Financial Studies, Vol. 19, No. 2, 2006, pp. 531-559.
- paper | Hennessy, Christopher A. and Toni M. Whited. "How Costly Is External Financing? Evidence from a Structural Estimation." The Journal of Finance, Vol. 62, No. 4, 2007, pp. 1705-1745.
- paper | Farre-Mensa, Joan and Alexander Ljungqvist. "Do Measures of Financial Constraints Measure Financial Constraints?" The Review of Financial Studies, Vol. 29, No. 2, 2016, pp. 271-308.

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the cash flow, the dividends
and the revenue are summed over; the balances are those at the end of the period.
The window counts calendar periods, so a period without a report makes it NaN.
Defaults to None, which is a single period: the quarter on quarterly data, as the
index was estimated on quarterly statements.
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

pd.DataFrame: The Whited-Wu index and its six components per ticker and period.

**Notes:**

- The industry sales growth is the average sales growth (equally weighted, the firm
itself included) of the tickers in the Toolkit that share the firm's industry in their
company profile (FinancialModelingPrep's industry, close to the three-digit SIC
industries of Whited and Wu). A firm without industry peers in the Toolkit, or without
a profile, uses its own sales growth: add companies of its industry to the tickers for
an industry figure.
- The first period (the first four on quarterly data) is NaN because the sales growth
needs a period to compare with.
- On yearly statements the cash flow is a year's, four times a quarter's, so the CF
term weighs more than in the quarterly estimation.
- Whited and Wu's Tables 2 and 3 report quartile means of a "structural index" of
0.55 to 0.80, a level equation 13 does not reproduce (it has no constant, and the
Euler equation is estimated in first differences, which leaves the level
unidentified). Compare firms by their rank on the index, as the literature does.
- The total assets are taken in the currency of the statements, so for a company
reporting in a currency other than the US dollar the LNTA term (and the index) shifts
by -0.044 times the log of the exchange rate; compare such companies within their
currency, or retrieve the statements converted to US dollars.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["F", "GM", "LEA", "SMP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_whited_wu_index().xs("Whited-Wu Index", level=1)
```

Which returns:

|     |    2020 |    2021 |    2022 |    2023 |    2024 |    2025 |
|:----|--------:|--------:|--------:|--------:|--------:|--------:|
| F   | -0.6137 | -0.6083 | -0.5897 | -0.602  | -0.6054 | -0.6073 |
| GM  | -0.6182 | -0.6054 | -0.6006 | -0.6063 | -0.609  | -0.6122 |
| LEA | -0.4838 | -0.4732 | -0.4797 | -0.4865 | -0.4812 | -0.4755 |
| SMP | -0.3814 | -0.3745 | -0.375  | -0.3751 | -0.3894 | -0.3925 |

---

## get_size_age_index
Calculates the size-age (SA) index of financial constraints of Hadlock and Pierce (2010).

The size-age (SA) index measures how financially constrained a firm is from its size and age alone. Hadlock and Pierce (2010) coded the financial constraints of a random sample of firms from the text of their 10-K filings (1995-2004) and found that, of the usual measures, only size and age predict the constraints well: the Kaplan-Zingales ratios do not, once size and age are known.

The index is their ordered logit on size and age, so it needs no market data and has few of the accounting choices that move the other indices.

The formula for the size-age index is as follows:

$$
\text{Size} = \ln\left(\min\left(\text{Real Total Assets}, 4500\right)\right)
$$

$$
\text{Age} = \min\left(\text{Years Listed}, 37\right)
$$

$$
\text{SA} = -0.737 \cdot \text{Size} + 0.043 \cdot \text{Size}^{2} - 0.040 \cdot \text{Age}
$$

Where Real Total Assets is the total assets in millions of 2004 dollars, so the cap of 4500 is $4.5 billion. The variables are as follows:

- Real Total Assets: the total assets at the end of the fiscal period divided by the US consumer price index (CPI-U, all items, from the Bank for International Settlements) of the month the period ends in, relative to its 2004 average; a month not published yet uses the latest published month.

- Years Listed: the year of the end of the fiscal period minus the year of the company's IPO date in its profile (FinancialModelingPrep), the count of years a firm has a stock price in Compustat in Hadlock and Pierce. A period before the IPO is NaN.

- The caps are those of Hadlock and Pierce: firms above $4.5 billion of assets or 37 years listed take those values, beyond which size and age hardly add to the prediction.

The size-age index can be interpreted as follows:

- A higher (less negative) index means a more constrained firm: a small, young firm.
- Its lowest value is -4.64, for a firm at both caps ($4.5 billion of 2004 assets and 37 years listed). A new firm with $1 million of 2004 assets has 0, and a smaller one above 0 (its Size is negative). A firm listed 10 years with $100 million of 2004 assets has -2.88.
- As with the other indices, the top third of firms ranked on it each year can be called constrained and the bottom third unconstrained; the index has no absolute cut-off.

**Also known as:** SA index, Hadlock-Pierce index, HP index.

**References:**

- paper | Hadlock, Charles J. and Joshua R. Pierce. "New Evidence on Measuring Financial Constraints: Moving Beyond the KZ Index." The Review of Financial Studies, Vol. 23, No. 5, 2010, pp. 1909-1940.

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: The size-age index, its Size and Age per ticker and period.

**Notes:**

- The age needs the IPO date of the company profile, which requires an API key; without
it, or for a company whose profile has no IPO date, the Age and the index are NaN (a
warning names the tickers). The IPO date of a company that listed again (after a
spin-off, merger or bankruptcy) is that of the latest listing, so its age counts
from then.
- The total assets are taken in the currency of the statements and deflated with the
US price level, as in Hadlock and Pierce's US sample, so for a company reporting in
another currency the Size is only indicative unless the statements are converted to
US dollars.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "F", "SMP", "ABNB"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_size_age_index().xs("Size-Age Index", level=1)
```

Which returns:

|      |    2020 |    2021 |    2022 |    2023 |    2024 |    2025 |
|:-----|--------:|--------:|--------:|--------:|--------:|--------:|
| AAPL | -4.6369 | -4.6369 | -4.6369 | -4.6369 | -4.6369 | -4.6369 |
| ABNB | -3.1569 | -3.1969 | -3.2369 | -3.2769 | -3.3169 | -3.3569 |
| F    | -4.6369 | -4.6369 | -4.6369 | -4.6369 | -4.6369 | -4.6369 |
| SMP  | -4.4611 | -4.4875 | -4.4849 | -4.4844 | -4.5306 | -4.5398 |

---

## get_altman_z_score
Calculates the Altman Z-Score, a financial metric used to predict the likelihood of a company going bankrupt.

The Altman Z-Score predicts bankruptcy from several accounting ratios at once rather than from one ratio at a time. Edward Altman introduced it in 1968: with multiple discriminant analysis he weighed the ratios of 66 US manufacturers, half of which had filed for bankruptcy, into one score that best separates the companies that failed from those that did not.

Every version of the score combines the liquidity, the accumulated and the current profitability and the leverage of a company, each scaled by its total assets or liabilities, and reads the result against two cut-offs: below the lower one companies resembled those that failed (the distress zone), above the upper one those that survived (the safe zone), and in between lies a grey zone.

Share buybacks charged to retained earnings and accumulated losses both lower the retained earnings term, so a company that returns most of its earnings scores lower without being closer to distress, which is why the score is best read as a trend and next to its equity term. None of the versions is meant for banks or insurers, whose working capital and sales do not have the meaning the models were estimated on.

A warning names the banks, insurers, brokers and lenders among the tickers: those whose company profile puts them in such an industry, or that report no cost of goods sold in most periods.

The Altman Z-Score is the original model of Altman (1968), estimated on listed US manufacturers. It measures the equity cushion at the market value of the shares, so a falling share price lowers the score before the accounts show any distress.

The formula for the Altman Z-Score starts from five ratios: $$X_{1}$$ the working capital, $$X_{2}$$ the retained earnings and $$X_{3}$$ the earnings before interest and taxes (EBIT), each over the total assets, $$X_{4}$$ the market value of the equity over the total liabilities and $$X_{5}$$ the sales over the total assets:

$$
X_{1} = \frac{\text{Working Capital}}{\text{Total Assets}}
$$

$$
X_{2} = \frac{\text{Retained Earnings}}{\text{Total Assets}}
$$

$$
X_{3} = \frac{\text{EBIT}}{\text{Total Assets}}
$$

$$
X_{4} = \frac{\text{Market Value of Equity}}{\text{Total Liabilities}}
$$

$$
X_{5} = \frac{\text{Sales}}{\text{Total Assets}}
$$

It weighs them with the coefficients of the discriminant function into the score Z:

$$
Z = 1.2 \cdot X_{1} + 1.4 \cdot X_{2} + 3.3 \cdot X_{3} + 0.6 \cdot X_{4} + 1.0 \cdot X_{5}
$$

A score below 1.81 falls in the distress zone, one above 2.99 in the safe zone, and one in between in the grey zone. The model was estimated on listed manufacturers, and its cut-offs are not meant for banks, insurers or most service companies.

The Altman Z'-Score is the version for private manufacturers that Altman (1983) estimated with the book value of the equity in place of its market value, as a private company has no share price. Every coefficient was estimated again, so the score is not the Altman Z-Score with one term replaced.

The formula for the Altman Z'-Score starts from five ratios: $$X_{1}$$ the working capital, $$X_{2}$$ the retained earnings and $$X_{3}$$ the earnings before interest and taxes (EBIT), each over the total assets, $$X_{4}$$ the book value of the equity (the total shareholder equity) over the total liabilities and $$X_{5}$$ the sales over the total assets:

$$
X_{1} = \frac{\text{Working Capital}}{\text{Total Assets}}
$$

$$
X_{2} = \frac{\text{Retained Earnings}}{\text{Total Assets}}
$$

$$
X_{3} = \frac{\text{EBIT}}{\text{Total Assets}}
$$

$$
X_{4} = \frac{\text{Total Shareholder Equity}}{\text{Total Liabilities}}
$$

$$
X_{5} = \frac{\text{Sales}}{\text{Total Assets}}
$$

It weighs them with the coefficients of the private model into the score Z:

$$
Z = 0.717 \cdot X_{1} + 0.847 \cdot X_{2} + 3.107 \cdot X_{3} + 0.420 \cdot X_{4} + 0.998 \cdot X_{5}
$$

A score below 1.23 falls in the distress zone, one above 2.90 in the safe zone, and one in between in the grey zone. It needs no share price, so it can be calculated for any company with a balance sheet.

The Altman Z''-Score leaves out the sales to total assets ratio, as asset turnover differs most between industries, so that the score fits non-manufacturers and companies outside the United States (Altman, Hartzell and Peck, 1995). It uses the book value of the equity, as the Altman Z'-Score does.

The formula for the Altman Z''-Score starts from four ratios: $$X_{1}$$ the working capital, $$X_{2}$$ the retained earnings and $$X_{3}$$ the earnings before interest and taxes (EBIT), each over the total assets, and $$X_{4}$$ the book value of the equity (the total shareholder equity) over the total liabilities:

$$
X_{1} = \frac{\text{Working Capital}}{\text{Total Assets}}
$$

$$
X_{2} = \frac{\text{Retained Earnings}}{\text{Total Assets}}
$$

$$
X_{3} = \frac{\text{EBIT}}{\text{Total Assets}}
$$

$$
X_{4} = \frac{\text{Total Shareholder Equity}}{\text{Total Liabilities}}
$$

It weighs them with the coefficients of the non-manufacturing model into the score Z:

$$
Z = 6.56 \cdot X_{1} + 3.26 \cdot X_{2} + 6.72 \cdot X_{3} + 1.05 \cdot X_{4}
$$

A score below 1.10 falls in the distress zone, one above 2.60 in the safe zone, and one in between in the grey zone.

The Altman Emerging Market Score (Z''-EM) is the Altman Z''-Score plus a constant of 3.25, which Altman set so that a score of zero or below matches a bond rated D. With the constant the scores line up with the bond ratings of emerging market companies, so a company can be given the rating whose median score is nearest (Altman, Hartzell and Peck, 1995; Altman, 2005).

The formula for the Altman Emerging Market Score starts from four ratios: $$X_{1}$$ the working capital, $$X_{2}$$ the retained earnings and $$X_{3}$$ the earnings before interest and taxes (EBIT), each over the total assets, and $$X_{4}$$ the book value of the equity (the total shareholder equity) over the total liabilities:

$$
X_{1} = \frac{\text{Working Capital}}{\text{Total Assets}}
$$

$$
X_{2} = \frac{\text{Retained Earnings}}{\text{Total Assets}}
$$

$$
X_{3} = \frac{\text{EBIT}}{\text{Total Assets}}
$$

$$
X_{4} = \frac{\text{Total Shareholder Equity}}{\text{Total Liabilities}}
$$

It weighs them with the coefficients of the Altman Z''-Score and adds the constant into the score Z:

$$
Z = 3.25 + 6.56 \cdot X_{1} + 3.26 \cdot X_{2} + 6.72 \cdot X_{3} + 1.05 \cdot X_{4}
$$

A score below 4.35 falls in the distress zone, one above 5.85 in the safe zone, and one in between in the grey zone: the cut-offs of the Altman Z''-Score plus the constant.

**Also known as:**

- Altman Z-Score: Z-Score, Altman Z-score, bankruptcy prediction score
- Altman Z'-Score: Z'-Score, Z prime score, private company Z-Score
- Altman Z''-Score: Z''-Score, Z double prime score, non-manufacturing Z-Score
- Altman Emerging Market Score: Z''-EM, EM score, emerging market Z-Score

**References:**

- paper | Altman Z-Score: Altman, E. I. (1968). Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy. The Journal of Finance, 23(4), 589-609.
- paper | Altman Z'-Score, Altman Z''-Score: Altman, E. I. (1983). Corporate Financial Distress: A Complete Guide to Predicting, Avoiding, and Dealing with Bankruptcy. John Wiley & Sons.
- paper | Altman Z-Score, Altman Z'-Score, Altman Z''-Score: Altman, E. I. (2000). Predicting Financial Distress of Companies: Revisiting the Z-Score and ZETA Models. Working paper, New York University.
- paper | Altman Z''-Score, Altman Emerging Market Score: Altman, E. I., Hartzell, J. and Peck, M. (1995). Emerging Markets Corporate Bonds: A Scoring System. Salomon Brothers.
- paper | Altman Emerging Market Score: Altman, E. I. (2005). An Emerging Market Credit Scoring System for Corporate Bonds. Emerging Markets Review, 6(4), 311-323.

**Args:**

- <u>diluted (bool, optional):</u> Whether to use diluted shares outstanding in the market value of equity of
the "original" model. Defaults to True.
- <u>method (str, optional):</u> The variant of the Altman Z-Score. Options are: "original" (Altman Z-Score,
listed manufacturers, market value of equity), "private" (Altman Z'-Score, book value of equity),
"non-manufacturing" (Altman Z''-Score, book value of equity, no sales term) or "emerging" (Altman
Emerging Market Score, the Altman Z''-Score plus 3.25). Defaults to "original".
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the flows are summed over; the balances
are those at the end of the period, the statement-date figures the score was estimated on.
The window counts calendar periods, so a period without a report makes it NaN. Defaults to
None, which is 4 on quarterly data (a trailing twelve months), as the score was estimated
on yearly statements.
- <u>zone (bool, optional):</u> Whether to add a "Zone" row per ticker: "Distress" below the lower cut-off of
the chosen model, "Grey" up to the upper one and "Safe" from it (see above). Not with growth or
standardize. Defaults to False.
- <u>rating (bool, optional):</u> Whether to add a "Rating Equivalent" row per ticker: the S&P rating
whose median score is nearest, from Altman's bond rating equivalents of the Z''-EM score
(the Z''-Score plus 3.25), the US medians per rating of 2013 (AAA/AA+ 8.80, A 6.94,
BBB 5.75, BB 5.52, B 4.03, CCC 2.57, CC/D 0.05). Only with the "non-manufacturing" and
"emerging" methods, and not with growth or standardize. Defaults to False.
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

pd.DataFrame: DataFrame containing the Altman Z-Score of the chosen model and its components.

**Notes:**

- The Altman Z-Score is a financial metric used to predict the likelihood of a company going bankrupt.
- The original Z-Score is most effective when used to analyze listed manufacturing companies with
assets of $1 million or more. The Z'-Score uses the book value of equity, so it needs no share
price, and the Z''-Score and Z''-EM score leave out sales to total assets.
- The book value of equity is the Total Shareholder Equity, which excludes minority interests.
- EBIT is the reported Operating Income, as in the EBIT based ratios of the Ratios module.
- The market value of equity is the closing share price at the end of the fiscal period (the
filing day with `point_in_time`) times the period's weighted average shares, taken at the date
of the balance sheet it is compared with.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["MCD", "NFLX", "UBER"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_altman_z_score(method="non-manufacturing").xs("Altman Z-Score", level=1)
```

Which returns:

|      |    2021 |    2022 |    2023 |    2024 |   2025 |
|:-----|--------:|--------:|--------:|--------:|-------:|
| MCD  |  5.0735 |  5.1966 |  5.1302 |  5.3948 | 5.1966 |
| NFLX |  2.379  |  2.8961 |  3.3806 |  4.3943 | 5.2949 |
| UBER | -2.0375 | -3.3028 | -1.6181 | -0.0662 | 1.0641 |

---

## get_ohlson_o_score
Calculates the Ohlson O-Score, a financial metric used to predict the likelihood of a company going bankrupt.

The Ohlson O-Score predicts how likely a company is to go bankrupt from nine accounting variables covering its size, leverage, liquidity and profitability. Unlike the Altman Z-Score, which is built with multiple discriminant analysis, its coefficients come from a fitted logistic regression (logit) model.

The Z-Score is only meaningful against Altman's empirically derived threshold bands, while the O-Score is directly interpretable as a probability of bankruptcy once passed through the logistic transform.

The formula for the Ohlson O-Score is as follows:

$$
\text{SIZE} = \ln\left(\frac{\text{Total Assets}}{\text{GNP Price Level Index}}\right)
$$

$$
\text{TLTA} = \frac{\text{Total Liabilities}}{\text{Total Assets}}
$$

$$
\text{WCTA} = \frac{\text{Working Capital}}{\text{Total Assets}}
$$

$$
\text{CLCA} = \frac{\text{Current Liabilities}}{\text{Current Assets}}
$$

$$
\text{OENEG} = 1 \quad \text{if } \text{Total Liabilities} > \text{Total Assets}
$$

$$
\text{OENEG} = 0 \quad \text{if } \text{Total Liabilities} \leq \text{Total Assets}
$$

$$
\text{NITA} = \frac{\text{Net Income}}{\text{Total Assets}}
$$

$$
\text{FUTL} = \frac{\text{Operating Cash Flow}}{\text{Total Liabilities}}
$$

$$
\text{INTWO} = 1 \quad \text{if } \max\left(\text{Net Income}, \text{Net Income}_{t-1}\right) < 0
$$

$$
\text{INTWO} = 0 \quad \text{if } \max\left(\text{Net Income}, \text{Net Income}_{t-1}\right) \geq 0
$$

$$
\text{CHIN} = \frac{\text{Net Income} - \text{Net Income}_{t-1}}{\left\lvert \text{Net Income}\right\rvert + \left\lvert \text{Net Income}_{t-1}\right\rvert}
$$

$$
\text{O Score} = -1.32 - 0.407 \cdot \text{SIZE} + 6.03 \cdot \text{TLTA} - 1.43 \cdot \text{WCTA} + 0.0757 \cdot \text{CLCA} - 1.72 \cdot \text{OENEG} - 2.37 \cdot \text{NITA} - 1.83 \cdot \text{FUTL} + 0.285 \cdot \text{INTWO} - 0.521 \cdot \text{CHIN}
$$

$$
\text{Bankruptcy Probability} = \frac{1}{1 + \exp\left(-\text{O Score}\right)}
$$

Where OENEG is 1 when the total liabilities exceed the total assets and 0 otherwise, INTWO is 1 when the net income was negative in both of the last two years and 0 otherwise and Net Income(t-1) is the net income of the year before (on quarterly data that of the same quarter a year earlier).

The Ohlson O-Score can be interpreted as follows:

- Ohlson's (1980) original cutoff is a bankruptcy probability of 0.038 (3.8%), the threshold that minimized the sum of Type I and Type II misclassification errors on his sample. It is deliberately far below the naive 0.50 midpoint because bankruptcy is a rare event. Equivalently, in raw O-Score terms the cutoff sits at $$\ln\left(\frac{0.038}{0.962}\right)$$, i.e. approximately -3.23.
- A higher probability indicates a higher likelihood of bankruptcy.

**Also known as:** Ohlson O-Score, O-Score.

**References:**

- paper | Ohlson, James A. "Financial Ratios and the Probabilistic Prediction of Bankruptcy." Journal of Accounting Research, Vol. 18, No. 1, 1980, pp. 109-131.

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the flows are summed over; the balances
are those at the end of the period, the statement-date figures the score was estimated on.
The window counts calendar periods, so a period without a report makes it NaN. Defaults to
None, which is 4 on quarterly data (a trailing twelve months), as the score was estimated
on yearly statements.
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

pd.DataFrame: DataFrame containing the Ohlson O-Score, its bankruptcy probability, and its
components.

**Notes:**

- The GNP Price-Level Index is the US implicit price deflator of the gross national
product (U.S. Bureau of Economic Analysis, NIPA table 1.7.9) rebased to 1968 = 100, as in
Ohlson (1980), of the year each period falls in; a year not published yet uses the latest
published one. It is the US price level for every company, as in Ohlson's US sample, and the
total assets are in the units of the statements, so for companies reporting in another
currency the SIZE term (and the 0.038 cutoff) is only indicative.
- Ohlson's original FUTL term uses "Funds from Operations", an accounting-flow concept that
predates standardized cash flow statements. This implementation approximates Funds from
Operations with Operating Cash Flow.
- The Beneish M-Score, Altman Z-Score, Piotroski F-Score and Ohlson O-Score use the same
normalized financial statements as their input.
- As with the other bankruptcy and distress models, this is a probabilistic, not a
definitive, indicator and should be combined with further fundamental analysis.


Note that the first year is NaN because the Change in Net Income and Negative Income
Indicator components require a prior year to compare against. On quarterly data both
compare with the same quarter a year earlier.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CCL", "RCL", "NCLH"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_ohlson_o_score().xs("Ohlson O-Score", level=1)
```

Which returns:

|      |    2021 |    2022 |    2023 |    2024 |    2025 |
|:-----|--------:|--------:|--------:|--------:|--------:|
| CCL  | -3.1546 | -2.808  | -3.5648 | -4.1767 | -4.1103 |
| NCLH | -1.8134 | -1.4699 | -2.4151 | -2.6099 | -2.3287 |
| RCL  | -2.3939 | -2.4157 | -3.5705 | -3.7051 | -4.0142 |

---

## get_zmijewski_score
Calculates the Zmijewski Score, a financial metric used to predict the likelihood of a company going bankrupt.

The Zmijewski Score estimates how likely a company is to go bankrupt from three ratios, its return on assets, its leverage and its liquidity, and turns them into a probability rather than a zone, which suits a lender or investor who wants to rank companies by their risk of failure. Zmijewski (1984) estimated it with a probit model on listed US industrial companies, a different technique from the discriminant analysis of the Altman Z-Score and the logistic regression of the Ohlson O-Score (Ohlson, 1980), and with fewer ratios than either. The paper itself is about method: it shows how oversampling bankrupt companies, and leaving out companies whose data is incomplete, bias the estimates of such models.

The formula for the Zmijewski Score is as follows:

$$
\text{Net Income to Total Assets} = \frac{\text{Net Income}}{\text{Total Assets}}
$$

$$
\text{Total Liabilities to Total Assets} = \frac{\text{Total Liabilities}}{\text{Total Assets}}
$$

$$
\text{Current Assets to Current Liabilities} = \frac{\text{Current Assets}}{\text{Current Liabilities}}
$$

$$
X = -4.336 - 4.513 \cdot \text{Net Income to Total Assets} + 5.679 \cdot \text{Total Liabilities to Total Assets} - 0.004 \cdot \text{Current Assets to Current Liabilities}
$$

$$
\text{Bankruptcy Probability} = \Phi(X)
$$

Where Net Income is the bottom line of the income statement, Total Assets, Total Liabilities, Current Assets and Current Liabilities the balances at the end of the period, X the Zmijewski Score and $$\Phi$$ the standard normal cumulative distribution function. On quarterly data the Net Income is summed over the trailing four quarters, as the score was estimated on yearly statements.

A score of 0 is a bankruptcy probability of 0.5, the point from which the model classifies a company as bankrupt; every step up in the score raises the probability, and a negative score means a probability below one half. Almost all of the score comes from the return on assets and the leverage: the weight on the current ratio is so small that liquidity hardly moves it. That makes it a measure of how indebted and how profitable a company is, and it is best read next to the company's own history, its peers and the Ohlson O-Score, which adds size, liquidity and the change in earnings.

The probability is only as good as the sample it was fitted on, which had its own bankruptcy rate, industries and decade, so it is a ranking more than a calibrated chance of failure today. The leverage term takes the book liabilities, so a company with negative equity after large buybacks, as some profitable companies have, shows a liabilities to assets ratio above one and a high probability without being close to failure. Since IFRS 16 and ASC 842 put lease liabilities on the balance sheet, airlines, retailers and other lease-heavy companies carry more liabilities than the companies of the sample did, which raises their score. Banks and insurers, whose liabilities are their business, fall outside it.

A warning names the banks, insurers, brokers and lenders among the tickers: those whose company profile puts them in such an industry, or that report no cost of goods sold in most periods.

**Also known as:** Zmijewski Score, ZFC score.

**References:**

- paper | Zmijewski, Mark E. "Methodological Issues Related to the Estimation of Financial Distress Prediction Models." Journal of Accounting Research, Vol. 22, 1984, pp. 59-82. [https://doi.org/10.2307/2490859](https://doi.org/10.2307/2490859){:target="_blank"}
- paper | Ohlson, James A. "Financial Ratios and the Probabilistic Prediction of Bankruptcy." Journal of Accounting Research, Vol. 18, No. 1, 1980, pp. 109-131. [https://doi.org/10.2307/2490395](https://doi.org/10.2307/2490395){:target="_blank"}
- paper | [IFRS Foundation, IFRS 16 Leases](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-16-leases/){:target="_blank"}

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the flows are summed over; the balances
are those at the end of the period, the statement-date figures the score was estimated on.
The window counts calendar periods, so a period without a report makes it NaN. Defaults to
None, which is 4 on quarterly data (a trailing twelve months), as the score was estimated
on yearly statements.
- <u>zone (bool, optional):</u> Whether to add a "Zone" row per ticker: "Distress" from a score of 0, a
bankruptcy probability of 0.5 and up (Zmijewski's classification), "Safe" below it. Not with
growth or standardize. Defaults to False.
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

pd.DataFrame: DataFrame containing the Zmijewski Score, its bankruptcy probability, and its
components.

**Notes:**

- Unlike the Ohlson O-Score, which uses a logistic (sigmoid) link to convert its score into
a probability, the Zmijewski Score uses a probit link (the standard normal CDF). Applying a
logistic transform to the Zmijewski Score instead would produce an incorrect probability.
- As with the Altman Z-Score, Piotroski F-Score, Beneish M-Score and Ohlson O-Score, this is
a probabilistic, not a definitive, indicator and should be combined with further fundamental
analysis.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["DAL", "UAL", "AAL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_zmijewski_score().xs("Zmijewski Score", level=1)
```

Which returns:

|     |   2021 |   2022 |   2023 |    2024 |    2025 |
|:----|-------:|-------:|-------:|--------:|--------:|
| AAL | 2.1018 | 1.8402 | 1.7502 |  1.6446 |  1.6755 |
| DAL | 1.017  | 0.7425 | 0.2026 | -0.0177 | -0.3885 |
| UAL | 1.0493 | 0.7082 | 0.4288 |  0.1763 |  0.0073 |

---

## get_springate_score
Calculates the Springate Score, a financial metric used to predict the likelihood of a company going bankrupt.

The Springate Score asks whether a company's accounts resemble those of companies that failed, so that a lender, supplier or investor can tell which companies to examine more closely. Springate (1978) followed the multiple discriminant analysis of the Altman Z-Score (Altman, 1968): from a list of candidate ratios he kept the four that together best separated failed from surviving companies, and weighed them into one score. He estimated it on a small sample of Canadian companies, so the coefficients and the cut-off carry the accounting and the economy of Canada in the 1970s.

The formula for the Springate Score is as follows:

$$
\text{Working Capital to Total Assets} = \frac{\text{Working Capital}}{\text{Total Assets}}
$$

$$
\text{EBIT to Total Assets} = \frac{\text{EBIT}}{\text{Total Assets}}
$$

$$
\text{EBT to Current Liabilities} = \frac{\text{Earnings Before Taxes}}{\text{Total Current Liabilities}}
$$

$$
\text{Sales to Total Assets} = \frac{\text{Sales}}{\text{Total Assets}}
$$

$$
\text{Springate Score} = 1.03 \cdot \text{Working Capital to Total Assets} + 3.07 \cdot \text{EBIT to Total Assets} + 0.66 \cdot \text{EBT to Current Liabilities} + 0.4 \cdot \text{Sales to Total Assets}
$$

Where Working Capital is the Total Current Assets minus the Total Current Liabilities, Total Assets the total of the balance sheet, both at the end of the period, EBIT the reported Operating Income, Earnings Before Taxes the Income Before Tax and Sales the Revenue of the income statement. On quarterly data the income statement items are summed over the trailing four quarters, as the score was estimated on yearly statements, while the balances stay those of the statement date.

Springate (1978) classifies a company with a score below 0.862 as failing and one from 0.862 up as sound. There is no grey zone as in the Altman Z-Score, so a company just above the cut-off counts as safe, and a score close to it in either direction says little: the trend over several years and the terms that drive it tell more than one crossing. Operating profitability carries the largest weight, and the pre-tax profit over the current liabilities adds whether the earnings after interest cover the obligations due within a year. Compare it with the company's own history, with peers in the same industry and with the Altman Z-Score and the Grover Score, which weigh similar ratios.

The sales to total assets term rewards asset turnover, so a retailer or distributor that turns its assets quickly scores higher than a utility or a property company with the same profitability and liquidity, without being safer. Banks and insurers have no working capital in the sense of the model and fall outside it. Since IFRS 16 and ASC 842 brought leases onto the balance sheet, the right-of-use assets raise the total assets and the current lease liabilities lower the working capital, so lease-heavy companies score lower than the companies it was estimated on without being closer to failure.

A warning names the banks, insurers, brokers and lenders among the tickers: those whose company profile puts them in such an industry, or that report no cost of goods sold in most periods.

**Also known as:** Springate Score, S-Score.

**References:**

- paper | Springate, Gordon L.V. "Predicting the Possibility of Failure in a Canadian Firm." Unpublished M.B.A. Research Project, Simon Fraser University, 1978.
- paper | Altman, E. I. (1968). Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy. The Journal of Finance, 23(4), 589-609. [https://doi.org/10.1111/j.1540-6261.1968.tb00843.x](https://doi.org/10.1111/j.1540-6261.1968.tb00843.x){:target="_blank"}
- paper | [IFRS Foundation, IFRS 16 Leases](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-16-leases/){:target="_blank"}

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the flows are summed over; the balances
are those at the end of the period, the statement-date figures the score was estimated on.
The window counts calendar periods, so a period without a report makes it NaN. Defaults to
None, which is 4 on quarterly data (a trailing twelve months), as the score was estimated
on yearly statements.
- <u>zone (bool, optional):</u> Whether to add a "Zone" row per ticker: "Distress" below Springate's cut-off
of 0.862, "Safe" from it. Not with growth or standardize. Defaults to False.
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

pd.DataFrame: DataFrame containing the Springate Score and its components.

**Notes:**

- As with the Altman Z-Score, Piotroski F-Score, Beneish M-Score, Ohlson O-Score and
Zmijewski Score, this is a probabilistic, not a definitive, indicator and should be
combined with further fundamental analysis.
- EBIT is the reported Operating Income, as in the Altman Z-Score calculation elsewhere
in this module.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["M", "KSS", "GAP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_springate_score().xs("Springate Score", level=1)
```

Which returns:

|     |   2021 |   2022 |   2023 |   2024 |
|:----|-------:|-------:|-------:|-------:|
| GAP | 0.8575 | 0.6249 | 0.9346 | 1.1942 |
| KSS | 1.2226 | 0.5896 | 0.809  | 0.6373 |
| M   | 1.2937 | 1.1721 | 0.7495 | 0.9653 |

---

## get_grover_score
Calculates the Grover Score, a financial metric used to predict the likelihood of a company going bankrupt.

The Grover Score asks whether a company's accounts resemble those of companies that went bankrupt, so that a lender, supplier or investor knows which companies deserve a closer look at their solvency. Grover (2003) built it by estimating the coefficients of a reduced form of the Altman Z-Score again and adding a return on assets term. Its sample paired each of Altman's original bankrupt firms with a matched non-bankrupt firm from the same industry and year, so it rests on the same population of listed US manufacturers that Altman (1968) used.

The formula for the Grover Score is as follows:

$$
\text{Working Capital to Total Assets} = \frac{\text{Working Capital}}{\text{Total Assets}}
$$

$$
\text{EBIT to Total Assets} = \frac{\text{EBIT}}{\text{Total Assets}}
$$

$$
\text{Return on Assets} = \frac{\text{Net Income}}{\text{Total Assets}}
$$

$$
\text{Grover Score} = 1.65 \cdot \text{Working Capital to Total Assets} + 3.404 \cdot \text{EBIT to Total Assets} - 0.016 \cdot \text{Return on Assets} + 0.057
$$

Where Working Capital is the Total Current Assets minus the Total Current Liabilities and Total Assets the total of the balance sheet, both at the end of the period, EBIT the reported Operating Income and Net Income the bottom line of the income statement. On quarterly data the EBIT and the Net Income are summed over the trailing four quarters, as the coefficients were estimated on yearly statements, while the balances stay those of the statement date.

Grover (2003) treats a score of -0.02 or lower as the profile of a company headed for bankruptcy, and the higher the score, the further the company is from that profile. Of the three terms the operating return on assets carries by far the largest weight, so the score mostly measures how much operating profit the assets earn, with liquidity second. The weight on the return on assets is small and negative, so at the same operating profit a higher net income lowers the score slightly, and the net income hardly moves it at all: interest, taxes and one-off items below the operating line leave the score almost unchanged. The score is best compared with the company's own history and with peers in the same industry, and next to the Altman Z-Score and the Springate Score, which weigh similar ratios.

The score misleads where the balance sheet differs from that of a manufacturer. Banks and insurers have no meaningful working capital, and companies that collect cash before they deliver, such as retailers and subscription businesses, run a negative working capital without any distress. Since IFRS 16 and ASC 842 brought leases onto the balance sheet, the right-of-use assets raise the total assets and the current lease liabilities lower the working capital of lease-heavy companies, both of which lower the score compared with the companies it was estimated on. The score uses no market data, so it reacts only when the accounts are published, and it says nothing about how close a company is to its debt maturities or covenants.

A warning names the banks, insurers, brokers and lenders among the tickers: those whose company profile puts them in such an industry, or that report no cost of goods sold in most periods.

**Also known as:** Grover Score, Grover G-Score.

**References:**

- paper | Grover, Jeffrey S. "Validating the Grover Bankruptcy Model." Doctoral dissertation, University of North Texas, 2003.
- paper | Altman, E. I. (1968). Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy. The Journal of Finance, 23(4), 589-609. [https://doi.org/10.1111/j.1540-6261.1968.tb00843.x](https://doi.org/10.1111/j.1540-6261.1968.tb00843.x){:target="_blank"}
- paper | [IFRS Foundation, IFRS 16 Leases](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-16-leases/){:target="_blank"}

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the flows are summed over; the balances
are those at the end of the period, the statement-date figures the score was estimated on.
The window counts calendar periods, so a period without a report makes it NaN. Defaults to
None, which is 4 on quarterly data (a trailing twelve months), as the score was estimated
on yearly statements.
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

pd.DataFrame: DataFrame containing the Grover Score and its components.

**Notes:**

- As with the Altman Z-Score, Springate Score, Ohlson O-Score and Zmijewski Score,
this is a probabilistic, not a definitive, indicator and should be combined with
further fundamental analysis.
- EBIT is the reported Operating Income, as in the Altman Z-Score calculation elsewhere
in this module. Return on
Assets uses the point-in-time Total Assets balance (not averaged), matching the
original Grover specification.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["F", "GM", "STLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_grover_score().xs("Grover Score", level=1)
```

Which returns:

|      |   2021 |   2022 |   2023 |   2024 |    2025 |
|:-----|-------:|-------:|-------:|-------:|--------:|
| F    | 0.2398 | 0.2688 | 0.2442 | 0.2194 |  0.1363 |
| GM   | 0.2379 | 0.2474 | 0.2157 | 0.2846 |  0.1825 |
| STLA | 0.477  | 0.5941 | 0.5796 | 0.2001 | -0.3018 |

---

## get_fulmer_h_score
Calculates the Fulmer H-Score, a financial metric used to predict the likelihood of a company going bankrupt.

The Fulmer H-Score asks whether a small company's accounts resemble those of small companies that failed, the question a bank asks before it lends to a business without listed shares or rated debt. Fulmer, Moon, Gavin and Erwin (1984) estimated it on a matched-pair sample of small failed and non-failed US companies, where the Altman Z-Score (Altman, 1968) rests on larger listed manufacturers: with stepwise multiple discriminant analysis they kept the nine ratios that together separated the two groups best, covering accumulated and current profitability, asset turnover, cash flow, leverage, size and interest cover.

The formula for the Fulmer H-Score is as follows:

$$
V_{1} = \frac{\text{Retained Earnings}}{\text{Total Assets}}
$$

$$
V_{2} = \frac{\text{Revenue}}{\text{Total Assets}}
$$

$$
V_{3} = \frac{\text{Income Before Tax}}{\text{Total Equity}}
$$

$$
V_{4} = \frac{\text{Operating Cash Flow}}{\text{Total Liabilities}}
$$

$$
V_{5} = \frac{\text{Total Debt}}{\text{Total Assets}}
$$

$$
V_{6} = \frac{\text{Total Current Liabilities}}{\text{Total Assets}}
$$

$$
V_{7} = \ln\left(\text{Total Assets} - \text{Goodwill and Intangible Assets}\right)
$$

$$
V_{8} = \frac{\text{Total Current Assets} - \text{Total Current Liabilities}}{\text{Total Liabilities}}
$$

$$
V_{9} = \ln\left(\frac{\text{EBIT}}{\text{Interest Expense}}\right)
$$

$$
\text{H Score} = 5.528 \cdot V_{1} + 0.212 \cdot V_{2} + 0.073 \cdot V_{3} + 1.270 \cdot V_{4} - 0.120 \cdot V_{5} + 2.335 \cdot V_{6} + 0.575 \cdot V_{7} + 1.083 \cdot V_{8} + 0.894 \cdot V_{9} - 6.075
$$

Where Retained Earnings, Total Assets, Total Equity, Total Debt, Total Liabilities, Total Current Assets, Total Current Liabilities and Goodwill and Intangible Assets the balances at the end of the period, Revenue, Income Before Tax (the earnings before taxes), EBIT (the reported Operating Income) and Interest Expense items of the income statement and Operating Cash Flow the cash flow from operations of the cash flow statement. On quarterly data the flows are summed over the trailing four quarters, as the score was estimated on yearly statements.

Fulmer et al. (1984) classify a company with an H-Score below 0 as failing and one above 0 as sound. Of the ratios, the retained earnings over the total assets have the largest coefficient, so the score rewards a company that has built up profits over the years more than one that had a single good year. The weights are those that separated the sample best together, not each a sign of health on its own: the coefficient on the current liabilities over the total assets is positive, so more short-term obligations raise the score, and the one on the debt is negative but small. Compare it with the company's own history and with peers of a similar size, and read it next to the Altman Z-Score and the Springate Score.

The size term is where it misleads most. It takes the logarithm of the tangible total assets in the currency units of the statements, so the score rises with the size of the company and with the unit it reports in: a large listed company scores far above zero whatever its health. The score is meant for the small companies it was estimated on and compares only across companies of a similar size reporting in the same currency. The interest cover enters as a logarithm, which has no value when the operating income is negative or the company reports no interest, so the score is missing in exactly the years a company makes an operating loss. Goodwill and intangible assets are left out of the size term, so a company that grew by acquisitions looks smaller than its total assets suggest, and since IFRS 16 and ASC 842 the right-of-use assets and lease liabilities of lease-heavy companies move several of the ratios away from those of the sample.

**Also known as:** Fulmer H-Score, H factor.

**References:**

- paper | Fulmer, John G., James E. Moon, Thomas A. Gavin, and Michael J. Erwin. "A Bankruptcy Classification Model for Small Firms." Journal of Commercial Bank Lending, Vol. 66, No. 11, 1984, pp. 25-37.
- paper | Altman, E. I. (1968). Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy. The Journal of Finance, 23(4), 589-609. [https://doi.org/10.1111/j.1540-6261.1968.tb00843.x](https://doi.org/10.1111/j.1540-6261.1968.tb00843.x){:target="_blank"}
- paper | [IFRS Foundation, IFRS 16 Leases](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-16-leases/){:target="_blank"}

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the flows are summed over; the balances
are those at the end of the period, the statement-date figures the score was estimated on.
The window counts calendar periods, so a period without a report makes it NaN. Defaults to
None, which is 4 on quarterly data (a trailing twelve months), as the score was estimated
on yearly statements.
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

pd.DataFrame: DataFrame containing the Fulmer H-Score and its components.

**Notes:**

- With trailing, the flows are summed over the trailing periods and the balance sheet items
are those at the end of the period, the statement-date balances the score was estimated on.
- Because V7 and V9 involve a natural logarithm, periods where Tangible Total Assets
is zero or negative, where EBIT and Interest Expense do not share the same sign, or
where the company reports no Interest Expense at all, will produce NaN and therefore
no H-Score for that period. This is a structural limitation of the log-linear Fulmer
specification, not a bug — the same kind of limitation documented for the Graham
Number elsewhere in this toolkit.
- Because V7 uses an un-normalized dollar figure, the H-Score is sensitive to the
absolute scale of a company's total assets; treat results for very large companies
(far outside the small-firm sample the model was calibrated on) with additional
caution.
- EBIT is the reported Operating Income, as in the Altman Z-Score calculation elsewhere
in this module.
- As with the Altman Z-Score, Springate Score and Grover Score, this is a
probabilistic, not a definitive, indicator and should be combined with further
fundamental analysis.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["DIS", "FOXA", "CMCSA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_fulmer_h_score().xs("Fulmer H-Score", level=1)
```

Which returns:

|       |    2021 |    2022 |    2023 |    2024 |    2025 |
|:------|--------:|--------:|--------:|--------:|--------:|
| CMCSA | 11.6317 | 11.6248 | 11.7028 | 11.8104 | 11.9431 |
| DIS   | 10.8945 | 11.5241 | 12.0105 | 12.4096 | 12.7101 |
| FOXA  | 10.9776 | 11.0388 | 10.9996 | 11.0274 | 11.8441 |

---

## get_taffler_z_score
Calculates the Taffler z-score, a discriminant model of financial distress estimated on UK listed industrial companies (Taffler, 1983).

The Taffler z-score asks whether a company's financial profile resembles that of companies that failed, for lenders, auditors and investors who want to know which companies are at risk of failure within the next year. Taffler (1983) estimated it with discriminant analysis on UK industrial companies listed on the London Stock Exchange: he computed a long list of ratios for samples of failed and solvent manufacturing and construction companies and kept the four that together separated the two groups best. They measure profitability, the working capital position, financial risk and liquidity (Agarwal and Taffler, 2007).

The formula for the Taffler z-score is as follows:

$$
X_{1} = \frac{\text{Income Before Tax}}{\text{Total Current Liabilities}}
$$

$$
X_{2} = \frac{\text{Total Current Assets}}{\text{Total Liabilities}}
$$

$$
X_{3} = \frac{\text{Total Current Liabilities}}{\text{Total Assets}}
$$

$$
\text{Daily Operating Expenses} = \frac{\text{Revenue} - \text{Income Before Tax} - \text{Depreciation and Amortization}}{\text{Days}}
$$

$$
X_{4} = \frac{\text{Total Current Assets} - \text{Inventory} - \text{Total Current Liabilities}}{\text{Daily Operating Expenses}}
$$

$$
\text{Taffler Z} = 3.20 + 12.18 \cdot X_{1} + 2.50 \cdot X_{2} - 10.68 \cdot X_{3} + 0.029 \cdot X_{4}
$$

Where $$X_{1}$$ is the Profit Before Tax to Current Liabilities, $$X_{2}$$ the Current Assets to Total Liabilities, $$X_{3}$$ the Current Liabilities to Total Assets, $$X_{4}$$ the No-Credit Interval in days (how long the quick assets less the current liabilities would pay the operating expenses without new credit) and Days the days the flows cover. Income Before Tax, Revenue and Depreciation and Amortization come from the income statement, summed over the trailing four quarters on quarterly data, and the balances are those of the balance sheet at the end of the period.

A score below zero puts a company in the at risk region, with a financial profile like that of companies that failed, and the more negative the score, the more it resembles them; a score above zero is a solvent profile (Agarwal and Taffler, 2007). Profitability carries about half of the discriminating power, so a loss year pulls the score down sharply. Read it as a trend and against peers, and next to the Altman Z-Score, which answers the same question for US companies.

A negative score is a warning, not a forecast of failure. Agarwal and Taffler (2007) find that most companies that failed had a negative score in their last accounts, yet many more companies have a negative score than fail, so the chance that a given company at risk fails within the year stays small. The model was estimated on industrial companies only, with separate models for retailers and service companies, so it is not meant for banks and insurers and is less reliable for retailers, software or service companies. A company with little inventory and current liabilities that are customer prepayments, such as a subscription business, shows a low or negative no-credit interval without being short of cash. Since IFRS 16 put lease liabilities on the balance sheet, lease-heavy companies carry more current liabilities than the companies of the sample did, which lowers $$X_{1}$$ and raises $$X_{3}$$, and both lower the score.

A warning names the banks, insurers, brokers and lenders among the tickers: those whose company profile puts them in such an industry, or that report no cost of goods sold in most periods.

**Also known as:** Taffler Z-Score, UK z-score.

**References:**

- paper | Taffler, R. J. (1983). The Assessment of Company Solvency and Performance Using a Statistical Model. Accounting and Business Research, 13(52), 295-308.
- paper | Agarwal, V. and Taffler, R. J. (2007). Twenty-Five Years of the Taffler z-Score Model: Does It Really Have Predictive Ability? Accounting and Business Research, 37(4), 285-300.
- paper | [IFRS Foundation, IFRS 16 Leases](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-16-leases/){:target="_blank"}

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation: flows are
summed over it and balances are those at the end of the period, the statement-date
balances of the paper. The window counts calendar periods, so a period without a
report makes it NaN. Defaults to None, which is 4 on quarterly data (a trailing twelve
months), as the score was estimated on yearly statements.
- <u>zone (bool, optional):</u> Whether to add a "Zone" row per ticker: "Distress" below zero (Taffler's at
risk profile), "Safe" from it. Not with growth or standardize. Defaults to False.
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

pd.DataFrame: DataFrame containing the Taffler z-score and its components.

**Notes:**

- The No-Credit Interval is in days. The days are those the flows cover: 365 a year, a quarter of
that for a quarter, times the number of trailing periods.
- Quick assets are the Total Current Assets less Inventory, and the Depreciation and Amortization
stands in for the depreciation of the paper's daily operating expenses.
- Agarwal and Taffler (2007, Table 1) attribute 53% of the discriminating power to X1, 13% to X2, 18%
to X3 and 16% to X4. The coefficients were estimated on UK industrial companies, so the model is not
meant for financial companies and is best read as a trend for companies elsewhere.
- As with the Altman Z-Score and the other scores in this module, this is a probabilistic, not a
definitive, indicator and should be combined with further fundamental analysis.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["M", "KSS", "GAP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_taffler_z_score().xs("Taffler Z-Score", level=1)
```

Which returns:

|     |     2020 |   2021 |    2022 |   2023 |   2024 |
|:----|---------:|-------:|--------:|-------:|-------:|
| GAP |  -2.1624 | 0.7496 |  0.1718 | 3.1604 | 5.9418 |
| KSS |   0.4845 | 5.7852 | -0.0302 | 2.4432 | 0.1935 |
| M   | -11.3244 | 3.8969 |  3.4676 | 0.2883 | 2.4301 |

---

## get_merton_distance_to_default
Calculate the distance to default and probability of default with the Merton (1974) structural credit model.

The Merton model is a structural credit model: it sees the equity of a company as a call option on its assets with the face value of its debt as strike price (Merton, 1974). At the horizon the shareholders receive what the assets are worth beyond the debt, and the company defaults when the assets are worth less than the debt. The market value and the volatility of the assets cannot be observed, but they can be solved from those of the shares, which react to news every day, long before a rating changes.

The distance to default is the number of standard deviations by which the asset value is expected to lie above the default point at the horizon, and the probability of default the chance that it ends below it. The default point is the short-term debt plus half of the long-term debt, the convention of Moody's KMV (Crosbie and Bohn, 2003), as debt that is not yet due gives a company room to continue for a while with assets below its total liabilities.

The Merton Distance to Default solves the two equations of the model on the last day of the period for the asset value and the asset volatility, and gives the distance to default, the risk-neutral probability of default, the value and the credit spread of the debt, the recovery rate and the expected loss.

The formula for the Merton Distance to Default first solves the asset value V and the asset volatility $$\sigma_{V}$$ from the market value of the equity E and its volatility $$\sigma_{E}$$, with D the default point, r the risk free rate, T the horizon in years and N the standard normal cumulative distribution function:

$$
E = V \cdot N(d_{1}) - D \cdot \exp\left(-r \cdot T\right) \cdot N(d_{2})
$$

$$
\sigma_{E} \cdot E = N(d_{1}) \cdot \sigma_{V} \cdot V
$$

$$
d_{1} = \frac{\ln\left(\frac{V}{D}\right) + \left(r + \frac{\sigma_{V}^{2}}{2}\right) \cdot T}{\sigma_{V} \cdot \sqrt{T}}
$$

$$
d_{2} = d_{1} - \sigma_{V} \cdot \sqrt{T}
$$

With V and $$\sigma_{V}$$, the distance to default counts the standard deviations between the expected asset value at the horizon and the default point, and the probability of default is the chance of ending below it:

$$
\text{Distance to Default} = \frac{\ln\left(\frac{V}{D}\right) + \left(r - \frac{\sigma_{V}^{2}}{2}\right) \cdot T}{\sigma_{V} \cdot \sqrt{T}}
$$

$$
\text{Probability of Default} = N(-\text{Distance to Default})
$$

The debt is a risk-free bond with face value D less a put on the assets, so its value is what the assets are worth beyond the equity, and its credit spread is the yield it pays over the risk free rate, both continuously compounded:

$$
\text{Debt Value} = V - E
$$

$$
\text{Credit Spread} = -\frac{\ln\left(\frac{\text{Debt Value}}{D}\right)}{T} - r
$$

The Recovery Rate is the average asset value below the default point at the horizon as a share of that point, and the Expected Loss the probability of default times the share of the default point lost:

$$
\text{Recovery Rate} = \frac{V \cdot \exp\left(r \cdot T\right) \cdot N(-d_{1})}{D \cdot N(-d_{2})}
$$

$$
\text{Expected Loss} = \text{Probability of Default} \cdot (1 - \text{Recovery Rate})
$$

A larger distance to default means a safer company. The probability is risk-neutral, and the credit spread of a one-year horizon is close to zero for all but the riskiest companies, well below the spreads their bonds trade at.

The Iterative Distance to Default is the procedure of Moody's KMV (Crosbie and Bohn, 2003) as Vassalou and Xing (2004) apply it. Instead of solving the two equations on one day, it solves the asset value of every day of the past year from that day's market value of the equity, estimates the asset volatility from those asset values and repeats both steps until the volatility settles. It uses the assets' own expected return, so its probability of default is an actual rather than a risk-neutral one; Vassalou and Xing used it to show that default risk is priced in equity returns.

The formula for the Iterative Distance to Default starts from the asset value $$V_{t}$$ of every day t of the past year, solved from that day's market value of the equity $$E_{t}$$ with the current estimate of the asset volatility $$\sigma_{V}$$, with D the default point, r the risk free rate of that day, T the horizon in years and N the standard normal cumulative distribution function:

$$
E_{t} = V_{t} \cdot N(d_{1}) - D \cdot \exp\left(-r \cdot T\right) \cdot N(d_{2})
$$

$$
d_{1} = \frac{\ln\left(\frac{V_{t}}{D}\right) + \left(r + \frac{\sigma_{V}^{2}}{2}\right) \cdot T}{\sigma_{V} \cdot \sqrt{T}}
$$

$$
d_{2} = d_{1} - \sigma_{V} \cdot \sqrt{T}
$$

The asset volatility is then re-estimated from the daily log returns of those asset values, annualized over 252 trading days, and both steps repeat until it changes by less than 0.0001; the drift $$\mu$$ of the assets is their annualized mean log return plus half their variance:

$$
\sigma_{V} = \sqrt{252} \cdot \operatorname{std}\left(\ln\left(\frac{V_{t}}{V_{t-1}}\right)\right)
$$

$$
\mu = 252 \cdot \operatorname{mean}\left(\ln\left(\frac{V_{t}}{V_{t-1}}\right)\right) + \frac{\sigma_{V}^{2}}{2}
$$

The distance to default uses that drift in place of the risk free rate, with V the asset value of the last day:

$$
\text{Distance to Default} = \frac{\ln\left(\frac{V}{D}\right) + \left(\mu - \frac{\sigma_{V}^{2}}{2}\right) \cdot T}{\sigma_{V} \cdot \sqrt{T}}
$$

$$
\text{Probability of Default} = N(-\text{Distance to Default})
$$

A larger distance to default means a safer company. As the drift is the past year's return of the assets, the probability rises after a year of losses and falls after a year of gains.

The Naive Distance to Default of Bharath and Shumway (2008) solves no equations: it takes the market value of the equity plus the face value of the debt as the asset value, and a weighted average of the equity volatility and a debt volatility derived from it as the asset volatility. In their paper it forecasts default as well as the solved model, which suggests that the value of the Merton model lies in the form of its distance to default rather than in solving its equations.

The formula for the Naive Distance to Default takes the market value of the equity E plus the default point F as the asset value, and five percentage points plus a quarter of the equity volatility $$\sigma_{E}$$ as the volatility of the debt:

$$
\text{Asset Value} = E + F
$$

$$
\text{Debt Volatility} = 0.05 + 0.25 \cdot \sigma_{E}
$$

The asset volatility weighs the equity and the debt volatility by their shares of the asset value:

$$
\text{Asset Volatility} = \frac{E}{E + F} \cdot \sigma_{E} + \frac{F}{E + F} \cdot \text{Debt Volatility}
$$

The distance to default takes the stock's return over the past year $$\mu$$ as the expected return of the assets, with T the horizon in years and N the standard normal cumulative distribution function:

$$
\text{Distance to Default} = \frac{\ln\left(\frac{E + F}{F}\right) + \left(\mu - \frac{\text{Asset Volatility}^{2}}{2}\right) \cdot T}{\text{Asset Volatility} \cdot \sqrt{T}}
$$

$$
\text{Probability of Default} = N(-\text{Distance to Default})
$$

A larger distance to default means a safer company. As with the Iterative Distance to Default, the past year's return makes the probability rise after a year of losses and fall after a year of gains.

The Black-Cox Model lets the company default when its assets first reach the default point at any time before the horizon, not only at the horizon, as bond covenants allow the debt holders to force a reorganisation once the assets fall that far (Black and Cox, 1976). It keeps the asset value, the asset volatility and the distance to default of the Merton solution and changes only the probability of default.

The formula for the Black-Cox Model starts from the asset value V and the asset volatility $$\sigma_{V}$$ of the Merton solution, with D the default point, r the risk free rate and T the horizon in years, and takes the log distance x of the assets from the default point and the drift $$\nu$$ of the log asset value:

$$
x = \ln\left(\frac{V}{D}\right)
$$

$$
\nu = r - \frac{\sigma_{V}^{2}}{2}
$$

The probability of default is the chance that the log asset value reaches the default point at any time before T, with N the standard normal cumulative distribution function:

$$
\text{Probability of Default} = N\left(\frac{-x - \nu \cdot T}{\sigma_{V} \cdot \sqrt{T}}\right) + \left(\frac{D}{V}\right)^{2 \cdot \nu/\sigma_{V}^{2}} \cdot N\left(\frac{-x + \nu \cdot T}{\sigma_{V} \cdot \sqrt{T}}\right)
$$

The distance to default is that of the Merton model:

$$
\text{Distance to Default} = \frac{x + \nu \cdot T}{\sigma_{V} \cdot \sqrt{T}}
$$

The probability is never below that of the Merton Distance to Default, as a path that ends above the default point can touch it on the way; the gap is largest for volatile companies close to their default point.

The CreditGrades Model of RiskMetrics (Finger et al., 2002) is a first passage model whose default barrier, the debt recovered in default, is uncertain. With a known barrier the assets need time to reach it, so a short horizon has almost no credit risk; an uncertain barrier may lie close to the assets already, so short horizons get a credit spread as well. It was built to give a credit default swap spread from the share price, its volatility and the debt per share, with all of the short- and long-term debt as the debt.

The formula for the CreditGrades Model starts from the asset volatility $$\sigma$$, derived from the share price S, its volatility $$\sigma_{S}$$ and the debt per share D with an average recovery L of 0.5, and from d, the distance of the assets from the barrier, with $$\lambda = 0.3$$ the uncertainty of the recovery:

$$
\sigma = \frac{\sigma_{S} \cdot S}{S + L \cdot D}
$$

$$
d = \frac{S + L \cdot D}{L \cdot D} \cdot \exp\left(\lambda^{2}\right)
$$

The survival probability to a horizon t follows from $$A_{t}$$, the standard deviation of the log distance to the barrier at t, with N the standard normal cumulative distribution function:

$$
A_{t} = \sqrt{\sigma^{2} \cdot t + \lambda^{2}}
$$

$$
\text{Survival}_{t} = N\left(-\frac{A_{t}}{2} + \frac{\ln\left(d\right)}{A_{t}}\right) - d \cdot N\left(-\frac{A_{t}}{2} - \frac{\ln\left(d\right)}{A_{t}}\right)
$$

The credit spread is the premium of a credit default swap to the horizon t with a recovery R of 0.5 and r the risk free rate. $$H_{t}$$ is the present value of the default payments, from G, the first-passage term of the CreditGrades technical document, and $$\xi$$, the time shift with which the model spreads the uncertainty of the barrier over the horizon:

$$
\text{Credit Spread} = \frac{r \cdot (1 - R) \cdot (1 - \text{Survival}(0) + H_{t})}{\text{Survival}(0) - \text{Survival}_{t} \cdot \exp\left(-r \cdot t\right) - H_{t}}
$$

$$
H_{t} = \exp\left(r \cdot \xi\right) \cdot (G_{t+\xi} - G(\xi))
$$

$$
G(u) = d^{z + 1/2} \cdot N\left(-\frac{\ln\left(d\right)}{\sigma \cdot \sqrt{u}} - z \cdot \sigma \cdot \sqrt{u}\right) + d^{-z + 1/2} \cdot N\left(-\frac{\ln\left(d\right)}{\sigma \cdot \sqrt{u}} + z \cdot \sigma \cdot \sqrt{u}\right)
$$

$$
\xi = \frac{\lambda^{2}}{\sigma^{2}}
$$

$$
z = \sqrt{\frac{1}{4} + \frac{2 \cdot r}{\sigma^{2}}}
$$

A lower survival probability and a wider spread mean more credit risk. The spread is in the units of the market's credit default swap spreads, which the model was built to track, so the two can be compared directly; a captive finance arm's debt raises the debt per share and with it the spread.

**Also known as:**

- Merton Distance to Default: Merton model, distance to default, DD, structural credit model, Merton credit spread, equity-implied credit spread
- Iterative Distance to Default: KMV model, Moody's KMV, expected default frequency, EDF, default likelihood indicator
- Naive Distance to Default: Bharath-Shumway distance to default, naive DD
- Black-Cox Model: first passage model, Black-Cox default probability
- CreditGrades Model: CreditGrades, CreditGrades credit default swap spread

**References:**

- paper | Merton Distance to Default: Merton, R.C. (1974). "On the Pricing of Corporate Debt: The Risk Structure of Interest Rates." The Journal of Finance, 29(2), 449-470.
- paper | Merton Distance to Default, Iterative Distance to Default: Crosbie, P. and Bohn, J. (2003). "Modeling Default Risk." Moody's KMV.
- paper | Iterative Distance to Default: Vassalou, M. and Xing, Y. (2004). "Default Risk in Equity Returns." The Journal of Finance, 59(2), 831-868.
- paper | Naive Distance to Default: Bharath, S.T. and Shumway, T. (2008). "Forecasting Default with the Merton Distance to Default Model." The Review of Financial Studies, 21(3), 1339-1369.
- paper | Black-Cox Model: Black, F. and Cox, J.C. (1976). "Valuing Corporate Securities: Some Effects of Bond Indenture Provisions." The Journal of Finance, 31(2), 351-367.
- paper | CreditGrades Model: Finger, C.C., Finkelstein, V., Lardy, J.-P., Pan, G., Ta, T. and Tierney, J. (2002). "CreditGrades Technical Document." RiskMetrics Group.
- library | Referenced against FinancePy's [MertonFirm.credit_spread](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/merton_firm.py#L124){:target="_blank"} (Merton Distance to Default)
- library | Referenced against FinancePy's [MertonFirm.debt_value](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/merton_firm.py#L109){:target="_blank"} (Merton Distance to Default)

**Args:**

- <u>method (str, optional):</u> The variant of the model. Options are: "merton" (Merton Distance to
Default, Merton's two equations on the last day of the period, with the recovery rate and
expected loss), "iterative" (Iterative Distance to Default, the KMV procedure on a year of daily
market values), "naive" (Naive Distance to Default, Bharath and Shumway's closed form),
"black_cox" (Black-Cox Model, default at the first passage of the default point) and
"creditgrades" (CreditGrades Model, an uncertain default barrier, with a credit default swap
spread). Defaults to "merton".
- <u>time_horizon (float, optional):</u> The horizon in years over which default is
measured, and the maturity of the CreditGrades spread. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the Equity Value, Equity Volatility and Default
Point, then per method: the Asset Value, Asset Volatility, Debt Value, Credit Spread
(a decimal), Recovery Rate and Expected Loss ("merton"); the Asset Value, Asset
Volatility and Asset Drift ("iterative"); the Past Return, Asset Value and Asset
Volatility ("naive"); the Asset Value and Asset Volatility ("black_cox"); the Debt Per
Share, Asset Volatility, Survival Probability and Credit Spread ("creditgrades"); and
for every method but CreditGrades the Distance to Default, with the Probability of
Default (a decimal) as the last row.

**Notes:**

- The probability is the model's risk-neutral probability.
- Financial companies, whose debt is their raw material, are outside the model's
intended use, and so is the debt of a captive finance arm (a carmaker's lending
business), which raises the default point and the CreditGrades spread.
- The iterative and naive methods use the past year's return of the assets or the
shares as the expected return, so their probabilities rise after a year of losses
and fall after a year of gains, as in the papers; the other methods are risk-neutral.
- The credit spread of a one-year horizon is close to zero for all but the riskiest
companies, well below the spreads their bonds trade at, a known shortfall of the
model (Jones, Mason and Rosenfeld, 1984, The Journal of Finance, 39(3)).
- The market capitalization, the equity volatility and the risk free rate are measured
on the last trading day of each fiscal period (the filing day with `point_in_time`), the
date of the balance sheet the default point comes from. The equity volatility is the
annualized standard deviation of the daily returns over the 252 trading days (at least
60) up to that day, and the default point the Short Term Debt plus half of the Long
Term Debt.
- The risk free rate is the Toolkit's (the 10-year Treasury yield unless set otherwise
with `risk_free_rate`) on that day, converted from its semi-annual bond-equivalent
quote to continuous compounding, where Vassalou and Xing (2004) and Bharath and
Shumway (2008) use the one-year rate for a one-year horizon; the difference moves the
distance to default only slightly.
- The iterative method starts from an asset volatility of $$\frac{\sigma_{E} \cdot E}{E + D}$$ and
solves every day's asset value with that day's risk free rate.
- The CreditGrades debt per share is all of the Short Term Debt and Long Term Debt over
the Weighted Average Shares Diluted.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["F", "AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_merton_distance_to_default().loc["F"]
```

Which returns:

|                        |        2021 |        2022 |        2023 |        2024 |        2025 |
|:-----------------------|------------:|------------:|------------:|------------:|------------:|
| Equity Value           | 8.37862e+10 | 4.66828e+10 | 4.92598e+10 | 3.98079e+10 | 5.22045e+10 |
| Equity Volatility      | 0.4163      | 0.4912      | 0.3551      | 0.3601      | 0.3313      |
| Default Point          | 9.3892e+10  | 9.45665e+10 | 9.945e+10   | 1.07294e+11 | 1.1133e+11  |
| Asset Value            | 1.76273e+11 | 1.37643e+11 | 1.44969e+11 | 1.42359e+11 | 1.59043e+11 |
| Asset Volatility       | 0.1979      | 0.1675      | 0.1207      | 0.1007      | 0.1088      |
| Debt Value             | 9.24864e+10 | 9.09604e+10 | 9.57091e+10 | 1.02551e+11 | 1.06838e+11 |
| Credit Spread          | 0           | 0.0005      | 0           | 0           | 0           |
| Recovery Rate          | 0.9487      | 0.947       | 0.9697      | 0.9736      | 0.974       |
| Expected Loss          | 0           | 0.0005      | 0           | 0           | 0           |
| Distance to Default    | 3.1593      | 2.387       | 3.3801      | 3.2055      | 3.6038      |
| Probability of Default | 0.0008      | 0.0085      | 0.0004      | 0.0007      | 0.0002      |

---

## get_campbell_hilscher_szilagyi_score
Calculate the probability of failure of Campbell, Hilscher and Szilagyi (2008), a logit model that combines accounting figures with market data to predict failure.

The failure model of Campbell, Hilscher and Szilagyi (2008) predicts whether a company will fail, which means a bankruptcy filing, a delisting or a D (default) rating. It measures profitability and leverage against the market value of the assets rather than the book value, and adds the excess return of the shares, their volatility, the company's size, its cash, its market-to-book ratio and its share price. In the paper it predicts failure better than Shumway's (2001) model and than the Merton distance to default.

The model is the 12-month-ahead logit of Table IV, column (3), of the paper.

The formula for the Campbell-Hilscher-Szilagyi model is as follows:

$$
\text{LPFD} = -9.164 - 20.264 \cdot \text{NIMTAAVG} + 1.416 \cdot \text{TLMTA} - 7.129 \cdot \text{EXRETAVG} + 1.411 \cdot \text{SIGMA} - 0.045 \cdot \text{RSIZE} - 2.132 \cdot \text{CASHMTA} + 0.075 \cdot \text{MB} - 0.058 \cdot \text{PRICE}
$$

$$
\text{Failure Probability} = \frac{1}{1 + \exp\left(-\text{LPFD}\right)}
$$

$$
\text{MTA} = \text{Market Value of Equity} + \text{Total Liabilities}
$$

$$
\text{NIMTA} = \frac{\text{Quarterly Net Income}}{\text{MTA}}
$$

$$
\text{NIMTAAVG} = \frac{1 - \phi^{3}}{1 - \phi^{12}} \cdot \left(\text{NIMTA} + \phi^{3} \cdot \text{NIMTA}_{t-1} + \phi^{6} \cdot \text{NIMTA}_{t-2} + \phi^{9} \cdot \text{NIMTA}_{t-3}\right)
$$

$$
\text{EXRET} = \ln\left(1 + \text{Return}\right) - \ln\left(1 + \text{Index Return}\right)
$$

$$
\text{EXRETAVG} = \frac{1 - \phi}{1 - \phi^{12}} \cdot \sum_{k=0}^{11} \phi^{k} \cdot \text{EXRET}_{t-k}
$$

$$
\phi = 2^{-1/3}
$$

$$
\text{TLMTA} = \frac{\text{Total Liabilities}}{\text{MTA}}
$$

$$
\text{CASHMTA} = \frac{\text{Cash and Short Term Investments}}{\text{MTA}}
$$

$$
\text{Adjusted Book Equity} = \text{Book Equity} + 0.1 \cdot (\text{Market Value of Equity} - \text{Book Equity})
$$

$$
\text{MB} = \frac{\text{Market Value of Equity}}{\text{Adjusted Book Equity}}
$$

$$
\text{SIGMA} = \sqrt{\frac{252}{N - 1} \cdot \sum_{i=1}^{N} r_{i}^{2}}
$$

$$
\text{RSIZE} = \ln\left(\frac{\text{Market Value of Equity}}{\text{Index Market Value}}\right)
$$

$$
\text{PRICE} = \ln\left(\min\left(\text{Share Price}, 15\right)\right)
$$

Where MTA is the market value of total assets. NIMTAAVG is the average of NIMTA over four quarters (NIMTA(t-k) is that of k quarters before) and EXRETAVG the average of the monthly EXRET over twelve months (EXRET(t-k) is that of k months before), with weights that halve every quarter. Index Return is the return of the S&P 500 and Index Market Value the total market value of the S&P 500. SIGMA is the annualized volatility around zero of the N daily returns $$r_{i}$$ of the three months before, NaN with fewer than five non-zero returns.

The Adjusted Book Equity follows Cohen, Polk and Vuolteenaho (2003), and a value that is still not positive becomes 1. Book Equity is Total Shareholder Equity plus Deferred Tax Liabilities minus Preferred Stock (Davis, Fama and French, 2000), the latter two counted as zero when not reported.

The probability is that of failing in the month 12 months ahead, given that the company survives until then. It is a monthly probability, not the probability of failing within a year. For comparison, between 0.4% and 3.7% of the companies in the paper's sample failed per year from 1983 to 2003 (Table I).

**Also known as:** CHS model, failure probability, distress risk, default probability, LPFD.

**References:**

- paper | Campbell, J.Y., Hilscher, J. and Szilagyi, J. (2008). "In Search of Distress Risk." The Journal of Finance, 63(6), 2899-2939.
- paper | Cohen, R.B., Polk, C. and Vuolteenaho, T. (2003). "The Value Spread." The Journal of Finance, 58(2), 609-641.
- paper | Davis, J.L., Fama, E.F. and French, K.R. (2000). "Characteristics, Covariances, and Average Returns: 1929 to 1997." The Journal of Finance, 55(1), 389-406.
- paper | Shumway, T. (2001). "Forecasting Bankruptcy More Accurately: A Simple Hazard Model." The Journal of Business, 74(1), 101-124.

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the eight variables as they enter the model,
the CHS Score (LPFD) and the Failure Probability (a decimal).

**Notes:**

- The market value of equity is the closing price times the diluted weighted average
shares, the returns are total returns (Adj Close) against the S&P 500 total return
index (^SP500TR), and every market variable is measured on the day each period's
figures apply from (the fiscal period end, or the filing day with `point_in_time`): no
market data after that day is used.
- Winsorization: the paper winsorizes every variable at the 5th and 95th
percentiles of the monthly cross-section of all US companies, which a
calculation per company cannot repeat. Each variable (NIMTA per quarter, EXRET
per month) is clipped instead to the range the winsorized variables span in
the paper's full sample (Table II, minimum and maximum): NIMTA -0.069 to 0.028,
TLMTA 0.036 to 0.923, EXRET -0.243 to 0.218, RSIZE -13.568 to -6.773, SIGMA
0.153 to 1.353, CASHMTA 0.002 to 0.358, MB 0.358 to 6.471 and PRICE -0.065 to
2.708. The variables are shown clipped, as they enter the score; a company
larger than about 0.1% of the S&P 500 has the largest RSIZE the paper used.
- RSIZE: the total market value of the S&P 500 is the sum of the latest market
capitalizations of its current companies (FinancialModelingPrep, each company
once), scaled back to each date with the S&P 500 price index (^GSPC). This
holds the companies and share counts of the latest date: changes in the index
membership and share counts that S&P offsets with its divisor are not
followed, and the index weighs float-adjusted shares while the total counts all
shares. As RSIZE enters with a coefficient of -0.045, an error of 5% in the
total moves the score by about 0.002. Without an API key that has access to
the constituents, RSIZE and the probability are NaN.
- On yearly statements NIMTAAVG is a quarter of the yearly net income over the
market value of total assets at the year end, equal weights for the four
quarters instead of weights that halve every quarter; on quarterly statements
it is calculated as in the paper. A missing quarter or month leaves the average
NaN where the paper fills it with the cross-sectional mean.
- PRICE uses the split-adjusted closing price, so for a company that split its
shares (or reverse-split them) after the period, the price differs from the
price traded then by the split ratio, which matters only below $15.
- The paper lags the accounting figures by two months so they are known; set
`point_in_time` on the Toolkit to measure on the filing day instead of the
fiscal period end.
- The coefficients were estimated on US companies from 1963 to 2003 with the S&P
500 as the market. For a company listed in another currency, its market value
is compared with the dollar total of the S&P 500, which moves RSIZE by the log
of the exchange rate (about 0.004 on the score for the euro).


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["F", "AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_campbell_hilscher_szilagyi_score().loc["F"]
```

Which returns:

|                                        |    2021 |    2022 |    2023 |    2024 |    2025 |
|:---------------------------------------|--------:|--------:|--------:|--------:|--------:|
| Net Income to Market Assets (NIMTAAVG) |  0.0153 | -0.0019 |  0.0039 |  0.0052 | -0.0067 |
| Liabilities to Market Assets (TLMTA)   |  0.7133 |  0.82   |  0.8239 |  0.8579 |  0.8291 |
| Excess Return (EXRETAVG)               |  0.0573 | -0.0308 | -0.007  | -0.037  |  0.015  |
| Volatility (SIGMA)                     |  0.4477 |  0.4187 |  0.4069 |  0.3133 |  0.3746 |
| Relative Size (RSIZE)                  | -6.773  | -6.773  | -6.7827 | -7.2053 | -7.0859 |
| Cash to Market Assets (CASHMTA)        |  0.1697 |  0.1699 |  0.1436 |  0.1369 |  0.126  |
| Market to Book (MB)                    |  1.567  |  1.0379 |  1.1113 |  0.8788 |  1.3456 |
| Log Price (PRICE)                      |  2.708  |  2.4536 |  2.5006 |  2.2925 |  2.5741 |
| CHS Score                              | -8.3383 | -7.2758 | -7.5146 | -7.3842 | -7.4308 |
| Failure Probability                    |  0.0002 |  0.0007 |  0.0005 |  0.0006 |  0.0006 |

---

## get_shumway_score
Calculate the bankruptcy probability of Shumway's (2001) hazard model, which combines two accounting ratios of Zmijewski's model with three market variables.

Shumway's (2001) hazard model predicts how likely a company is to file for bankruptcy from two accounting ratios of Zmijewski's model and three market variables: the company's size relative to the market, its excess return over the past year and the volatility of its returns that the market does not explain. Shumway estimated it as a discrete-time hazard model (a logit on every firm year), which uses every year a company is observed rather than one per company, and found that the market variables predict bankruptcy better than most accounting ratios.

The model is Table 6 of the paper: Combined H is panel B (the combined model) and Market H panel A (the market model), and H in the probability is the score of the chosen model.

The formula for the Shumway hazard model is as follows:

$$
\text{Combined H} = -13.303 - 1.982 \cdot \text{NITA} + 3.593 \cdot \text{TLTA} - 0.467 \cdot \text{RELSIZE} - 1.809 \cdot \text{EXRET} + 5.791 \cdot \text{SIGMA}
$$

$$
\text{Market H} = -12.027 - 0.503 \cdot \text{RELSIZE} - 2.072 \cdot \text{EXRET} + 9.834 \cdot \text{SIGMA}
$$

$$
\text{Bankruptcy Probability} = \frac{\exp\left(H\right)}{1 + \exp\left(H\right)}
$$

$$
\text{NITA} = \frac{\text{Net Income}}{\text{Total Assets}}
$$

$$
\text{TLTA} = \frac{\text{Total Liabilities}}{\text{Total Assets}}
$$

$$
\text{RELSIZE} = \ln\left(\frac{\text{Market Value of Equity}}{\text{Index Market Value}}\right)
$$

$$
\text{EXRET} = \prod_{m=1}^{12} (1 + \text{Return}_{m}) - \prod_{m=1}^{12} (1 + \text{Index Return}_{m})
$$

$$
\text{Return}_{m} = a + b \cdot \text{Index Return}_{m} + e_{m}
$$

$$
\text{SIGMA} = \sqrt{\frac{\sum_{m=1}^{12} e_{m}^{2}}{12 - 2}}
$$

Where NITA is the NI/TA and TLTA the TL/TA. EXRET is the return of the shares over the past twelve months, cumulated from the monthly returns $$\text{Return}_{m}$$, minus that of the S&P 500 total return index (Index $$\text{Return}_{m}$$), and Index Market Value is the total market value of the S&P 500. SIGMA is the standard deviation of the residuals $$e_{m}$$ of a regression of the twelve monthly returns of the shares on those of the S&P 500 (the standard error of the regression), a monthly figure.

The probability is that of a bankruptcy filing in the year after the period, the statements and market data being known at its end. For comparison, 300 of the 39,745 firm years in Shumway's sample ended in bankruptcy (0.75%).

**Also known as:** Shumway hazard model, hazard model bankruptcy probability, Shumway score.

**References:**

- paper | Shumway, T. (2001). "Forecasting Bankruptcy More Accurately: A Simple Hazard Model." The Journal of Business, 74(1), 101-124.
- paper | Zmijewski, M. E. (1984). "Methodological Issues Related to the Estimation of Financial Distress Prediction Models." Journal of Accounting Research, 22, 59-82.

**Args:**

- <u>method (str, optional):</u> The variant of the hazard model. Options are: "combined" (the
market and accounting variables, Table 6, panel B) or "market" (the market variables only,
panel A, which also works for companies without statements). Defaults to "combined".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the variables as they enter the model (NI/TA and
TL/TA only for the combined model), the Shumway Score (H) and the Bankruptcy
Probability (a decimal).

**Notes:**

- Truncation: Shumway truncates every variable at the 1st and 99th percentiles of his
sample, which a calculation per company cannot repeat. Each variable is clipped instead
to the range it spans in the paper's sample after truncation (Table 1, minimum and
maximum): NI/TA -0.329 to 0.231, TL/TA 0.090 to 1.028, RELSIZE -13.616 to -6.115,
EXRET -0.817 to 2.181 and SIGMA 0.030 to 0.325. A company larger than about 0.2% of the
S&P 500 has the largest RELSIZE the paper used.
- The market: Shumway compares with all NYSE and AMEX companies (the value-weighted CRSP
index and their total market value); this uses the S&P 500, its total return index
(^SP500TR) and the total market value of its companies (see
the Campbell-Hilscher-Szilagyi score), which holds most of the US market value. As
RELSIZE enters with -0.467, a total market value 25% too low moves the score by about
-0.1. Without an API key that has access to the constituents, RELSIZE and the
probability are NaN.
- The market value of equity is the closing price times the diluted weighted average
shares, the returns are total returns (Adj Close), and every market variable is
measured up to the day each period's figures apply from (the fiscal period end, or the
filing day with `point_in_time`): no later data is used. Shumway lags the statements by
at least six months so they are known; set `point_in_time` on the Toolkit to measure on
the filing day instead.
- On quarterly statements the net income is that of the trailing twelve months, as the
model was estimated on yearly figures.
- A month without a price leaves EXRET and SIGMA NaN, where Shumway substitutes the
market return for a missing month.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["F", "AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_shumway_score().loc["F"]
```

Which returns:

|                                     |    2021 |    2022 |    2023 |    2024 |    2025 |
|:------------------------------------|--------:|--------:|--------:|--------:|--------:|
| Net Income to Total Assets (NI/TA)  |  0.0698 | -0.0077 |  0.0159 |  0.0206 | -0.0283 |
| Liabilities to Total Assets (TL/TA) |  0.8108 |  0.8313 |  0.8434 |  0.8427 |  0.8756 |
| Relative Size (RELSIZE)             | -6.2444 | -6.6131 | -6.7763 | -7.1989 | -7.0795 |
| Excess Return (EXRET)               |  1.0878 | -0.2407 | -0.1047 | -0.3812 |  0.2447 |
| Idiosyncratic Volatility (SIGMA)    |  0.111  |  0.0861 |  0.1102 |  0.0533 |  0.036  |
| Shumway Score                       | -8.9366 | -6.2785 | -6.3123 | -5.9556 | -7.0292 |
| Bankruptcy Probability              |  0.0001 |  0.0019 |  0.0018 |  0.0026 |  0.0009 |

---

## get_synthetic_credit_rating
Calculate a synthetic credit rating and the cost of debt that comes with it, from the interest coverage ratio (EBIT divided by interest expense), following Aswath Damodaran.

A synthetic credit rating is the rating a company would get on the strength of its interest coverage ratio, and the cost of debt that goes with it. It answers the question a valuation needs answered for the discount rate: at what rate could this company borrow today? Most companies have no traded bonds and no rating of their own, so Damodaran (2012) maps the coverage ratio to the rating that rated companies with a similar ratio have, and that rating to the default spread its bonds trade at over the risk free rate. His table links the two from all rated companies in the United States, and takes the spreads from traded bonds.

The formula for the synthetic credit rating is as follows:

$$
\text{Interest Coverage Ratio} = \frac{\text{EBIT}}{\text{Interest Expense}}
$$

$$
\text{Pre Tax Cost of Debt} = \text{Risk Free Rate} + \text{Default Spread}
$$

Where EBIT is the reported Operating Income and Interest Expense the interest expense of the income statement of the same period, Rating and Default Spread the row of Damodaran's table whose coverage range holds the ratio and Risk Free Rate the Toolkit's risk free rate of that period; the Pre Tax Cost of Debt is a yearly rate as a decimal. The table has separate ranges for large companies, smaller and riskier companies, which need a higher coverage for the same rating, and financial companies. By default a company counts as large when its market capitalization at the end of the period is above five billion.

The higher the coverage, the better the rating and the lower the spread: a company whose operating income covers its interest many times over gets the top rating, one whose operating income does not cover its interest falls to the bottom of the scale. The pre-tax cost of debt is the cost of debt to use in the weighted average cost of capital, after tax, and a synthetic rating that differs much from an actual rating is worth a look at what the agencies see that the coverage ratio does not.

One ratio is a narrow basis for a rating: an actual rating also reflects the leverage, the size, the business and the terms of the debt, so the synthetic rating is a starting point rather than a substitute. The coverage ratio of a single year swings with the business cycle and with one-off items in the operating income, so a company can jump several notches from one year to the next, as in a year with an operating loss. Operating leases capitalized under IFRS 16 move part of the rent below the operating line into interest, which changes the ratio without any change in the business. The spreads are those of Damodaran's latest table, applied to every period with that period's risk free rate, so the history shows today's spreads rather than the spreads of the time. A company without reported interest gets the top rating even when it has debt whose interest is not shown separately.

**Also known as:** implied credit rating, interest coverage rating, cost of debt.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 8.
- paper | Damodaran, A. "Ratings, Interest Coverage Ratios and Default Spread." [https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html){:target="_blank"}
- paper | [IFRS Foundation, IFRS 16 Leases](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-16-leases/){:target="_blank"}

**Args:**

- <u>firm_type (str, optional):</u> The table to use. Options are: "large" (market capitalization above five
billion), "small" (smaller and riskier firms), "financial" (banks and other financial firms), "auto"
(large or small from the market capitalization of every period). Defaults to "auto".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the Interest Coverage Ratio, Rating, Default
Spread, Risk Free Rate and Pre-tax Cost of Debt.

**Notes:**

- The table, with this year's default spreads, is read from Damodaran's website.
- A period without interest expense (reported as zero or not reported) and with a
positive EBIT has an infinite coverage ratio, which Damodaran's tables map to the
highest rating (Aaa/AAA): there is no interest the operating income has to cover.
Its coverage ratio shows as NaN. This also holds for a company with debt whose
statements do not report its interest separately, such as Apple from its fiscal
year 2024. The rating is NaN where the EBIT (Operating Income) is missing, and for
an operating loss without interest expense, as the coverage ratio then says
nothing about the rating the company would get if it borrowed.
- A coverage ratio below the lowest bound of the table gets the worst rating.
- The market capitalization is compared with five billion in the reporting
currency; for companies that do not report in US dollars, pass the firm type.
- The Pre-tax Cost of Debt is in the currency of the risk free rate, the Toolkit's
one rate for every ticker: a company that reports in another currency is said in
a warning, and gets the cost of debt in its own currency from a Toolkit with the
risk free rate of that currency, such as the euro area spot rates of the ECB.
- The Total of a basket has no share price; its market capitalization is the sum
of those of its companies, and is missing when one of them has none.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["F", "AAPL", "T"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_synthetic_credit_rating()
```

Which returns:

|      |                         | 2021     | 2022    | 2023    | 2024     | 2025    |
|:-----|:------------------------|:---------|:--------|:--------|:---------|:--------|
| AAPL | Interest Coverage Ratio | 41.1905  | 40.7496 | 29.062  |          |         |
| AAPL | Rating                  | Aaa/AAA  | Aaa/AAA | Aaa/AAA | Aaa/AAA  | Aaa/AAA |
| AAPL | Default Spread          | 0.004    | 0.004   | 0.004   | 0.004    | 0.004   |
| AAPL | Risk Free Rate          | 0.0144   | 0.0296  | 0.0397  | 0.0421   | 0.0429  |
| AAPL | Pre-tax Cost of Debt    | 0.0184   | 0.0336  | 0.0437  | 0.0461   | 0.0469  |
| F    | Interest Coverage Ratio | 2.7915   | 5.0905  | 4.1306  | 4.5695   | 2.0191  |
| F    | Rating                  | Baa2/BBB | A2/A    | A3/A-   | A2/A     | Ba2/BB  |
| F    | Default Spread          | 0.0111   | 0.0078  | 0.0089  | 0.0078   | 0.0184  |
| F    | Risk Free Rate          | 0.0144   | 0.0296  | 0.0397  | 0.0421   | 0.0429  |
| F    | Pre-tax Cost of Debt    | 0.0255   | 0.0374  | 0.0486  | 0.0499   | 0.0613  |
| T    | Interest Coverage Ratio | 3.856    | -0.7472 | 3.7011  | 2.8183   | 3.5511  |
| T    | Rating                  | A3/A-    | D2/D    | A3/A-   | Baa2/BBB | A3/A-   |
| T    | Default Spread          | 0.0089   | 0.19    | 0.0089  | 0.0111   | 0.0089  |
| T    | Risk Free Rate          | 0.0144   | 0.0296  | 0.0397  | 0.0421   | 0.0429  |
| T    | Pre-tax Cost of Debt    | 0.0233   | 0.2196  | 0.0486  | 0.0532   | 0.0518  |

---

## get_cash_runway
Calculate the cash runway of a company: how many months its cash lasts when its operations keep using as much cash as they did.

A company whose operations use more cash than they bring in, such as a young software company or a biotechnology company without a product on the market, lives off the cash it raised before. The cash runway divides that cash by the amount used per month, and so says how much time there is until new funding or a lower use of cash is needed.

The formula for the Cash Runway is as follows:

$$
\text{Monthly Cash Burn} = -\frac{\text{Operating Cash Flow}}{\text{Months}}
$$

$$
\text{Cash Runway} = \frac{\text{Cash and Short Term Investments}}{\text{Monthly Cash Burn}}
$$

Where Operating Cash Flow is that of the cash flow statement over one period, a year by default (the trailing four quarters on quarterly data), Months the number of months in that period and Cash and Short Term Investments the balance at the end of it. With the capital expenditure included, the Free Cash Flow takes the place of the Operating Cash Flow.

A negative Monthly Cash Burn means that the operations brought in cash. There is then no runway to measure and the Cash Runway is NaN.

The Australian Securities Exchange (ASX) has companies that it admitted under its "commitments test", mostly ones with a developing business, publish this measure every quarter, in quarters instead of months: the cash and unused finance facilities over the net cash used in operating activities in the latest quarter, or "N/A" when the operations brought in cash. Below two quarters they have to explain how they will continue. A burn over one quarter of quarterly data follows that window. Two differences remain: the short term investments, which can be sold within a year, are included here, and unused facilities are not, as the statements do not hold them.

The runway carries the past forward and is not a forecast. It does not know of a funding round after the balance sheet date, of debt that falls due or of a plan to spend more or less, and one large receipt or payment can move it a lot, more so over a single quarter.

**Also known as:** runway, months of cash, estimated quarters of funding.

**References:**

- paper | ASX (2020). Listing Rules Appendix 4C, "Quarterly cash flow report for entities subject to Listing Rule 4.7B", version of 17 July 2020, item 8.5, as filed by for example CurveBeam AI ([https://announcements.asx.com.au/asxpdf/20241031/pdf/069v698jlh88vm.pdf](https://announcements.asx.com.au/asxpdf/20241031/pdf/069v698jlh88vm.pdf){:target="_blank"}).
- paper | ASX (2021). Guidance Note 23, "Quarterly Reports", section 7 ([https://www.asx.com.au/content/dam/asx/rules-guidance-notes-waivers/asx-listing-rules/guidance-notes/gn23-quarterly-reporting.pdf](https://www.asx.com.au/content/dam/asx/rules-guidance-notes-waivers/asx-listing-rules/guidance-notes/gn23-quarterly-reporting.pdf){:target="_blank"}).

**Args:**

- <u>include_capital_expenditure (bool, optional):</u> Whether the cash burn includes the capital expenditure, so
that it is the negative of the Free Cash Flow. Defaults to False, the operations only.
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the cash burn is averaged over. The window
counts calendar periods, so a period without a report makes it NaN. Defaults to None, which
is 4 on quarterly data (a trailing twelve months) and single years on yearly data. Use 1 on
quarterly data for the burn of the latest quarter only.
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

pd.DataFrame: Per ticker the Cash and Short Term Investments, the Monthly Cash Burn and the Cash
Runway in months.

**Notes:**

- Rivian in the example below shows what the capital expenditure can add: with
the capital expenditure included, its runway in 2025 is 29.3 months instead of 93.7.
- A balance of 0 is read as not reported: the Cash and Short Term Investments and the Cash Runway are NaN,
with a warning naming the ticker, and not a runway of 0 months.
- When the statements are converted to another currency, the balance is converted at the rate at the end of
the period and the cash flow at the average rate, which moves the runway a little.
- Related measure: the defensive interval ratio (`Toolkit.ratios.get_defensive_interval_ratio`) sets the
liquid assets, receivables included, against all cash expenses as if no revenue came in, so it also has a
value for a company that uses no cash.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BYND", "RIVN"],
    start_date="2022-01-01",
    end_date="2025-12-31",
    enforce_source="YahooFinance",
)

toolkit.models.get_cash_runway()
```

Which returns:

|      |                                 |        2022 |        2023 |        2024 |        2025 |
|:-----|:--------------------------------|------------:|------------:|------------:|------------:|
| BYND | Cash and Short Term Investments | 3.09922e+08 | 1.90505e+08 | 1.31913e+08 | 2.0389e+08  |
| BYND | Monthly Cash Burn               | 2.6687e+07  | 8.98542e+06 | 8.23442e+06 | 1.20776e+07 |
| BYND | Cash Runway                     |     11.6132 |     21.2016 |     16.0197 |     16.8817 |
| RIVN | Cash and Short Term Investments | 1.1568e+10  | 9.368e+09   | 7.7e+09     | 6.082e+09   |
| RIVN | Monthly Cash Burn               | 4.21e+08    | 4.055e+08   | 1.43e+08    | 6.49167e+07 |
| RIVN | Cash Runway                     |     27.4774 |     23.1023 |     53.8462 |     93.6893 |

---

## get_dupont_analysis
Perform a Dupont analysis to breakdown the return on equity (ROE) into its components.

The DuPont decomposition writes the return on equity (ROE) as a product of ratios that each stand for one driver. The return on equity says how much a company earns on the capital of its shareholders, but not how it earns it; the decomposition, named after the DuPont Corporation, traces a change in the return to the margin, the use of the assets or the leverage behind it.

The value of the decomposition is in comparing the factors with peers and over time: two companies can earn the same return on equity, one through its asset turnover and the other through its margin or its leverage. Soliman (2008) found that the components carry information about future profitability that the return on equity alone does not.

The DuPont Analysis splits the return on equity into three factors: the Net Profit Margin (profitability), the Asset Turnover (efficiency) and the Equity Multiplier (leverage).

The formula for the DuPont Analysis multiplies the share of revenue kept as net income, the revenue earned per unit of assets and the assets financed per unit of equity, with the Total Assets and the Total Shareholder Equity averaged over the period:

$$
\text{Net Profit Margin} = \frac{\text{Net Income}}{\text{Revenue}}
$$

$$
\text{Asset Turnover} = \frac{\text{Revenue}}{\text{Average Total Assets}}
$$

$$
\text{Equity Multiplier} = \frac{\text{Average Total Assets}}{\text{Average Total Shareholder Equity}}
$$

$$
\text{ROE} = \text{Net Profit Margin} \cdot \text{Asset Turnover} \cdot \text{Equity Multiplier}
$$

A rising return on equity driven only by the Equity Multiplier, for example through share buybacks that shrink the equity, comes from leverage rather than from the margin or the turnover, and with negative equity the decomposition stops being meaningful.

The Extended DuPont Analysis splits the Net Profit Margin of the three-factor analysis further into the Tax Burden, the Interest Burden and the Operating Profit Margin, so that the effect of taxation, of financing costs and of operating performance on the return on equity can be read separately.

The formula for the Extended DuPont Analysis multiplies five factors: the share of operating income left after interest, the share of pre-tax income left after tax, the operating income per unit of revenue, the revenue earned per unit of assets and the assets financed per unit of equity, with the Total Assets and the Total Shareholder Equity averaged over the period:

$$
\text{Interest Burden Ratio} = \frac{\text{Income Before Tax}}{\text{Operating Income}}
$$

$$
\text{Tax Burden Ratio} = \frac{\text{Net Income}}{\text{Income Before Tax}}
$$

$$
\text{Operating Profit Margin} = \frac{\text{Operating Income}}{\text{Revenue}}
$$

$$
\text{Asset Turnover} = \frac{\text{Revenue}}{\text{Average Total Assets}}
$$

$$
\text{Equity Multiplier} = \frac{\text{Average Total Assets}}{\text{Average Total Shareholder Equity}}
$$

$$
\text{ROE} = \text{Interest Burden Ratio} \cdot \text{Tax Burden Ratio} \cdot \text{Operating Profit Margin} \cdot \text{Asset Turnover} \cdot \text{Equity Multiplier}
$$

An Interest Burden Ratio of 1 means no net interest expense, and it falls as interest costs rise; the Tax Burden Ratio is one minus the effective tax rate. The first three factors multiply back to the Net Profit Margin, so both analyses give the same return on equity. As with the three-factor analysis, a return on equity that rises through the Equity Multiplier alone comes from leverage, and with negative equity the decomposition stops being meaningful.

**Also known as:**

- DuPont Analysis: DuPont, three-factor DuPont, ROE decomposition, ROE breakdown, DuPont identity
- Extended DuPont Analysis: five-factor DuPont, five-step DuPont, extended ROE decomposition

**References:**

- paper | DuPont Analysis, Extended DuPont Analysis: CFA Institute (2020). "International Financial Statement Analysis." 4th edition, Wiley, chapter "Financial Analysis Techniques".
- paper | DuPont Analysis, Extended DuPont Analysis: Soliman, M.T. (2008). "The Use of DuPont Analysis by Market Participants." The Accounting Review, 83(3), 823-853.

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum flows (income statement items)
over, with the Total Assets and Total Shareholder Equity averaged over the trailing + 1
period ends that open and close those periods, so trailing=1 equals the default average
of the opening and closing balance. E.g. 4 with quarterly data gives the trailing twelve
months (TTM). The window counts calendar periods, so a period without a report makes it
NaN. Defaults to None.
- <u>method (str, optional):</u> Options are: "standard" (DuPont Analysis, the three-factor decomposition),
"extended" (Extended DuPont Analysis, the five-factor decomposition). Defaults to "standard".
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

pd.DataFrame: DataFrame containing Dupont analysis results, including Net Profit Margin, Asset
Turnover, Equity Multiplier, and the calculated ROE values. In
the extended analysis the Interest Burden Ratio, Tax Burden Ratio and Operating
Profit Margin take the place of the Net Profit Margin.

**Notes:**

- The Net Profit Margin is the ratio of Net Income to Total Revenue, indicating the percentage
of revenue that translates into profit.
- The Interest Burden Ratio (Income Before Tax / Operating Income) measures how much of
operating profit survives the cost of debt financing. It equals 1 for a company with no
net interest expense and falls as interest costs rise.
- The Tax Burden Ratio (Net Income / Income Before Tax) measures how much of pre-tax
profit survives taxation, i.e. it equals ($$1 - \text{Effective Tax Rate}$$).
- The Operating Profit Margin measures operating performance before financing and tax
effects.
- Asset Turnover measures the efficiency of a company's use of its assets to generate sales
revenue.
- The Equity Multiplier measures financial leverage, the use of debt to finance a company's
operations, which can amplify returns as well as risks.
- The equity is the Total Shareholder Equity, which excludes minority interests, as the
Net Income is the income attributable to the shareholders; this is the Return on Equity
of the Ratios module.
- Multiplying the Interest Burden Ratio, Tax Burden Ratio and Operating Profit Margin back
together reproduces the Net Profit Margin, so both decompositions resolve to the same ROE.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GOOGL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_dupont_analysis()
```

Which returns:

|                   |   2021 |   2022 |   2023 |   2024 |   2025 |
|:------------------|-------:|-------:|-------:|-------:|-------:|
| Net Profit Margin | 0.2951 | 0.212  | 0.2401 | 0.286  | 0.3281 |
| Asset Turnover    | 0.759  | 0.7807 | 0.8009 | 0.821  | 0.7706 |
| Equity Multiplier | 1.4317 | 1.4269 | 1.4228 | 1.4013 | 1.4122 |
| Return on Equity  | 0.3207 | 0.2362 | 0.2736 | 0.3291 | 0.357  |

---

## get_nissim_penman_decomposition
Perform the Nissim and Penman (2001) decomposition of the return on common equity (ROCE) into the return on the operations and the effect of how they are financed.

The Nissim and Penman (2001) decomposition splits the return on common equity (ROCE) into the return the operations earn and the effect of how they are financed. Where the DuPont analyses split the return on equity into margins, turnover and an equity multiplier that mixes operating and financing liabilities, Nissim and Penman separate the operating activities from the financing activities.

The return on common equity then becomes the return on net operating assets (RNOA) plus a leverage effect: the financial leverage (FLEV) times the spread between the RNOA and the net borrowing cost (NBC). Borrowing raises the return on equity only while the operations earn more than the debt costs, and a company with net financial assets (negative FLEV) has a return on equity below its RNOA when its financial assets earn less than its operations.

The formula for the Nissim and Penman decomposition is as follows:

$$
\text{Net Financial Expense} = (\text{Interest Expense} - \text{Interest Income}) \cdot (1 - \text{Effective Tax Rate})
$$

$$
\text{Operating Income} = \text{Net Income} + \text{Net Financial Expense}
$$

$$
\text{Net Financial Obligations} = \text{Total Debt} + \text{Preferred Stock} - \text{Cash and Short Term Investments} - \text{Long Term Investments}
$$

$$
\text{Common Equity} = \text{Total Shareholder Equity} - \text{Preferred Stock}
$$

$$
\text{Net Operating Assets} = \text{Net Financial Obligations} + \text{Common Equity}
$$

$$
\text{RNOA} = \frac{\text{Operating Income}}{\text{Average Net Operating Assets}}
$$

$$
\text{NBC} = \frac{\text{Net Financial Expense}}{\text{Average Net Financial Obligations}}
$$

$$
\text{Spread} = \text{RNOA} - \text{NBC}
$$

$$
\text{FLEV} = \frac{\text{Average Net Financial Obligations}}{\text{Average Common Equity}}
$$

$$
\text{Leverage Effect} = \text{FLEV} \cdot \text{Spread}
$$

$$
\text{ROCE} = \text{RNOA} + \text{Leverage Effect}
$$

Where RNOA is the Return on Net Operating Assets, NBC the Net Borrowing Cost, FLEV the Financial Leverage and ROCE the Return on Common Equity.

The return on net operating assets is in turn the product of the margin and the turnover of the operations, with PM the Operating Profit Margin and ATO the Net Operating Asset Turnover. Soliman (2008) finds that the changes in the two predict future changes in the RNOA and stock returns that analysts and investors only partly anticipate.

The formula for the margin and the turnover is as follows:

$$
\text{PM} = \frac{\text{Operating Income}}{\text{Revenue}}
$$

$$
\text{ATO} = \frac{\text{Revenue}}{\text{Average Net Operating Assets}}
$$

$$
\text{RNOA} = \text{PM} \cdot \text{ATO}
$$

The balance sheet is split into operating and financial items:

- Financial assets: the cash and cash equivalents, the short term investments and the long term investments. Nissim and Penman treat the marketable securities as financial; the long term investments of the statements are mostly those securities (Apple's long term marketable securities), but also hold equity method stakes (Coca-Cola's bottlers), which Nissim and Penman count as operating and which are financial here.
- Financial obligations: the Total Debt, which holds the short and long term debt and the lease obligations (capital leases are debt in Nissim and Penman), and the preferred stock, which Nissim and Penman treat as a financial claim.
- Common equity: the Total Shareholder Equity minus the preferred stock.
- Operating: everything else, so the net operating assets are the net financial obligations plus the common equity (the operating assets minus the operating liabilities and the minority interest).

A positive leverage effect means the borrowing added to the return on common equity, which holds only while the RNOA stays above the net borrowing cost. A negative FLEV, from net financial assets, makes the leverage effect a drag whenever the RNOA is above that cost, that is, whenever those assets earn less than the operations. The margin and turnover split shows which part of the RNOA moved: the margin shows what the operations keep from each unit of revenue, and the turnover how much revenue each unit of net operating assets generates.

**Also known as:** Nissim-Penman decomposition, ROCE decomposition, advanced DuPont analysis.

**References:**

- paper | Nissim, D. and Penman, S.H. (2001). "Ratio Analysis and Equity Valuation: From Research to Practice." Review of Accounting Studies, 6(1), 109-154.
- paper | Soliman, M.T. (2008). "The Use of DuPont Analysis by Market Participants." The Accounting Review, 83(3), 823-853.

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum the income statement items
over, with the balance sheet items averaged over the trailing + 1 period ends that
open and close those periods, as in the Ratios module. E.g. 4 with quarterly data
gives the trailing twelve months (TTM). The window counts calendar periods, so a
period without a report makes it NaN. Defaults to None, which uses single-period
flows over the average of the opening and closing balance.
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

pd.DataFrame: DataFrame containing the Operating Profit Margin and Net Operating Asset
Turnover, whose product is the Return on Net Operating Assets, the Net Borrowing
Cost, the Spread, the Financial Leverage, the Leverage Effect and the Return on Common
Equity per ticker and period.

**Notes:**

- The changes in the margin and the turnover that Soliman (2008) studies are the result
with growth or a "diff" transform.
- The Return on Common Equity equals Net Income / Average Common Equity exactly, as the
net operating assets are the net financial obligations plus the common equity and the
operating income the net income plus the net financial expense. It differs from the
Return on Equity of the Ratios module only by the preferred stock, which that ratio
keeps in the equity.
- Nissim and Penman add the minority interest to the net operating assets and its share
of the income to the operating income, and multiply the decomposition by a minority
sharing ratio. The statements give no minority share of the income, so the minority
interest is deducted from the net operating assets instead: the operating income and
the net operating assets are both the share of the parent's shareholders, and the
decomposition adds up without a sharing ratio.
- Nissim and Penman use the comprehensive income to common shareholders; the net
income here leaves out the other comprehensive income (such as currency translation
differences). The net financial expense is taxed at the effective tax rate (bounded to
[0, 1], 0 for a pre-tax loss) instead of the marginal statutory rate, and holds no
preferred dividends, which the statements do not report.
- Missing data is treated in two ways. A short or long term investment, preferred
stock or interest income that is not reported is absent and counts as zero (a company
with debt but no interest income is normal). A period with neither an interest
expense nor an interest income (both missing or zero, as in Apple's statements from
fiscal 2024) has an unknown net financial expense rather than a zero one, so the
Return on Net Operating Assets, the Net Borrowing Cost, the Spread, the Leverage
Effect and the Return on Common Equity are NaN for that period (and every trailing
window that holds it); the Financial Leverage remains.
- The Return on Net Operating Assets, the Net Borrowing Cost and the Financial Leverage
are also available as `Toolkit.ratios.get_return_on_net_operating_assets`,
the net borrowing cost and the financial leverage.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_nissim_penman_decomposition()
```

Which returns:

|                                |   2021 |   2022 |   2023 |   2024 |   2025 |
|:-------------------------------|-------:|-------:|-------:|-------:|-------:|
| Operating Profit Margin        | 0.2797 | 0.2301 | 0.2454 | 0.2374 | 0.2883 |
| Net Operating Asset Turnover   | 1.1118 | 1.2146 | 1.303  | 1.2954 | 1.169  |
| Return on Net Operating Assets | 0.311  | 0.2795 | 0.3197 | 0.3076 | 0.337  |
| Net Borrowing Cost             | 0.0765 | 0.0299 | 0.0508 | 0.0497 | 0.057  |
| Spread                         | 0.2345 | 0.2496 | 0.2689 | 0.2579 | 0.28   |
| Financial Leverage             | 0.644  | 0.5033 | 0.4032 | 0.4304 | 0.4383 |
| Leverage Effect                | 0.151  | 0.1256 | 0.1085 | 0.111  | 0.1227 |
| Return on Common Equity        | 0.462  | 0.4051 | 0.4282 | 0.4186 | 0.4597 |

---

## get_return_decomposition
The Return Decomposition splits the share price return over a window into the growth of the Earnings per Share and the change of the Price-to-Earnings ratio.

The return decomposition separates the two sources of a share's price return over a window: the growth of its Earnings per Share and the change of the multiple investors pay for those earnings, the Price-to-Earnings ratio. Adding the dividends paid over the window gives the total return.

Since the share price equals the Earnings per Share times the P/E ratio, the price relative over a window is the product of the earnings relative and the multiple relative, which is the earnings and valuation split of equity returns used in return attribution (e.g. Bogle, "Common Sense on Mutual Funds").

The formula for the return decomposition is as follows:

$$
1 + \text{Price Return} = (1 + \text{EPS Growth}) \cdot (1 + \text{PE Change})
$$

$$
\text{EPS Growth} = \frac{\text{EPS}}{\text{EPS}_{t-k}} - 1
$$

$$
\text{PE Change} = \frac{\frac{\text{Price}}{\text{EPS}}}{\frac{\text{Price}_{t-k}}{\text{EPS}_{t-k}}} - 1
$$

$$
\text{Window Dividends} = \sum_{j=0}^{k - 1} \text{Dividends per Share}_{t-j}
$$

$$
\text{Dividend Return} = \frac{\text{Window Dividends}}{\text{Price}_{t-k}}
$$

$$
\text{Total Return} = \text{Price Return} + \text{Dividend Return}
$$

Where the window spans k periods, so Price(t-k) and EPS(t-k) are those at its start, PE Change is the change of the P/E ratio and Window Dividends the Dividends per Share paid over the window.

In logarithmic form the parts are log returns that add up.

The formula for the logarithmic form is as follows:

$$
\ln\left(1 + \text{Total Return}\right) = \ln\left(1 + \text{EPS Growth}\right) + \ln\left(1 + \text{PE Change}\right) + \ln\left(1 + \frac{\text{Window Dividends}}{\text{Price}}\right)
$$

A share can rise because the company earned more or because investors paid more for the same earnings: a share whose earnings beat expectations but whose price fell because its multiple contracted is the case the split is for. Read the EPS growth and the P/E change together, since the price return is their product and a large gain in one can be cancelled by a fall in the other. The dividend return is added on top, so the total return can be positive when the price return is slightly negative.

**Also known as:** earnings and multiple decomposition, P/E expansion and contraction, multiple expansion, return attribution by earnings growth and re-rating.

**References:**

- paper | Bogle, J.C. (1999). "Common Sense on Mutual Funds: New Imperatives for the Intelligent Investor." Wiley.

**Args:**

- <u>lag (int &#124; None, optional):</u> The number of periods the window spans. Defaults to None,
which compares each period with the same period a year earlier: 1 with annual
data and 4 with quarterly data.
- <u>diluted (bool, optional):</u> Whether to use the diluted Earnings per Share. Defaults to
True.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum the Net Income over
(and average the shares over). The window counts calendar periods, so a period
without a report makes it NaN. Defaults to None, which uses the trailing twelve
months (4 quarters) with quarterly data and single years with annual data, as
the P/E ratio does.
- <u>logarithmic (bool, optional):</u> Whether to return log returns, which add up, instead of
simple returns, which multiply. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit (4 unless set otherwise).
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

pd.DataFrame: The Price Return, EPS Growth, P/E Change, Dividend Return and Total
Return per ticker (rows) and period (columns), as decimals.

**Notes:**

- The window of k periods is the lag.
- The share price is the traded Close (adjusted for splits, not for dividends) at the end
of each fiscal period, and the Earnings per Share is the Net Income over the weighted
average (diluted) shares, as in `ratios.get_earnings_per_share`.
- The P/E ratio has no meaning when the earnings are zero or negative, so the EPS Growth
and P/E Change are NaN when the Earnings per Share at either end of the window is not
positive. The Price Return, Dividend Return and Total Return remain; the growth of the
earnings themselves is the growth of `ratios.get_earnings_per_share`.
- Dividends are added as paid, without reinvestment, so the Total Return differs slightly
from a return on the dividend-adjusted price.
- The price is the close on the last trading day of each fiscal period (the filing day
with `point_in_time`), the date the earnings reported for it run up to, and the dividends
are those paid between two such days. The calendar period's close and dividends are
used where the daily prices do not reach those days.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AMD", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_return_decomposition()
```

Which returns:

|      |                 |    2022 |    2023 |    2024 |    2025 |
|:-----|:----------------|--------:|--------:|--------:|--------:|
| AMD  | Price Return    | -0.5568 |  1.2759 | -0.1507 |  0.7173 |
| AMD  | EPS Growth      | -0.6734 | -0.3745 |  0.9075 |  1.6433 |
| AMD  | P/E Change      |  0.3571 |  2.6387 | -0.5548 | -0.3503 |
| AMD  | Dividend Return |  0      |  0      |  0      |  0      |
| AMD  | Total Return    | -0.5568 |  1.2759 | -0.1507 |  0.7173 |
| MSFT | Price Return    | -0.0519 |  0.3259 |  0.3125 |  0.1129 |
| MSFT | EPS Growth      |  0.1979 |  0.0039 |  0.2185 |  0.156  |
| MSFT | P/E Change      | -0.2085 |  0.3208 |  0.0771 | -0.0373 |
| MSFT | Dividend Return |  0.0089 |  0.0104 |  0.0086 |  0.0072 |
| MSFT | Total Return    | -0.043  |  0.3363 |  0.3211 |  0.1201 |

---

## get_sustainable_growth_rate
The Sustainable Growth Rate (SGR) is the maximum rate at which a company can grow its revenue without new equity or more leverage.

The sustainable growth rate (SGR) is the fastest a company can grow its revenue without issuing new equity or raising its leverage. Higgins (1977) introduced it to answer the question management faces when growth outruns the cash: how much growth can the company afford with its current profitability, payout and financial policy? The retained earnings add to the equity, the debt grows in step to keep the ratio of debt to equity the same, and the assets those two fund carry the extra revenue, so the equity grows by the return on equity times the share of the profit that is retained.

The formula for the sustainable growth rate is as follows:

$$
\text{Return on Equity} = \frac{\text{Net Income}}{\text{Beginning Total Shareholder Equity}}
$$

$$
\text{Retention Ratio} = 1 - \text{Dividend Payout Ratio}
$$

$$
\text{SGR} = \text{Return on Equity} \cdot \text{Retention Ratio}
$$

Where Net Income is the bottom line of the income statement, Beginning Total Shareholder Equity the Total Shareholder Equity of the balance sheet at the beginning of the period (the end of the previous one), Dividend Payout Ratio the dividends paid of the cash flow statement (as a positive amount) over the Net Income and Retention Ratio the share of the Net Income that is kept. The flows cover one period, or the sum of the trailing periods when a trailing window is given, and the result is a decimal (0.05 is 5%) per period of those flows.

Higgins (1977) reads the rate against the actual growth: a company that grows faster than its sustainable growth rate has to raise its profitability, retain more, borrow more or issue shares, and one that grows slower builds up cash it can pay out or invest. Splitting the return on equity into margin, asset turnover and leverage (the DuPont analysis) shows which of these levers drives the rate. Compare it with the company's actual revenue growth, its own history and its internal growth rate, which leaves out the extra debt and is lower for a company that borrows.

The SGR assumes the company keeps its leverage and pays out only through dividends. Companies that return cash mainly through share buybacks have a low payout ratio on paper and a return on equity inflated by a shrinking equity base, so their SGR overstates what they can fund internally. A company with negative equity has no meaningful return on equity, and in a loss year the payout ratio turns negative and the rate says nothing. One-off gains and losses in the net income move the rate for a single year, and goodwill impairments (IAS 36) shrink the equity and lift the return on equity of the following years without any change in the business. A rate that holds only while the leverage holds is no guide for a company that is deleveraging or near its borrowing limits.

**Also known as:** SGR, self-sustainable growth rate.

**References:**

- paper | Higgins, R.C. (1977). "How Much Growth Can a Firm Afford?" Financial Management, 6(3), 7-16. [https://doi.org/10.2307/3665251](https://doi.org/10.2307/3665251){:target="_blank"}
- paper | [IFRS Foundation, IAS 36 Impairment of Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-36-impairment-of-assets/){:target="_blank"}

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window counts
calendar periods, so a period without a report makes it NaN. Defaults to None.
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

pd.DataFrame: DataFrame containing the Sustainable Growth Rate.

**Notes:**

- Growing faster than the SGR without external financing requires either
improving profitability, reducing the dividend payout, or increasing leverage.
- Following Higgins ("Analysis for Financial Management"), the Return on Equity is measured
on the equity at the beginning of the period (the previous period's closing balance, or that of
`trailing` periods back with `trailing` set): the retained earnings then grow that equity by
exactly the SGR. The two forms are equal under the model's assumption that equity grows only
through retained earnings: with that assumption the SGR equals ROE * b / (1 - ROE * b) with the
Return on Equity measured on the ending equity. Share issuance, buybacks and other changes in
equity break the equality.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NKE", "LULU", "DECK"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_sustainable_growth_rate()
```

Which returns:

|      |   2021 |   2022 |   2023 |   2024 |
|:-----|-------:|-------:|-------:|-------:|
| DECK | 0.3129 | 0.3359 | 0.4302 | 0.4584 |
| LULU | 0.3812 | 0.312  | 0.4923 | 0.4288 |
| NKE  | 0.3297 | 0.2001 | 0.2521 | 0.0637 |

---

## get_internal_growth_rate
The Internal Growth Rate (IGR) is the maximum rate at which a company can grow its revenue using only its retained earnings.

The internal growth rate (IGR) is the fastest a company can grow its revenue using only its retained earnings, without raising any external financing, neither debt nor equity. It answers a planning question: how much growth can the business fund from its own profits, and from which growth rate on does it need lenders or shareholders? The model behind it assumes that the assets grow in step with the revenue and that the profit margin and the payout ratio stay as they are, so the retained earnings are the only source of the new assets (Ross, Westerfield and Jordan, 2022).

The formula for the internal growth rate is as follows:

$$
\text{Return on Assets} = \frac{\text{Net Income}}{\text{Ending Total Assets}}
$$

$$
\text{Retention Ratio} = 1 - \text{Dividend Payout Ratio}
$$

$$
\text{IGR} = \frac{\text{Return on Assets} \cdot \text{Retention Ratio}}{1 - (\text{Return on Assets} \cdot \text{Retention Ratio})}
$$

Where Net Income is the bottom line of the income statement, Ending Total Assets the Total Assets of the balance sheet at the end of the period, Dividend Payout Ratio the dividends paid of the cash flow statement (as a positive amount) over the Net Income and Retention Ratio the share of the Net Income that is kept. The flows cover one period, or the sum of the trailing periods when a trailing window is given, and the result is a decimal (0.05 is 5%) per period of those flows.

A company that grows its revenue faster than its internal growth rate has to borrow, issue shares or stretch its suppliers to fund the extra assets, while one growing slower builds up cash or pays down debt. The rate rises with the return on assets and with the share of the profit that is retained, so a profitable company that pays no dividend has the highest one. Compare it with the company's actual revenue growth and with its sustainable growth rate, which also lets the debt grow in step with the equity and is therefore higher for a company with debt.

The payout ratio counts only dividends, so a company that returns its cash through share buybacks looks as if it retains everything and gets an internal growth rate it cannot fund while it keeps buying back shares. A loss makes the return on assets negative and the payout ratio meaningless, so the rate says nothing in a loss year. The return on assets is measured on all the assets, including those funded by suppliers and other non-interest-bearing liabilities, which grow with the revenue on their own; for companies whose payables fund much of their assets the model therefore understates the growth they can fund without new capital. A one-off gain in the net income lifts the rate for one year without any change in the funding capacity of the business.

**Also known as:** IGR.

**References:**

- paper | Ross, S.A., Westerfield, R.W. and Jordan, B.D. (2022). "Fundamentals of Corporate Finance." McGraw-Hill, 13th edition, chapter 4 (Long-Term Financial Planning and Growth).

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window counts
calendar periods, so a period without a report makes it NaN. Defaults to None.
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

pd.DataFrame: DataFrame containing the Internal Growth Rate.

**Notes:**

- The IGR is more conservative than the Sustainable Growth Rate (SGR) since it assumes
no additional debt is raised to fund growth, whereas the SGR assumes the company
maintains its current level of financial leverage.
- The Return on Assets is measured on the Total Assets at the end of the period, as in
Ross, Westerfield and Jaffe ("Corporate Finance"). Under the model's assumption that assets
grow only through retained earnings, the formula equals the Return on Assets on the beginning
Total Assets times the Retention Ratio, the growth the retained earnings add to the beginning
assets, consistent with the beginning-equity definition of the Sustainable Growth Rate. Assets
funded otherwise (new debt, equity or payables) break the equality.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["ADBE", "INTU", "ADSK"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_internal_growth_rate()
```

Which returns:

|      |   2021 |   2022 |   2023 |   2024 |     2025 |
|:-----|-------:|-------:|-------:|-------:|---------:|
| ADBE | 0.2151 | 0.2122 | 0.2229 | 0.2254 |   0.3188 |
| ADSK | 0.0613 | 0.0955 | 0.1006 | 0.1144 |          |
| INTU | 0.1004 | 0.0489 | 0.0569 | 0.0639 |   0.0782 |

---

## get_fundamental_growth_rate
Calculate Damodaran's fundamental growth rate of operating income.

Damodaran's fundamental growth rate is the growth in operating income that a company's reinvestment produces at its return on capital. It comes with the reinvestment rate and the sales-to-capital ratio it is built from.

Where the sustainable growth rate grows the equity with the retained net income, the fundamental growth rate grows the operating income with the capital reinvested in the operations. It is the growth a discounted cash flow valuation of the firm assumes.

The formula for the fundamental growth rate is as follows:

$$
\text{NOPAT} = \text{EBIT} \cdot (1 - \text{Tax Rate})
$$

$$
\text{Net Capital Expenditure} = \text{Capital Expenditure} - \text{Depreciation and Amortization}
$$

$$
\text{Reinvestment} = \text{Net Capital Expenditure} + \text{Change in Working Capital}
$$

$$
\text{Reinvestment Rate} = \frac{\text{Reinvestment}}{\text{NOPAT}}
$$

$$
\text{Invested Capital} = \text{Total Equity} + \text{Total Debt} - \text{Cash and Short Term Investments}
$$

$$
\text{Return on Invested Capital} = \frac{\text{NOPAT}}{\text{Beginning Invested Capital}}
$$

$$
\text{Fundamental Growth Rate} = \text{Reinvestment Rate} \cdot \text{Return on Invested Capital}
$$

$$
\text{Sales to Capital} = \frac{\text{Revenue}}{\text{Beginning Invested Capital}}
$$

Where Beginning Invested Capital is the Invested Capital at the beginning of the period.

The reinvestment is NOPAT minus the free cash flow to the firm, so a company that reinvests less than its depreciation has a negative reinvestment rate and a negative fundamental growth. The sales-to-capital ratio links revenue growth to the reinvestment it needs: Reinvestment = Change in Revenue / Sales to Capital.

**Also known as:** Damodaran reinvestment rate, fundamental growth, expected growth in EBIT, reinvestment rate times return on capital, sales to capital ratio, sales to invested capital.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 11 (Estimating Growth) and chapter 12 (Closure in Valuation).

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum the flows over, with the
invested capital taken `trailing` periods back. The window counts calendar periods, so
a period without a report makes it NaN. Defaults to None, which is 4 on quarterly data
(a trailing twelve months against the capital a year earlier) and single years on
yearly data.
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

pd.DataFrame: Per ticker the NOPAT, Net Capital Expenditure, Change in Working Capital,
Reinvestment, Reinvestment Rate, Invested Capital (at the beginning of the period), Return
on Invested Capital, Fundamental Growth Rate and Sales to Capital, rates as decimals.

**Notes:**

- The reinvestment is NOPAT minus the free cash flow to firm.
- The tax rate is the effective tax rate kept within 0 and 1 (0 without a pre-tax profit), as
in the economic value added, and EBIT the reported Operating Income.
- The Capital Expenditure is the purchase of property, plant and equipment of the cash flow
statement; Damodaran also counts acquisitions, which are lumpy and left out here. The Change
in Working Capital is that of the cash flow statement (an increase is positive here), the
non-cash working capital Damodaran uses.
- The Invested Capital is Damodaran's: the book value of equity and debt net of cash, at the
beginning of the period, as the return on capital measures the income on the capital already
in place. A non-positive invested capital leaves the return and the ratio NaN, and a
non-positive NOPAT the reinvestment rate.
- This is a different measure from the retention ratio of the Ratios module
(the retention ratio, 1 minus the dividend payout), the equity counterpart that the
sustainable growth rate multiplies with the return on equity.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["MSFT", "GOOGL", "META"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_fundamental_growth_rate().loc["MSFT"]
```

Which returns:

|                                  |       2021 |         2022 |        2023 |         2024 |        2025 |
|:---------------------------------|-----------:|-------------:|------------:|-------------:|------------:|
| Net Operating Profit After Taxes | 6.0249e+10 |  7.24487e+10 | 7.17226e+10 |  8.94819e+10 | 1.05869e+11 |
| Net Capital Expenditure          | 8.936e+09  |  9.426e+09   | 1.4246e+10  |  2.219e+10   | 3.0398e+10  |
| Change in Working Capital        | 9.36e+08   | -4.46e+08    | 2.388e+09   | -1.824e+09   | 5.35e+09    |
| Reinvestment                     | 9.872e+09  |  8.98e+09    | 1.6634e+10  |  2.0366e+10  | 3.5748e+10  |
| Reinvestment Rate                | 0.1639     |  0.1239      | 0.2319      |  0.2276      | 0.3377      |
| Invested Capital                 | 6.3887e+10 |  9.401e+10   | 1.40193e+11 |  1.74408e+11 | 2.90798e+11 |
| Return on Invested Capital       | 0.9431     |  0.7706      | 0.5116      |  0.5131      | 0.3641      |
| Fundamental Growth Rate          | 0.1545     |  0.0955      | 0.1187      |  0.1168      | 0.1229      |
| Sales to Capital                 | 2.631      |  2.109       | 1.5116      |  1.4055      | 0.9688      |

---

## get_rule_of_40
Calculate the Rule of 40 score: the revenue growth plus the profit margin, the measure of software and other subscription companies that trade growth against profitability.

The Rule of 40 is a rule of thumb for software and other subscription companies, which trade growth against profitability: their revenue growth plus their profit margin should reach 40% (0.40) or more. A company growing 30% a year should keep a margin of at least 10%, one that grows 10% a margin of 30%. It answers the question an investor or a board asks of a company that spends heavily to grow: is the growth worth the losses, or is a slow grower profitable enough to make up for it?

The rule comes from venture capital practice rather than research. Feld (2015) wrote it down after hearing it from a late-stage investor, as a test for software companies at scale (he assumes revenue of at least 50 million dollars), with the year-over-year growth of the recurring revenue as the growth and the EBITDA margin as his preferred profit measure, checked against the operating, net and free cash flow margins. It has no academic source, and the 40% is a convention, not an estimated threshold.

The formula for the Rule of 40 is as follows:

$$
\text{Revenue Growth} = \frac{\text{Revenue}}{\text{Revenue}_{t-1}} - 1
$$

$$
\text{Free Cash Flow Margin} = \frac{\text{Free Cash Flow}}{\text{Revenue}}
$$

$$
\text{EBITDA Margin} = \frac{\text{EBITDA}}{\text{Revenue}}
$$

$$
\text{Score} = \text{Revenue Growth} + \text{Free Cash Flow Margin}
$$

$$
\text{Score} = \text{Revenue Growth} + \text{EBITDA Margin}
$$

Where Revenue is that of the income statement over a year (the trailing four quarters on quarterly data), Revenue(t-1) the revenue a year earlier, Free Cash Flow the Operating Cash Flow minus the Capital Expenditure of the cash flow statement, EBITDA the earnings before interest, taxes, depreciation and amortization of the income statement; the Score adds either the Free Cash Flow Margin or the EBITDA Margin to the growth. Every part is a decimal, so the rule is met from a score of 0.40.

A score above 0.40 says the company balances growth and profitability as the rule asks; how far above or below matters more than the crossing, and so does the mix: a score of 0.40 from 40% growth and no margin depends on the growth lasting, one from 10% growth and a 30% margin does not. Compare the score with the company's own history, to see whether it keeps its balance as it grows, and with peers that report the same way, and look at the revenue growth and the margin of the components separately.

The two margins tell different stories. The EBITDA margin leaves out the capital expenditure, the interest and the development costs a company capitalizes under IAS 38, so it flatters companies that invest heavily or capitalize their software development. The free cash flow margin includes the cash collected in advance on annual subscriptions, which lifts it while the billings grow, and leaves out the share-based compensation, an expense under IFRS 2 but not a cash outflow; the free cash flow margin of a company that pays its staff largely in shares overstates its profitability. Revenue growth from acquisitions counts as growth here, and so does a change in revenue recognition. Outside software and subscription businesses, with their high gross margins and recurring revenue, the rule has no basis.

**Also known as:** Rule of 40, 40% rule, growth plus margin, SaaS rule of 40.

**References:**

- paper | Feld, B. (2015). "The Rule of 40% For a Healthy SaaS Company." Feld Thoughts ([https://feld.com/archives/2015/02/rule-40-healthy-saas-company/](https://feld.com/archives/2015/02/rule-40-healthy-saas-company/){:target="_blank"}).
- paper | [IFRS Foundation, IAS 38 Intangible Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-38-intangible-assets/){:target="_blank"}
- paper | [IFRS Foundation, IFRS 2 Share-based Payment](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-2-share-based-payment/){:target="_blank"}

**Args:**

- <u>margin (str, optional):</u> The margin to add. Options are: "free_cash_flow" (Free Cash Flow / Revenue),
"ebitda" (EBITDA / Revenue). Defaults to "free_cash_flow".
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum the revenue and cash flows
over. The window counts calendar periods, so a period without a report makes it NaN.
Defaults to None, which is 4 on quarterly data (a trailing twelve months, its growth
against the trailing twelve months a year earlier) and single years on yearly data.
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

pd.DataFrame: Per ticker the Revenue Growth, the margin (Free Cash Flow Margin or EBITDA
Margin) and the Rule of 40 Score, as decimals.

**Notes:**

- The margin parameter chooses between the free cash flow margin and the EBITDA margin.
- The revenue growth compares with the same period a year earlier (four quarters back on
quarterly data), so the first year has no score. Growth from a negative or zero revenue is
NaN.
- The Free Cash Flow is that of the cash flow statement (Operating Cash Flow minus Capital
Expenditure).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CRM", "NOW", "ADBE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_rule_of_40().xs("Rule of 40 Score", level=1)
```

Which returns:

|      |   2021 |   2022 |   2023 |   2024 |     2025 |
|:-----|-------:|-------:|-------:|-------:|---------:|
| ADBE | 0.6627 | 0.5354 | 0.4601 | 0.4741 |   0.5198 |
| CRM  | 0.446  | 0.3848 | 0.3843 | 0.4153 |          |
| NOW  | 0.6097 | 0.5287 | 0.5396 | 0.5353 |   0.5535 |

---

## get_sales_efficiency
Calculate the sales efficiency of a listed company: the magic number and the payback period of its selling and marketing expenses.

The magic number is the revenue a company adds, as an amount per year, for every unit it spent on selling and marketing in the period before. The payback period turns it around and takes the cost of delivering that revenue into account: the number of months the gross profit on the added revenue needs to earn the spending back. Together they answer whether a company that spends heavily to grow gets the growth it pays for, which the selling and marketing to revenue ratio does not show.

Both come from the analysis of software companies. O'Driscoll (2010) describes the magic number with subscription revenue and chose it because it needs nothing but reported figures, so it can be compared between listed companies. A subscription starts to show in the revenue after it is sold, which is why the spending is that of the period before.

These are proxies for listed companies. They use the total reported revenue, not the annual recurring revenue or the revenue of new customers, which the financial statements do not hold. The revenue added is therefore net of churn and includes expansion, price increases, one-off sales, acquisitions and currency effects, and the gross margin is that of the whole company, services included. The payback period is not the customer acquisition cost payback a company reports itself, which uses the recurring revenue of new customers and is usually shorter.

The formula for the Sales Efficiency is as follows:

$$
\text{New Revenue} = (\text{Revenue} - \text{Revenue}_{t-1}) \cdot \text{Periods per Year}
$$

$$
\text{Gross Margin} = \frac{\text{Revenue} - \text{Cost of Goods Sold}}{\text{Revenue}}
$$

$$
\text{Magic Number} = \frac{\text{New Revenue}}{\text{Selling and Marketing Expenses}_{t-1}}
$$

$$
\text{Payback Period} = \frac{12 \cdot \text{Selling and Marketing Expenses}_{t-1}}{\text{New Revenue} \cdot \text{Gross Margin}}
$$

Where Revenue, Cost of Goods Sold and Selling and Marketing Expenses are those of the income statement over one period, a year by default (the trailing four quarters on quarterly data), (t-1) is the period before, without overlap, and Periods per Year is 1 for a year and 4 for a quarter. The Payback Period is in months.

O'Driscoll (2010) reads a magic number above 1 as a compelling investment and one below 0.5 as a business model that does not work yet. These are rules of thumb of a venture capital investor for subscription companies, not estimated thresholds. Outside such companies, where revenue does not recur and depends less on selling and marketing, neither measure has a basis.

The published magic number compares two consecutive quarters, which a window of one period gives on quarterly data. It reacts sooner, but four times the change of one quarter also repeats the season: a company with a strong fourth quarter looks efficient in that quarter and wasteful in the next. The default compares whole years, which leaves the season out and, at the end of a fiscal year, equals the figure on yearly data. Published benchmarks are mostly on the quarterly form, with the spending of one quarter before and not that of one year before, so compare those with the figures over a single quarter.

**Also known as:** SaaS magic number, sales and marketing efficiency, CAC payback, customer acquisition cost payback, S&M payback.

**References:**

- paper | O'Driscoll, R. (2010). "Magic Number Math." Scale Venture Partners ([https://www.scalevp.com/blog/magic-number-math](https://www.scalevp.com/blog/magic-number-math){:target="_blank"}).
- paper | Ball, J. "Clouded Judgement", which publishes the gross margin adjusted payback of listed software companies on the quarterly change of revenue ([https://cloudedjudgement.substack.com](https://cloudedjudgement.substack.com){:target="_blank"}).

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum the revenue and expenses over,
each sum compared with the one of as many periods before it. The window counts calendar
periods, so a period without a report makes it NaN. Defaults to None, which is 4 on
quarterly data (a trailing twelve months against the twelve months before) and single
years on yearly data. Use 1 on quarterly data for the change between two quarters.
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

pd.DataFrame: Per ticker the Gross Margin as a decimal, the Magic Number and the Payback
Period in months.

**Notes:**

- Not every company reports Selling and Marketing Expenses separately from General and
Administrative Expenses. The data then gives 0, which is read as not reported: both measures are
NaN, with a warning naming the ticker.
- The Magic Number is negative when the revenue shrinks. The Payback Period is NaN when the revenue
does not grow or the Gross Margin is not positive, as the expenses are then never earned back, and
it becomes very long when the revenue hardly grows.
- The first value needs two windows of data: two years, or eight quarters on quarterly data unless
`trailing` is shorter.
- Related measures: the selling and marketing to revenue ratio
(`Toolkit.ratios.get_selling_and_marketing_ratio`) and the Rule of 40
(`Toolkit.models.get_rule_of_40`).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CRM", "DDOG", "HUBS"],
    start_date="2022-01-01",
    end_date="2025-12-31",
    enforce_source="YahooFinance",
)

toolkit.models.get_sales_efficiency()
```

Which returns:

|      |                |   2022 |    2023 |    2024 |    2025 |
|:-----|:---------------|-------:|--------:|--------:|--------:|
| CRM  | Gross Margin   | 0.7334 |   0.755 |  0.7719 |         |
| CRM  | Magic Number   |        |  0.2591 |  0.2535 |         |
| CRM  | Payback Period |        | 61.3384 |  61.333 |         |
| DDOG | Gross Margin   |  0.793 |  0.8074 |  0.8079 |  0.7996 |
| DDOG | Magic Number   |        |  0.9151 |  0.9124 |  0.9819 |
| DDOG | Payback Period |        | 16.2405 | 16.2781 | 15.2856 |
| HUBS | Gross Margin   | 0.8221 |  0.8441 |  0.8503 |  0.8376 |
| HUBS | Magic Number   |        |  0.4957 |   0.428 |  0.4133 |
| HUBS | Payback Period |        | 28.6773 | 32.9746 | 34.6654 |

---

## get_calculated_billings
Calculate the calculated billings of a company, its revenue plus the change in its deferred revenue: an estimate of what it invoiced its customers.

A company that is paid in advance, such as for a yearly subscription, invoices the full amount at once but recognizes it as revenue over the time it delivers. Until then the amount is deferred revenue, a liability on the balance sheet. The revenue of a period therefore mostly reflects contracts sold earlier, while the billings also hold what was invoiced now for later periods. So they can show that sales speed up or slow down before the revenue does.

The formula for the Calculated Billings is as follows:

$$
\text{Calculated Billings} = \text{Revenue} + \text{Deferred Revenue} - \text{Deferred Revenue}_{t-1}
$$

Where Revenue is that of the income statement over one period, a year by default (the trailing four quarters on quarterly data), Deferred Revenue is the current and the non-current deferred revenue of the balance sheet at the end of that period and (t-1) is the end of the period before, so the start of this one.

Billings above the revenue mean that the deferred revenue grew: more was invoiced than recognized. Billings below it mean that the deferred revenue shrank: part of the revenue was drawn from earlier invoices without new ones to replace them. Their growth rates can be shown next to each other.

The measure is not part of US GAAP or IFRS and companies define it differently. Smartsheet (2024) uses the formula above, while others also deduct the change in unbilled receivables or leave out the deferred revenue that came with an acquisition, neither of which the statements here hold. So the result can differ from the billings a company publishes. It also moves with the timing and the length of the invoices: a customer that goes from paying per year to paying per month lowers the billings without buying less.

**Also known as:** billings, implied billings.

**References:**

- paper | Smartsheet Inc. (2024). Annual report on Form 10-K for the fiscal year ended January 31, 2024, "Calculated billings" ([https://www.sec.gov/Archives/edgar/data/1366561/000136656124000062/smar-20240131.htm](https://www.sec.gov/Archives/edgar/data/1366561/000136656124000062/smar-20240131.htm){:target="_blank"}).

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1. Use 4 on
quarterly data for the growth over a year.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the billings cover: the revenue is summed
over them and the deferred revenue compared with that of as many periods before. The window
counts calendar periods, so a period without a report makes it NaN. Defaults to None, which
is 4 on quarterly data (a trailing twelve months) and single years on yearly data. Use 1 on
quarterly data for the billings of each quarter, which follow the season of the renewals.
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

pd.DataFrame: Per ticker the Revenue, the Deferred Revenue at the end of the period (current and
non-current) and the Calculated Billings.

**Notes:**

- Without any deferred revenue the data gives 0, which is read as not reported: the Deferred Revenue and
the Calculated Billings are NaN, with a warning naming the ticker, and not equal to the revenue.
- Only a total of 0 is read as not reported. When a company states its current deferred revenue in some
periods only, next to a non-current part in all of them, the billings of the first period with both include
the whole current part.
- Deferred revenue that a company only states within its other liabilities is not in the data. For
Apple, for example, only the current part is.
- When the statements are converted to another currency, the balances are converted at the rate at the end
of the period and the revenue at the average rate, so the billings then include the effect of
the exchange rate on the deferred revenue.
- Related measures: the deferred revenue ratio (`Toolkit.ratios.get_deferred_revenue_ratio`) and the sales
efficiency (`Toolkit.models.get_sales_efficiency`).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2023-12-31",
)

toolkit.models.get_calculated_billings()
```

Which returns:

|      |                     |        2021 |        2022 |        2023 |
|:-----|:--------------------|------------:|------------:|------------:|
| AAPL | Revenue             | 3.65817e+11 | 3.94328e+11 | 3.83285e+11 |
| AAPL | Deferred Revenue    |   7.612e+09 |   7.912e+09 |   8.061e+09 |
| AAPL | Calculated Billings | 3.66786e+11 | 3.94628e+11 | 3.83434e+11 |
| MSFT | Revenue             | 1.68088e+11 |  1.9827e+11 | 2.11915e+11 |
| MSFT | Deferred Revenue    |  4.4141e+10 |  4.8408e+10 |  5.3813e+10 |
| MSFT | Calculated Billings | 1.73049e+11 | 2.02537e+11 |  2.1732e+11 |

---

## get_piotroski_score
Calculate the Piotroski Score, a comprehensive financial assessment tool that helps investors and analysts evaluate a company's financial health and fundamental strength.

The Piotroski Score, developed by Joseph Piotroski, rates a company's financial strength on nine fundamental criteria. Each criterion scores 0 or 1 and the score is their sum, so the maximum of 9 indicates the highest financial strength and the minimum of 0 suggests potential financial weaknesses.

Piotroski designed the F-Score to separate winners from losers among value stocks (high book-to-market), where scores of 8 or 9 marked the strongest companies and scores of 0 or 1 the weakest. Because most criteria compare this year with last year, the score measures the direction of change rather than the level of financial strength, and a single strong year after a weak one can score highly.

The nine criteria fall into three groups, each earning a point when the condition holds:

1. Profitability:
   - Return on Assets (ROA) Criteria: a positive net income on the assets at the start of the year.
   - Operating Cash Flow Criteria: a positive cash flow from operations.
   - Change in ROA Criteria: a higher return on assets than a year earlier.
   - Accruals Criteria: an operating cash flow above the net income, so the earnings are backed by cash.
2. Leverage, Liquidity and Source of Funds:
   - Change in Leverage Criteria: a lower ratio of long-term debt to assets than a year earlier.
   - Change in Current Ratio Criteria: a higher current ratio than a year earlier.
   - Number of Shares Criteria: no new common shares issued in the year.
3. Operating Efficiency:
   - Gross Margin Criteria: a higher gross margin than a year earlier.
   - Asset Turnover Ratio Criteria: a higher asset turnover than a year earlier.

Following Piotroski (2000), the Return on Assets (ROA) and the Asset Turnover divide the Net Income and the Revenue by the total assets at the beginning of the period, as does the accruals signal with the Operating Cash Flow, while the Leverage divides the Long Term Debt by the average of the beginning and ending total assets. The Current Ratio is the Total Current Assets over the Total Current Liabilities and the Gross Margin the Revenue less the Cost of Goods Sold, as a share of the Revenue.

The formula for the Piotroski Score is as follows:

$$
\text{Return on Assets Criteria} = 1 \quad \text{if } \text{ROA} > 0
$$

$$
\text{Operating Cashflow Criteria} = 1 \quad \text{if } \text{Operating Cash Flow} > 0
$$

$$
\text{Change in Return on Assets Criteria} = 1 \quad \text{if } \text{ROA} > \text{ROA}_{t-1}
$$

$$
\text{Accruals Criteria} = 1 \quad \text{if } \frac{\text{Operating Cash Flow}}{\text{Beginning Total Assets}} > \text{ROA}
$$

$$
\text{Change in Leverage Criteria} = 1 \quad \text{if } \text{Leverage} < \text{Leverage}_{t-1}
$$

$$
\text{Change in Current Ratio Criteria} = 1 \quad \text{if } \text{Current Ratio} > \text{Current Ratio}_{t-1}
$$

$$
\text{Number of Shares Criteria} = 1 \quad \text{if } \text{Common Stock Issued} \leq 0
$$

$$
\text{Gross Margin Criteria} = 1 \quad \text{if } \text{Gross Margin} > \text{Gross Margin}_{t-1}
$$

$$
\text{Asset Turnover Criteria} = 1 \quad \text{if } \text{Asset Turnover} > \text{Asset Turnover}_{t-1}
$$

Where (t-1) is the same period a year earlier and Beginning Total Assets are the total assets at the end of the previous period. Every criterion is 1 when the condition of its line holds and 0 otherwise, and the Piotroski Score is the sum of the nine criteria.

A firm that issues shares each year scores lower on the share issuance criterion, so compare scores within a sector.

**Also known as:** Piotroski F-score, financial strength, quality score.

**References:**

- paper | Piotroski, J.D. (2000). "Value Investing: The Use of Historical Financial Statement Information to Separate Winners from Losers." Journal of Accounting Research, 38(Supplement), 1-41.

**Args:**

- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window
counts calendar periods, so a period without a report makes it NaN. Defaults to None, which
is 4 on quarterly data (a trailing twelve months), as the score was estimated on yearly
statements.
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

pd.DataFrame: DataFrame containing the Piotroski F-Score and its components.

Periods for which the financial statements have not been reported yet are returned as NaN
rather than being scored zero across the board.

**Notes:**

- (t-1) is the previous column on yearly data and four quarters back on quarterly data, so
quarterly comparisons are year over year. Beginning Total Assets are taken trailing periods
back when trailing is set, one year earlier with four trailing quarters.
- With trailing, the flows (net income, operating cash flow, revenue, cost of goods sold and
common stock issued) are summed over the trailing periods, while the balance sheet items
(total assets, long term debt, current assets and current liabilities) are taken at the end
of each period.
- With a currency on the Toolkit, the income and cash flow statement are converted at the
average rate of each fiscal period and the balance sheet at its closing rate, so a criterion
that divides a flow by assets (the return on assets, the accruals and the asset turnover)
moves with the exchange rate as well and can differ from the score in the reporting
currency. The score compares a company with itself, so the Toolkit without a currency and
with `convert_currency`=False gives it on the statements as reported.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["F", "GM", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_piotroski_score().xs("Piotroski Score", level=1)
```

Which returns:

|      |   2022 |   2023 |   2024 |   2025 |
|:-----|-------:|-------:|-------:|-------:|
| F    |      5 |      6 |      6 |      3 |
| GM   |      6 |      6 |      7 |      5 |
| TSLA |      8 |      3 |      4 |      5 |

---

## get_beneish_m_score
The Beneish M-Score shows how likely it is that a company has manipulated its earnings.

The Beneish M-Score separates companies that manipulated their earnings from those that did not, using their financial statements alone. Messod Beneish compared companies known to have manipulated their earnings, most of them through enforcement actions of the SEC, with other companies of the same industries, and found that the manipulators had receivables growing faster than their sales, worsening gross margins, more of their assets in costs carried forward, fast sales growth and large accruals.

Each of those signals is an index that compares a ratio with its value a year earlier, so an index of 1 means no change, and a probit model weighs the indices into one score: the higher the score, the more the company looks like the manipulators.

Fast-growing companies are flagged more often because sales growth itself raises the score, and the model was estimated without financial companies and is not suited to banks and insurers, so a score above the threshold is a prompt to read the accounts, not a finding.

A warning names the banks, insurers, brokers and lenders among the tickers: those whose company profile puts them in such an industry, or that report no cost of goods sold in most periods.

The Eight-Variable Beneish M-Score is the model of Beneish (1999), which weighs eight indices: the five of the five-variable model and the indices of the overhead costs, the leverage and the total accruals.

The formula for the Eight-Variable Beneish M-Score starts from the eight indices, each comparing a ratio with its value of the same period a year earlier (t-1): the Days Sales in Receivables Index DSRI, the Gross Margin Index GMI, the Asset Quality Index AQI, the Sales Growth Index SGI, the Depreciation Index DEPI, the SG&A Expenses Index SGAI (selling, general and administrative expenses), the Leverage Index LVGI and the Total Accruals to Total Assets TATA, with PPE the property, plant and equipment:

$$
\text{Receivables to Sales} = \frac{\text{Net Receivables}}{\text{Revenue}}
$$

$$
\text{DSRI} = \frac{\text{Receivables to Sales}}{\text{Receivables to Sales}_{t-1}}
$$

$$
\text{Gross Margin} = \frac{\text{Revenue} - \text{Cost of Goods Sold}}{\text{Revenue}}
$$

$$
\text{GMI} = \frac{\text{Gross Margin}_{t-1}}{\text{Gross Margin}}
$$

$$
\text{Asset Quality} = 1 - \frac{\text{Total Current Assets} + \text{PPE}}{\text{Total Assets}}
$$

$$
\text{AQI} = \frac{\text{Asset Quality}}{\text{Asset Quality}_{t-1}}
$$

$$
\text{SGI} = \frac{\text{Revenue}}{\text{Revenue}_{t-1}}
$$

$$
\text{Depreciation Rate} = \frac{\text{Depreciation and Amortization}}{\text{Depreciation and Amortization} + \text{PPE}}
$$

$$
\text{DEPI} = \frac{\text{Depreciation Rate}_{t-1}}{\text{Depreciation Rate}}
$$

$$
\text{SGA to Sales} = \frac{\text{SGA Expenses}}{\text{Revenue}}
$$

$$
\text{SGAI} = \frac{\text{SGA to Sales}}{\text{SGA to Sales}_{t-1}}
$$

$$
\text{Leverage} = \frac{\text{Total Current Liabilities} + \text{Long Term Debt}}{\text{Total Assets}}
$$

$$
\text{LVGI} = \frac{\text{Leverage}}{\text{Leverage}_{t-1}}
$$

$$
\text{TATA} = \frac{\text{Net Income} - \text{Operating Cash Flow}}{\text{Total Assets}}
$$

The probit model of Beneish (1999) weighs them into the M-Score:

$$
\text{M Score} = -4.84 + 0.92 \cdot \text{DSRI} + 0.528 \cdot \text{GMI} + 0.404 \cdot \text{AQI} + 0.892 \cdot \text{SGI} + 0.115 \cdot \text{DEPI} - 0.172 \cdot \text{SGAI} + 4.679 \cdot \text{TATA} - 0.327 \cdot \text{LVGI}
$$

A score above -1.78 suggests that the company is likely to be an earnings manipulator, and a score below it that it is unlikely to be one (Beneish, 1999).

The Five-Variable Beneish M-Score is the model of Beneish (1997), which weighs only the five indices of the receivables, the gross margin, the asset quality, the sales growth and the depreciation, and leaves out the overhead costs, the leverage and the total accruals.

The formula for the Five-Variable Beneish M-Score starts from the five indices, each comparing a ratio with its value of the same period a year earlier (t-1): the Days Sales in Receivables Index DSRI, the Gross Margin Index GMI, the Asset Quality Index AQI, the Sales Growth Index SGI and the Depreciation Index DEPI, with PPE the property, plant and equipment:

$$
\text{Receivables to Sales} = \frac{\text{Net Receivables}}{\text{Revenue}}
$$

$$
\text{DSRI} = \frac{\text{Receivables to Sales}}{\text{Receivables to Sales}_{t-1}}
$$

$$
\text{Gross Margin} = \frac{\text{Revenue} - \text{Cost of Goods Sold}}{\text{Revenue}}
$$

$$
\text{GMI} = \frac{\text{Gross Margin}_{t-1}}{\text{Gross Margin}}
$$

$$
\text{Asset Quality} = 1 - \frac{\text{Total Current Assets} + \text{PPE}}{\text{Total Assets}}
$$

$$
\text{AQI} = \frac{\text{Asset Quality}}{\text{Asset Quality}_{t-1}}
$$

$$
\text{SGI} = \frac{\text{Revenue}}{\text{Revenue}_{t-1}}
$$

$$
\text{Depreciation Rate} = \frac{\text{Depreciation and Amortization}}{\text{Depreciation and Amortization} + \text{PPE}}
$$

$$
\text{DEPI} = \frac{\text{Depreciation Rate}_{t-1}}{\text{Depreciation Rate}}
$$

The model of Beneish (1997) weighs them into the M-Score:

$$
\text{M Score} = -6.065 + 0.823 \cdot \text{DSRI} + 0.906 \cdot \text{GMI} + 0.593 \cdot \text{AQI} + 0.717 \cdot \text{SGI} + 0.107 \cdot \text{DEPI}
$$

The -1.78 threshold belongs to the eight-variable model and does not carry over, as the constant and the weights differ; -2.22 is the threshold commonly used with the five-variable model.

**Also known as:**

- Eight-Variable Beneish M-Score: Beneish M-Score, M-Score, earnings manipulation score
- Five-Variable Beneish M-Score: five-factor M-Score, Beneish (1997) model

**References:**

- paper | Five-Variable Beneish M-Score: Beneish, Messod D. "Detecting GAAP Violation: Implications for Assessing Earnings Management among Firms with Extreme Financial Performance." Journal of Accounting and Public Policy, Vol. 16, No. 3, 1997, pp. 271-309.
- paper | Eight-Variable Beneish M-Score: Beneish, Messod D. "The Detection of Earnings Manipulation." Financial Analysts Journal, Vol. 55, No. 5, 1999, pp. 24-36.
- paper | Eight-Variable Beneish M-Score: Beneish, Messod D., Charles M. C. Lee, and D. Craig Nichols. "Earnings Manipulation and Expected Returns." Financial Analysts Journal, Vol. 69, No. 2, 2013, pp. 57-82.

**Args:**

- <u>method (str, optional):</u> The variant of the M-Score. Options are: "eight" (Eight-Variable Beneish
M-Score, Beneish, 1999) or "five" (Five-Variable Beneish M-Score, Beneish, 1997, which returns its
five indices and score). Defaults to "eight".
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window
counts calendar periods, so a period without a report makes it NaN. Defaults to None, which
is 4 on quarterly data (a trailing twelve months), as the score was estimated on yearly
statements.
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

pd.DataFrame: DataFrame containing the Beneish M-Score and its components.

**Notes:**

- A M-Score greater than -1.78 suggests that the company is likely to be an earnings
manipulator. A M-Score lower than -1.78 suggests the company is unlikely to be a manipulator.
- As with the Altman Z-Score and Piotroski F-Score, this is a probabilistic, not a
definitive, indicator and should be combined with further fundamental analysis.
- Every index compares the current period with the same period a year earlier, so the first
year of the results (one period on yearly data, four on quarterly data) has no M-Score.
- Total Accruals are Net Income minus Cash Flow from Operations, the cash flow form of
Beneish, Lee and Nichols (2013), rather than the balance sheet form of Beneish (1999).
- The Depreciation Index uses Depreciation and Amortization, since statements report the two
as one line, where Beneish (1999) uses depreciation alone.
- With `trailing`, the flows are summed over the trailing periods, while the balance sheet
items are taken at the end of each period.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NFLX", "DIS", "CMCSA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_beneish_m_score().xs("Beneish M-Score", level=1)
```

Which returns:

|       |    2021 |    2022 |    2023 |    2024 |    2025 |
|:------|--------:|--------:|--------:|--------:|--------:|
| CMCSA | -2.6609 | -2.8625 | -2.661  | -2.6852 | -2.734  |
| DIS   | -2.5143 | -2.5357 | -2.6392 | -2.6963 | -2.595  |
| NFLX  | -1.6697 | -1.3345 | -2.5628 | -2.3319 | -2.1611 |

---

## get_magic_formula
Calculate Joel Greenblatt's Magic Formula ranking, which shows the good businesses at a low price.

Joel Greenblatt's Magic Formula looks for good businesses at a low price. Companies are ranked on two measures and the ranks are added: the Earnings Yield shows how cheap the company is and the Return on Capital how good the business is, so the lowest total combines a good business with a low price. It answers a stock picker's question in one number: which of these companies offers the most operating profit per unit of price while earning the most on the capital it needs? Greenblatt (2006) applies it to a broad universe of listed companies, leaves out utilities and financial companies, and buys the best ranked ones in a portfolio held for a year.

The formula for the Magic Formula is as follows:

$$
\text{Earnings Yield} = \frac{\text{EBIT}}{\text{Enterprise Value}}
$$

$$
\text{Return on Capital} = \frac{\text{EBIT}}{\text{Net Working Capital} + \text{Net Fixed Assets}}
$$

$$
\text{Magic Formula Rank} = \text{Rank}(\text{Earnings Yield Rank} + \text{Return on Capital Rank})
$$

Where EBIT is the reported Operating Income (summed over the trailing four quarters on quarterly data), Enterprise Value the market capitalization (the share price at the end of the period times the weighted average shares) plus the Total Debt, Minority Interest and Preferred Stock minus the Cash and Cash Equivalents, Net Working Capital the current assets without the cash minus the current liabilities without the short-term debt, Net Fixed Assets the net Property, Plant and Equipment, and Rank the rank across the Toolkit's tickers in each period, 1 for the highest Earnings Yield or Return on Capital and 1 for the lowest sum of the two ranks. Leaving the cash and the debt out of the capital makes the return on capital measure the operating business, independent of how it is financed, and taking the EBIT over the enterprise value makes the earnings yield compare companies with different debt fairly.

A rank of 1 is the most attractive company of the group on both counts together; a company can reach the top by being very cheap with an average business or excellent at an average price. As the ranks are relative, they say nothing about whether the group as a whole is cheap, and they change when tickers are added or removed, so the universe passed to the Toolkit is the choice that matters most. Look at the earnings yield and the return on capital themselves, and at their history, next to the ranks.

The return on capital leaves out goodwill and other intangible assets, so a company that grew through acquisitions shows a high return on the tangible capital without having earned it on what it paid, and a company whose capital is in brands, software or research, expensed under IAS 38 rather than capitalized, shows a return far above that of a manufacturer. A company with little or negative capital, such as one whose suppliers fund its working capital, has no meaningful return on capital and gets none. The EBIT of a single year can be lifted by a cyclical peak or by one-off items, which makes a cyclical company look cheapest just before its profits fall. Banks and insurers have no operating income or working capital in this sense, which is why Greenblatt leaves them out.

A warning names the banks, insurers, brokers and lenders among the tickers: those whose company profile puts them in such an industry, or that report no cost of goods sold in most periods.

**Also known as:** Greenblatt formula, earnings yield and return on capital ranking.

**References:**

- paper | Greenblatt, J. (2006). "The Little Book That Beats the Market." Wiley.
- paper | [IFRS Foundation, IAS 38 Intangible Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-38-intangible-assets/){:target="_blank"}

**Args:**

- <u>diluted (bool, optional):</u> Whether to use the diluted share count for the market
capitalization. Defaults to True.
- <u>trailing (int &#124; None, optional):</u> Sum the operating income over this many periods
(e.g. 4 quarters, a trailing twelve months). The enterprise value and the
capital are taken at the period end. The window counts calendar periods, so a
period without a report makes it NaN. Defaults to None, which is 4 for
quarterly data (a year of operating income) and 1 otherwise.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the Earnings Yield, Return on Capital, their
ranks and the Magic Formula Rank (1 is the most attractive).

**Notes:**

- The ranking is across the Toolkit's tickers, so pass the universe to choose from.
- With quarterly data and the default trailing twelve months, the first ranks are in
the fourth quarter of statements. When the statements cover fewer periods, the
result is empty and a warning names the number of periods needed; set an earlier
`start_date` to obtain the ranks.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "GOOGL", "META", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_magic_formula().xs("Magic Formula Rank", level=1)
```

Which returns:

|       |   2021 |   2022 |   2023 |   2024 |   2025 |
|:------|-------:|-------:|-------:|-------:|-------:|
| AAPL  |      1 |      1 |      1 |      1 |      1 |
| GOOGL |      4 |      2 |      2 |      1 |      4 |
| INTC  |      3 |      5 |      5 |      5 |      5 |
| META  |      1 |      2 |      2 |      3 |      2 |
| MSFT  |      4 |      4 |      4 |      3 |      2 |

---

## get_mohanram_g_score
Calculate Partha Mohanram's G-Score, which separates winners from losers among growth companies.

Partha Mohanram's G-Score separates winners from losers among growth companies. It is a score from 0 to 8 for companies with a low book-to-market ratio, where value measures such as the Piotroski F-Score say little.

Each signal is 1 when the company does better than the median of its peers, the Toolkit's tickers:

- Profitability: return on assets (G1) and cash flow return on assets (G2) above the median, and cash flow above net income (G3).
- Naive extrapolation: a lower than median variance of the return on assets (G4) and of revenue growth (G5).
- Accounting conservatism: research and development (G6), capital expenditure (G7) and advertising (G8, selling and marketing expenses) relative to assets above the median, as these investments depress current earnings.

As in the paper, the return on assets, the cash flow return on assets and the three intensities are scaled by the total assets at the start of the year, and the variances are taken over the past five years with at least three available.

A higher G-Score means more of the eight signals are met, which Mohanram (2005) built to separate winners from losers among low book-to-market (growth) stocks. Each signal is relative to the median of the tickers given, so the score changes when the group does, and two scores are comparable only within the same group and period.

**Also known as:** G-Score, growth stock score.

**References:**

- paper | Mohanram, P.S. (2005). "Separating Winners from Losers among Low Book-to-Market Stocks using Financial Statement Analysis." Review of Accounting Studies, 10, 133-170.

**Args:**

- <u>variance_periods (int, optional):</u> The number of yearly values (at least 2) the
variances of G4 (return on assets) and G5 (revenue growth) are calculated over,
of which at least three (or all, when fewer are asked for) must be available. With
`trailing` the values are `trailing` periods apart (one a year with 4
quarters); without it, one per period. Defaults to 5, the five years of the
paper.
- <u>trailing (int &#124; None, optional):</u> Sum the flows over this many periods (e.g. 4
quarters, a trailing twelve months) and compare with the values `trailing`
periods back, so that with quarterly data every change is year over year.
Balance sheet items are taken at the period end. The window counts calendar
periods, so a period without a report makes it NaN. Defaults to None, which
is 4 for quarterly data (a year) and 1 otherwise; pass 1 for quarterly data
to compare quarter over quarter.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the eight signals and the G-Score.

**Notes:**

- A signal that cannot be calculated for a company (a missing item, or too short a
history) scores 0.
- The paper compares with industry medians; here the medians are those of the
tickers given, so pass a peer group of the same industry.
- The variances need three yearly values and revenue growth needs the year before
the first, so the first G-Score is in the fourth year of statements (with
quarterly data, the sixteenth quarter). A company with a shorter history than its
peers scores 0 on G4 and G5. When the statements cover fewer periods than that,
the result is empty and a warning names the number of periods needed; set an
earlier `start_date` to obtain the score.
- The variances are of yearly values, as in the paper (Tables 2 to 4: the variance of
the return on assets and of the annual sales growth over the past three to five
years), also with quarterly data, where the values are trailing years a year apart.
- Net Income stands in for the net income before extraordinary items of the paper, as
the statements do not report extraordinary items separately.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "GOOGL", "META", "NVDA", "ADBE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_mohanram_g_score().xs("G-Score", level=1)
```

Which returns:

|       |   2023 |   2024 |   2025 |
|:------|-------:|-------:|-------:|
| AAPL  |      4 |      4 |      2 |
| ADBE  |      5 |      5 |      5 |
| GOOGL |      4 |      4 |      6 |
| META  |      6 |      5 |      4 |
| MSFT  |      4 |      5 |      3 |
| NVDA  |      3 |      3 |        |

---

## get_dechow_f_score
Calculate the Dechow F-Score, the probability that a company's financial statements are misstated relative to the average company.

The Dechow F-Score expresses the probability that a company's financial statements are misstated relative to the average company. Dechow, Ge, Larson and Sloan (2011) estimated it on companies the SEC charged with misstating their earnings, and it combines:

- Accrual quality: RSST accruals (the change in non-cash working capital, non-current operating assets and financial assets), the changes in receivables and inventory, and the share of soft assets (assets other than cash and short-term investments and net property, plant and equipment).
- Performance: the change in cash sales and in return on assets.
- Incentives: whether the company issued long-term debt or stock.

The formula for the Dechow F-Score is as follows:

$$
\text{Predicted Value} = -7.893 + 0.790 \cdot \text{RSST Accruals} + 2.518 \cdot \Delta\text{Receivables} + 1.191 \cdot \Delta\text{Inventory} + 1.979 \cdot \text{Soft Assets} + 0.171 \cdot \Delta\text{Cash Sales} - 0.932 \cdot \Delta\text{ROA} + 1.029 \cdot \text{Issuance}
$$

$$
\text{Probability} = \frac{\exp\left(\text{Predicted Value}\right)}{1 + \exp\left(\text{Predicted Value}\right)}
$$

$$
\text{F Score} = \frac{\text{Probability}}{0.0037}
$$

Where $$\Delta$$ is the change over the year (for the cash sales, the relative change), Issuance is 1 when the company issued long-term debt or stock and 0 otherwise. The F Score divides the probability by 0.0037, the unconditional probability of a misstatement in the sample.

An F-Score of 1 is average risk; above 1 the risk is elevated, above 1.85 substantial and above 2.45 high.

**Also known as:** F-Score (Dechow), misstatement score, earnings manipulation probability.

**References:**

- paper | Dechow, P.M., Ge, W., Larson, C.R. and Sloan, R.G. (2011). "Predicting Material Accounting Misstatements." Contemporary Accounting Research, 28(1), 17-82.

**Args:**

- <u>trailing (int &#124; None, optional):</u> Sum the flows over this many periods (e.g. 4
quarters, a trailing twelve months) and compare with the values `trailing`
periods back, so that with quarterly data every change is year over year.
Balance sheet items are taken at the period end. The window counts calendar
periods, so a period without a report makes it NaN. Defaults to None, which
is 4 for quarterly data (a year) and 1 otherwise; pass 1 for quarterly data
to compare quarter over quarter.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the seven inputs, the Predicted Value, the
Probability of Misstatement and the F-Score.

**Notes:**

- The paper counts the gross issuance of long-term debt. Where the statements only
report the net issuance (issuance minus repayments), as Financial Modeling Prep's
do, a company that issued debt but repaid more counts as not issuing.
- The model was estimated on yearly statements, so with quarterly data the flows
are summed over the trailing twelve months by default.
- The changes compare with the year before and the change in return on assets with
the return a year back, so the first F-Score is in the third year of statements
(with quarterly data and the default trailing twelve months, the ninth quarter).
When the statements cover fewer periods, the result is empty and a warning names
the number of periods needed; set an earlier `start_date` to obtain the score.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "SMCI"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_dechow_f_score().xs("F-Score", level=1)
```

Which returns:

|      |   2022 |   2023 |   2024 |   2025 |
|:-----|-------:|-------:|-------:|-------:|
| AAPL | 0.4226 | 0.3916 | 0.3913 | 0.3962 |
| MSFT | 0.811  | 0.7759 | 1.018  | 0.8628 |
| SMCI | 2.797  | 0.6471 | 6.128  | 0.8275 |

---

## get_montier_c_score
Calculate James Montier's C-Score, a count from 0 to 6 of warning signs that a company is "cooking the books".

James Montier's C-Score counts the warning signs that a company is "cooking the books", from 0 to 6. It answers an investor's screening question: which companies show the accounting patterns that tend to come before earnings disappointments, so that their reported profits deserve a closer look? Montier (2008) picked six signs that are simple to check from the statements, each pointing at a way to bring profits forward or hide costs, and counts them with equal weight rather than estimating a model.

The formula for the Montier C-Score compares every ratio with its value a year earlier, with a sign of 1 when it moves in the suspicious direction and 0 otherwise:

$$
\text{Gap} = \text{Net Income} - \text{Operating Cash Flow}
$$

$$
S_{1} = 1 \quad \text{if } \text{Gap} > \text{Gap}_{t-1}
$$

$$
S_{2} = 1 \quad \text{if } \frac{\text{Accounts Receivable}}{\text{Revenue}} > \frac{\text{Accounts Receivable}_{t-1}}{\text{Revenue}_{t-1}}
$$

$$
S_{3} = 1 \quad \text{if } \frac{\text{Inventory}}{\text{Cost of Goods Sold}} > \frac{\text{Inventory}_{t-1}}{\text{Cost of Goods Sold}_{t-1}}
$$

$$
S_{4} = 1 \quad \text{if } \frac{\text{Other Current Assets}}{\text{Revenue}} > \frac{\text{Other Current Assets}_{t-1}}{\text{Revenue}_{t-1}}
$$

$$
S_{5} = 1 \quad \text{if } \frac{\text{Depreciation}}{\text{Fixed Assets}} < \frac{\text{Depreciation}_{t-1}}{\text{Fixed Assets}_{t-1}}
$$

$$
S_{6} = 1 \quad \text{if } \frac{\text{Total Assets}}{\text{Total Assets}_{t-1}} - 1 > 0.10
$$

$$
\text{C Score} = S_{1} + S_{2} + S_{3} + S_{4} + S_{5} + S_{6}
$$

Where Gap is the gap between the Net Income of the income statement and the Operating Cash Flow of the cash flow statement, $$S_{1}$$ to $$S_{6}$$ the six signs (the Net Income to Cash Flow Gap, Days Sales Outstanding, Days Sales of Inventory, Other Current Assets to Revenue, Depreciation to Fixed Assets and Total Asset Growth), Revenue and Cost of Goods Sold from the income statement, Depreciation the Depreciation and Amortization, Fixed Assets the gross Property, Plant and Equipment (the net amount for a company that does not report the gross one), and Accounts Receivable, Inventory, Other Current Assets and Total Assets the balances at the end of the period. The flows cover a year (the trailing four quarters on quarterly data), and a company without inventory never raises the inventory sign.

Montier found that companies scoring 5 or 6 underperformed the market markedly, so the higher the score, the more reason to check the accounts. The signs have support of their own: earnings made of accruals rather than cash persist less and are overpriced by the market (Sloan, 1996), and companies that grow their assets fastest earn low subsequent returns (Cooper, Gulen and Schill, 2008). Read the score next to its signs, as a 3 from rising receivables and a fall in depreciation is a different story from a 3 that is all growth, and next to the Beneish M-Score and the accruals ratio, which look for the same patterns.

Each sign has an innocent explanation. A fast-growing company raises its receivables, inventory and assets as a matter of course, and an acquisition adds them in one step, so growth companies collect signs without any manipulation. A longer useful life under IAS 16, or a large share of assets under construction, which are not depreciated until they are in use, lowers the depreciation rate, and a company whose sales are seasonal or that changed its fiscal year end shows jumps in the days ratios. The signs are binary, so a tiny increase counts as much as a large one, and the score of a single year moves a lot; a score that stays high for several years says more. Banks and insurers have no inventory or working capital in this sense, and the score is not meant for them.

A warning names the banks, insurers, brokers and lenders among the tickers: those whose company profile puts them in such an industry, or that report no cost of goods sold in most periods.

**Also known as:** C-Score, cooking the books score.

**References:**

- paper | Montier, J. (2008). "Cooking the Books, or, More Sailing Under the Black Flag." Société Générale, Mind Matters.
- paper | Sloan, R. G. (1996). "Do Stock Prices Fully Reflect Information in Accruals and Cash Flows About Future Earnings?" The Accounting Review, 71(3), 289-315. [https://doi.org/10.2308/tar-9608042309](https://doi.org/10.2308/tar-9608042309){:target="_blank"}
- paper | Cooper, M. J., Gulen, H. and Schill, M. J. (2008). "Asset Growth and the Cross-Section of Stock Returns." The Journal of Finance, 63(4), 1609-1651. [https://doi.org/10.1111/j.1540-6261.2008.01370.x](https://doi.org/10.1111/j.1540-6261.2008.01370.x){:target="_blank"}
- paper | [IFRS Foundation, IAS 16 Property, Plant and Equipment](https://www.ifrs.org/issued-standards/list-of-standards/ias-16-property-plant-and-equipment/){:target="_blank"}

**Args:**

- <u>trailing (int &#124; None, optional):</u> Sum the flows over this many periods (e.g. 4
quarters, a trailing twelve months) and compare with the values `trailing`
periods back, so that with quarterly data every change is year over year.
Balance sheet items are taken at the period end. The window counts calendar
periods, so a period without a report makes it NaN. Defaults to None, which
is 4 for quarterly data (a year) and 1 otherwise; pass 1 for quarterly data
to compare quarter over quarter.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the six signals and the C-Score.

**Notes:**

- Gross property, plant and equipment is reported by Yahoo Finance but not by
Financial Modeling Prep; for a company without it, depreciation is compared with
the net amount, whose ratio also rises as the assets age and so can hide a decline.
- The signs compare with the year before, so the first C-Score is in the second year
of statements (with quarterly data and the default trailing twelve months, the
eighth quarter). When the statements cover fewer periods, the result is empty and a
warning names the number of periods needed; set an earlier `start_date` to obtain
the score.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "SMCI"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_montier_c_score().xs("C-Score", level=1)
```

Which returns:

|      |   2021 |   2022 |   2023 |   2024 |   2025 |
|:-----|-------:|-------:|-------:|-------:|-------:|
| AAPL |      4 |      2 |      3 |      3 |      3 |
| MSFT |      5 |      2 |      5 |      3 |      2 |
| SMCI |      5 |      5 |      2 |      5 |      2 |

---

## get_quality_score
The Quality Score follows the Quality Minus Junk (QMJ) score of Asness, Frazzini and Pedersen (2019).

The Quality Score rates how high the quality of a company is against the other tickers, following the Quality Minus Junk (QMJ) score of Asness, Frazzini and Pedersen (2019). A company is of high quality when it is profitable, growing, safe and pays out to its shareholders.

Every measure is ranked across the tickers given in each period and turned into a z-score, each of the four components is the z-score of the average of its measures, and the Quality Score is the z-score of their sum.

A higher value of a measure is a higher quality, so the measures marked "low" enter with a minus sign. Profitability takes the Gross Profits to Assets (Novy-Marx 2013), Return on Equity, Return on Assets, Cash Flow to Assets, Gross Margin and Low Accruals. Growth takes the change in Gross Profits to Assets, Return on Equity, Return on Assets, Cash Flow to Assets and Gross Margin over the growth years. Safety takes a low Beta (of the period's returns against the benchmark), low leverage, a low Ohlson O-Score, a high Altman Z-Score and low earnings volatility (the standard deviation of the Return on Equity over the growth years). Payout takes the low equity issuance, the low debt issuance and the net payout ratio.

The formula for the measures is as follows:

$$
\text{Gross Profits to Assets} = \frac{\text{Revenue} - \text{Cost of Goods Sold}}{\text{Total Assets}}
$$

$$
\text{Cash Flow to Assets} = \frac{\text{Operating Cash Flow} - \left\lvert \text{Capital Expenditure}\right\rvert}{\text{Total Assets}}
$$

$$
\text{Low Accruals} = \frac{\text{Operating Cash Flow} - \text{Net Income}}{\text{Total Assets}}
$$

$$
\text{Low Leverage} = -\frac{\text{Total Debt}}{\text{Total Assets}}
$$

$$
\text{Low Equity Issuance} = -\ln\left(\frac{\text{Diluted Shares}}{\text{Diluted Shares}_{t-1}}\right)
$$

$$
\text{Low Debt Issuance} = -\ln\left(\frac{\text{Total Debt}}{\text{Total Debt}_{t-1}}\right)
$$

$$
\text{Net Payout Ratio} = \frac{\text{Dividends} + \text{Share Repurchases} - \text{Shares Issued}}{\text{Net Income}}
$$

$$
\text{Quality Score} = Z(\text{Profitability} + \text{Growth} + \text{Safety} + \text{Payout})
$$

Where Diluted Shares(t-1) are those of a year earlier and Z is the rank z-score across the tickers.

A positive Quality Score means the company is of higher quality than the average of the tickers given, and a negative one lower. The score is relative to the group, so the same company moves when the other tickers change. The four components show where the quality comes from: a company high on profitability but low on payout scores differently from one high on safety, so read the components beside the total. Compare scores only for the same tickers and period.

**Also known as:** QMJ, Quality Minus Junk, quality factor, quality composite.

**References:**

- paper | Asness, C.S., Frazzini, A. and Pedersen, L.H. (2019). "Quality Minus Junk." Review of Accounting Studies, 24(1), 34-112.
- paper | Novy-Marx, R. (2013). "The Other Side of Value: The Gross Profitability Premium." Journal of Financial Economics, 108(1), 1-28.

**Args:**

- <u>growth_years (int, optional):</u> The number of years over which the growth and the
earnings volatility are measured. Defaults to 5, as in the paper.
- <u>trailing (int &#124; None, optional):</u> Sum the flows over this many periods. The window
counts calendar periods, so a period without a report makes it NaN. Defaults to
None, which is 4 for quarterly data (a trailing twelve months) and 1 otherwise.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit (4 unless set
otherwise).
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

pd.DataFrame: Per ticker and period the z-scores of Profitability, Growth, Safety
and Payout, and the Quality Score.

**Notes:**

- The growth years are set with `growth_years`, for the growth measures and the earnings
volatility alike.
- The scores are relative to the tickers given: AQR ranks every stock in the market,
while this ranks the tickers passed to the Toolkit, so pass a broad or comparable set
(at least three tickers, preferably many more). With fewer than three, it is empty.
- The growth measures need `growth_years` of earlier statements, so the first Quality
Score is `growth_years` after the first period (with quarterly data, plus the three
quarters of the first trailing year). Set an earlier `start_date` to obtain it.
- The paper measures growth as the change in profits per share scaled by the assets
of five years earlier; this takes the change in the profitability ratios themselves,
and it leaves out the idiosyncratic volatility of the safety component.
- A ticker without one of the components has no Quality Score.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "GOOGL", "META", "NVDA", "INTC", "IBM", "ORCL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_quality_score().xs("Quality Score", level=1)
```

Which returns:

|       |    2019 |    2020 |    2021 |    2022 |    2023 |    2024 |     2025 |
|:------|--------:|--------:|--------:|--------:|--------:|--------:|---------:|
| AAPL  |  0.6124 |  0.6124 |  1.0206 |  1.4289 |  0.6124 |  0.6124 |   1.3363 |
| GOOGL | -1.0206 | -1.0206 |  0.2041 |  0.6124 |  1.0206 |  1.0206 |   0.8018 |
| IBM   | -1.4289 | -1.4289 | -0.6124 | -0.6124 | -0.6124 | -0.6124 |  -0.2673 |
| INTC  | -0.6124 | -0.6124 | -1.0206 | -1.4289 | -1.4289 | -1.4289 |  -1.3363 |
| META  |  1.0206 |  1.4289 |  1.4289 |  0.2041 | -0.2041 |  0.2041 |   0.2673 |
| MSFT  |  0.2041 |  1.0206 |  0.6124 |  1.0206 |  0.2041 | -0.2041 |  -0.8018 |
| NVDA  |  1.4289 |  0.2041 | -0.2041 | -0.2041 |  1.4289 |  1.4289 |          |
| ORCL  | -0.2041 | -0.2041 | -1.4289 | -1.0206 | -1.0206 | -1.0206 |          |

---

## get_value_score
The Value Score ranks how cheap each company is against the others on six valuation yields at once, the value counterpart of the Quality Score.

The Value Score rates how cheap a company is against the other tickers on six valuation yields at once, the value counterpart of the Quality Score. A single multiple can mislead (a loss makes the earnings yield useless, a large debt load flatters the price-to-sales ratio), so composites of several yields pick value more reliably: O'Shaughnessy's Value Composite Two combines these six, and Asness, Moskowitz and Pedersen (2013) find a value premium across markets and asset classes.

Every yield is ranked across the tickers given in each period and turned into a z-score, and the Value Score is the z-score of their average.

The formula for the yields is as follows:

$$
\text{Earnings Yield} = \frac{\text{Net Income}}{\text{Market Capitalization}}
$$

$$
\text{Book to Price} = \frac{\text{Total Shareholder Equity}}{\text{Market Capitalization}}
$$

$$
\text{Sales to Price} = \frac{\text{Revenue}}{\text{Market Capitalization}}
$$

$$
\text{EBITDA to Enterprise Value} = \frac{\text{EBITDA}}{\text{Market Capitalization} + \text{Total Debt} + \text{Minority Interest} + \text{Preferred Stock} - \text{Cash and Cash Equivalents}}
$$

$$
\text{Cash Flow to Price} = \frac{\text{Operating Cash Flow}}{\text{Market Capitalization}}
$$

$$
\text{Shareholder Yield} = \frac{\left\lvert \text{Dividends Paid}\right\rvert + \left\lvert \text{Common Stock Purchased}\right\rvert - \left\lvert \text{Common Stock Issued}\right\rvert}{\text{Market Capitalization}}
$$

A higher Value Score means the company is cheaper than the average of the tickers given on its yields, so a positive score is cheaper than the group and a negative one dearer. The score is relative to the group and the period, so the same company can move in rank when the others change, and a negative yield, from a loss or a net share issue, counts as expensive on that measure. Compare scores within the same group rather than across different universes.

**Also known as:** value composite, VC2, cheapness score, value factor score.

**References:**

- paper | O'Shaughnessy, J. P. (2012). "What Works on Wall Street." McGraw-Hill, 4th edition, chapter 15 (Value Composite Two).
- paper | Asness, C. S., Moskowitz, T. J. and Pedersen, L. H. (2013). "Value and Momentum Everywhere." The Journal of Finance, 68(3), 929-985.

**Args:**

- <u>diluted (bool, optional):</u> Whether the market capitalization uses the diluted shares.
Defaults to True.
- <u>trailing (int &#124; None, optional):</u> Sum the flows over this many periods. The window
counts calendar periods, so a period without a report makes it NaN. Defaults to
None, which is 4 for quarterly data (a trailing twelve months) and 1 otherwise.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit (4 unless set
otherwise).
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

pd.DataFrame: Per ticker and period the rank z-score of every yield and the Value
Score.

**Notes:**

- The dividends, buybacks and issuance count by their size, as cash flow statements
report the cash paid out as a negative amount.
- The scores are relative to the tickers given: pass a broad or comparable set (at least
three tickers, preferably many more). With fewer than three, it is empty.
- Yields rather than multiples are ranked, so a negative earnings or cash flow ranks as
expensive instead of breaking the ratio. A yield that is missing for a ticker is left out
of that ticker's average, as in the Quality Score; O'Shaughnessy gives such a ticker the
middle rank instead.
- O'Shaughnessy ranks percentiles over the whole market and averages them; the rank
z-scores here are the method of the Quality Score, which orders the tickers the same way.
- The market capitalization is the traded close at the fiscal period end times the
(diluted) weighted average shares, as the other market values of the Models module.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "GOOGL", "META", "NVDA", "INTC", "IBM", "ORCL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_value_score().xs("Value Score", level=1)
```

Which returns:

|       |    2021 |    2022 |    2023 |    2024 |     2025 |
|:------|--------:|--------:|--------:|--------:|---------:|
| AAPL  | -0.6124 | -0.2041 | -0.6161 | -0.6124 |  -0.8018 |
| GOOGL | -0.2041 |  0.6124 |  0.8214 |  1.4289 |  -0.2673 |
| IBM   |  1.0206 |  0.2041 |  1.4375 |  1.0206 |   0.8018 |
| INTC  |  1.4289 |  1.4289 | -0.2054 |  0.2041 |   0.2673 |
| META  |  0.6124 |  1.0206 |  0.8214 |  0.6124 |   1.3363 |
| MSFT  | -1.0206 | -0.6124 | -1.0268 | -1.0206 |  -1.3363 |
| NVDA  | -1.4289 | -1.4289 | -1.4375 | -1.4289 |          |
| ORCL  |  0.2041 | -1.0206 |  0.2054 | -0.2041 |          |

---

## get_accrual_quality
Calculate the accrual quality of Dechow and Dichev (2002).

Accrual quality measures how reliably a company's accruals turn into cash. Accruals anticipate cash flows: a sale on credit is booked as revenue this year and collected next year, and an expense is booked before it is paid. Accruals that the cash flows of the year before, the year itself and the year after do not explain are estimation errors, so the variability of those errors measures the quality of the accruals and of the earnings they are part of.

A higher value means lower quality. Francis et al. (2005) found that companies with poor accrual quality have a higher cost of capital.

The Dechow-Dichev Accrual Quality of Dechow and Dichev (2002) maps the working capital accruals of a company into its operating cash flows of the year before, the year itself and the year after, and takes the variability of what the cash flows leave unexplained.

The formula for the Dechow-Dichev Accrual Quality starts from a regression, per company over the N years before the period, of the increase in working capital Delta WC on the cash flow from operations CFO of the year before, the year itself and the year after, with coefficients $$b_{0}$$ to $$b_{3}$$ and residual $$e_{t}$$, every variable divided by the average total assets of its year:

$$
\Delta\text{WC} = b_{0} + b_{1} \cdot \text{CFO}_{t-1} + b_{2} \cdot \text{CFO} + b_{3} \cdot \text{CFO}_{t+1} + e_{t}
$$

The accrual quality is the standard deviation of the residuals:

$$
\text{Accrual Quality} = \operatorname{std}\left(e_{t}\right)
$$

A larger standard deviation means accruals that turn into cash less predictably, and with them less reliable earnings. Companies with volatile operations, long operating cycles or large accruals tend to have a higher value by their nature, so the measure is best compared within an industry.

The McNichols Accrual Quality adds the change in revenue and the property, plant and equipment to the regression of Dechow and Dichev. McNichols (2002) proposed to combine the regression with those drivers of accruals from the Jones model, so that the residual no longer counts the accruals that follow from growth and from the asset base as estimation errors.

The formula for the McNichols Accrual Quality starts from a regression, per company over the N years before the period, of the increase in working capital Delta WC on the cash flow from operations CFO of the year before, the year itself and the year after, the change in revenue Delta Revenue and the property, plant and equipment PPE, with coefficients $$b_{0}$$ to $$b_{5}$$ and residual $$e_{t}$$, every variable divided by the average total assets of its year:

$$
\Delta\text{WC} = b_{0} + b_{1} \cdot \text{CFO}_{t-1} + b_{2} \cdot \text{CFO} + b_{3} \cdot \text{CFO}_{t+1} + b_{4} \cdot \Delta\text{Revenue} + b_{5} \cdot \text{PPE} + e_{t}
$$

The accrual quality is the standard deviation of the residuals:

$$
\text{Accrual Quality} = \operatorname{std}\left(e_{t}\right)
$$

As with the Dechow-Dichev Accrual Quality, a larger value means lower quality. Over the same years it is never above the Dechow-Dichev value of the same company, as the two extra variables can only explain more of the accruals.

**Also known as:**

- Dechow-Dichev Accrual Quality: Dechow-Dichev model, DD model, accruals quality, AQ
- McNichols Accrual Quality: McNichols model, modified Dechow-Dichev model

**References:**

- paper | Dechow-Dichev Accrual Quality, McNichols Accrual Quality: Dechow, P. M. and Dichev, I. D. (2002). "The Quality of Accruals and Earnings: The Role of Accrual Estimation Errors." The Accounting Review, 77(Supplement), 35-59.
- paper | McNichols Accrual Quality: McNichols, M. F. (2002). "Discussion of The Quality of Accruals and Earnings: The Role of Accrual Estimation Errors." The Accounting Review, 77(Supplement), 61-69.
- paper | Dechow-Dichev Accrual Quality, McNichols Accrual Quality: Francis, J., LaFond, R., Olsson, P. and Schipper, K. (2005). "The Market Pricing of Accruals Quality." Journal of Accounting and Economics, 39(2), 295-327.

**Args:**

- <u>method (str, optional):</u> Options are: "dechow_dichev" (Dechow-Dichev Accrual Quality, Dechow and
Dichev, 2002), "mcnichols" (McNichols Accrual Quality, McNichols, 2002, which adds the change in
revenue and the property, plant and equipment). Defaults to "dechow_dichev".
- <u>window (int, optional):</u> The number of years every regression is estimated on, at
least one more than the coefficients it estimates: 5 for the Dechow and Dichev
model and 7 for the McNichols model. Dechow and Dichev required at least 8 years
per company. Defaults to 8.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the Working Capital Accruals and the Cash Flow from
Operations (both over the average total assets) and the Accrual Quality.

**Notes:**

- No look-ahead: the regression needs the cash flow of the year after each accrual, so the
Accrual Quality of period T uses the accruals of the `window` years up to $$T - 1$$, whose
next-year cash flow is known at T at the latest. It therefore needs `window` + 2 years of
statements: set a `start_date` at least that many years back.
- Dechow and Dichev estimate one regression per company over its whole history and
Francis et al. (2005) estimate them per industry and year; this rolls a regression per
company over the window, so the measure is known at each period.
- On quarterly data the flows are summed over the trailing twelve months and the years of
the regression are four quarters apart.
- The increase in working capital is minus the Change in Working Capital of the cash flow
statement (the change in receivables and inventory less the change in payables, taxes
payable and other working capital), and the standard deviation of the residuals is a
sample standard deviation (with $$n - 1$$ in the denominator).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2010-01-01",
    end_date="2025-12-31",
)

# The last six years, each estimated on the eight years before it
toolkit.models.get_accrual_quality().xs("Accrual Quality", level=1).iloc[:, -6:]
```

Which returns:

|      |   2020 |   2021 |   2022 |   2023 |   2024 |   2025 |
|:-----|-------:|-------:|-------:|-------:|-------:|-------:|
| AAPL | 0.0295 | 0.0282 | 0.0291 | 0.0199 | 0.0216 | 0.0216 |
| MSFT | 0.0546 | 0.054  | 0.0346 | 0.0352 | 0.0225 | 0.0197 |

---

## get_earnings_attributes
Calculate the accounting-based earnings attributes of Francis, LaFond, Olsson and Schipper (2004).

The Francis Earnings Attributes are the persistence, predictability and smoothness of a company's earnings over the past years, three of the accounting-based attributes that Francis, LaFond, Olsson and Schipper (2004) relate to the cost of equity; the fourth is the accrual quality. Persistent and predictable earnings are more useful to forecast with, and the paper finds that companies with less favourable attributes have a higher cost of equity.

The formula for the Francis Earnings Attributes starts from a regression of the earnings per share EPS on those of the year before over the N years up to the period, with intercept $$\phi_{0}$$, slope $$\phi_{1}$$ and residual $$\nu_{t}$$. The persistence is the slope, and the predictability the standard deviation of the residuals:

$$
\text{EPS} = \phi_{0} + \phi_{1} \cdot \text{EPS}_{t-1} + \nu_{t}
$$

$$
\text{Persistence} = \phi_{1}
$$

$$
\text{Predictability} = \sqrt{\frac{\sum_{t=1}^{N} \nu_{t}^{2}}{N - 2}}
$$

The smoothness compares how much the earnings vary with how much the cash flows from operations vary, both over the total assets at the start of the year, with std the standard deviation over the same N years:

$$
\text{Smoothness} = \frac{\operatorname{std}\left(\frac{\text{Net Income}}{\text{Total Assets}_{t-1}}\right)}{\operatorname{std}\left(\frac{\text{Cash Flow from Operations}}{\text{Total Assets}_{t-1}}\right)}
$$

Where EPS is the net income from continuing operations (the earnings before extraordinary items of the paper) over the weighted average shares, and the net income in the smoothness is that same income. A persistence near 1 means earnings shocks last; larger predictability and smoothness values mean less predictable and less smooth earnings, and as in the paper larger values are less desirable.

The Leuz Earnings Management Measures show how much management smooths the reported earnings with accruals instead of letting them follow the cash flows. Leuz, Nanda and Wysocki (2003) built them to compare earnings management across countries and found it to be lower where outside investors are better protected.

The formula for the Leuz Earnings Management Measures starts from the accruals of the balance sheet, as in the paper, with $$\Delta$$ the change from the year before:

$$
\text{Accruals} = (\Delta\text{Current Assets} - \Delta\text{Cash}) - (\Delta\text{Current Liabilities} - \Delta\text{Short Term Debt} - \Delta\text{Taxes Payable}) - \text{Depreciation}
$$

The three measures compare the operating income, the accruals and the cash flows from operations, each over the total assets at the start of the year, over the N years up to the period, with std the standard deviation, Spearman the rank correlation and Median the median over those years:

$$
\text{Operating Earnings Smoothness} = \frac{\operatorname{std}\left(\frac{\text{Operating Income}}{\text{Total Assets}_{t-1}}\right)}{\operatorname{std}\left(\frac{\text{Cash Flow from Operations}}{\text{Total Assets}_{t-1}}\right)}
$$

$$
\text{Accruals and Cash Flow Correlation} = \text{Spearman}\left(\frac{\Delta\text{Accruals}}{\text{Total Assets}_{t-1}}, \frac{\Delta\text{Cash Flow from Operations}}{\text{Total Assets}_{t-1}}\right)
$$

$$
\text{Accruals Magnitude} = \text{Median}\left(\frac{\left\lvert \text{Accruals}\right\rvert}{\left\lvert \text{Cash Flow from Operations}\right\rvert}\right)
$$

The Operating Earnings Smoothness is below 1 when the reported earnings vary less than the cash flows they come from, the Accruals and Cash Flow Correlation is strongly negative when accruals absorb the cash flow shocks, and the Accruals Magnitude shows how large the accruals are next to the cash earnings. Lower smoothness, a more negative correlation and a larger magnitude point at more earnings management.

**Also known as:**

- Francis Earnings Attributes: accounting-based earnings attributes, earnings quality attributes
- Leuz Earnings Management Measures: Leuz earnings management measures

**References:**

- paper | Francis Earnings Attributes: Francis, J., LaFond, R., Olsson, P. M. and Schipper, K. (2004). "Costs of Equity and Earnings Attributes." The Accounting Review, 79(4), 967-1010.
- paper | Leuz Earnings Management Measures: Leuz, C., Nanda, D. and Wysocki, P.D. (2003). "Earnings Management and Investor Protection: An International Comparison." Journal of Financial Economics, 69(3), 505-527.

**Args:**

- <u>method (str, optional):</u> The set of attributes. Options are: "francis" (Francis Earnings
Attributes, the persistence, predictability and smoothness of Francis et al., 2004) and "leuz"
(Leuz Earnings Management Measures, those of Leuz, Nanda and Wysocki, 2003). Defaults to
"francis".
- <u>window (int &#124; None, optional):</u> The number of years of every window, at least 3.
Defaults to None, which is 10 for "francis" (as in the paper) and 5 for "leuz".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the Persistence, Predictability and Smoothness
("francis"), or the Operating Earnings Smoothness, Accruals and Cash Flow Correlation
and Accruals Magnitude ("leuz").

**Notes:**

- The windows only use the years up to the period (no look-ahead) and need every one of
them, plus the year before for the lagged EPS and the beginning total assets: set a
`start_date` at least `window` + 1 years back.
- The net income from continuing operations falls back on the net income where the
statements do not report it.
- On quarterly data the flows are summed over the trailing twelve months and the years of
the window are four quarters apart.
- The windows cover the `window` years up to the period (N in the formulas), and the
standard deviations are sample standard deviations (with $$n - 1$$ in the denominator).
- Leuz, Nanda and Wysocki measure their earnings management per country over its
companies; here the measures are per company over the years of the window.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2010-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_earnings_attributes()
```

Which returns:

|      |                |    2018 |    2019 |   2020 |   2021 |   2022 |   2023 |   2024 |   2025 |
|:-----|:---------------|--------:|--------:|-------:|-------:|-------:|-------:|-------:|-------:|
| AAPL | Persistence    |  0.9719 |  0.8779 | 0.8644 | 1.3562 | 1.1528 | 0.9926 | 0.9229 | 1.015  |
| AAPL | Predictability |  0.3459 |  0.3408 | 0.3384 | 0.7336 | 0.7608 | 0.7721 | 0.7744 | 0.8457 |
| AAPL | Smoothness     |  0.7622 |  0.7474 | 0.7391 | 0.8799 | 0.8643 | 0.9365 | 0.9284 | 1.1048 |
| MSFT | Persistence    | -0.0581 | -0.3582 | 0.6982 | 1.1725 | 1.1663 | 1.0312 | 1.0803 | 1.0464 |
| MSFT | Predictability |  0.5798 |  1.0244 | 1.2588 | 1.4298 | 1.3595 | 1.4282 | 1.4569 | 1.2686 |
| MSFT | Smoothness     |  1.2413 |  1.2008 | 1.2202 | 1.1846 | 1.5726 | 1.616  | 1.4189 | 1.3102 |

---

## get_graham_criteria
Calculate the seven criteria Benjamin Graham sets for the stocks of the defensive investor in The Intelligent Investor (chapter 14), with the number met.

Benjamin Graham's criteria for the defensive investor are seven tests a stock should pass: an adequate size, a strong financial condition, earnings stability, a dividend record, earnings growth, a moderate price to earnings and a moderate price to assets. Graham meant them as a minimum of quality and a maximum of price for an investor who does not want to analyse companies in depth.

The strong financial condition asks for current assets of at least twice the current liabilities and long term debt of at most the net current assets, the earnings growth for a recent EPS at least a third above the past one, and the moderate price to assets for a positive recent EPS and book value, with Graham's 15 times earnings and 1.5 times book value (a lower multiple of the one allowing a higher multiple of the other).

The formula for the Graham criteria is as follows:

$$
\text{Recent EPS} = \frac{\text{EPS} + \text{EPS}_{t-1} + \text{EPS}_{t-2}}{3}
$$

$$
\text{Past EPS} = \frac{\text{EPS}_{t-10} + \text{EPS}_{t-11} + \text{EPS}_{t-12}}{3}
$$

$$
\text{Adequate Size} = 1 \quad \text{if } \text{Revenue} \geq \texttt{minimum\_revenue}
$$

$$
\text{Strong Financial Condition} = 1 \quad \text{if } \min\left(\text{Current Assets} - 2 \cdot \text{Current Liabilities}, \text{Current Assets} - \text{Current Liabilities} - \text{Long Term Debt}\right) \geq 0
$$

$$
\text{Earnings Stability} = 1 \quad \text{if } \min\left(\text{Net Income}_{t-j}\right) > 0
$$

$$
\text{Dividend Record} = 1 \quad \text{if } \min\left(\left\lvert \text{Dividends Paid}_{t-j}\right\rvert\right) > 0
$$

$$
\text{Earnings Growth} = 1 \quad \text{if } \text{Recent EPS} \geq \text{Past EPS} + \frac{\left\lvert \text{Past EPS}\right\rvert}{3}
$$

$$
\text{Moderate Price to Earnings} = 1 \quad \text{if } \text{Price} \leq 15 \cdot \text{Recent EPS}
$$

$$
\text{Moderate Price to Assets} = 1 \quad \text{if } \frac{\frac{\text{Price}}{\text{Recent EPS}} \cdot \text{Price}}{\text{Book Value per Share}} \leq 22.5
$$

$$
\text{Criteria Met} = \sum_{c=1}^{7} \text{Criterion}_{c}
$$

Where Recent EPS is the average EPS of the last 3 years and Past EPS that of the 3 years ending ten years earlier, (t-j) is j years earlier, and the minimum runs over the past 10 years ($$j = 0$$ to 9) for the earnings stability and the past 20 years ($$j = 0$$ to 19) for the dividend record. Every criterion is 1 when the condition of its line holds and 0 when not; Criteria Met adds the criteria that could be evaluated, and Criteria Evaluated is their number.

A higher Criteria Met means the stock passes more of Graham's tests, with seven the most. It is read against Criteria Evaluated, because a company with less data is tested on fewer criteria and its count is not comparable with a full one. Graham meant the criteria as a minimum, so a 0 in one of the seven columns names the test a company failed.

**Also known as:** Graham defensive investor criteria, Graham screen, Graham's seven criteria, defensive stock selection.

**References:**

- paper | Graham, B. (1973). "The Intelligent Investor." Harper & Row, 4th revised edition, chapter 14 (Stock Selection for the Defensive Investor).

**Args:**

- <u>minimum_revenue (float, optional):</u> The yearly revenue of the size criterion, in the
reporting currency. Graham asked for at least $100 million of sales for an
industrial company in 1971, about $800 million in 2025 prices (the US consumer price
index rose about eightfold). Defaults to 800,000,000.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and period the seven criteria (1, 0 or NaN), Criteria Met and
Criteria Evaluated.

**Notes:**

- A criterion is NaN when the statements do not go back far enough (the dividend record
needs 20 years of statements, the earnings growth 13).
- Graham's criteria for public utilities differ (debt below twice the equity at book
value instead of the current ratio); these are the criteria for industrial companies.
- The price is the close at the end of the fiscal period (traded, adjusted for splits),
the EPS the diluted EPS and the book value the Total Shareholder Equity over the diluted
weighted average shares. The dividend record counts a year with dividends paid on the
cash flow statement.
- On quarterly data the flows are summed over the trailing twelve months and the years
are four quarters apart.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "JNJ", "PG"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2000-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_graham_criteria().loc["KO"].iloc[:, -3:]
```

Which returns:

|                            |   2023 |   2024 |   2025 |
|:---------------------------|-------:|-------:|-------:|
| Adequate Size              |      1 |      1 |      1 |
| Strong Financial Condition |      0 |      0 |      0 |
| Earnings Stability         |      1 |      1 |      1 |
| Dividend Record            |      1 |      1 |      1 |
| Earnings Growth            |      0 |      0 |      1 |
| Moderate Price to Earnings |      0 |      0 |      0 |
| Moderate Price to Assets   |      0 |      0 |      0 |
| Criteria Met               |      3 |      3 |      4 |
| Criteria Evaluated         |      7 |      7 |      7 |

---

## get_accruals_ratio
Calculate the accruals ratios: the part of earnings that is not backed by cash, relative to the average of the total assets at the start and the end of the year.

The accruals ratio is the part of a company's earnings that is not backed by cash, relative to its average total assets. Richard Sloan showed that earnings driven by accruals are less persistent than cash earnings and that companies with high accruals earn lower future returns (the accrual anomaly).

The formula for the accruals ratios is as follows:

$$
\text{Balance Sheet Accruals Ratio} = \frac{(\Delta\text{Current Assets} - \Delta\text{Cash}) - (\Delta\text{Current Liabilities} - \Delta\text{Short Term Debt} - \Delta\text{Taxes Payable}) - \text{Depreciation}}{\text{Average Total Assets}}
$$

$$
\text{Cash Flow Accruals Ratio} = \frac{\text{Net Income} - \text{Cash Flow from Operations} - \text{Cash Flow from Investing}}{\text{Average Total Assets}}
$$

Where $$\Delta$$ is the change over the year.

The balance sheet version is Sloan's (1996). The cash flow version, earnings minus free cash flow, takes the accruals from the cash flow statement instead: Hribar and Collins (2002) showed that balance sheet changes misstate accruals when a company acquires, divests or discontinues operations (their own measure is earnings before extraordinary items minus cash flow from operations), and subtracting the investing cash flow as well counts the investment in long-term operating assets as an accrual, as the broad accruals of Richardson, Sloan, Soliman and Tuna (2005) do.

A higher accruals ratio means more of the earnings are not backed by cash, and Sloan links high accruals to lower future returns, so values near zero or negative are a sign of high earnings quality. The two versions count different things: Hribar and Collins (2002) show that balance sheet changes misstate accruals when a company acquires or divests, which the cash flow version avoids, so where they disagree the cash flow version is the better guide.

**Also known as:** Sloan ratio, accrual ratio.

**References:**

- paper | Sloan, R.G. (1996). "Do Stock Prices Fully Reflect Information in Accruals and Cash Flows about Future Earnings?" The Accounting Review, 71(3), 289-315.
- paper | Hribar, P. and Collins, D.W. (2002). "Errors in Estimating Accruals: Implications for Empirical Research." Journal of Accounting Research, 40(1), 105-134.
- paper | Richardson, S.A., Sloan, R.G., Soliman, M.T. and Tuna, I. (2005). "Accrual Reliability, Earnings Persistence and Stock Prices." Journal of Accounting and Economics, 39(3), 437-485.

**Args:**

- <u>trailing (int &#124; None, optional):</u> Sum the flows over this many periods (e.g. 4
quarters, a trailing twelve months) and compare with the values `trailing`
periods back, so that with quarterly data every change is year over year.
Balance sheet items are taken at the period end. The window counts calendar
periods, so a period without a report makes it NaN. Defaults to None, which
is 4 for quarterly data (a year) and 1 otherwise; pass 1 for quarterly data
to compare quarter over quarter.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the Balance Sheet Accruals Ratio and the Cash
Flow Accruals Ratio.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_accruals_ratio()
```

Which returns:

|      |                              |    2021 |    2022 |    2023 |    2024 |    2025 |
|:-----|:-----------------------------|--------:|--------:|--------:|--------:|--------:|
| AAPL | Balance Sheet Accruals Ratio | -0.1047 | -0.0446 | -0.0115 | -0.0285 | -0.108  |
| AAPL | Cash Flow Accruals Ratio     |  0.0154 |  0      | -0.0489 | -0.0765 | -0.0405 |
| MSFT | Balance Sheet Accruals Ratio | -0.0687 | -0.1109 | -0.0683 | -0.1017 | -0.0735 |
| MSFT | Cash Flow Accruals Ratio     |  0.0381 |  0.0401 |  0.0192 |  0.144  |  0.0677 |

---

## get_discretionary_accruals
Calculate the discretionary accruals of the modified Jones model.

Discretionary accruals are the part of a company's accruals that its change in revenues and its fixed assets do not explain, and that is therefore attributed to management's discretion. Jones (1991) modelled the accruals a company needs as a function of its change in revenues (working capital moves with sales) and its property, plant and equipment (depreciation). Dechow, Sloan and Sweeney (1995) subtracted the change in receivables from the change in revenues, because revenue booked on credit can itself be managed, and found this modified model the most powerful at detecting earnings management.

The formula for the modified Jones model is as follows:

$$
\text{Total Accruals} = \frac{\text{Net Income} - \text{Cash Flow from Operations}}{\text{Total Assets}_{t-1}}
$$

$$
\text{Total Accruals} = \frac{a_{1} \cdot 1}{A_{t-1}} + \frac{a_{2} \cdot \Delta\text{Revenue}}{A_{t-1}} + \frac{a_{3} \cdot \text{PPE}}{A_{t-1}} + e
$$

$$
\text{Non Discretionary Accruals} = \frac{a_{1} \cdot 1}{A_{t-1}} + \frac{a_{2} \cdot (\Delta\text{Revenue} - \Delta\text{Receivables})}{A_{t-1}} + \frac{a_{3} \cdot \text{PPE}}{A_{t-1}}
$$

$$
\text{Discretionary Accruals} = \text{Total Accruals} - \text{Non Discretionary Accruals}
$$

$$
\text{Discretionary Accruals to Net Income} = \frac{\text{Discretionary Accruals} \cdot A_{t-1}}{\left\lvert \text{Net Income}\right\rvert}
$$

Where $$A_{t-1}$$ is the total assets at the start of the year, Delta Revenue and Delta Receivables the changes over the year and PPE the property, plant and equipment at the end of it. The regression of the Total Accruals on the scaled inverse assets, revenue change and PPE is the estimation (Jones, 1991). The coefficients $$a_{1}$$, $$a_{2}$$ and $$a_{3}$$ are estimated with ordinary least squares without an intercept, as in Jones (1991); with an intercept a constant $$a_{0}$$ is added to the estimation and the Non-Discretionary Accruals (Kothari, Leone and Wasley, 2005).

Large positive discretionary accruals point at earnings that were managed up.

**Also known as:** modified Jones model, abnormal accruals, Jones model, earnings management, percent discretionary accruals.

**References:**

- paper | Jones, J.J. (1991). "Earnings Management During Import Relief Investigations." Journal of Accounting Research, 29(2), 193-228.
- paper | Dechow, P.M., Sloan, R.G. and Sweeney, A.P. (1995). "Detecting Earnings Management." The Accounting Review, 70(2), 193-225.
- paper | Kothari, S.P., Leone, A.J. and Wasley, C.E. (2005). "Performance Matched Discretionary Accrual Measures." Journal of Accounting and Economics, 39(1), 163-197.
- paper | Hafzalla, N., Lundholm, R. and Van Winkle, E.M. (2011). "Percent Accruals." The Accounting Review, 86(1), 209-236.
- paper | Hribar, P. and Collins, D.W. (2002). "Errors in Estimating Accruals: Implications for Empirical Research." Journal of Accounting Research, 40(1), 105-134.
- library | Referenced against statsmodels' [OLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html){:target="_blank"} (time series)
- library | Referenced against statsmodels' [OLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html){:target="_blank"} (with an intercept)

**Args:**

- <u>method (str, optional):</u> How the coefficients are estimated. Options are: "time_series" (for every year
on the company's own earlier years, as Jones (1991) and Dechow, Sloan and Sweeney (1995) did, with
the change in revenues in the estimation and the change in receivables subtracted only for the year
itself), "cross_section" (per year across the tickers of the Toolkit, with the change in revenues
minus the change in receivables in the estimation as well, which is meaningful with many companies
of one industry). Defaults to "time_series".
- <u>min_observations (int, optional):</u> The fewest observations a regression is
estimated on: earlier years of the company with "time_series", tickers with
"cross_section". At least the number of coefficients: 3, or 4 with an
intercept. Defaults to 10, the minimum estimation period of Dechow, Sloan and
Sweeney (1995).
- <u>intercept (bool, optional):</u> Whether to add a constant to the regression, as
Kothari, Leone and Wasley (2005) do, in both methods. It removes the average
level of the accruals from the other coefficients at the cost of a degree of
freedom (one observation more is needed). Defaults to False, the formulation
of Jones (1991) and Dechow, Sloan and Sweeney (1995).
- <u>trailing (int &#124; None, optional):</u> Sum the flows over this many periods (e.g. 4
quarters, a trailing twelve months) and compare with the values `trailing`
periods back, so that with quarterly data every change is year over year.
Balance sheet items are taken at the period end. The window counts calendar
periods, so a period without a report makes it NaN. Defaults to None, which
is 4 for quarterly data (a year) and 1 otherwise; pass 1 for quarterly data
to compare quarter over quarter.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the Total Accruals, Non-Discretionary
Accruals and Discretionary Accruals, as a share of the total assets at the start
of the period, and the Discretionary Accruals to Net Income, the discretionary
accruals as a share of the absolute net income (Hafzalla, Lundholm and Van Winkle,
2011). The last three are NaN where fewer than `min_observations` observations are
available.

**Notes:**

- Total accruals are Net Income minus Cash Flow from Operations, the cash flow form
of Hribar and Collins (2002) that the Beneish M-Score's Total Accruals to Total
Assets also uses; Jones (1991) and Dechow, Sloan and Sweeney (1995) derived them
from balance sheet changes, which misstate them around acquisitions and
divestitures.
- Jones (1991) uses gross property, plant and equipment. Where a company's
statements report no gross amount (Financial Modeling Prep's do not), the net
amount is used in every year, as switching between the two would move the ratio.
- The time series design estimates every year on the years before it only (an
expanding window ending a year earlier), so there is no look-ahead. With the
default of 10 observations, the first discretionary accruals are in the twelfth
year of statements (a year for the beginning assets and ten to estimate on), so set
a `start_date` well over a decade back; the Toolkit's data plan may cover fewer
years, in which case only the Total Accruals are returned. Lowering
`min_observations` gives earlier but noisier estimates.
- The cross-section design uses the companies of the same year, so it needs at
least `min_observations` tickers that report every input. Kothari, Leone and
Wasley (2005) estimate it per industry and year with an intercept, which the
intercept option does.
- Without an intercept the PPE term carries the average level of the accruals, so a
company whose PPE intensity or size trends away from its estimation years gets
discretionary accruals of one sign. In the example below AAPL's and MSFT's PPE
averaged about 0.11 of their beginning assets in the estimation years and is 0.15
to 0.17 (AAPL) and 0.24 to 0.45 (MSFT) in the years shown, where their
discretionary accruals are positive in every year. An intercept removes this
level bias within the estimation years at the cost of a degree of freedom, and
gives both companies discretionary accruals of either sign in these years.
- The expanding window of the time series design starts at the first year loaded,
so the estimates, and with them the discretionary accruals, depend on the
`start_date` of the Toolkit.
- On quarterly data the flows are summed over the trailing twelve months and the
time series estimation uses the same quarter of earlier years, so that the
observations do not overlap.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2005-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_discretionary_accruals().loc[:, "2021":]
```

Which returns:

|      |                                      |    2021 |    2022 |    2023 |    2024 |    2025 |
|:-----|:-------------------------------------|--------:|--------:|--------:|--------:|--------:|
| AAPL | Total Accruals                       | -0.0289 | -0.0637 | -0.0384 | -0.0695 |  0.0014 |
| AAPL | Non-Discretionary Accruals           | -0.1208 | -0.084  | -0.0696 | -0.0707 | -0.0794 |
| AAPL | Discretionary Accruals               |  0.0919 |  0.0203 |  0.0312 |  0.0012 |  0.0808 |
| AAPL | Discretionary Accruals to Net Income |  0.3142 |  0.0714 |  0.1135 |  0.0044 |  0.2634 |
| MSFT | Total Accruals                       | -0.0513 | -0.0488 | -0.0417 | -0.0738 | -0.067  |
| MSFT | Non-Discretionary Accruals           | -0.1076 | -0.0973 | -0.1047 | -0.0961 | -0.1061 |
| MSFT | Discretionary Accruals               |  0.0563 |  0.0485 |  0.063  |  0.0223 |  0.039  |
| MSFT | Discretionary Accruals to Net Income |  0.2769 |  0.2224 |  0.3175 |  0.104  |  0.1964 |

---

## get_accrual_components
Calculate the accrual components of Richardson, Sloan, Soliman and Tuna (2005): which changes in the balance sheet make up a company's total accruals, each over the average total assets.

The accrual components of Richardson, Sloan, Soliman and Tuna (2005) show which changes in the balance sheet make up a company's total accruals. Sloan (1996) measured the accruals as the change in working capital. Richardson et al. widen them to every part of the balance sheet that is not cash, split into operating and financial assets and liabilities, and rank the parts by how reliably they can be measured: the working capital and non-current operating parts are the least reliable, are the least persistent in earnings and predict the lowest future returns when high.

The components are the asset growth signals of many anomaly studies (Fairfield, Whisenant and Yohn, 2003, find that the growth in net operating assets predicts lower returns as well as the accruals do).

The formula for the accrual components is as follows:

$$
\text{COA} = \text{Current Assets} - \text{Cash and Short Term Investments}
$$

$$
\text{COL} = \text{Current Liabilities} - \text{Short Term Debt}
$$

$$
\text{NCOA} = \text{Total Assets} - \text{Current Assets} - \text{Long Term Investments}
$$

$$
\text{NCOL} = \text{Total Liabilities} - \text{Current Liabilities} - \text{Long Term Debt}
$$

$$
\text{FINL} = \text{Short Term Debt} + \text{Long Term Debt} + \text{Preferred Stock}
$$

$$
\text{Change in Working Capital} = \Delta\text{COA} - \Delta\text{COL}
$$

$$
\text{Change in Net Non Current Operating Assets} = \Delta\text{NCOA} - \Delta\text{NCOL}
$$

$$
\text{Change in Net Financial Assets} = \Delta\text{Short Term Investments} + \Delta\text{Long Term Investments} - \Delta\text{FINL}
$$

$$
\text{Total Accruals} = \text{Change in Working Capital} + \text{Change in Net Non Current Operating Assets} + \text{Change in Net Financial Assets}
$$

Where COA are the Current Operating Assets, COL the Current Operating Liabilities, NCOA the Non-Current Operating Assets, NCOL the Non-Current Operating Liabilities, FINL the Financial Liabilities and Delta the change over the year. Every change is over the average of the total assets at the start and the end of the year. The total accruals are the change in the common equity other than the cash, the change of Total Assets - Total Liabilities - Preferred Stock - Cash, with the short term investments counted as financial assets.

Each component shows how much of the total accruals comes from that part of the balance sheet, scaled by the average total assets, so the components add up to the total. Richardson et al. (2005) study how persistent each part is in earnings, so the parts are worth reading one by one rather than only through their total. A negative component offsets accruals from the other parts, and the total is the figure to compare with the balance sheet accruals ratio.

**Also known as:** Richardson accruals, total accruals, change in net operating assets, change in working capital, change in net financial assets, balance sheet accruals.

**References:**

- paper | Richardson, S.A., Sloan, R.G., Soliman, M.T. and Tuna, I. (2005). "Accrual Reliability, Earnings Persistence and Stock Prices." Journal of Accounting and Economics, 39(3), 437-485.
- paper | Sloan, R.G. (1996). "Do Stock Prices Fully Reflect Information in Accruals and Cash Flows about Future Earnings?" The Accounting Review, 71(3), 289-315.
- paper | Fairfield, P.M., Whisenant, J.S. and Yohn, T.L. (2003). "Accrued Earnings and Growth: Implications for Future Profitability and Market Mispricing." The Accounting Review, 78(1), 353-371.

**Args:**

- <u>trailing (int &#124; None, optional):</u> The number of periods back the changes are taken
over. Defaults to None, which is 4 for quarterly data (a year) and 1 otherwise;
pass 1 for quarterly data to compare quarter over quarter.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the changes in the Current Operating Assets,
Current Operating Liabilities, Working Capital, Non-Current Operating Assets,
Non-Current Operating Liabilities, Net Non-Current Operating Assets, Short Term
Investments, Long Term Investments, Financial Liabilities and Net Financial Assets,
and the Total Accruals, each a decimal of the average total assets.

**Notes:**

- A short or long term investment, debt or preferred stock that is not reported counts
as none.
- Richardson et al. measure the components from Compustat items; the statements here
put leases in the debt where the company does, which makes them financial liabilities.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_accrual_components()
```

Which returns:

|      |                                             |    2021 |    2022 |    2023 |    2024 |    2025 |
|:-----|:--------------------------------------------|--------:|--------:|--------:|--------:|--------:|
| AAPL | Change in Current Operating Assets          |  0.0576 |  0.0424 | -0.0144 |  0.0162 |  0.015  |
| AAPL | Change in Current Operating Liabilities     |  0.0541 |  0.0654 | -0.0096 |  0.0725 | -0.0282 |
| AAPL | Change in Working Capital                   |  0.0035 | -0.023  | -0.0049 | -0.0563 |  0.0432 |
| AAPL | Change in Non-Current Operating Assets      |  0.0267 |  0.0235 |  0.0338 |  0.0336 |  0.036  |
| AAPL | Change in Non-Current Operating Liabilities | -0.0035 | -0.0119 |  0.002  | -0.011  | -0.012  |
| AAPL | Change in Net Non-Current Operating Assets  |  0.0301 |  0.0354 |  0.0318 |  0.0446 |  0.048  |
| AAPL | Change in Short Term Investments            | -0.0748 | -0.0086 |  0.0197 |  0.0101 | -0.0455 |
| AAPL | Change in Long Term Investments             |  0.08   | -0.0201 | -0.0575 | -0.0253 | -0.038  |
| AAPL | Change in Financial Liabilities             |  0.0364 | -0.0132 | -0.0255 | -0.0124 | -0.022  |
| AAPL | Change in Net Financial Assets              | -0.0312 | -0.0155 | -0.0123 | -0.0027 | -0.0614 |
| AAPL | Total Accruals                              |  0.0025 | -0.0032 |  0.0146 | -0.0144 |  0.0298 |
| MSFT | Change in Current Operating Assets          |  0.0276 |  0.0309 |  0.0208 |  0.0242 |  0.0219 |
| MSFT | Change in Current Operating Liabilities     |  0.0379 |  0.0336 |  0.0169 |  0.0377 |  0.0387 |
| MSFT | Change in Working Capital                   | -0.0103 | -0.0028 |  0.0039 | -0.0135 | -0.0168 |
| MSFT | Change in Non-Current Operating Assets      |  0.0849 |  0.1285 |  0.0761 |  0.2597 |  0.1324 |
| MSFT | Change in Non-Current Operating Liabilities |  0.0061 |  0.0089 |  0.0088 |  0.0348 |  0.0326 |
| MSFT | Change in Net Non-Current Operating Assets  |  0.0788 |  0.1195 |  0.0673 |  0.2248 |  0.0998 |
| MSFT | Change in Short Term Investments            | -0.0218 | -0.0722 | -0.0367 | -0.0418 |  0.0125 |
| MSFT | Change in Long Term Investments             |  0.0095 |  0.0026 |  0.0077 |  0.0102 |  0.0009 |
| MSFT | Change in Financial Liabilities             | -0.0163 | -0.0239 | -0.0065 |  0.0095 | -0.015  |
| MSFT | Change in Net Financial Assets              |  0.004  | -0.0456 | -0.0225 | -0.0411 |  0.0285 |
| MSFT | Total Accruals                              |  0.0725 |  0.0711 |  0.0487 |  0.1702 |  0.1115 |

---

## get_accounting_conservatism
Calculate the accounting conservatism of Givoly and Hayn (2000): how much of a company's losses and write-downs it recognizes before its gains, measured by its accumulated negative non-operating accruals.

Accounting conservatism is the habit of recognizing bad news early (impairments, provisions, restructuring charges) and good news only when realized. Those charges are accruals outside the working capital, so a company that is conservative keeps negative non-operating accruals for years, while the operating accruals reverse with its working capital. Givoly and Hayn (2000) measure conservatism with those accumulated non-operating accruals, and found that those of US companies turned increasingly negative from the 1980s, a sign of more conservative reporting.

The formula for the accounting conservatism is as follows:

$$
\text{Total Accruals} = \text{Net Income} + \text{Depreciation and Amortization} - \text{Cash Flow from Operations}
$$

$$
\text{Operating Accruals} = \Delta\text{Accounts Receivable} + \Delta\text{Inventory} + \Delta\text{Prepaids} - \Delta\text{Accounts Payable} - \Delta\text{Taxes Payable}
$$

$$
\text{Non Operating Accruals} = \text{Total Accruals} - \text{Operating Accruals}
$$

$$
\text{Conservatism} = -\frac{\sum_{j=0}^{Y - 1} \text{Non Operating Accruals}_{t-j}}{\text{Average Total Assets}}
$$

$$
\text{Average Total Assets} = \frac{\sum_{j=0}^{Y - 1} \text{Total Assets}_{t-j}}{Y}
$$

Where $$\Delta$$ is the change over the year, (t-j) j years earlier and Y the number of years accumulated.

A higher value means more conservative accounting; a negative value means the company booked more non-operating gains than charges over the years.

**Also known as:** Givoly-Hayn conservatism, negative accruals, non-operating accruals, conditional conservatism.

**References:**

- paper | Givoly, D. and Hayn, C. (2000). "The Changing Time-Series Properties of Earnings, Cash Flows and Accruals: Has Financial Reporting Become More Conservative?" Journal of Accounting and Economics, 29(3), 287-320.

**Args:**

- <u>years (int, optional):</u> The number of years the non-operating accruals are
accumulated over; Givoly and Hayn use 3. Defaults to 3.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker the Accounting Conservatism per period, a decimal of the
average total assets.

**Notes:**

- The window needs `years` years of flows and the year before the first for the
changes in working capital: set a `start_date` at least `years` + 1 years back.
- A working capital item that is not reported counts as none.
- On quarterly data the flows are summed over the trailing twelve months and the years
of the window are four quarters apart.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_accounting_conservatism().loc[:, "2021":]
```

Which returns:

|      |                         |   2021 |   2022 |   2023 |    2024 |   2025 |
|:-----|:------------------------|-------:|-------:|-------:|--------:|-------:|
| AAPL | Accounting Conservatism | 0.0554 | 0.0093 | -0.006 | -0.0185 | 0.0447 |
| MSFT | Accounting Conservatism | 0.0442 | 0.0528 |  0.045 |  0.0445 | 0.0541 |

---

## get_benford_score
Calculate how closely the first digits of a company's reported numbers follow Benford's law, a test of whether its financial statements look manipulated or in error.

Benford's law describes how first digits are spread in many sets of naturally occurring numbers, such as the items of financial statements: the first digit is far more often small than large, a 1 in 30.1% of the numbers and a 9 in only 4.6%, a share of log10(1 + 1/d) for digit d (Benford, 1938). Numbers that were made up, rounded to targets or misstated tend to be spread more evenly, which makes the law a test of whether financial statements look manipulated or in error.

Amiram, Bozanic and Rouen (2015) call the mean absolute deviation of the first digits of all of a company's statement items in a year its Financial Statement Divergence (FSD) score, and find it higher before restatements and for companies with lower-quality earnings. Nigrini (2012) gives the ranges of the deviation that conform to the law.

The formula for the Benford score is as follows:

$$
\text{Expected Share}_{d} = \frac{\ln\left(1 + \frac{1}{d}\right)}{\ln\left(10\right)}
$$

$$
\text{Mean Absolute Deviation} = \frac{\sum_{d=1}^{9} \left\lvert \text{Actual Share}_{d} - \text{Expected Share}_{d}\right\rvert}{9}
$$

$$
\text{Kolmogorov Smirnov Statistic} = \max\left(\left\lvert \sum_{j=1}^{d} \text{Actual Share}_{j} - \sum_{j=1}^{d} \text{Expected Share}_{j}\right\rvert\right)
$$

$$
\text{Critical Value} = \frac{1.36}{\sqrt{N}}
$$

Where the first digit d runs from 1 to 9, the maximum runs over d, the Mean Absolute Deviation is the FSD Score, and N is the number of items. The Critical Value is the Kolmogorov-Smirnov statistic above which the digits depart from Benford's law at the 5% level.

A higher Mean Absolute Deviation means the first digits of the company's items depart further from Benford's law, which Amiram, Bozanic and Rouen link to restatements and lower earnings quality. A Kolmogorov-Smirnov statistic above its critical value means the digits depart from the law at the 5% level, and the critical value shrinks as the number of items grows, so a company with many items is flagged for smaller departures. A departure is a reason to look at the statements, not evidence of misstatement.

**Also known as:** Benford's law, first digit test, FSD score, financial statement divergence, digit analysis.

**References:**

- paper | Benford, F. (1938). "The Law of Anomalous Numbers." Proceedings of the American Philosophical Society, 78(4), 551-572.
- paper | Nigrini, M.J. (2012). Benford's Law: Applications for Forensic Accounting, Auditing, and Fraud Detection. Wiley.
- paper | Amiram, D., Bozanic, Z. and Rouen, E. (2015). "Financial Statement Errors: Evidence from the Distributional Properties of Financial Statement Numbers." Review of Accounting Studies, 20(4), 1540-1593.

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and period the number of Items, the Mean Absolute Deviation
(FSD Score), the Kolmogorov-Smirnov Statistic and its Critical Value.

**Notes:**

- Every item of the balance sheet, income statement and cash flow statement of the
period counts, as in Amiram et al., with the absolute value of negative items. Items
below 1 (per-share amounts in cents, ratios) and zeros are left out.
- A year of statements holds about a hundred numbers, too few for Nigrini's (2012)
conformity ranges of the mean absolute deviation (0.006, 0.012 and 0.015 for first
digits), which were set for large sets of numbers and which nearly every company
exceeds at this size. The Kolmogorov-Smirnov test, which Amiram et al. use as well,
takes the number of items into account; the FSD score is meant to be compared across
companies and years.
- The subtotals of the statements are sums of their items; Amiram et al. use all of
the items in the same way.
- Translating the statements into another currency (`convert_currency`) multiplies
every number by one rate, to which Benford's law is invariant on the whole, but it
changes the digits of each number.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_benford_score()
```

Which returns:

|      |                              |     2021 |     2022 |     2023 |     2024 |     2025 |
|:-----|:-----------------------------|---------:|---------:|---------:|---------:|---------:|
| AAPL | Items                        |  97      |  99      |  97      |  95      |  95      |
| AAPL | Mean Absolute Deviation      |   0.0313 |   0.0315 |   0.0361 |   0.0264 |   0.032  |
| AAPL | Kolmogorov-Smirnov Statistic |   0.1217 |   0.0828 |   0.0701 |   0.0806 |   0.0767 |
| AAPL | Critical Value               |   0.1381 |   0.1367 |   0.1381 |   0.1395 |   0.1395 |
| MSFT | Items                        | 103      | 103      | 103      | 104      | 103      |
| MSFT | Mean Absolute Deviation      |   0.0318 |   0.0279 |   0.0393 |   0.028  |   0.0305 |
| MSFT | Kolmogorov-Smirnov Statistic |   0.0888 |   0.0878 |   0.0684 |   0.0613 |   0.0403 |
| MSFT | Critical Value               |   0.134  |   0.134  |   0.134  |   0.1334 |   0.134  |

---

## get_earnings_consistency
Calculate how steadily a company's earnings per share grow: the number of periods in a row they rose against a year earlier, and how consistent their changes were.

Earnings consistency describes how steadily a company's earnings per share grow: how many periods in a row they rose against a year earlier, and how consistent their changes were. Loh and Warachka (2012) find that investors underreact to a streak of good earnings news, so that companies whose earnings rose for several quarters in a row keep earning higher returns, and Alwathainani (2009) that companies whose earnings grew consistently over the past years outperform those whose growth was erratic. Both are momentum signals of the earnings rather than the price.

The formula for the earnings consistency is as follows:

$$
\Delta\text{EPS} = \text{EPS} - \text{EPS}_{t-k}
$$

$$
\text{Earnings Increase Streak} = \min\left(\text{Earnings Increase Streak}_{t-1} + 1, 8\right) \quad \text{if } \Delta\text{EPS} > 0
$$

$$
\text{Earnings Increase Streak} = 0 \quad \text{if } \Delta\text{EPS} \leq 0
$$

$$
\text{Earnings Consistency} = \frac{\operatorname{mean}\left(\Delta\text{EPS}\right)}{\operatorname{mean}\left(\left\lvert \Delta\text{EPS}\right\rvert\right)}
$$

Where EPS(t-k) is the EPS a year earlier, so the streak counts the consecutive periods up to t with a rise, up to 8. The means run over the window of years up to t, so the consistency runs from -1 (every change a decline) to 1 (every change an increase).

A higher earnings consistency means the changes in EPS over the window were more often rises on balance: 1 when every change is an increase, -1 when every change is a decline, and values near zero where rises and falls offset each other. The streak is capped at 8 periods and resets to zero at the first period without a rise, so a long run reads as 8. Read the two together, since the streak looks only at the latest run of rises while the consistency looks at the whole window.

**Also known as:** earnings streak, number of earnings increases, earnings consistency, consecutive earnings increases.

**References:**

- paper | Loh, R.K. and Warachka, M. (2012). "Streaks in Earnings Surprises and the Cross-Section of Stock Returns." Management Science, 58(7), 1305-1321.
- paper | Alwathainani, A.M. (2009). "Consistency of Firms' Past Financial Performance Measures and Future Returns." The British Accounting Review, 41(3), 184-196.

**Args:**

- <u>window (int, optional):</u> The number of years of changes in the consistency.
Defaults to 4 (48 months, as Alwathainani).
- <u>diluted (bool, optional):</u> Whether to use the diluted earnings per share, which
falls back on the basic earnings per share where the statements do not report
it. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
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

pd.DataFrame: Per ticker and period the Earnings Increase Streak and the Earnings
Consistency.

**Notes:**

- A period with an unknown change is NaN and starts the streak again.
- With quarterly statements every quarter is compared with the same quarter a year
earlier, as in the papers.
- The streak counts from the first change the statements allow, so it reaches its
true length only when the `start_date` lies before the streak began; it is at most 8,
as in Loh and Warachka.
- The consistency needs `window` years of changes, the `start_date` `window` + 1 years
back.
- A period whose earnings did not change neither extends the streak nor counts as a
decline in the consistency's numerator.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_earnings_consistency().loc[:, "2021":]
```

Which returns:

|      |                          |   2021 |   2022 |   2023 |   2024 |   2025 |
|:-----|:-------------------------|-------:|-------:|-------:|-------:|-------:|
| AAPL | Earnings Increase Streak | 2      | 3      |      4 | 0      | 1      |
| AAPL | Earnings Consistency     | 0.994  | 0.9937 |      1 | 0.9655 | 0.9487 |
| MSFT | Earnings Increase Streak | 3      | 4      |      5 | 6      | 7      |
| MSFT | Earnings Consistency     | 0.6818 | 1      |      1 | 1      | 1      |

---

## get_enterprise_value_breakdown
Calculate the Enterprise Value (EV) breakdown, providing a detailed view of its components.

The Enterprise Value (EV) is the value of a company's operations to all of its capital providers: the market value of its shares plus its debt, preferred equity and minority interest, less the cash and marketable securities it holds. The breakdown shows each of these components for every quarter or year:

- Share Price: The market price per share of the company's stock.
- Market Capitalization (Market Cap): The total value of a company's outstanding common shares, i.e. the share price multiplied by the shares outstanding. Preferred shares are excluded here and enter as their own component below, so that they are counted once rather than twice.
- Debt: The sum of long-term and short-term debt on the company's balance sheet.
- Preferred Equity: The value of preferred shares, if applicable.
- Minority Interest: The share of outside shareholders in the equity of subsidiaries the company controls (usually owns more than 50% of) and consolidates in full.
- Cash and Cash Equivalents: The cash and the investments that are readily convertible to cash within three months, such as money market funds and Treasury bills.
- Short Term Investments: The marketable securities that are not cash equivalents.

Cash and marketable securities are deducted together, as Damodaran does.

The formula for the Enterprise Value breakdown is as follows:

$$
\text{Market Capitalization} = \text{Share Price} \cdot \text{Weighted Average Shares Diluted}
$$

$$
\text{Enterprise Value} = \text{Market Capitalization} + \text{Total Debt} + \text{Preferred Equity} + \text{Minority Interest} - \text{Cash and Cash Equivalents} - \text{Short Term Investments}
$$

A higher enterprise value than market capitalization means the company carries more debt, preferred equity and minority interest than the cash and marketable securities it holds, so the value of its operations is above the value of its shares. A lower one means net cash. Compare enterprise value with market capitalization to see how much debt, preferred equity and minority interest add to the price of the company, since an enterprise value multiple counts those claims as well. The value can turn negative when the cash and investments exceed the market value of the shares plus the debt, preferred equity and minority interest.

**Also known as:** EV breakdown, enterprise value components, EV bridge.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 18 (earnings multiples).
- paper | [Damodaran, A. "Variables used in Datasets", the definitions of his data sets](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/variable.htm){:target="_blank"}

**Args:**

- <u>diluted (bool, optional):</u> Whether to use diluted shares in the calculation. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: DataFrame containing the Enterprise Value breakdown, including the calculated components.

**Notes:**

- The Enterprise Value is the same as `toolkit.ratios.get_enterprise_value` returns.
- The share price is the traded close at the end of each quarter or year, and the shares
are the Weighted Average Shares without dilution when diluted is False.
- The breakdown is a DataFrame for each company and can show growth values as well.
- All the inputs must be in the same currency and unit for accurate calculations.
- The Enterprise Value is an important metric used for valuation and investment analysis.
It represents the cost of acquiring the entire business: the equity is bought at its market
value, the debt (and any preferred equity and minority interest) is assumed, and the acquired
cash reduces the effective price, which is why cash is subtracted rather than added.
- Enterprise Value only turns negative
when a company's cash exceeds its market capitalization plus its debt, which is a sign of a
cash-rich balance sheet priced below its net cash — not of financial distress. A distressed,
heavily indebted company shows the opposite: an Enterprise Value far above its market
capitalization.
- Understanding the Enterprise Value breakdown can provide insights into the sources of a
company's value and potential risks.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["F"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_enterprise_value_breakdown().loc[
    ["Market Capitalization", "Total Debt", "Cash and Cash Equivalents", "Enterprise Value"]
]
```

Which returns:

|                           |        2021 |        2022 |        2023 |        2024 |        2025 |
|:--------------------------|------------:|------------:|------------:|------------:|------------:|
| Market Capitalization     | 8.37862e+10 | 4.66828e+10 | 4.92598e+10 | 3.98079e+10 | 5.22045e+10 |
| Total Debt                | 1.39485e+11 | 1.40474e+11 | 1.51107e+11 | 1.60862e+11 | 1.67573e+11 |
| Cash and Cash Equivalents | 2.054e+10   | 2.5134e+10  | 2.4862e+10  | 2.2935e+10  | 2.3356e+10  |
| Enterprise Value          | 1.73781e+11 | 1.43012e+11 | 1.60221e+11 | 1.62345e+11 | 1.81318e+11 |

---

## get_tobins_q_ratio
Calculate Tobin's Q Ratio, a valuation metric developed by economist James Tobin that compares the market value of a company to the cost of replacing its assets.

Tobin's Q, developed by the economist James Tobin, compares the market value of a company with the cost of replacing its assets. The market value is that of the equity plus the liabilities, and the total assets stand in for the replacement cost.

The formula for Tobin's Q Ratio is as follows:

$$
\text{Market Value of Equity} = \text{Share Price} \cdot \text{Total Shares Outstanding}
$$

$$
\text{Tobin Q Ratio} = \frac{\text{Market Value of Equity} + \text{Total Liabilities}}{\text{Total Assets}}
$$

Tobin's Q Ratio can be interpreted as follows:

- A Q ratio greater than 1 indicates that the market values the company above the cost of replacing its assets, which can reflect growth expectations, unrecognized intangible value, or overvaluation.
- A Q ratio less than 1 indicates that the market values the company below the cost of replacing its assets, which can reflect undervaluation or declining growth prospects.

Because the book value of assets leaves out most intangibles (brands, software, research), companies built on them show a Q far above 1 without being overvalued in Tobin's sense, so the ratio is most informative within an industry and over time. In macroeconomics the aggregate Q of the corporate sector is read as a signal for investment: a Q above 1 makes new capital worth more than it costs.

**Also known as:** Tobin's Q, Q ratio.

**References:**

- paper | Tobin, James. "A General Equilibrium Approach to Monetary Theory." Journal of Money, Credit and Banking, Vol. 1, No. 1, 1969, pp. 15-29.

**Args:**

- <u>diluted (bool, optional):</u> Whether to use diluted shares in the calculation. Defaults to True.
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: DataFrame containing the Market Value of Equity, Total Liabilities,
Total Assets and Tobin's Q Ratio.

**Notes:**

- This implementation approximates the market value of debt with the book value of
Total Liabilities, and the replacement cost of assets with the book value of Total
Assets, consistent with the simplifications used in the Weighted Average Cost of
Capital calculation elsewhere in this module.
- The market value of equity (the share price at the end of the fiscal period times the
period's weighted average shares) and the balances are taken at the end of the period,
the same date, on yearly and quarterly data alike.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["INTC", "QCOM", "TXN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_tobins_q_ratio().xs("Tobin's Q Ratio", level=1)
```

Which returns:

|      |   2021 |   2022 |   2023 |   2024 |   2025 |
|:-----|-------:|-------:|-------:|-------:|-------:|
| INTC | 1.6797 | 1.0312 | 1.5308 | 0.9076 | 1.178  |
| QCOM | 4.3523 | 3.2533 | 3.0273 | 4.0076 | 4.3057 |
| TXN  | 7.6086 | 6.0875 | 5.3046 | 5.3769 | 5.1094 |

---

## get_weighted_average_cost_of_capital
The Weighted Average Cost of Capital (WACC) is a financial metric used to estimate the cost of capital for a company.

The Weighted Average Cost of Capital (WACC) is the average rate of return a company must pay to its investors for using their capital. It takes into account the cost of both equity and debt, weighted by their respective proportions in the company's capital structure.

The formula for the Weighted Average Cost of Capital is as follows:

$$
\text{Market Value of Equity} = \text{Share Price} \cdot \text{Total Shares Outstanding}
$$

$$
\text{Total Market Value} = \text{Market Value of Equity} + \text{Total Debt}
$$

$$
\text{Cost of Equity} = \text{Risk Free Rate} + \text{Beta} \cdot \text{Market Risk Premium}
$$

$$
\text{Cost of Debt} = \frac{\text{Interest Expense}}{\text{Total Debt}}
$$

$$
\text{WACC} = \left(\frac{\text{Market Value of Equity}}{\text{Total Market Value}}\right) \cdot \text{Cost of Equity} + \left(\frac{\text{Total Debt}}{\text{Total Market Value}}\right) \cdot \text{Cost of Debt} \cdot (1 - \text{Corporate Tax Rate})
$$

The cost of equity (Re) is the return required by the company's shareholders or equity investors, the cost of raising funds by selling equity (such as common stock). It is often estimated with methods like the Capital Asset Pricing Model (CAPM) or the Dividend Discount Model (DDM).

The cost of debt (Rd) is the interest rate the company pays on its outstanding debt, the cost of raising funds through borrowing, such as issuing bonds or taking loans. It is typically based on the prevailing interest rates in the market and the company's creditworthiness.

The corporate tax rate (Tc) is the percentage of a company's profits that is paid in taxes. Interest expenses on debt reduce taxable income, and the tax shield represents the tax savings resulting from these deductions.

The market value of equity (E) is the total value of the company's outstanding shares of common stock, the current stock price times the number of shares outstanding. The market value of debt (D) is the total value of the company's outstanding debt obligations, such as bonds and loans, at the current market price of the debt instruments. The total market value of capital (V) is their sum ($$V = E + D$$), the total value of the company's financing through equity and debt.

Most debt is not traded, so by default the book value of the debt stands in for its market value and the Cost of Debt is the Interest Expense over the Total Debt. With the value of the debt set to its market value, the debt is instead valued as Damodaran (2012, chapter 8) does: as one coupon bond, with the interest expense as its coupon, the book debt as its face value and the average maturity of the debt as its life (five years unless set otherwise), discounted at the pre-tax cost of debt of the company's synthetic rating. Debt taken on when rates were lower is then worth less than its book value, and the Cost of Debt is the rate the company would pay today:

$$
\text{Market Value of Debt} = \frac{\text{Interest Expense} \cdot \left(1 - (1 + k_{d})^{-T}\right)}{k_{d}} + \frac{\text{Total Debt}}{(1 + k_{d})^{T}}
$$

$$
\text{Cost of Debt} = k_{d} = \text{Risk Free Rate} + \text{Default Spread of the synthetic rating}
$$

A higher WACC means investors require more to fund the company, so its future cash flows are worth less today. It is read as the hurdle rate for new investments and the discount rate for the free cash flow to the firm: compare it with the Return on Invested Capital, as a return above the WACC creates value and a return below it destroys value (Damodaran, 2012). Analysts usually build it from forward-looking inputs: a long-term government bond yield, an equity risk premium, a beta measured over several years and the yield on the company's debt. Small changes matter: in a DCF with 2.5% perpetual growth, moving the WACC from 8% to 9% lowers the terminal value by about 15%, so test a range.

**Also known as:** WACC, blended cost of capital, discount rate.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 8.

**Args:**

- <u>show_full_results (bool, optional):</u> Whether to show the full results or just the WACC values.
Defaults to True.
- <u>diluted (bool, optional):</u> Whether to use diluted shares in the calculation. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window counts
calendar periods, so a period without a report makes it NaN. Defaults to None.
- <u>market_risk_premium (float &#124; None, optional):</u> The annual equity risk premium the Cost of Equity
uses. Defaults to None, which takes the equity risk premium of each company's country
(Damodaran's Total Equity Risk Premium, see the market risk premium) and, where that is
not available, the benchmark's average return above the risk-free rate over the company's periods.
- <u>debt_value (str, optional):</u> The value of the debt in the weights. Options are: "book" (the Total Debt,
with the Interest Expense over it as the Cost of Debt), "market" (the debt valued as a coupon bond
at the pre-tax cost of debt of the synthetic credit rating, which is then the Cost of Debt).
Defaults to "book".
- <u>debt_maturity (float, optional):</u> The average maturity of the debt in years, for the market value
of the debt. Defaults to 5.0.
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

pd.DataFrame: DataFrame containing the WACC values.

**Notes:**

- The Cost of Equity follows from the Capital Asset Pricing Model (CAPM): the risk-free rate of
the period plus Beta times the market risk premium. That premium defaults to the equity risk
premium of the company's country (Damodaran's Total Equity Risk Premium, about 4.5% for the
United States), today's premium for every period, as the source keeps no history. Without it (no API key, or a country the
table does not cover) it is the benchmark's average return above the risk-free rate over the
periods of the company's own statements, which a short or strong sample makes large: about 15% a
year for the S&P 500 over 2022-2026. Set `market_risk_premium` to use one premium for every
company. Beta is estimated from the period's daily returns. The market value of a period is taken at
the close of its fiscal period end; for a first period that ends before the start date, that close
and the period's daily returns come from the year before the start date where available, and its
market value is left empty where they do not reach. With quarterly data the rates are per quarter, the
risk-free yield divided by four.
- A company that reports less often than every quarter, such as half-yearly, has quarterly columns whose
Interest Expense covers the time since its previous report (six months), so its quarterly Cost of Debt
is that of six months while its Cost of Equity is a quarter's. The statements hold no interest of a
single quarter, so this is logged as a warning for every such company (detected from how many quarters
lie between its reported columns) rather than adjusted; use yearly data for these companies.
- With `trailing` set, the Interest Expense is summed over the trailing periods, so the
Cost of Debt covers that span, the risk-free rate and premium of the Cost of Equity
are the per-period rates times `trailing` and the Beta is estimated from the daily
returns of the trailing periods. With quarterly data and four trailing quarters, every
rate is an annual rate on a year of daily returns.
- The Market Value of Debt is approximated as the Total Debt, unless the debt is valued at market
value. Its synthetic rating (see the synthetic credit rating) uses Damodaran's table of this year
for every period and the risk free rate of each period, and a period without a rating keeps the
book value of its debt with a Cost of Debt and WACC of NaN.
- The capital weights are taken at the end of the fiscal period, also with `trailing` set: the
Market Value of Equity is the closing share price on that day times the period's weighted
average shares, and the debt is the Total Debt on the balance sheet of that day.
- The Cost of Debt is the Interest Expense divided by the Total Debt at the end of the period,
so debt raised or repaid during the period moves it away from the rate on the average debt
outstanding. A period with debt but an Interest Expense of 0 (financial statements that
include the interest in another line item or leave it out) has an unknown Cost of Debt, so
its Cost of Debt and Weighted Average Cost of Capital are NaN rather than a WACC that treats
the debt as free. Without any debt the WACC is the Cost of Equity.
- The Corporate Tax Rate is the effective tax rate (Income Tax Expense / Income Before Tax),
kept within 0 and 1 so that a tax benefit does not turn the tax shield negative, and 0 for a
period without a pre-tax profit, which leaves no taxable income for the interest to shield.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["VZ", "T", "TMUS"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2022-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_weighted_average_cost_of_capital().xs(
    "Weighted Average Cost of Capital", level=1
)
```

Which returns:

|      |   2022 |   2023 |   2024 |   2025 |
|:-----|-------:|-------:|-------:|-------:|
| T    | 0.0453 | 0.0457 | 0.0358 | 0.0411 |
| TMUS | 0.0469 | 0.0437 | 0.0447 | 0.0425 |
| VZ   | 0.0304 | 0.0407 | 0.036  | 0.0377 |

---

## get_optimal_capital_structure
Calculate the optimal capital structure: the cost of capital each company would have at debt ratios from 0% to 90%, and the debt ratio at which it is lowest.

The optimal capital structure is the mix of debt and equity at which a company's cost of capital is lowest. Damodaran's cost of capital approach finds it by replacing equity with debt at today's firm value. Debt is cheaper than equity and its interest is tax-deductible, but more of it raises the beta of the equity and, as the interest coverage falls, lowers the rating and raises the cost of the debt. Up to the optimum the first effect wins and the WACC falls; beyond it the second does.

At each debt ratio the Debt and Equity split today's firm Value, and the Beta is relevered from the Unlevered Beta of today's debt and equity (Hamada). The Pre-tax Cost of Debt is the risk free rate plus the Default Spread of the synthetic rating of the Interest Coverage Ratio, the EBIT over the Interest Expense (the Debt times the Pre-tax Cost of Debt), iterated from the best rating until the rating no longer changes. The Effective Tax Rate (the column Tax Rate) only shields the interest the EBIT covers.

The formula for the optimal capital structure is as follows:

$$
\text{Unlevered Beta} = \frac{\text{Levered Beta}}{1 + \frac{(1 - \text{Tax Rate}) \cdot \text{Current Debt}}{\text{Current Equity}}}
$$

$$
\text{Beta} = \text{Unlevered Beta} \cdot \left(1 + \frac{(1 - \text{Tax Rate}) \cdot \text{Debt}}{\text{Equity}}\right)
$$

$$
\text{Cost of Equity} = \text{Risk Free Rate} + \text{Beta} \cdot \text{Equity Risk Premium}
$$

$$
\text{Effective Tax Rate} = \text{Tax Rate} \cdot \min\left(1, \frac{\max\left(\text{EBIT}, 0\right)}{\text{Interest Expense}}\right)
$$

$$
\text{WACC} = \frac{\text{Equity}}{\text{Value}} \cdot \text{Cost of Equity} + \frac{\text{Debt}}{\text{Value}} \cdot \text{Pre Tax Cost of Debt} \cdot (1 - \text{Effective Tax Rate})
$$

The optimal debt ratio is the one with the lowest WACC in the table, and it is a target only if the business and its rating would really carry that debt. The table stops at 90% debt, so a lowest WACC at either end is the edge of the table and not an optimum. The WACC falls as debt replaces equity while the interest is covered, and rises once the rating falls and the cost of debt and the beta climb, so read the rows on either side of the minimum together. The beta and the cost of equity at each ratio show what the leverage costs, which is what stops the WACC from falling without limit.

**Also known as:** optimal debt ratio, target capital structure, WACC-minimizing leverage.

**References:**

- paper | Damodaran, A. (2014). "Applied Corporate Finance." Wiley, 4th edition, chapter 8.
- paper | Damodaran, A. "Ratings, Interest Coverage Ratios and Default Spread." [https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html){:target="_blank"}

**Args:**

- <u>firm_type (str, optional):</u> The synthetic rating table to use. Options are: "large" (market
capitalization above five billion), "small" (smaller and riskier firms), "financial" (banks
and other financial firms), "auto" (large or small from the latest market capitalization).
Defaults to "auto".
- <u>tax_rate (float &#124; None, optional):</u> The tax rate the interest saves. Defaults to None, which is
the latest effective tax rate of each company (the Corporate Tax Rate of
the weighted average cost of capital).
- <u>market_risk_premium (float &#124; None, optional):</u> The annual equity risk premium. Defaults to None,
which is the premium of the weighted average cost of capital: the equity risk premium of each
company's country and, where that is not available, the benchmark's average return above the
risk-free rate.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None,
which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and Debt Ratio (rows) the Beta, Cost of Equity, Interest Expense, Interest
Coverage Ratio, Rating, Pre-tax Cost of Debt, Tax Rate, After-tax Cost of Debt, Weighted Average
Cost of Capital and whether that debt ratio is the Optimal one.

**Notes:**

- The inputs are the latest of each company: the operating income (of the last four quarters with
quarterly data), the market value of the equity, the Total Debt, the Beta of the last period's daily
returns, the risk free rate and the tax rate. The operating income is held fixed at every debt ratio,
while a lower rating can cost sales and margins as well; Damodaran's indirect bankruptcy costs are
not modelled.
- The default spreads are those of Damodaran's table of this year, so the optimum is today's.
- A company with an operating loss has no coverage at any debt ratio and gets the worst rating for
any debt, so its optimum is no debt.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_optimal_capital_structure(
    show_columns=["Rating", "Weighted Average Cost of Capital", "Optimal"]
).loc["KO"]
```

Which returns:

|   Debt Ratio | Rating   |   Weighted Average Cost of Capital | Optimal   |
|-------------:|:---------|-----------------------------------:|:----------|
|          0   |          |                             0.0447 | False     |
|          0.1 | Aa2/AA   |                             0.0444 | True      |
|          0.2 | A3/A-    |                             0.0446 | False     |
|          0.3 | Ba1/BB+  |                             0.0457 | False     |
|          0.4 | C2/C     |                             0.1015 | False     |
|          0.5 | C2/C     |                             0.1175 | False     |
|          0.6 | C2/C     |                             0.1335 | False     |
|          0.7 | C2/C     |                             0.1494 | False     |
|          0.8 | C2/C     |                             0.1654 | False     |
|          0.9 | C2/C     |                             0.1814 | False     |

---

## get_implied_cost_of_capital
Calculate the implied cost of equity capital: the return on equity the share price implies, from the earnings analysts expect.

The implied cost of capital is the expected rate of return on equity at which the share price equals the value of the earnings, book value and dividends that analysts expect. Where the cost of equity of the Capital Asset Pricing Model (CAPM) is the return required for a beta and a market risk premium, the implied cost of capital is the return the market price itself implies, an ex-ante estimate that does not rest on past returns. A higher rate means the market pays less for the same expected earnings. The models differ in what they assume after the years analysts forecast, so the research literature reports several of them and their average (Hou, van Dijk and Zhang, 2012). Every rate is a yearly rate, annually compounded.

The Easton Model of Easton (2004) derives the cost of equity from the growth in the expected earnings from the first to the second forecast year relative to the share price, the idea behind the PEG ratio, and assumes that the abnormal growth in earnings stays constant after the second year. The MPEG rate, which Easton prefers, includes the expected dividends; the PEG rate leaves them out.

The formula for the Easton Model starts from Easton's valuation equation, with $$\text{EPS}_{1}$$ and $$\text{EPS}_{2}$$ the consensus EPS estimates of the first and second fiscal year after the period, $$P_{0}$$ the share price at the end of the period, $$\text{DPS}_{1}$$ the dividends per share of the next year and r the cost of equity:

$$
P_{0} = \frac{\text{EPS}_{1}}{r} + \frac{\text{EPS}_{2} + r \cdot \text{DPS}_{1} - (1 + r) \cdot \text{EPS}_{1}}{r^{2}}
$$

Its positive root is the MPEG rate:

$$
r_{\text{MPEG}} = A + \sqrt{A^{2} + \frac{\text{EPS}_{2} - \text{EPS}_{1}}{P_{0}}}
$$

$$
A = \frac{\text{DPS}_{1}}{2 \cdot P_{0}}
$$

Without the dividends ($$\text{DPS}_{1} = 0$$) the root is the PEG rate:

$$
r_{\text{PEG}} = \sqrt{\frac{\text{EPS}_{2} - \text{EPS}_{1}}{P_{0}}}
$$

The rate rises with the expected growth in earnings per unit of price. There is no rate when the earnings are not expected to grow, and as it rests on two years of estimates alone, a revision of either moves it strongly.

The Gebhardt-Lee-Swaminathan Model of Gebhardt, Lee and Swaminathan (2001) is a residual income model: the share price equals the book value plus the discounted earnings above the cost of equity on that book value. The return on equity follows the analysts for three years and then fades to a target return on equity by year twelve, as competition pulls profitability towards that of the industry, after which the residual income stays flat.

The formula for the Gebhardt-Lee-Swaminathan Model forecasts the return on equity $$\text{FROE}_{t}$$ of every year t up to twelve: the consensus EPS estimate $$\text{EPS}_{t}$$ over the book value per share B of the year before for the first three years, then a linear fade to the Target ROE:

$$
\text{FROE}_{t} = \frac{\text{EPS}_{t}}{B_{t-1}} \quad \text{if } t \leq 3
$$

$$
\text{FROE}_{t} = \text{FROE}_{3} + \frac{t - 3}{9} \cdot (\text{Target ROE} - \text{FROE}_{3}) \quad \text{if } t \geq 4
$$

The book value grows by the earnings retained, with the Payout Ratio the share of the earnings paid out in every forecast year:

$$
B_{t} = B_{t-1} + \text{FROE}_{t} \cdot B_{t-1} \cdot (1 - \text{Payout Ratio})
$$

The cost of equity r is the rate at which the book value per share $$B_{0}$$ plus the discounted residual income equals the share price $$P_{0}$$ at the end of the period, with the residual income of year twelve as a perpetuity:

$$
P_{0} = B_{0} + \sum_{t=1}^{11} \frac{(\text{FROE}_{t} - r) \cdot B_{t-1}}{(1 + r)^{t}} + \frac{(\text{FROE}_{12} - r) \cdot B_{11}}{r \cdot (1 + r)^{11}}
$$

Most of the value lies beyond the years analysts forecast, so the target return on equity drives the rate: a higher target gives a higher rate for the same price.

The Claus-Thomas Model of Claus and Thomas (2001) is a residual income model over five years of forecasts, after which the abnormal earnings grow at the expected rate of inflation. Claus and Thomas used it to show that the equity premium implied by analysts' forecasts was as low as three percent, well below the historical excess return of equities.

The formula for the Claus-Thomas Model starts from the abnormal earnings $$\text{AE}_{t}$$ of every forecast year t, the consensus EPS estimate $$\text{EPS}_{t}$$ less the cost of equity r on the book value per share B of the year before, with the book value growing by the earnings retained (the Payout Ratio is the share paid out):

$$
\text{AE}_{t} = \text{EPS}_{t} - r \cdot B_{t-1}
$$

$$
B_{t} = B_{t-1} + \text{EPS}_{t} \cdot (1 - \text{Payout Ratio})
$$

After year five the abnormal earnings grow at g, the expected inflation, which Claus and Thomas set at the risk free rate less three percentage points:

$$
g = \text{Risk Free Rate} - 0.03
$$

The cost of equity r is the rate at which the book value per share $$B_{0}$$ plus the discounted abnormal earnings equals the share price $$P_{0}$$ at the end of the period:

$$
P_{0} = B_{0} + \sum_{t=1}^{5} \frac{\text{AE}_{t}}{(1 + r)^{t}} + \frac{\text{AE}_{5} \cdot (1 + g)}{(r - g) \cdot (1 + r)^{5}}
$$

It needs five years of estimates, so it is the model most often without a rate.

A higher Claus-Thomas rate means the price is lower relative to the book value and the abnormal earnings forecast, so the market requires a higher return on the same forecast. The growth in perpetuity is set at the 10-year risk-free rate less three percentage points, which stands in for inflation, so a change in the risk-free rate moves the growth of the perpetuity as well as the discount rate. Read it with the Average Implied Cost of Capital rather than alone.

The Ohlson-Juettner-Nauroth Model of Ohlson and Juettner-Nauroth (2005) values a share by its expected earnings and their abnormal growth, without book values: the growth from the first to the second forecast year decays towards a perpetual growth rate. Gode and Mohanram (2003) derived the closed form for the cost of equity used here.

The formula for the Ohlson-Juettner-Nauroth Model starts from the short-term growth $$g_{2}$$ of the consensus EPS estimates from the first year $$\text{EPS}_{1}$$ to the second $$\text{EPS}_{2}$$, and the perpetual growth g, the expected inflation, which Gode and Mohanram set at the risk free rate less three percentage points:

$$
g_{2} = \frac{\text{EPS}_{2} - \text{EPS}_{1}}{\text{EPS}_{1}}
$$

$$
g = \text{Risk Free Rate} - 0.03
$$

The cost of equity r follows from the next year's $$\text{EPS}_{1}$$ and dividends per share $$\text{DPS}_{1}$$ over the share price $$P_{0}$$ at the end of the period:

$$
r = A + \sqrt{A^{2} + \frac{\text{EPS}_{1}}{P_{0}} \cdot (g_{2} - g)}
$$

$$
A = 0.5 \cdot \left(g + \frac{\text{DPS}_{1}}{P_{0}}\right)
$$

The rate rises with the short-term growth above the perpetual growth; like the Easton Model it rests on the estimates of two years, so a revision of either moves it.

The Gordon Growth Model cost of equity, as Hou, van Dijk and Zhang (2012) apply it, is the expected earnings yield of the next year: with all earnings paid out and no growth, the dividend discount model of Gordon (1962) reduces to the next year's earnings over the price.

The formula for the Gordon Growth Model divides the consensus EPS estimate of the next fiscal year $$\text{EPS}_{1}$$ by the share price $$P_{0}$$ at the end of the period:

$$
r = \frac{\text{EPS}_{1}}{P_{0}}
$$

It needs only one year of estimates, so it has a rate where the other models do not, but it leaves out growth, so for a company that invests at returns above its cost of equity it understates that cost.

The Average Implied Cost of Capital is the mean of the rates of the five models, as Hou, van Dijk and Zhang (2012) report it, so that the errors in the assumptions of each model partly cancel out.

The formula for the Average Implied Cost of Capital takes the mean of the rates r of the Easton Model (the MPEG or the PEG rate), the Gebhardt-Lee-Swaminathan Model, the Claus-Thomas Model, the Ohlson-Juettner-Nauroth Model and the Gordon Growth Model:

$$
r_{\text{Average}} = \operatorname{mean}\left(r_{\text{Easton}}, r_{\text{GLS}}, r_{\text{CT}}, r_{\text{OJN}}, r_{\text{Gordon}}\right)
$$

A model without a rate for a period, because an estimate is missing or no rate solves its equation, is left out of the mean, so the averages of different periods can rest on different models.

A higher average means the five models together require a higher return for the share's price and forecasts. Averages are comparable across companies or periods only when the same models are in them, which the models left out for lack of a rate does not guarantee. Where one model sits far from the others, its assumptions about the years after the forecast are usually the cause, not the market.

**Also known as:**

- Easton Model: PEG cost of equity, MPEG cost of equity, Easton PEG model
- Gebhardt-Lee-Swaminathan Model: GLS, GLS implied cost of capital
- Claus-Thomas Model: CT model, Claus-Thomas implied cost of capital
- Ohlson-Juettner-Nauroth Model: OJ model, Ohlson-Juettner, Gode-Mohanram, abnormal earnings growth model
- Gordon Growth Model: forward earnings yield, Gordon implied cost of capital
- Average Implied Cost of Capital: implied cost of capital, ICC, expected return from analyst forecasts

**References:**

- paper | Easton Model: Easton, P. D. (2004). PE Ratios, PEG Ratios, and Estimating the Implied Expected Rate of Return on Equity Capital. The Accounting Review, 79(1), 73-95.
- paper | Gebhardt-Lee-Swaminathan Model: Gebhardt, W. R., Lee, C. M. C. and Swaminathan, B. (2001). Toward an Implied Cost of Capital. Journal of Accounting Research, 39(1), 135-176.
- paper | Claus-Thomas Model: Claus, J. and Thomas, J. (2001). Equity Premia as Low as Three Percent? Evidence from Analysts' Earnings Forecasts for Domestic and International Stock Markets. The Journal of Finance, 56(5), 1629-1666.
- paper | Ohlson-Juettner-Nauroth Model: Ohlson, J. A. and Juettner-Nauroth, B. E. (2005). Expected EPS and EPS Growth as Determinants of Value. Review of Accounting Studies, 10(2-3), 349-365.
- paper | Ohlson-Juettner-Nauroth Model: Gode, D. and Mohanram, P. (2003). Inferring the Cost of Capital Using the Ohlson-Juettner Model. Review of Accounting Studies, 8(4), 399-431.
- paper | Gordon Growth Model: Gordon, M. J. (1962). The Investment, Financing, and Valuation of the Corporation. Irwin.
- paper | Gordon Growth Model, Average Implied Cost of Capital: Hou, K., van Dijk, M. A. and Zhang, Y. (2012). The Implied Cost of Capital: A New Approach. Journal of Accounting and Economics, 53(3), 504-526.

**Args:**

- <u>method (str, optional):</u> The model whose implied rate to return. Options are: "easton" (Easton
Model, the PEG or MPEG rate), "gebhardt_lee_swaminathan" (Gebhardt-Lee-Swaminathan Model, a
residual income model), "claus_thomas" (Claus-Thomas Model, an abnormal earnings model),
"ohlson_juettner_nauroth" (Ohlson-Juettner-Nauroth Model, an abnormal earnings growth model),
"gordon" (Gordon Growth Model, the earnings yield of the next year), "average" (Average Implied
Cost of Capital, the mean of the five). Defaults to "easton".
- <u>modified (bool, optional):</u> Whether Easton's rate is the MPEG rate, which includes the
dividends and is the version Easton prefers, instead of the PEG rate; it applies
to Easton's model and to the average. Defaults to True.
- <u>target_return_on_equity (float &#124; dict[str, float] &#124; None, optional):</u> The return on
equity the Gebhardt, Lee and Swaminathan forecast fades to by year twelve, one
number or a number per ticker. Defaults to None, which uses each company's median
Return on Equity over the up to 10 years up to the period (from at least 3).
- <u>min_analysts (int &#124; None, optional):</u> The minimum number of analysts behind the EPS
consensus of an estimate period; a period that relies on one covered by fewer is
NaN. The number per period is the "Number of Analysts EPS" of
`Toolkit.get_analyst_estimates`. Defaults to None, which keeps every period.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: The implied cost of equity capital per ticker (rows) and fiscal period
(columns) as a decimal.

**Notes:**

- EPS₁ to EPS₅ of a fiscal year are the consensus estimates of the next five fiscal
years. On quarterly data each is a year of estimates, as in the forward P/E: EPS₁ the sum
of the estimates of the four quarters after the period, EPS₂ that of the four quarters
after those, and so on. Easton, Ohlson-Juettner-Nauroth and Gordon need two years (one
for Gordon), Gebhardt-Lee-Swaminathan three and Claus-Thomas five; where an estimate is
missing the rate is NaN. The papers extend the forecasts with the analysts' long-term
growth rate, which FinancialModelingPrep does not give, so its estimates of the later
years take its place.
- P₀ is the traded close (adjusted for splits, not for dividends) on the last trading day up
to the end of the fiscal period, as the other market values of the Models module.
- DPS₁ is the dividends per share paid over the year up to the end of the fiscal period.
FinancialModelingPrep has no dividend forecasts, and Easton allows the current dividend in
their place.
- B₀ is the Total Shareholder Equity minus the Preferred Stock over the Weighted Average
Shares Diluted. The Payout Ratio is the Dividends Paid over the Net Income of the year up
to the period, or over 6% of the Total Assets when the Net Income is not positive (as
Gebhardt, Lee and Swaminathan set it), kept within 0 and 1.
- Gebhardt, Lee and Swaminathan fade the return on equity to the median of the company's
industry. The Toolkit has no industry universe, so the target is the company's own median
return on equity unless `target_return_on_equity` is given.
- The risk-free rate is the Toolkit's risk-free rate (the 10-year Treasury yield unless set
otherwise) on the fiscal period end.
- A rate is NaN where the model has no positive rate up to 100%: the estimated earnings do
not grow (Easton), the earnings or price are not positive, or no rate solves the valuation
equation. It is never shown as 0.
- FinancialModelingPrep keeps the latest consensus for every fiscal year, not the consensus as
it stood at the end of each period, so historical periods use today's estimates and look
ahead: they may include later revisions, the same as the forward P/E. Only the latest periods
are ex-ante estimates; earlier ones show the rate the price implied for the earnings now
expected for those years. With `point_in_time` on the Toolkit, which has no earlier estimates to take, only the
last statement period has a value and only with an end date within the last week; every earlier
period is NaN, and with an earlier end date the result is empty.
- On quarterly data FinancialModelingPrep gives estimates for the coming quarters only, so
only the latest periods have a rate, and the models needing three or five years rarely do.
- Without daily data from a year before the start date, the dividends of the first periods
cover less than a year, which is logged.
- The estimates are the analysts' consensus from FinancialModelingPrep, the same estimates
as the forward price earnings ratio of the Ratios module uses, which requires an
`api_key` and a Premium FMP subscription. They are fetched once per Toolkit instance.
These are the current analyst estimates, also for past periods, so the result of every
period, the example below included, changes as analysts revise their estimates.
- The Cost of Equity of the weighted average cost of capital is the CAPM counterpart of
these rates.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP", "MDLZ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_implied_cost_of_capital(method="average")
```

Which returns:

|      |   2021 |   2022 |   2023 |   2024 |   2025 |
|:-----|-------:|-------:|-------:|-------:|-------:|
| KO   | 0.0569 | 0.059  | 0.0681 | 0.078  | 0.0705 |
| MDLZ | 0.0584 | 0.0584 | 0.0538 | 0.0658 | 0.0777 |
| PEP  | 0.0576 | 0.0594 | 0.0679 | 0.0705 | 0.0637 |

---

## get_frankel_lee_value
Calculate the intrinsic value of Frankel and Lee (1998) and its ratio to the share price (V/P): what the analysts' earnings forecasts make a share worth against what it costs.

The Frankel and Lee (1998) value of a share is its book value plus three years of residual income forecast from the analyst consensus, the third held as a perpetuity. Its ratio to the share price, V/P, shows what the analysts' earnings forecasts make a share worth against what it costs. Frankel and Lee show that V/P predicts returns better than the book-to-price ratio, as it adds the profitability that analysts expect to the book value.

The formula for the Frankel and Lee value is as follows:

$$
V = B_{0} + \frac{(\text{FROE}_{1} - r) \cdot B_{0}}{1 + r} + \frac{(\text{FROE}_{2} - r) \cdot B_{1}}{(1 + r)^{2}} + \frac{(\text{FROE}_{3} - r) \cdot B_{2}}{(1 + r)^{2} \cdot r}
$$

$$
\text{FROE}_{t} = \frac{\text{EPS}_{t}}{B_{t-1}}
$$

$$
B_{t} = B_{t-1} + \text{EPS}_{t} \cdot (1 - \text{Payout Ratio})
$$

$$
\text{Value to Price} = \frac{V}{P_{0}}
$$

Where B₀ is the book value of common equity per share at the end of the period, EPSₜ the analyst consensus EPS of the t-th fiscal year after it, P₀ the share price and r the cost of equity, a yearly rate, annually compounded.

A V/P above 1 means the share is cheap against those forecasts at the cost of equity used.

**Also known as:** V/P, Frankel-Lee value, residual income value from analyst forecasts.

**References:**

- paper | Frankel, R. and Lee, C. M. C. (1998). Accounting Valuation, Market Expectation, and Cross-Sectional Stock Returns. Journal of Accounting and Economics, 25(3), 283-319.
- paper | Ohlson, J. A. (1995). Earnings, Book Values, and Dividends in Equity Valuation. Contemporary Accounting Research, 11(2), 661-687.

**Args:**

- <u>cost_of_equity (float &#124; dict[str, float] &#124; None, optional):</u> The cost of equity (r), one
number or a number per ticker. Defaults to None, which uses each company's Cost of
Equity of the period (the CAPM of the weighted average cost of capital, over a
year with quarterly data).
- <u>min_analysts (int &#124; None, optional):</u> The minimum number of analysts behind the EPS
consensus of an estimate period; a period that relies on one covered by fewer is
NaN. Defaults to None, which keeps every period.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: Per ticker the Book Value per Share, Cost of Equity, Payout Ratio,
Intrinsic Value, Share Price and Value to Price per period.

**Notes:**

- The estimates are the analysts' consensus from FinancialModelingPrep, as in
the implied cost of capital, which requires an `api_key` and a Premium FMP subscription.
- EPS₁ to EPS₃ are the consensus estimates of the three fiscal years after the period (on
quarterly data each the sum of four quarters), the Payout Ratio and the book value as in
the implied cost of capital: dividends over the net income of the year (over 6% of the
total assets when it is not positive), kept within 0 and 1.
- Frankel and Lee divide the forecast earnings by the average book value of the year;
this takes the book value at its start, so that the residual income of every year is the
forecast earnings minus the cost of equity on the capital invested at its start (Ohlson,
1995), which gives the same value.
- FinancialModelingPrep keeps the latest consensus for every fiscal year, so historical
periods use today's estimates and look ahead: they may include later revisions; only the
latest periods are ex-ante. With `point_in_time` on the Toolkit, which has no earlier estimates to take, only the
last statement period has a value and only with an end date within the last week; every earlier
period is NaN, and with an earlier end date the result is empty.
- The value is NaN where the book value per share or the cost of equity is not positive.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_frankel_lee_value().xs("Value to Price", level=1)
```

Which returns:

|      |   2021 |   2022 |   2023 |   2024 |   2025 |
|:-----|-------:|-------:|-------:|-------:|-------:|
| AAPL | 0.53   | 0.484  | 0.4978 | 0.4228 | 0.3534 |
| KO   | 1.238  | 0.8926 | 0.9629 | 1.247  | 1.1627 |
| MSFT | 0.6172 | 0.5295 | 0.4738 | 0.4084 | 0.5206 |

---

## get_equity_duration
Calculate the implied equity duration of Dechow, Sloan and Soliman (2004): the weighted average time, in years, at which the shareholders receive the cash flows that make up the market value of the shares.

The implied equity duration of Dechow, Sloan and Soliman (2004) is the weighted average time, in years, at which the shareholders receive the cash flows that make up the market value of the shares. Like a bond's duration, it measures how sensitive the value of the shares is to the discount rate.

The cash flows to equity of the forecast years follow from a return on equity and a sales growth that revert to their long-run levels, with the book value growing at the sales growth. The part of the market value they do not explain is received as a perpetuity from the end of the forecast.

The formula for the implied equity duration is as follows:

$$
\text{ROE}_{t} = \text{Long Run ROE} + 0.57^{t} \cdot (\text{ROE}_{0} - \text{Long Run ROE})
$$

$$
\text{Growth}_{t} = \text{Long Run Growth} + 0.24^{t} \cdot (\text{Growth}_{0} - \text{Long Run Growth})
$$

$$
B_{t} = B_{t-1} \cdot (1 + \text{Growth}_{t})
$$

$$
E_{t} = \text{ROE}_{t} \cdot B_{t-1}
$$

$$
\text{CF}_{t} = E_{t} - (B_{t} - B_{t-1})
$$

$$
\text{Duration} = \frac{\sum_{t=1}^{T} \frac{t \cdot \text{CF}_{t}}{(1 + r)^{t}}}{P} + \frac{\left(T + \frac{1 + r}{r}\right) \cdot \left(P - \sum_{t=1}^{T} \frac{\text{CF}_{t}}{(1 + r)^{t}}\right)}{P}
$$

Where the sums run over the forecast years t = 1 to T, ROE₀ is the Return on Equity of the year up to the period (Net Income over the shareholders' equity at its start), Growth₀ the revenue growth over that year, B₀ the Total Shareholder Equity minus the Preferred Stock, P the market value of equity (the share price times the diluted shares) and r the cost of equity, a yearly rate, annually compounded. The autoregressive coefficients 0.57 and 0.24 are those Dechow, Sloan and Soliman estimate.

A longer duration means the value of the shares rests on cash flows further in the future, so the shares are more sensitive to a change in the cost of equity. Growth companies sit at the long end and value companies at the short end, and Weber (2018) finds that the short-duration shares earned the higher returns, so the figure is a risk measure as well as a description of growth. Read the duration in years, and compare it only with companies at a similar cost of equity.

**Also known as:** implied equity duration, cash flow duration, equity duration.

**References:**

- paper | Dechow, P. M., Sloan, R. G. and Soliman, M. T. (2004). Implied Equity Duration: A New Measure of Equity Risk. Review of Accounting Studies, 9(2-3), 197-228.
- paper | Weber, M. (2018). Cash Flow Duration and the Term Structure of Equity Returns. Journal of Financial Economics, 128(3), 486-503.

**Args:**

- <u>forecast_years (int, optional):</u> The number of forecast years (T), at least 1.
Defaults to 10, as in the paper.
- <u>cost_of_equity (float, optional):</u> The cost of equity (r), the same for every company
as in the paper, so that the duration reflects the timing of the cash flows only.
Defaults to 0.12.
- <u>long_run_return_on_equity (float, optional):</u> The Return on Equity the forecast
reverts to. Defaults to 0.12, as in the paper.
- <u>long_run_sales_growth (float, optional):</u> The sales growth the forecast reverts to.
Defaults to 0.06, as in the paper.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: The equity duration in years per ticker (rows) and period (columns).

**Notes:**

- On quarterly data the Return on Equity and the revenue growth are those of the trailing
twelve months against the four quarters before, as the forecast years are years.
- The first period (the first four quarters on quarterly data) has no year before it and
is NaN, so set an earlier start date to obtain it.
- The duration is NaN where the book value or the market value of equity is not
positive. A market value far above what the forecast cash flows explain gives a long
duration, one below them a short or even negative one.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "KO", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_equity_duration()
```

Which returns:

|      |    2021 |    2022 |    2023 |    2024 |    2025 |
|:-----|--------:|--------:|--------:|--------:|--------:|
| AAPL | 18.5402 | 18.637  | 18.4158 | 18.8083 | 18.5437 |
| KO   | 18.163  | 18.3327 | 18.0971 | 18.2586 | 17.8533 |
| MSFT | 18.4179 | 18.2008 | 18.3622 | 18.4005 | 18.3437 |
| XOM  | 16.2457 | 15.6105 | 15.2809 | 15.3117 | 16.2173 |

---

## get_analyst_growth_forecast
Calculate the EPS growth the analysts' consensus implies: for the next fiscal year, per year over the furthest years they cover, and the disparity between the two.

The analyst growth forecast is the growth in earnings per share that the analysts' consensus implies, both for the next fiscal year and per year over the furthest years they cover. The long-term growth forecast is biased: La Porta (1996) finds that the companies analysts expect to grow fastest underperform, as the forecasts are too optimistic and the market believes them, and Da and Warachka (2011) that a long-term forecast far above the short-term one predicts lower returns.

FinancialModelingPrep gives the consensus EPS per fiscal year rather than a long-term growth figure, so the long-term growth is the compound growth between the consensus of the first and the furthest estimated year.

The formula for the analyst growth forecast is as follows:

$$
\text{Short Term Growth} = \frac{\text{EPS}_{\text{FY1}}}{\text{EPS}_{\text{FY0}}} - 1
$$

$$
\text{Long Term Growth} = \left(\frac{\text{EPS}_{\text{FYn}}}{\text{EPS}_{\text{FY1}}}\right)^{1/Y} - 1
$$

$$
\text{Growth Disparity} = \text{Long Term Growth} - \text{Short Term Growth}
$$

Where FY0 is the last fiscal year of the statements (its reported EPS), FY1 the year after it, FYn the furthest year whose consensus enough analysts cover and Y the years between FY1 and FYn. Short Term Growth is the growth over the next fiscal year and Long Term Growth the compound growth per year from FY1 to FYn.

A higher Long Term Growth means the analysts expect earnings per share to grow faster per year over the later years. A positive Growth Disparity means the long-term figure is above the short-term one, which Da and Warachka link to lower returns. Both are forecasts of the consensus and not of the company, and the long-term growth weights the furthest year with enough estimates, so compare it with the company's own growth history before using it.

**Also known as:** long-term growth forecast, LTG, implied EPS growth, consensus growth, earnings forecast disparity, growth disparity.

**References:**

- paper | La Porta, R. (1996). "Expectations and the Cross-Section of Stock Returns." The Journal of Finance, 51(5), 1715-1742.
- paper | Da, Z. and Warachka, M. (2011). "The Disparity between Long-Term and Short-Term Forecasted Earnings Growth." Journal of Financial Economics, 100(2), 424-442.

**Args:**

- <u>min_analysts (int &#124; None, optional):</u> The minimum number of analysts behind the
consensus of a year for it to count as FY1 or FYn. Defaults to 3, as the furthest
years are often one analyst's forecast; None keeps every year.
- <u>diluted (bool, optional):</u> Whether the reported EPS is the diluted one (FinancialModelingPrep's
consensus is of the diluted EPS). Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Last Reported Period, EPS FY0, EPS FY1, Furthest Period,
EPS FYn, Short-Term Growth, Long-Term Growth and Growth Disparity (the growth rates as
decimals).

**Notes:**

- FYn is the furthest year that at least `min_analysts` analysts cover.
- The estimates are the analysts' consensus from FinancialModelingPrep (see
`Toolkit.get_analyst_estimates`), which requires an `api_key` and a Premium FMP subscription.
- A growth rate is NaN where an EPS it compares is zero or negative, and the long-term
growth also when only one year is estimated.
- The estimates are today's consensus, so the result describes the expectations now; with
`point_in_time` only an end date within the last week has estimates.
- On quarterly data the short-term growth compares the first estimated quarter with the
same quarter a year earlier and the long-term growth is annualized.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "KO", "NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2022-01-01",
    end_date="2026-12-31",
)

toolkit.models.get_analyst_growth_forecast(
    show_columns=["Furthest Period", "Short-Term Growth", "Long-Term Growth", "Growth Disparity"]
)
```

Which returns:

|      |   Furthest Period |   Short-Term Growth |   Long-Term Growth |   Growth Disparity |
|:-----|------------------:|--------------------:|-------------------:|-------------------:|
| AAPL |              2031 |              0.0506 |             0.0759 |             0.0252 |
| KO   |              2030 |              0.1004 |             0.0623 |            -0.0381 |
| MSFT |              2031 |              0.1189 |             0.2322 |             0.1134 |
| NVDA |              2030 |              0.9644 |             0.2942 |            -0.6702 |

---

## get_analyst_forecast_dispersion
Calculate the dispersion of the analysts' forecasts of the EPS, revenue or EBITDA: how far apart the highest and lowest estimate of a fiscal year lie relative to the consensus.

The analyst forecast dispersion measures how much analysts disagree about a company: how far apart the highest and lowest estimate of a fiscal year lie relative to the consensus. Diether, Malloy and Scherbina (2002) find that shares with a higher dispersion of analyst forecasts earn lower returns: with short sales constrained, the price reflects the more optimistic investors when opinions differ widely.

They measure dispersion as the standard deviation of the forecasts over the absolute mean forecast. FinancialModelingPrep gives the highest, lowest and average estimate but no standard deviation, so the range of the forecasts takes its place.

The formula for the analyst forecast dispersion is as follows:

$$
\text{Forecast Dispersion} = \frac{\text{Estimated EPS High} - \text{Estimated EPS Low}}{\left\lvert \text{Estimated EPS Average}\right\rvert}
$$

The dispersion of the revenue and the EBITDA follows in the same way from their estimates. Disagreement about the revenue separates uncertainty about the business from uncertainty about costs and accounting, which the EPS dispersion mixes.

**Also known as:** analyst disagreement, dispersion in analysts' earnings forecasts, EPS forecast range, revenue forecast dispersion, EBITDA forecast dispersion.

**References:**

- paper | Diether, K. B., Malloy, C. J. and Scherbina, A. (2002). Differences of Opinion and the Cross Section of Stock Returns. The Journal of Finance, 57(5), 2113-2141.

**Args:**

- <u>item (str, optional):</u> The estimate. Options are: "eps" (the earnings per share),
"revenue" (the revenue), "ebitda" (the EBITDA). Defaults to "eps".
- <u>min_analysts (int &#124; None, optional):</u> The minimum number of analysts behind the
consensus of an estimate period (the EPS analysts for "eps", the revenue analysts
otherwise, as FinancialModelingPrep reports no separate EBITDA count); a period
covered by fewer is NaN, as the range of one or two forecasts says little about
disagreement. Defaults to None, which keeps every period.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The forecast dispersion per ticker (rows) and estimated fiscal period
(columns) as a decimal, from the start date onwards, the future fiscal periods
included.

**Notes:**

- The estimates are the analysts' consensus from FinancialModelingPrep (see
`Toolkit.get_analyst_estimates`), which requires an `api_key` and a Premium FMP subscription.
- The range grows with the number of analysts while the standard deviation does not, so
compare companies with a similar coverage or set `min_analysts`. With two forecasts the range is twice their
standard deviation (with n in the denominator) and √2 times it (with $$n - 1$$ in the denominator).
- The dispersion is NaN where the consensus EPS is zero.
- FinancialModelingPrep keeps the latest estimates for every fiscal year: a fiscal year
that has been reported mostly shows the dispersion analysts had left at its end, which is
small, and every year shows today's estimates rather than those known before, so they look
ahead. With `point_in_time` on the Toolkit only the fiscal years after the last one filed have
a value, and only with an end date within the last week; with an earlier end date the
result is empty.
- For some fiscal years FinancialModelingPrep gives a high and low estimate that lie a fixed
12.4% around the mean (AAPL's 2022, 2024, 2030 and 2031), which is not a spread of actual
forecasts: such years show a dispersion of exactly 0.2481.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "KO", "ASML.AS"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2026-01-01",
    end_date="2026-12-31",
)

toolkit.models.get_analyst_forecast_dispersion()
```

Which returns:

|         |   2026 |   2027 |   2028 |   2029 |   2030 |   2031 |
|:--------|-------:|-------:|-------:|-------:|-------:|-------:|
| AAPL    | 0.0056 | 0.2286 | 0.2373 | 0.269  | 0.2481 | 0.2481 |
| ASML.AS | 0.1607 | 0.4644 | 0.6083 | 0.3714 | 0.3714 |        |
| KO      | 0.012  | 0.0283 | 0.1183 | 0.0626 | 0.0626 |        |
| MSFT    | 0.011  | 0.0231 | 0.1092 | 0.1877 | 0.1481 | 0.1481 |

---

## get_economic_value_added
Economic Value Added (EVA) shows the value a company creates above the return its capital providers require.

Economic profit is the profit a company makes after charging the cost of all of its capital, which shows whether it earns more on its capital than that capital costs. Accounting profit charges the cost of debt against the earnings but not the cost of equity, so a company can report a profit while earning less than its shareholders could earn elsewhere at the same risk. Stewart (1991) made economic profit operational as Economic Value Added, with adjustments to the accounts, as a measure of performance and a basis for management compensation.

The Economic Value Added (EVA) is the operating profit after tax less a charge for the capital invested to earn it, at the weighted average cost of capital. It is mostly used to compare value creation across business units or companies and over time.

The formula for the Economic Value Added starts from the net operating profit after tax (NOPAT), the earnings before interest and taxes (EBIT) after tax at the Corporate Tax Rate, and the Invested Capital, the equity plus the debt that finance the business:

$$
\text{NOPAT} = \text{EBIT} \cdot (1 - \text{Corporate Tax Rate})
$$

$$
\text{Invested Capital} = \text{Total Equity} + \text{Total Debt}
$$

It compares the return on that capital with its cost, the Weighted Average Cost of Capital (WACC); the difference is the EVA Spread:

$$
\text{Return on Invested Capital} = \frac{\text{NOPAT}}{\text{Invested Capital}}
$$

$$
\text{EVA Spread} = \text{Return on Invested Capital} - \text{Weighted Average Cost of Capital}
$$

The Economic Value Added subtracts the cost of the capital from the NOPAT; the result equals the EVA Spread times the Invested Capital:

$$
\text{EVA} = \text{NOPAT} - \text{Weighted Average Cost of Capital} \cdot \text{Invested Capital}
$$

A positive Economic Value Added means the company earns more than its capital costs and creates value for its capital providers; a negative one means it destroys value even when it reports a profit. As the EVA is the spread times the capital, a company with a high return on a small capital base can create less EVA than a larger, less profitable one; the EVA Spread compares value creation between companies of different sizes.

The Economic Value Added Momentum (EVA Momentum) of Stewart (2009) is the change in the Economic Value Added over a year as a share of the revenue of the year before. It rises only when the company creates more value than a year earlier, through margins, capital efficiency or profitable growth, and compares companies of every size because the revenue, unlike the invested capital, is rarely tiny or negative.

The formula for the Economic Value Added Momentum starts from the Economic Value Added of the period: the net operating profit after tax (NOPAT, the EBIT after tax) less the Weighted Average Cost of Capital times the Invested Capital (the equity plus the debt):

$$
\text{EVA} = \text{NOPAT} - \text{Weighted Average Cost of Capital} \cdot \text{Invested Capital}
$$

It divides the change in the EVA over a year, with t-1 the same period a year earlier, by the revenue of that earlier period:

$$
\text{EVA Momentum} = \frac{\text{EVA}_{t} - \text{EVA}_{t-1}}{\text{Revenue}_{t-1}}
$$

A positive EVA Momentum means growing economic profit, and Stewart presented it as the one ratio a company should maximize, since raising it requires creating more value rather than only being large. A company whose EVA is negative but less negative than a year earlier also has a positive EVA Momentum.

**Also known as:**

- Economic Value Added: EVA, economic profit, EVA spread, economic spread, ROIC minus WACC
- Economic Value Added Momentum: EVA Momentum

**References:**

- paper | Economic Value Added: Stewart, G. B. (1991). "The Quest for Value." HarperBusiness.
- paper | Economic Value Added: Stern, J. M., Stewart, G. B. and Chew, D. H. (1995). "The EVA Financial Management System." Journal of Applied Corporate Finance, 8(2), 32-46.
- paper | Economic Value Added Momentum: Stewart, G. B. (2009). "EVA Momentum: The One Ratio That Tells the Whole Story." Journal of Applied Corporate Finance, 21(2), 74-86.

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum the flows (EBIT, taxes)
over, with the Total Equity and Total Debt averaged over the trailing + 1 period ends
that open and close those periods, so trailing=1 equals the default average of the
opening and closing balance. E.g. 4 with quarterly data gives the trailing twelve
months (TTM). The window counts calendar periods, so a period without a report makes
it NaN. Defaults to None.
- <u>market_risk_premium (float &#124; None, optional):</u> The annual equity risk premium the Cost of Equity
uses. Defaults to None, which takes the equity risk premium of each company's country
(Damodaran's Total Equity Risk Premium, see the market risk premium) and, where that is
not available, the benchmark's average return above the risk-free rate over the company's periods.
- <u>method (str, optional):</u> The measures to show. Options are: "standard" (Economic Value Added, the
EVA and its components), "momentum" (Economic Value Added Momentum, also the Revenue of a year
earlier and the EVA Momentum). Defaults to "standard".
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

pd.DataFrame: DataFrame containing the EVA and its components: NOPAT, Invested Capital, the
WACC, the Return on Invested Capital, the EVA Spread and the EVA, and with the momentum
also the Prior Revenue and the Economic Value Added Momentum.

**Notes:**

- A positive EVA indicates that the company is generating returns in excess of its cost of
capital, i.e. it is creating value for its capital providers. A negative EVA indicates the
company is destroying value.
- EBIT is the reported Operating Income, as in the other models of this module and the
EBIT based ratios of the Ratios module.
- The Corporate Tax Rate is the effective tax rate (Income Tax Expense / Income Before Tax)
kept within 0 and 1, and 0 for a period without a pre-tax profit, the same rate the
Weighted Average Cost of Capital uses.
- Invested Capital is the sum of the average Total Equity and the average Total Debt over
the period ends that open and close the period (the trailing + 1 period ends with
`trailing` set), i.e. the capital employed over the course of the period rather than its
closing balance, consistent with the Return on Invested Capital calculation in the Ratios
module.
- The Weighted Average Cost of Capital comes from
the weighted average cost of capital, with the market risk premium given by
`market_risk_premium` (by default the equity risk premium of the company's country)
and the same `trailing`, so that it covers the span of the NOPAT (an annual rate for
four trailing quarters).
- EVA Momentum compares each period with the same period a year earlier (four quarters back
with quarterly data), so a quarterly EVA Momentum without `trailing` is the change of one
quarter's EVA over the revenue of that quarter a year before; trailing=4 gives the annual
measure of Stewart. A period a year back without an EVA or revenue leaves it NaN.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["V", "MA", "HD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2022-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_economic_value_added().xs("Economic Value Added", level=1)
```

Which returns:

|    |        2022 |        2023 |        2024 |         2025 |
|:---|------------:|------------:|------------:|-------------:|
| HD | 1.51589e+10 | 1.23635e+10 | 1.2118e+10  |              |
| MA | 8.7863e+09  | 9.8349e+09  | 1.15046e+10 |   1.3298e+10 |
| V  | 1.1435e+10  | 1.30387e+10 | 1.5465e+10  |   1.5322e+10 |

---

## get_market_value_added
Market Value Added (MVA) shows the difference between a company's market value and the capital invested in it.

Market Value Added (MVA) is the difference between a company's market value, that of both its equity and its debt, and all the capital that has been invested in it. It answers how much wealth the company has created for its investors over and above what they put in, as the market judges it today. Stewart (1991) introduced it next to the economic value added, as its market-priced counterpart: where the economic value added measures a single period's excess return over the cost of capital, the MVA reflects the market's verdict on all the economic value added it expects in the future, discounted to today.

The formula for the Market Value Added is as follows:

$$
\text{Market Value of Equity} = \text{Share Price} \cdot \text{Total Shares Outstanding}
$$

$$
\text{Invested Capital} = \text{Total Equity} + \text{Total Debt}
$$

$$
\text{MVA} = (\text{Market Value of Equity} + \text{Market Value of Debt}) - \text{Invested Capital}
$$

Where Share Price is the closing price at the end of the fiscal period, Total Shares Outstanding the weighted average (diluted) shares of the income statement, Total Equity and Total Debt the balances of the balance sheet of that day and Market Value of Debt the book value of the Total Debt. With the debt at its book value on both sides, the MVA comes down to the market value of the equity minus its book value, in the reporting currency.

A positive MVA means the market values the company above the capital invested in it, because it expects returns above the cost of capital; a negative one means the market expects the capital to earn less than it costs, so the company is worth less than was put in. The MVA grows when the company invests in projects that earn more than their cost of capital and when the market raises its expectations. As an amount it favours large companies, so divide it by the invested capital, or look at the price-to-book ratio and Tobin's Q, to compare companies of different sizes, and follow it over time next to the economic value added that should justify it.

The MVA moves with the share price, so a market rally or sell-off can change it more than a year of operations does, and it measures expectations rather than results. The invested capital is the book value, which understates the capital put in wherever accounting has written it off: research and brand building expensed under IAS 38, accumulated losses, and goodwill impaired under IAS 36 all lower the book value and raise the MVA without any value being created. Stewart (1991) adds such items back as equity equivalents; this calculation takes the balance sheet as reported. The Total Equity includes the minority interests while the market value covers only the common shares, which lowers the MVA of companies with large minority stakes.

**Also known as:** MVA, market value added.

**References:**

- paper | Stern, Joel M., G. Bennett Stewart, and Donald H. Chew. "The EVA Financial Management System." Journal of Applied Corporate Finance, Vol. 8, No. 2, 1995, pp. 32-46. [https://doi.org/10.1111/j.1745-6622.1995.tb00285.x](https://doi.org/10.1111/j.1745-6622.1995.tb00285.x){:target="_blank"}
- paper | Stewart, G. Bennett. "The Quest for Value: A Guide for Senior Managers." HarperBusiness, 1991.
- paper | [IFRS Foundation, IAS 36 Impairment of Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-36-impairment-of-assets/){:target="_blank"}
- paper | [IFRS Foundation, IAS 38 Intangible Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-38-intangible-assets/){:target="_blank"}

**Args:**

- <u>diluted (bool, optional):</u> Whether to use diluted shares in the calculation. Defaults to True.
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the Invested Capital is averaged
over. The window counts calendar periods, so a period without a report makes it
NaN. Defaults to None, which uses the closing balances.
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

pd.DataFrame: DataFrame containing the MVA and its components.

**Notes:**

- The Market Value of Debt is approximated as the closing book value of Total Debt,
the same simplification used in the Weighted Average Cost of Capital calculation
elsewhere in this module.
- The Market Value of Equity is the closing share price at the end of the fiscal period
times the period's weighted average shares, and the Invested Capital is the Total
Equity plus the Total Debt on the balance sheet of that day, so both sides of the MVA
have the same date. With the debt at its book value on both sides, it cancels out:
the MVA is the market value of equity minus the book Total Equity.
- With `trailing` set, the Invested Capital is the average of the closing balances of
the trailing periods, while the market values stay those at the end of the period.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["LLY", "JNJ", "MRK"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_market_value_added().xs("Market Value Added", level=1)
```

Which returns:

|     |        2021 |        2022 |        2023 |        2024 |        2025 |
|:----|------------:|------------:|------------:|------------:|------------:|
| JNJ | 3.83418e+11 | 3.93774e+11 | 3.32543e+11 | 2.80894e+11 | 4.22872e+11 |
| LLY | 2.4267e+11  | 3.2017e+11  | 5.15679e+11 | 6.83662e+11 | 9.3853e+11  |
| MRK | 1.56255e+11 | 2.35977e+11 | 2.40039e+11 | 2.06407e+11 | 2.11225e+11 |

---

## get_return_on_incremental_invested_capital
Calculate the Return on Incremental Invested Capital (ROIIC): the growth in after-tax operating profit over the capital invested to produce it.

The Return on Incremental Invested Capital (ROIIC) is the growth in after-tax operating profit over the capital invested to produce it. Where the Return on Invested Capital measures the return on all the capital in place, ROIIC measures the return on the newest investments, which shows whether growth creates value: growth adds value only while the ROIIC exceeds the cost of capital (Koller, Goedhart and Wessels, 2020). It answers the question behind every plan to grow: does the next unit of capital earn as much as the capital already in the business, or is the company investing in ever weaker projects?

The formula for the Return on Incremental Invested Capital is as follows:

$$
\text{NOPAT} = \text{EBIT} \cdot (1 - \text{Tax Rate})
$$

$$
\text{Invested Capital} = \text{Total Equity} + \text{Total Debt}
$$

$$
\text{ROIIC}_{t} = \frac{\text{NOPAT}_{t} - \text{NOPAT}_{t-n}}{\text{Invested Capital}_{t-1} - \text{Invested Capital}_{t-1-n}}
$$

Where n is the number of years and t the year, EBIT the reported Operating Income (summed over the trailing four quarters on quarterly data), Tax Rate the effective tax rate kept within 0 and 1, NOPAT the net operating profit after taxes, and Total Equity and Total Debt the balances at the end of the year. Following Mauboussin and Callahan (2014), the invested capital is lagged by a year: the capital invested in a year earns its profit in the years after. A longer span (such as 3 or 5 years) smooths the lumpy year-to-year changes. The result is a decimal, and NaN where the invested capital did not grow.

An ROIIC above the cost of capital means the new investments create value and growth is worth pursuing; one below it means the company grows by investing at returns its investors could beat elsewhere, and an ROIIC well above the return on invested capital means the returns on the business are rising. Compare it with the weighted average cost of capital, with the return on invested capital, which it pulls towards itself over time, and with the economic value added, which turns the spread over the cost of capital into an amount.

A single year's ROIIC swings wildly, as a small change in invested capital in the denominator can make it huge, and the NOPAT moves with the cycle, prices and one-off items that have nothing to do with the new capital: a recovery from a recession shows a high ROIIC on little investment. The invested capital is the book value, so acquisitions add their full price including goodwill while organic investment in research, brands or people, expensed under IAS 38, adds nothing, which makes companies that grow organically through the income statement show a high ROIIC. Buybacks lower the equity and with it the invested capital, and goodwill impairments under IAS 36 do the same without any capital being returned. Read it over several years and next to the growth in NOPAT, as a high ROIIC on a tiny investment says little about the room the company has to reinvest.

**Also known as:** ROIIC, incremental ROIC, return on new invested capital, RONIC.

**References:**

- paper | Mauboussin, M. J. and Callahan, D. (2014). "Calculating Return on Invested Capital." Credit Suisse Global Financial Strategies.
- paper | Koller, T., Goedhart, M. and Wessels, D. (2020). "Valuation: Measuring and Managing the Value of Companies." Wiley, 7th edition.
- paper | [IFRS Foundation, IAS 36 Impairment of Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-36-impairment-of-assets/){:target="_blank"}
- paper | [IFRS Foundation, IAS 38 Intangible Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-38-intangible-assets/){:target="_blank"}

**Args:**

- <u>years (int, optional):</u> The number of years n the changes span, at least 1. Defaults to 1.
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum the NOPAT over. The window
counts calendar periods, so a period without a report makes it NaN. Defaults to None,
which is 4 on quarterly data (a trailing twelve months, with every lag counted in
years of four quarters) and single years on yearly data.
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

pd.DataFrame: Per ticker the Net Operating Profit After Taxes, the Change in NOPAT, the
Invested Capital (a year earlier), the Change in Invested Capital and the Return on
Incremental Invested Capital (a decimal).

**Notes:**

- The span of n years is set with years.
- NOPAT and the Invested Capital are calculated as in the economic value added (the effective tax
rate kept within 0 and 1, EBIT the reported Operating Income), with the Invested Capital at
the period end rather than averaged, as its change is what was invested.
- The ROIIC is NaN where the invested capital did not grow: a ratio on shrinking capital
has no meaning as a return (a fall in NOPAT on less capital would show as a positive return).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["COST", "WMT", "TGT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_return_on_incremental_invested_capital().xs(
    "Return on Incremental Invested Capital", level=1
)
```

Which returns:

|      |   2021 |   2022 |     2023 |    2024 |   2025 |
|:-----|-------:|-------:|---------:|--------:|-------:|
| COST |        |        |   0.0657 |  0.2493 |        |
| TGT  |        |        |   1.3141 | -0.0469 |        |
| WMT  |        |        |          |  0.264  |        |

---

## get_owner_earnings
Calculate Warren Buffett's owner earnings: the cash a business could pay its owners while keeping its competitive position and unit volume.

Owner earnings are the cash a business could pay its owners while keeping its competitive position and unit volume. Warren Buffett defines them in the 1986 Berkshire Hathaway letter as the reported earnings plus depreciation, depletion and amortization and other non-cash charges, less the average yearly capital expenditure the business needs to keep its position (and any additional working capital that requires).

The formula for the owner earnings is as follows:

$$
\text{Owner Earnings} = \text{Net Income} + \text{Depreciation and Amortization} - \text{Maintenance Capital Expenditure} - \text{Change in Working Capital}
$$

$$
\text{Owner Earnings per Share} = \frac{\text{Owner Earnings}}{\text{Weighted Average Shares Diluted}}
$$

The statements do not split the capital expenditure into maintenance and growth, which Buffett himself calls a guess. There are two estimates of the maintenance part:

- Total: all the capital expenditure, the conservative estimate (owner earnings then differ from the free cash flow only by the non-cash items other than depreciation).
- Greenwald: the capital expenditure minus the growth capital expenditure, the investment the growth in revenue required at the company's ratio of property, plant and equipment to revenue a year earlier (Greenwald et al., 2001), at least 0.

The formula for Greenwald's maintenance capital expenditure is as follows, with t-1 a year earlier:

$$
\text{Maintenance Capital Expenditure} = \max\left(\text{Capital Expenditure} - \frac{\text{PPE}_{t-1}}{\text{Revenue}_{t-1}} \cdot \max\left(\text{Change in Revenue}, 0\right), 0\right)
$$

A higher owner earnings figure means more cash could be paid out without shrinking the business, so it is the figure to set against the price. The Total and Greenwald estimates bracket it: Total gives the lower figure, and Greenwald the same or a higher one, since it takes the growth capital expenditure out of the capital expenditure. The gap between the two is the growth spending the Greenwald estimate assumes, so a company that invests heavily in growth looks much better on Greenwald than on Total, and the Greenwald figure depends on that assumption.

**Also known as:** owner earnings, Buffett owner earnings, maintenance free cash flow.

**References:**

- paper | Buffett, W. E. (1986). "Chairman's Letter." Berkshire Hathaway Inc. Annual Report 1986, appendix on purchase-price accounting adjustments and owner earnings.
- paper | Greenwald, B. C. N., Kahn, J., Sonkin, P. D. and van Biema, M. (2001). "Value Investing: From Graham to Buffett and Beyond." Wiley, chapter 6.

**Args:**

- <u>method (str, optional):</u> The estimate of the maintenance capital expenditure. Options are: "total" (all
the capital expenditure), "greenwald" (the capital expenditure minus the growth capital expenditure,
Greenwald et al., 2001). Defaults to "total".
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum the flows over. The window
counts calendar periods, so a period without a report makes it NaN. Defaults to None,
which uses single periods (per quarter on quarterly data).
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

pd.DataFrame: Per ticker the Net Income, Depreciation and Amortization, Capital
Expenditure, Maintenance Capital Expenditure, Change in Working Capital, Owner Earnings
and Owner Earnings per Share.

**Notes:**

- The Change in Working Capital is that of the cash flow statement with its sign turned, so
an increase in working capital (a use of cash) is positive and lowers the owner earnings.
- Depreciation and Amortization is that of the cash flow statement; other non-cash charges
(such as share-based compensation) are not added back, as Buffett adds back only the
charges that do not reflect an economic cost.
- With Greenwald's estimate on quarterly data, the change in revenue is measured against
the same period a year earlier and divided over the four quarters of that year when
`trailing` is not set.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP", "MDLZ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_owner_earnings().xs("Owner Earnings", level=1)
```

Which returns:

|      |       2021 |      2022 |      2023 |      2024 |      2025 |
|:-----|-----------:|----------:|----------:|----------:|----------:|
| KO   | 1.1181e+10 | 8.713e+09 | 9.144e+09 | 3.408e+09 | 4.837e+09 |
| MDLZ | 3.799e+09  | 2.405e+09 | 4.553e+09 | 3.557e+09 | 1.556e+09 |
| PEP  | 6.926e+09  | 6.095e+09 | 6.737e+09 | 6.379e+09 | 6.358e+09 |

---

## get_normalized_earnings
Normalized earnings show what a company earns in a typical year of its business cycle, rather than in the boom or bust of the latest year, the earnings to value a cyclical company on.

Normalized earnings are what a company earns in a typical year of its business cycle, rather than in the boom or bust of the latest year, and they are the earnings to value a cyclical company on. A steel maker, chip maker or airline at the top of its cycle reports earnings that a multiple or a DCF should not carry forward, and at the bottom a loss that leaves no earnings to value.

Damodaran (2012, chapter 22) normalizes such earnings over a whole cycle in three ways, which Graham and Dodd (1934) already did with the average earnings of seven to ten years:

- The average margin over the cycle times the current revenue, which keeps the growth of the company over the cycle and suits a company whose margins swing with the cycle.
- The average return on capital over the cycle times the capital at the start of the period, which also keeps the growth and suits a company whose capital grew over the cycle.
- The average earnings over the cycle, which suits a company that did not grow over it.

The formula for the average margin is as follows:

$$
\text{Normalized Operating Income} = \operatorname{mean}\left(\frac{\text{Operating Income}}{\text{Revenue}}\right) \cdot \text{Revenue}
$$

$$
\text{Normalized Net Income} = \operatorname{mean}\left(\frac{\text{Net Income}}{\text{Revenue}}\right) \cdot \text{Revenue}
$$

$$
\text{Normalized EPS} = \frac{\text{Normalized Net Income}}{\text{Weighted Average Shares Diluted}}
$$

The formula for the average return on capital is as follows, with Beginning Invested Capital and Beginning Shareholder Equity those at the start of the period:

$$
\text{Normalized Operating Income} = \operatorname{mean}\left(\frac{\text{Operating Income}}{\text{Beginning Invested Capital}}\right) \cdot \text{Beginning Invested Capital}
$$

$$
\text{Normalized Net Income} = \operatorname{mean}\left(\frac{\text{Net Income}}{\text{Beginning Shareholder Equity}}\right) \cdot \text{Beginning Shareholder Equity}
$$

The formula for the average earnings is as follows:

$$
\text{Normalized Operating Income} = \operatorname{mean}\left(\text{Operating Income}\right)
$$

$$
\text{Normalized Net Income} = \operatorname{mean}\left(\text{Net Income}\right)
$$

A higher normalized figure means the company earns more in a typical year of its cycle than its latest reported earnings show. A normalized figure above the reported one means the latest year is below the cycle average, a trough, and one below it means a peak, so compare the two with the company's own cycle. The average-earnings method suits a company that did not grow over the cycle, while the margin and return methods keep its growth, and each is only as good as the years it averages over.

**Also known as:** normalised earnings, mid-cycle earnings, cyclically adjusted earnings.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 22.
- paper | Graham, B. and Dodd, D. L. (1934). "Security Analysis." McGraw-Hill, chapter 37.

**Args:**

- <u>method (str, optional):</u> How the earnings are normalized. Options are: "margin" (the average
margin times the revenue), "return_on_capital" (the average return on capital times the
capital), "average" (the average earnings). Defaults to "margin".
- <u>window (int, optional):</u> The years of the cycle the averages cover, at least 2. At least
three years (or the whole window when shorter) are needed. Defaults to 5.
- <u>diluted (bool, optional):</u> Whether the Normalized EPS uses the diluted shares. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum the earnings and revenue over.
The window counts calendar periods, so a period without a report makes it NaN. Defaults
to None, which is 4 (a trailing year) with quarterly data and a single year with yearly data.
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

pd.DataFrame: Per ticker the scale of the method (Revenue, or the Invested Capital and
Shareholder Equity at the start of the period), the Operating Income and Net Income, their
normalized values and the Normalized EPS.

**Notes:**

- Each mean covers the window up to and including the period, so no period uses later
figures.
- The Operating Income is the reported operating income, as in the other models of this module.
- The Invested Capital is the Total Equity plus the Total Debt, as in the economic value added,
and the Shareholder Equity excludes the minority interests, as the Net Income is the income
of the shareholders. A margin or return on a revenue or capital that is not positive counts
as missing.
- With quarterly data the window covers `window` years of quarters, each a trailing year, so
that the seasons do not move the average.
- The statements start at `start_date`, so the first periods average fewer years; a start
date a cycle before the first period of interest gives every period its full window.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["X", "NUE", "STLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_normalized_earnings().loc[:, "2021":].xs(
    "Normalized Operating Income", level=1
)
```

Which returns:

|      |        2021 |        2022 |        2023 |        2024 |          2025 |
|:-----|------------:|------------:|------------:|------------:|--------------:|
| NUE  | 4.76162e+09 | 6.74758e+09 | 5.9373e+09  | 5.3169e+09  |   5.63271e+09 |
| STLD | 2.48048e+09 | 3.51991e+09 | 3.0545e+09  | 2.90834e+09 |   2.98828e+09 |
| X    | 1.11321e+09 | 1.60929e+09 | 1.50028e+09 | 1.28996e+09 |               |

---

## get_lintner_dividend_model
Lintner's dividend model shows the payout ratio a company aims for and how fast it moves its dividend towards that target when its earnings change.

Lintner's dividend model describes how companies set their dividends: they aim for a target share of the earnings, but move the dividend only part of the way to that target each year, so that they rarely have to cut it again. Lintner (1956) found this pattern when he interviewed the managers of 28 companies. Regressing the yearly change in the dividends on the earnings and the dividends of the year before estimates both parts.

Fama and Babiak (1968) confirmed the model on 392 companies, and Brav, Graham, Harvey and Michaely (2005) found that managers still smooth dividends this way, while share buybacks take the role of the flexible payout.

The formula for Lintner's dividend model is as follows:

$$
\text{Dividends}_{t} - \text{Dividends}_{t-1} = a + b \cdot \text{Net Income}_{t} - c \cdot \text{Dividends}_{t-1} + e_{t}
$$

$$
\text{Speed of Adjustment} = c
$$

$$
\text{Target Payout Ratio} = \frac{b}{c}
$$

A speed of adjustment close to 1 means the dividend follows the earnings each year, and one close to 0 means the dividend is smooth and hardly reacts to them. The target payout ratio is the long-run share of earnings the company aims for, so a payout that sits below it is one the dividend has yet to close the gap on over the years. Lintner's companies had a speed of about 0.3 and a target of about 0.5, so read the estimates against the company's own history and not against these figures.

**Also known as:** partial adjustment model of dividends, dividend smoothing, target payout ratio.

**References:**

- paper | Lintner, J. (1956). "Distribution of Incomes of Corporations Among Dividends, Retained Earnings, and Taxes." The American Economic Review, 46(2), 97-113.
- paper | Fama, E. F. and Babiak, H. (1968). "Dividend Policy: An Empirical Analysis." Journal of the American Statistical Association, 63(324), 1132-1161.
- paper | Brav, A., Graham, J. R., Harvey, C. R. and Michaely, R. (2005). "Payout Policy in the 21st Century." Journal of Financial Economics, 77(3), 483-527.

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker (rows) the Intercept, Earnings Coefficient, Speed of Adjustment,
Target Payout Ratio, R Squared and number of Observations of the least-squares fit
over every year of the statements.

**Notes:**

- The dividends are the Dividends Paid of the cash flow statement (as a positive amount) and
the earnings the Net Income, both of the whole company, as in Lintner's study.
- The model is fitted on yearly figures: with quarterly data, on the trailing years that end
every fourth quarter back from the latest one, so the years do not overlap.
- The fit needs at least four years with a dividend change and earnings, and gives a stable
estimate only with ten or more, so a `start_date` well before today is needed. A company
that pays no dividend gives a speed of zero and no target payout.
- A dividend that grows by a steady amount each year, whatever the earnings do, ends up in the
Intercept with a speed of adjustment near zero, and then the Target Payout Ratio ($$\frac{b}{c}$$) has
no meaning, as for JNJ and KO below; a low R Squared says the model does not describe the
company's dividend policy.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JNJ", "PG", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2005-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_lintner_dividend_model()
```

Which returns:

|     |   Intercept |   Earnings Coefficient |   Speed of Adjustment |   Target Payout Ratio |   R Squared |   Observations |
|:----|------------:|-----------------------:|----------------------:|----------------------:|------------:|---------------:|
| JNJ | 4.99995e+08 |                -0.0008 |                0.007  |               -0.1091 |      0.0214 |             21 |
| KO  | 2.2009e+08  |                 0.0044 |               -0.009  |               -0.4907 |      0.1177 |             21 |
| PG  | 4.97458e+08 |                 0.0137 |                0.0482 |                0.2843 |      0.138  |             21 |

---

## get_relative_valuation
Relative valuation by regression shows the multiple each company would trade at given its growth, payout and risk, and how far its actual multiple lies above or below that.

Relative valuation by regression estimates the multiple each company would trade at given its growth, payout and risk. Comparing a company's P/E with the average of its peers ignores that a company with higher growth, a higher payout or lower risk deserves a higher multiple. Damodaran (2012, chapters 18 to 20) therefore regresses the multiple of every company in a market or sector on the fundamentals that drive it in a discounted cash flow model, and compares each company with the multiple the regression predicts for its fundamentals. The regression runs per period across the Toolkit's tickers:

- Price-to-Earnings on the expected growth, the payout ratio and the beta.
- Price-to-Book on the return on equity, the expected growth, the payout ratio and the beta.
- Price-to-Sales on the net profit margin, the expected growth, the payout ratio and the beta.

The formula for the relative valuation is as follows:

$$
\text{Multiple}_{i} = a + \sum_{j=1}^{k} b_{j} \cdot \text{Fundamental}_{j,i} + e_{i}
$$

$$
\text{Predicted Multiple}_{i} = a + \sum_{j=1}^{k} b_{j} \cdot \text{Fundamental}_{j,i}
$$

$$
\text{Mispricing}_{i} = \frac{\text{Multiple}_{i} - \text{Predicted Multiple}_{i}}{\text{Predicted Multiple}_{i}}
$$

The regression of the $$\text{Multiple}_{i}$$ is fitted by least squares across the companies of each period.

A negative mispricing means the company trades below what the others' pricing of its fundamentals implies. The regression is only as good as its universe: Damodaran runs it on hundreds or thousands of companies, and the coefficients of a handful of tickers are unstable, so the R Squared and number of Observations come with every period.

**Also known as:** relative valuation regression, market regression, sector regression, fair multiple.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapters 18 to 20.
- paper | Damodaran, A. (2006). "Damodaran on Valuation." Wiley, 2nd edition, chapter 8.

**Args:**

- <u>method (str, optional):</u> The multiple to explain. Options are: "price_to_earnings" (the P/E on
the growth, payout and beta), "price_to_book" (the P/B on the return on equity, growth,
payout and beta), "price_to_sales" (the P/S on the net profit margin, growth, payout and
beta). Defaults to "price_to_earnings".
- <u>growth_years (int, optional):</u> The years over which the Expected Growth, the compound growth
of the revenue, is measured, at least 1. Defaults to 3.
- <u>diluted (bool, optional):</u> Whether the market value uses the diluted shares. Defaults to True.
- <u>trailing (int &#124; None, optional):</u> The number of periods to sum the flows (Net Income, Revenue,
Dividends) over and the beta's daily returns cover. The window counts calendar periods,
so a period without a report makes it NaN. Defaults to None, which is 4 (a trailing year)
with quarterly data and a single year with yearly data.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and period the multiple, the fundamentals, the Predicted multiple
and the Mispricing, and under "Regression" the Intercept, the coefficient of every
fundamental, the R Squared and the Observations of each period's fit.

**Notes:**

- The market value is the closing share price at the end of the fiscal period times the
period's weighted average shares, as in the other models of this module.
- The Expected Growth is the compound annual growth of the revenue over `growth_years`
years up to the period. Damodaran uses the analysts' expected growth in earnings, which
needs estimates for every company; the revenue growth is available for all of them and
is not distorted by one-off items in the earnings.
- The Payout Ratio is the Dividends Paid over the Net Income, and the Return on Equity the Net
Income over the shareholder equity at the start of the period. A company with a loss has
no P/E, payout ratio or return on equity, and a company without positive book equity no
P/B, so it is left out of the fit of that period; it still gets a predicted multiple where
its fundamentals are known.
- The Beta is that of the daily returns within the period against the benchmark, as in
the weighted average cost of capital.
- A period needs more companies with every value than coefficients plus one; with fewer the
fit and predictions are NaN.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP", "MDLZ", "HSY", "GIS", "KHC", "K", "CPB"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_relative_valuation().loc[:, "2024"]
```

Which returns:

|            |                             |     2024 |
|:-----------|:----------------------------|---------:|
| CPB        | Price-to-Earnings           |  24.7354 |
| CPB        | Expected Growth             |   0.0437 |
| CPB        | Payout Ratio                |   0.7848 |
| CPB        | Beta                        |  -0.1615 |
| CPB        | Predicted Price-to-Earnings |  25.1809 |
| CPB        | Mispricing                  |  -0.0177 |
| GIS        | Price-to-Earnings           |  13.0255 |
| GIS        | Expected Growth             |   0.0086 |
| GIS        | Payout Ratio                |   0.5859 |
| GIS        | Beta                        |  -0.2218 |
| GIS        | Predicted Price-to-Earnings |  18.4263 |
| GIS        | Mispricing                  |  -0.2931 |
| HSY        | Price-to-Earnings           |  15.5141 |
| HSY        | Expected Growth             |   0.0768 |
| HSY        | Payout Ratio                |   0.4884 |
| HSY        | Beta                        |   0.0874 |
| HSY        | Predicted Price-to-Earnings |  16.1007 |
| HSY        | Mispricing                  |  -0.0364 |
| K          | Price-to-Earnings           |  20.912  |
| K          | Expected Growth             |  -0.0349 |
| K          | Payout Ratio                |   0.5778 |
| K          | Beta                        |  -0.3181 |
| K          | Predicted Price-to-Earnings |  16.4525 |
| K          | Mispricing                  |   0.2711 |
| KHC        | Price-to-Earnings           |  13.5846 |
| KHC        | Expected Growth             |  -0.0025 |
| KHC        | Payout Ratio                |   0.7037 |
| KHC        | Beta                        |   0.101  |
| KHC        | Predicted Price-to-Earnings |  15.1732 |
| KHC        | Mispricing                  |  -0.1047 |
| KO         | Price-to-Earnings           |  25.2999 |
| KO         | Expected Growth             |   0.0678 |
| KO         | Payout Ratio                |   0.7863 |
| KO         | Beta                        |   0.0507 |
| KO         | Predicted Price-to-Earnings |  23.5547 |
| KO         | Mispricing                  |   0.0741 |
| MDLZ       | Price-to-Earnings           |  17.4488 |
| MDLZ       | Expected Growth             |   0.0826 |
| MDLZ       | Payout Ratio                |   0.5094 |
| MDLZ       | Beta                        |   0.1636 |
| MDLZ       | Predicted Price-to-Earnings |  15.8118 |
| MDLZ       | Mispricing                  |   0.1035 |
| PEP        | Price-to-Earnings           |  21.9965 |
| PEP        | Expected Growth             |   0.0494 |
| PEP        | Payout Ratio                |   0.7548 |
| PEP        | Beta                        |   0.0216 |
| PEP        | Predicted Price-to-Earnings |  21.817  |
| PEP        | Mispricing                  |   0.0082 |
| Regression | Intercept                   |  -0.7743 |
| Regression | Expected Growth             |  77.5695 |
| Regression | Payout Ratio                |  25.3281 |
| Regression | Beta                        | -16.6498 |
| Regression | R Squared                   |   0.6487 |
| Regression | Observations                |   8      |

---

## get_unlevered_beta
Calculate the unlevered (asset) beta: the beta each company's shares would have without debt, its business risk apart from its financial leverage, with the formula of Hamada (1972), Harris and Pringle (1985) or Miles and Ezzell (1985).

The unlevered or asset beta is the beta a company's shares would have without debt: the risk of its business alone. The beta of the shares measures the risk of the business and the risk its debt adds on top: the more debt, the more the shareholders' returns swing with those of the business. Removing the effect of the debt gives a beta that can be compared across companies with different amounts of debt, averaged over an industry and relevered at a company's own leverage (Damodaran's bottom-up beta).

The formulas differ in what they assume about the debt policy, and with it about the risk of the tax shields the debt brings (Fernandez, 2004). All of them can take a debt beta, the beta of the debt itself, which is close to zero for investment grade debt; a debt beta above zero suits companies whose debt trades well below investment grade, as its holders then share the business risk.

The Hamada Unlevered Beta assumes a fixed amount of debt, whose tax shields are as risky as the debt itself. Hamada (1972) combined the capital structure theory of Modigliani and Miller with the Capital Asset Pricing Model to separate the business risk from the financial risk in the beta of the shares.

The formula for the Hamada Unlevered Beta starts from the Debt to Equity, the Total Debt over the market value of the equity:

$$
\text{Debt to Equity} = \frac{\text{Total Debt}}{\text{Market Value of Equity}}
$$

It removes the leverage from the Levered Beta, the regression beta of the shares against the benchmark, with the Tax Rate shielding part of the debt and $$\beta_{D}$$ the debt beta:

$$
\text{Unlevered Beta} = \frac{\text{Levered Beta} + \beta_{D} \cdot (1 - \text{Tax Rate}) \cdot \text{Debt to Equity}}{1 + (1 - \text{Tax Rate}) \cdot \text{Debt to Equity}}
$$

With a debt beta of zero this is the familiar Unlevered Beta = Levered Beta / ($$1 + (1 - \text{Tax Rate}) \cdot \text{Debt}$$ to Equity). It gives a higher unlevered beta than the Harris-Pringle and Miles-Ezzell formulas for the same leverage (with a debt beta below the Levered Beta), as it counts the debt net of its tax shield.

The Harris-Pringle Unlevered Beta assumes that the company keeps its debt at a fixed share of its value, so that the debt and its tax shields rise and fall with the value of the business and the tax shields are as risky as the assets (Harris and Pringle, 1985). The tax rate then drops out.

The formula for the Harris-Pringle Unlevered Beta starts from the Debt to Equity, the Total Debt over the market value of the equity:

$$
\text{Debt to Equity} = \frac{\text{Total Debt}}{\text{Market Value of Equity}}
$$

It removes the leverage from the Levered Beta, the regression beta of the shares against the benchmark, with $$\beta_{D}$$ the debt beta:

$$
\text{Unlevered Beta} = \frac{\text{Levered Beta} + \beta_{D} \cdot \text{Debt to Equity}}{1 + \text{Debt to Equity}}
$$

With a debt beta of zero this is the "practitioners'" formula of Fernandez (2004). It gives a lower unlevered beta than the Hamada and Miles-Ezzell formulas for the same leverage.

The Miles-Ezzell Unlevered Beta assumes that the company rebalances its debt to a target share of its value once a year: the tax shield of the coming year is known and as risky as the debt, those of later years as risky as the assets (Miles and Ezzell, 1980, 1985).

The formula for the Miles-Ezzell Unlevered Beta starts from the Debt to Equity, the Total Debt over the market value of the equity:

$$
\text{Debt to Equity} = \frac{\text{Total Debt}}{\text{Market Value of Equity}}
$$

The tax shield of the coming year enters through x, with the Tax Rate and the Cost of Debt:

$$
x = 1 - \frac{\text{Tax Rate} \cdot \text{Cost of Debt}}{1 + \text{Cost of Debt}}
$$

It removes the leverage from the Levered Beta, the regression beta of the shares against the benchmark, with $$\beta_{D}$$ the debt beta:

$$
\text{Unlevered Beta} = \frac{\text{Levered Beta} + \beta_{D} \cdot x \cdot \text{Debt to Equity}}{1 + x \cdot \text{Debt to Equity}}
$$

As x lies just below 1, the Miles-Ezzell Unlevered Beta lies between the Hamada and the Harris-Pringle Unlevered Beta, close to the Harris-Pringle Unlevered Beta.

**Also known as:**

- Hamada Unlevered Beta: Hamada equation, asset beta, unlevered beta, business risk beta
- Harris-Pringle Unlevered Beta: Harris-Pringle beta, practitioners' beta, Fernandez beta
- Miles-Ezzell Unlevered Beta: Miles-Ezzell beta

**References:**

- paper | Hamada Unlevered Beta: Hamada, R. S. (1972). "The Effect of the Firm's Capital Structure on the Systematic Risk of Common Stocks." The Journal of Finance, 27(2), 435-452.
- paper | Hamada Unlevered Beta: Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 8.
- paper | Harris-Pringle Unlevered Beta: Harris, R. S. and Pringle, J. J. (1985). "Risk-Adjusted Discount Rates: Extensions from the Average-Risk Case." Journal of Financial Research, 8(3), 237-244.
- paper | Miles-Ezzell Unlevered Beta: Miles, J. A. and Ezzell, J. R. (1980). "The Weighted Average Cost of Capital, Perfect Capital Markets, and Project Life: A Clarification." Journal of Financial and Quantitative Analysis, 15(3), 719-730.
- paper | Miles-Ezzell Unlevered Beta: Miles, J. A. and Ezzell, J. R. (1985). "Reformulating Tax Shield Valuation: A Note." The Journal of Finance, 40(5), 1485-1492.
- paper | Hamada Unlevered Beta, Harris-Pringle Unlevered Beta, Miles-Ezzell Unlevered Beta: Fernandez, P. (2004). "The Value of Tax Shields Is NOT Equal to the Present Value of Tax Shields." Journal of Financial Economics, 73(1), 145-165.

**Args:**

- <u>method (str, optional):</u> The unlevering formula. Options are: "hamada" (Hamada Unlevered Beta, a
fixed amount of debt), "harris_pringle" (Harris-Pringle Unlevered Beta, debt at a fixed share of
the value), "miles_ezzell" (Miles-Ezzell Unlevered Beta, debt rebalanced yearly, with the Cost of
Debt of the weighted average cost of capital). Defaults to "hamada".
- <u>debt_beta (float, optional):</u> The beta of the debt. Defaults to 0, debt without market
risk.
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The number of periods the beta is measured over (and the
taxes summed over). The window counts calendar periods, so a period without a report
makes it NaN. Defaults to None, which is a single period.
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

pd.DataFrame: Per ticker the Levered Beta, Debt to Equity, Tax Rate and Unlevered Beta.

**Notes:**

- The Levered Beta, the market value of equity and the tax rate are those of
the weighted average cost of capital: the beta of the daily returns within the period
against the benchmark, the closing price at the fiscal period end times the diluted
weighted average shares, and the effective tax rate kept within 0 and 1 (0 without a
pre-tax profit). The debt is the book value of Total Debt, the usual stand-in for its
market value.
- By default the debt is assumed to carry no market risk (a debt beta of zero), as Hamada
and Damodaran's bottom-up betas do. Damodaran also corrects the unlevered beta for the cash a
company holds (Unlevered Beta / ($$1 - \frac{\text{Cash}}{\text{Firm Value}}$$)), which this leaves out.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["F", "GM", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_unlevered_beta().xs("Unlevered Beta", level=1)
```

Which returns:

|      |   2021 |   2022 |   2023 |   2024 |   2025 |
|:-----|-------:|-------:|-------:|-------:|-------:|
| F    | 0.4549 | 0.3568 | 0.3472 | 0.2686 | 0.1996 |
| GM   | 0.6333 | 0.4549 | 0.4088 | 0.3555 | 0.3454 |
| TSLA | 1.9416 | 1.7191 | 2.223  | 2.3614 | 2.2258 |

---

## get_bottom_up_beta
Calculate Damodaran's bottom-up beta: the unlevered beta of each company's industry, relevered at the company's own debt to equity, a steadier beta than a regression on the company's own returns.

Damodaran's bottom-up beta is the unlevered beta of a company's industry, relevered at the company's own debt to equity. A regression beta of one company over a year or a few has a standard error of 0.2 to 0.3 and reflects the company's past mix of businesses and leverage. The average unlevered beta of the hundreds of companies in an industry is far more precise, and relevering it at the company's current debt to equity gives the beta of its business at its leverage today (Damodaran, Investment Valuation, chapter 8).

The formula for the bottom-up beta is as follows:

$$
\text{Debt to Equity} = \frac{\text{Total Debt}}{\text{Market Value of Equity}}
$$

$$
\text{Bottom Up Beta} = \text{Industry Unlevered Beta} \cdot (1 + (1 - \text{Tax Rate}) \cdot \text{Debt to Equity})
$$

Where the Industry Unlevered Beta is Damodaran's unlevered beta of the industry, corrected for cash: the average regression beta unlevered at the industry's debt to equity, divided by one minus the industry's cash over firm value.

A higher bottom-up beta means the business is more sensitive to the market, given the industry's unlevered beta and the company's own debt. Compare it with the company's regression beta: a large difference points to a mix of businesses or leverage that differs from the industry, which the bottom-up figure is designed to set aside. The figure changes with the debt, the tax rate and the industry's annual update, not with the company's recent returns.

**Also known as:** bottom-up beta, relevered industry beta, pure play beta.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 8.
- paper | Damodaran, A. "Betas by Sector" and "Industry Classifications", the data sets on his Current Data page: [https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html){:target="_blank"}
- paper | [Damodaran, A. "Betas by Sector" of earlier years, on his Archived Data page](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html){:target="_blank"}
- paper | Hamada, R. S. (1972). "The Effect of the Firm's Capital Structure on the Systematic Risk of Common Stocks." The Journal of Finance, 27(2), 435-452.

**Args:**

- <u>region (str &#124; None, optional):</u> The region whose industry betas to use for every
company. Options are: "United States", "Europe", "Japan", "Australia, New Zealand
and Canada", "Emerging Markets", "China", "India", "Global". Defaults to None, which
uses the region of each company (Damodaran's region of its country); "Global" suits
companies that sell worldwide.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: Per ticker the Industry Unlevered Beta, Debt to Equity, Tax Rate and
Bottom-Up Beta per period.

**Notes:**

- The industry of each company and its region are those Damodaran assigns it in his list of
companies, found by its listing (or, for a share class or listing the list does not hold,
by its name), and the industry betas those of his betas dataset for that region (United
States, Europe, Japan, Australia, New Zealand and Canada, China, India or the other
emerging markets).
- Each period uses the industry betas Damodaran published at the start of its year: he
updates them every January from the returns up to the previous year and archives each year's
file, so the fiscal year 2023 uses the betas of January 2023 (his archive file of the 2022
data), and the years from the one his current file was published in use the current file.
A backtest sees the industry risk as it was known then. A year whose archive file does not
exist (the regional files start with the betas of January 2012, the US file with those of
January 2000, and the Australia, New Zealand and Canada files of January 2014 and 2015 are
missing) or whose file does not have the company's industry (most industries of the files
before January 2014 are named differently) is NaN.
- The industry of each company is the one Damodaran assigns it in his current company list,
also for the earlier years.
- The debt to equity and the tax rate are calculated as in the unlevered beta: the book value of
Total Debt over the closing price at the fiscal period end times the diluted shares, and
the effective tax rate kept within 0 and 1 (over the trailing year with quarterly data).
Damodaran relevers with the marginal tax rate of the country.
- The industry and region found for each ticker are logged. A ticker the company list does
not hold (by listing or name) is NaN, which is logged as well.
- Damodaran publishes his data sets openly on his Current Data page, the same source as the
industry statistics in Discovery, and the earlier years on his
Archived Data page; they are retrieved from his website when first needed and cached for 30
days (the company list is about 22 MB), the archive files for a year.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "KO", "ASML.AS"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_bottom_up_beta()
```

Which returns:

|         |                         |   2021 |   2022 |   2023 |   2024 |   2025 |
|:--------|:------------------------|-------:|-------:|-------:|-------:|-------:|
| AAPL    | Industry Unlevered Beta | 1.1386 | 1.2488 | 1.227  | 1.1004 | 1.12   |
| AAPL    | Debt to Equity          | 0.0551 | 0.0539 | 0.0458 | 0.0339 | 0.0293 |
| AAPL    | Tax Rate                | 0.133  | 0.162  | 0.1472 | 0.2409 | 0.1561 |
| AAPL    | Bottom-Up Beta          | 1.1929 | 1.3052 | 1.2749 | 1.1287 | 1.1477 |
| ASML.AS | Industry Unlevered Beta | 1.3669 | 1.4989 | 1.8277 | 1.743  | 1.8275 |
| ASML.AS | Debt to Equity          | 0.0158 | 0.0212 | 0.0172 | 0.0175 | 0.0076 |
| ASML.AS | Tax Rate                | 0.1479 | 0.1471 | 0.1548 | 0.1816 | 0.1732 |
| ASML.AS | Bottom-Up Beta          | 1.3853 | 1.5261 | 1.8543 | 1.768  | 1.8389 |
| KO      | Industry Unlevered Beta | 0.7063 | 1.1155 | 1.2014 | 0.7018 | 0.51   |
| KO      | Debt to Equity          | 0.1733 | 0.1467 | 0.1698 | 0.17   | 0.1566 |
| KO      | Tax Rate                | 0.2109 | 0.181  | 0.1736 | 0.1862 | 0.1788 |
| KO      | Bottom-Up Beta          | 0.8029 | 1.2496 | 1.37   | 0.7989 | 0.5756 |
| MSFT    | Industry Unlevered Beta | 0.8935 | 1.1225 | 1.413  | 1.2725 | 1.22   |
| MSFT    | Debt to Equity          | 0.0399 | 0.0405 | 0.0312 | 0.0293 | 0.0302 |
| MSFT    | Tax Rate                | 0.1383 | 0.1311 | 0.1898 | 0.1823 | 0.1763 |
| MSFT    | Bottom-Up Beta          | 0.9243 | 1.1619 | 1.4487 | 1.303  | 1.2504 |

---

## get_fama_french_cost_of_equity
Calculate the cost of equity of the Fama and French three-factor model: the return each company's exposure to the market, size and value factors requires.

The Fama and French cost of equity is the return a company's exposure to the market, size and value factors requires. Where the Capital Asset Pricing Model prices only the market risk, Fama and French (1997) estimate industry costs of equity from the loadings on all three factors times their long-run premiums. Small companies and value companies load positively on the size (SMB) and value (HML) factors and get a higher cost of equity than their market beta alone gives; large growth companies a lower one.

The loadings come from a regression over the months up to the period end. The premium $$\lambda_{F}$$ of each factor F is its average monthly return $$R_{F,m}$$ over the N months from the start of the factor file (July 1963) up to the period end, times 12.

The formula for the Fama and French cost of equity is as follows:

$$
R_{i} - R_{f} = \alpha + \beta_{M} \cdot (R_{M} - R_{f}) + \beta_{\text{SMB}} \cdot \text{SMB} + \beta_{\text{HML}} \cdot \text{HML} + \epsilon
$$

$$
\lambda_{F} = \frac{12 \cdot \sum_{m=1}^{N} R_{F,m}}{N}
$$

$$
\text{Cost of Equity} = \text{Risk Free Rate} + \beta_{M} \cdot \lambda_{M} + \beta_{\text{SMB}} \cdot \lambda_{\text{SMB}} + \beta_{\text{HML}} \cdot \lambda_{\text{HML}}
$$

The cost of equity is a yearly rate.

A higher cost of equity means the company's exposure to the size and value factors, times their premiums, requires a higher return than its market beta alone. A company with a positive value loading gets a higher rate than the CAPM gives when the value premium is positive over the sample, and a large growth company with negative loadings gets a lower one. The premiums come from the same history as the loadings, so compare the rate with the CAPM rate of the same company rather than reading it as an absolute number.

**Also known as:** three-factor cost of equity, Fama-French cost of capital, FF3 required return.

**References:**

- paper | Fama, E. F. and French, K. R. (1993). Common Risk Factors in the Returns on Stocks and Bonds. Journal of Financial Economics, 33(1), 3-56.
- paper | Fama, E. F. and French, K. R. (1997). Industry Costs of Equity. Journal of Financial Economics, 43(2), 153-193.

**Args:**

- <u>window (int, optional):</u> The number of months of returns the loadings are estimated on,
up to each period end; a period with fewer than 24 months of returns is NaN.
Defaults to 60, five years as in Fama and French (1997).
- <u>region (str, optional):</u> The region whose factors to use. Options are: "United
States", "Developed", "Developed ex US", "Europe", "Japan", "Asia Pacific ex
Japan", "North America". Every region's factors are U.S. dollar returns. Defaults
to "United States".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: Per ticker and period the Mkt-RF, SMB and HML Beta, the Mkt-RF, SMB and
HML Premium, the Risk Free Rate and the Cost of Equity.

**Notes:**

- The regression runs over the window months up to the period end.
- The monthly returns are compounded from the daily returns of the stock and of the factors
of Kenneth French's data library (the market's total return and the one-month Treasury
bill rate compounded apart, their difference the market factor). The risk-free rate is the
Toolkit's risk-free rate (the 10-year Treasury yield unless set otherwise) at the fiscal
period end, as in the Cost of Equity of the CAPM in the weighted average cost of capital.
- The loadings need months of returns before the start date: the Toolkit's daily data
reaches a year before it at most, so set the start date `window` months before the first
period wanted (five years by default), or a smaller window.
- The premiums are long-run averages from the same factor file, so every period uses only
the factor returns up to its end. Fama and French (1997) stress that the premiums, more
than the loadings, make any factor cost of equity imprecise: over 1963 to 2025 the yearly
premiums are about 6% for the market, 2% for size and 3% for value, each with a standard
error of about 2 percentage points.
- The factors are measured against the one-month Treasury bill, while the risk-free rate
here is the Toolkit's (a long rate by default, as the CAPM Cost of Equity uses), so the
cost of equity is higher by the term spread than Fama and French's short-rate version.
Compounding the daily long-short factor returns into months approximates Kenneth
French's monthly factors, which are built from monthly portfolio returns.
- Companies outside the region of the factors (such as European shares against the United
States factors) have lower loadings from the time difference between the markets; pass
the region of the company.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "KO", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_fama_french_cost_of_equity().xs("Cost of Equity", level=1).loc[:, "2021":]
```

Which returns:

|      |   2021 |   2022 |   2023 |   2024 |   2025 |
|:-----|-------:|-------:|-------:|-------:|-------:|
| AAPL | 0.0801 | 0.0986 | 0.1146 | 0.1065 | 0.1005 |
| KO   | 0.0682 | 0.0835 | 0.085  | 0.0984 | 0.0838 |
| MSFT | 0.0603 | 0.0739 | 0.0815 | 0.0883 | 0.0882 |
| XOM  | 0.1274 | 0.1584 | 0.1426 | 0.1496 | 0.1246 |

---

## get_capitalized_research_and_development
Capitalize the research and development expenses as Aswath Damodaran does: accounting treats R&D as an expense, while it is an investment whose benefit lasts several years.

Capitalizing research and development (R&D) treats it as the investment it is rather than as an expense: accounting books R&D as an expense, while its benefit lasts several years. Following Aswath Damodaran, every year's R&D becomes an asset amortized straight-line over its amortizable life, which changes the operating income, the net income, the book equity, the invested capital and with them the return on capital of research-intensive companies.

The formula for the capitalized research and development is as follows:

$$
\text{Research Asset} = \sum_{k=0}^{n - 1} \frac{\text{RD}_{t-k} \cdot (n - k)}{n}
$$

$$
\text{Amortization} = \sum_{k=1}^{n} \frac{\text{RD}_{t-k}}{n}
$$

$$
\text{Adjusted Operating Income} = \text{Operating Income} + \text{RD} - \text{Amortization}
$$

$$
\text{Adjusted Net Income} = \text{Net Income} + \text{RD} - \text{Amortization}
$$

$$
\text{Adjusted Total Equity} = \text{Total Equity} + \text{Research Asset}
$$

$$
\text{Adjusted Invested Capital} = \text{Total Equity} + \text{Total Debt} + \text{Research Asset}
$$

$$
\text{Adjusted Return on Invested Capital} = \frac{\text{Adjusted Operating Income} \cdot (1 - \text{Tax Rate})}{\text{Adjusted Invested Capital}_{t-1}}
$$

Where n is the amortizable life in years, RD the research and development expense, RD(t-k) that of k years before year t, and Adjusted Invested Capital(t-1) the Adjusted Invested Capital at the beginning of the period (a year earlier).

The expense of the current year is not amortized yet, and that of n years ago is written off in full this year, as in Damodaran's R&D converter.

The adjusted return differs from the reported one only through the research spending: where R&D is growing, the adjusted operating income is above the reported one, since the spending is larger than its amortization, and the invested capital rises as well, so the two effects partly offset. Compare the adjusted and reported returns of the same company over time, because the gap moves with the growth of research spending rather than with the return itself.

**Also known as:** R&D capitalization, research asset, capitalized R&D, adjusted operating income for R&D.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 9.
- paper | Damodaran, A. "R&D Converter" (R&D.xls), [https://pages.stern.nyu.edu/~adamodar/New_Home_Page/spreadsh.htm](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/spreadsh.htm){:target="_blank"}
- paper | Lev, B. and Sougiannis, T. (1996). "The Capitalization, Amortization, and Value-Relevance of R&D." Journal of Accounting and Economics, 21(1), 107-138.

**Args:**

- <u>amortization_years (int, optional):</u> The amortizable life n of the research asset in
years, at least 1. Damodaran uses 2 years for software, 3 to 5 for most industries and up
to 10 for pharmaceuticals (the life it takes to turn research into products). Defaults to 5.
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: Per ticker the Research and Development Expenses, Research Asset,
Amortization of Research Asset, Adjusted Operating Income, Adjusted Net Income,
Adjusted Total Equity, Adjusted Invested Capital and Adjusted Return on Invested Capital.

**Notes:**

- The asset needs the expenses of the n years before: with a start date less than n years
back the results are NaN (set an earlier `start_date`). A year without a reported R&D expense
leaves the years that include it NaN rather than counting it as zero.
- On quarterly data every quarter holds the expenses of the trailing year, the asset and
amortization are those of the years ending with the quarter, and the adjusted incomes are
trailing twelve months figures.
- The tax rate is the effective tax rate kept within 0 and 1 (0 without a pre-tax profit),
as in the economic value added. Damodaran notes that the tax benefit of R&D stays that of
the expense, which these adjustments keep by not changing the taxes.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["MRK", "PFE", "LLY"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01",
    end_date="2025-12-31",
)

# The last four years, the first with ten years of spending behind them
toolkit.models.get_capitalized_research_and_development(
    amortization_years=10
).loc["MRK"].iloc[:, -4:]
```

Which returns:

|                                     |         2022 |          2023 |        2024 |        2025 |
|:------------------------------------|-------------:|--------------:|------------:|------------:|
| Research and Development Expenses   |   1.3548e+10 |   3.0531e+10  | 1.7938e+10  | 1.2514e+10  |
| Research Asset                      |              |   8.18812e+10 | 8.74511e+10 | 8.65212e+10 |
| Amortization of Research Asset      |              |   1.00653e+10 | 1.23681e+10 | 1.34439e+10 |
| Adjusted Operating Income           |              |   2.34197e+10 | 2.57909e+10 | 2.25561e+10 |
| Adjusted Net Income                 |              |   2.08307e+10 | 2.26869e+10 | 1.73241e+10 |
| Adjusted Total Equity               |              |   1.19516e+11 | 1.33823e+11 | 1.39183e+11 |
| Adjusted Invested Capital           |              |   1.55784e+11 | 1.72093e+11 | 1.89717e+11 |
| Adjusted Return on Invested Capital |              |               | 0.1423      | 0.1136      |

---

## get_organization_capital
Calculate the organization capital of Eisfeldt and Papanikolaou (2013): the stock of know-how, processes and talent a company builds with its selling, general and administrative expenses, as an amount and against its total assets.

Organization capital is the stock of know-how, processes and talent a company builds with its selling, general and administrative expenses. Accounting expenses this spending, while much of it builds lasting capabilities that the balance sheet does not show. Eisfeldt and Papanikolaou (2013) accumulate it with the perpetual inventory method, as is done for physical capital, and find that companies with more organization capital relative to their assets earn higher returns, as the key talent that embodies it can leave.

The formula for the organization capital is as follows:

$$
\text{Organization Capital}_{0} = \frac{\frac{\text{SGA}_{0}}{\text{CPI}_{0}}}{g + \delta}
$$

$$
\text{Organization Capital}_{t} = (1 - \delta) \cdot \text{Organization Capital}_{t-1} + \frac{\text{SGA}_{t}}{\text{CPI}_{t}}
$$

$$
\text{Organization Capital in Money}_{t} = \text{Organization Capital}_{t} \cdot \text{CPI}_{t}
$$

$$
\text{Organization Capital to Assets} = \frac{\text{Organization Capital in Money}}{\text{Total Assets}}
$$

Where $$\text{SGA}_{t}$$ is the selling, general and administrative expense of period t, $$\text{CPI}_{t}$$ the consumer price index and period 0 the first year with expenses. The paper uses a depreciation delta of 15% a year and starts the stock at its steady state for a growth g of 10%. The stock is shown in the money of each period, so it compares with the total assets of the same date.

**Also known as:** OrgCap, organizational capital, capitalized SG&A.

**References:**

- paper | Eisfeldt, A. L. and D. Papanikolaou (2013). "Organization Capital and the Cross-Section of Expected Returns." The Journal of Finance, 68(4), 1365-1406.
- paper | Lev, B. and S. Radhakrishnan (2005). "The Valuation of Organization Capital." In Measuring Capital in the New Economy, University of Chicago Press, 73-110.

**Args:**

- <u>depreciation_rate (float, optional):</u> The yearly depreciation δ of the organization capital, as
a decimal. Defaults to 0.15.
- <u>growth_rate (float, optional):</u> The yearly growth g of the expenses before the first year, which
sets the starting stock, as a decimal. Defaults to 0.10.
- <u>inflation_adjusted (bool, optional):</u> Whether to deflate the expenses by the consumer price
index before accumulating them. Defaults to True.
- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: Per ticker the Selling, General and Administrative Expenses, the Organization
Capital and the Organization Capital to Assets.

**Notes:**

- The expenses are deflated by the US consumer price index (CPI-U, all items, as the Bank for
International Settlements publishes it) of the month the fiscal period ends in. Without
`inflation_adjusted`, $$\text{CPI}_{t}$$ is 1.
- The stock starts in the first period with statements, so its level depends on the start date for
the first years; an earlier start date gives a stock closer to the paper's, which starts with the
first year in Compustat.
- A period without expenses between the first and the last reported one counts as zero.
- With quarterly data the expenses are those of each quarter and both rates are converted to
quarterly rates.
- The paper standardizes the ratio within industries before sorting on it; compare companies of the
same industry.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_organization_capital().loc["MSFT"].iloc[:, -4:]
```

Which returns:

|                                              |        2022 |        2023 |        2024 |        2025 |
|:---------------------------------------------|------------:|------------:|------------:|------------:|
| Selling, General and Administrative Expenses | 2.7725e+10  | 3.0334e+10  | 3.2065e+10  | 3.2877e+10  |
| Organization Capital                         | 1.60166e+11 | 1.70518e+11 | 1.81312e+11 | 1.91106e+11 |
| Organization Capital to Assets               | 0.439       | 0.4139      | 0.354       | 0.3087      |

---

## get_cash_flow_return_on_investment
Calculate the Cash Flow Return on Investment (CFROI) of Bartley Madden (the HOLT model): the internal rate of return of a company's assets seen as one project.

The Cash Flow Return on Investment (CFROI) of Bartley Madden (the HOLT model) is the internal rate of return of a company's assets seen as one project. The gross investment buys a gross cash flow for every year of the life of the depreciating assets, and the non-depreciating assets (working capital) come back at the end. Where the return on invested capital divides an accounting profit by depreciated book values, the CFROI compares cash flows with the original cost of the assets, which makes companies with old and new assets comparable.

The formula for the Cash Flow Return on Investment is as follows, solved for the CFROI:

$$
\text{Gross Cash Flow} = \text{Net Income} + \text{Depreciation and Amortization} + \text{Interest Expense}
$$

$$
\text{Non Depreciating Assets} = \text{Total Current Assets} - (\text{Total Current Liabilities} - \text{Short Term Debt})
$$

$$
\text{Gross Investment} = \text{Depreciating Assets} + \text{Non Depreciating Assets}
$$

$$
\text{Asset Life} = \frac{\text{Depreciating Assets}}{\text{Depreciation and Amortization}}
$$

$$
\text{Gross Investment} = \sum_{t=1}^{N} \frac{\text{Gross Cash Flow}}{(1 + \text{CFROI})^{t}} + \frac{\text{Non Depreciating Assets}}{(1 + \text{CFROI})^{N}}
$$

Where the Depreciating Assets are the gross property, plant and equipment (Gross PPE), or the net property, plant and equipment where the gross amount is not reported, and N is the Asset Life, a fractional life taking the annuity formula for the sum.

This is the simplified, nominal form of Madden's model that the statements allow. HOLT's CFROI also restates the gross investment and the cash flows for inflation (a real return), capitalizes operating leases and R&D and adds the rental expense to the cash flow; practitioner versions differ in these choices, so the levels are best compared between companies and over time rather than with a published CFROI.

**Also known as:** CFROI, HOLT CFROI, cash flow return on investment, Madden CFROI.

**References:**

- paper | Madden, B. J. (1999). "CFROI Valuation: A Total System Approach to Valuing the Firm." Butterworth-Heinemann.
- paper | Madden, B. J. (2010). "Wealth Creation: A Systems Mindset for Building and Investing in Businesses for the Long Term." Wiley.

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: Per ticker the Gross Cash Flow, Depreciating Assets, Non-Depreciating
Assets, Gross Investment, Asset Life (years) and the Cash Flow Return on Investment (a
decimal per year, annually compounded).

**Notes:**

- The balance sheet items are averaged over the period ends that open and close the year,
as the invested capital of the economic value added. On quarterly data the flows are
those of the trailing twelve months, so the CFROI stays a yearly rate.
- FinancialModelingPrep reports the property, plant and equipment net of depreciation. The
net amount understates the original cost and its life (Net PP&$$\frac{E}{\text{Depreciation}}$$) is the
remaining life of the assets, which gives a remaining-life CFROI. Where the statements
report the gross amount (Yahoo Finance), the gross amount and the full life are used.
- The CFROI is NaN where the life or the gross investment is not positive or no rate
between -99% and 1,000% solves the equation (such as a gross cash flow that never
returns the investment).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["HD", "LOW"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_cash_flow_return_on_investment().loc["HD"]
```

Which returns:

|                                |         2021 |         2022 |        2023 |       2024 |
|:-------------------------------|-------------:|-------------:|------------:|-----------:|
| Gross Cash Flow                |  2.0642e+10  |  2.1697e+10  |  2.0333e+10 | 2.0888e+10 |
| Depreciating Assets            |  3.0917e+10  |  3.18695e+10 |  3.3305e+10 | 3.4666e+10 |
| Non-Depreciating Assets        |  5.2855e+09  |  7.218e+09   |  9.86e+09   | 8.524e+09  |
| Gross Investment               |  3.62025e+10 |  3.90875e+10 |  4.3165e+10 | 4.319e+10  |
| Asset Life                     | 10.8026      | 10.7124      | 10.2572     | 9.2172     |
| Cash Flow Return on Investment |  0.5664      |  0.551       |  0.4637     | 0.4726     |

---

## get_intrinsic_valuation
Intrinsic value shows what a share is worth by its discounted future cash flows, independent of its market price.

The intrinsic value of a share is what it is worth independent of its market price. A Discounted Cash Flow (DCF) valuation estimates it from the cash flows the business is expected to generate: those cash flows are projected for a number of periods and discounted to the present to account for the time value of money, and a terminal value captures everything after them.

The formula for the Discounted Cash Flow valuation is as follows:

$$
\text{Cash Flow Projection}_{t} = \text{Cash Flow Projection}_{t-1} \cdot (1 + \text{Growth Rate})
$$

$$
\text{Terminal Value} = \frac{\text{Cash Flow Projection}_{N} \cdot (1 + \text{Perpetual Growth Rate})}{\text{Weighted Average Cost of Capital} - \text{Perpetual Growth Rate}}
$$

$$
\text{Present Value of Cash Flows} = \sum_{t=1}^{N} \frac{\text{Cash Flow Projection}_{t}}{(1 + \text{Weighted Average Cost of Capital})^{t}}
$$

$$
\text{Present Value of Terminal Value} = \frac{\text{Terminal Value}}{(1 + \text{Weighted Average Cost of Capital})^{N}}
$$

$$
\text{Enterprise Value} = \text{Present Value of Cash Flows} + \text{Present Value of Terminal Value}
$$

$$
\text{Equity Value} = \text{Enterprise Value} + \text{Cash and Cash Equivalents} + \text{Short Term Investments} - \text{Total Debt} - \text{Minority Interest} - \text{Preferred Stock}
$$

$$
\text{Intrinsic Value} = \frac{\text{Equity Value}}{\text{Weighted Average Shares Diluted}}
$$

Where $$\text{Cash Flow Projection}_{0}$$ is the base cash flow and N the number of projection periods. The base cash flow is by default the Free Cash Flow to the Firm, the cash flow available to both debt and equity holders. That is the cash flow the Weighted Average Cost of Capital discounts into an Enterprise Value, from which the debt is then subtracted.

Compare the intrinsic value with the share price: a value above the price means the market prices the share below what its projected cash flows are worth on these assumptions. In a five-year DCF the discounted terminal value can make up most of the enterprise value, so the result is driven mostly by the gap between the WACC and the perpetual growth rate. The intrinsic value is therefore better read as a range over several WACC and growth assumptions than as a single number, with the perpetual growth rate at or below long-run nominal GDP growth (Koller, Goedhart and Wessels, 2020).

The terminal value can also come from the value driver formula of McKinsey or from an exit multiple. The growing perpetuity assumes the cash flow keeps growing with the reinvestment of the projection's last year, however much growth that reinvestment buys. The value driver formula ties the growth to the reinvestment it needs at a return on new capital (RONIC), so growth only adds value when RONIC exceeds the WACC. The exit multiple values the company at the end of the projection at a multiple of its EBITDA, which puts the market's pricing into the terminal value.

The formula for these terminal values is as follows, with $$\text{NOPAT}_{N+1}$$ the NOPAT of the first year after the projection and the RONIC equal to the WACC unless one is given:

$$
\text{NOPAT}_{N+1} = \text{NOPAT} \cdot (1 + \text{Growth Rate})^{N} \cdot (1 + \text{Perpetual Growth Rate})
$$

$$
\text{Value Driver Terminal Value} = \frac{\text{NOPAT}_{N+1} \cdot \left(1 - \frac{\text{Perpetual Growth Rate}}{\text{RONIC}}\right)}{\text{Weighted Average Cost of Capital} - \text{Perpetual Growth Rate}}
$$

$$
\text{Exit Multiple Terminal Value} = \text{EBITDA} \cdot (1 + \text{Growth Rate})^{N} \cdot \text{Exit Multiple}
$$

The economic profit valuation of McKinsey (Koller, Goedhart and Wessels, 2020, chapter 10) gives the same value as a DCF with the same assumptions, but splits it into the capital invested in the company and the present value of the economic profits it earns above the cost of that capital, so that it shows how much of the value rests on returns above the WACC. The NOPAT and the invested capital grow at the growth rate, so the return on capital stays that of the latest year, and the continuing value is McKinsey's economic profit formula, the value driver formula in other terms:

$$
\text{Economic Profit}_{t} = \text{NOPAT}_{t} - \text{WACC} \cdot \text{Invested Capital}_{t-1}
$$

$$
\text{Continuing Value} = \frac{\text{Economic Profit}(T + 1)}{\text{WACC}} + \frac{\text{NOPAT}(T + 1) \cdot \left(\frac{\text{Perpetual Growth Rate}}{\text{RONIC}}\right) \cdot (\text{RONIC} - \text{WACC})}{\text{WACC} \cdot (\text{WACC} - \text{Perpetual Growth Rate})}
$$

$$
\text{Enterprise Value} = \text{Invested Capital} + \text{Present Value of Economic Profits} + \text{Present Value of Continuing Value}
$$

The Free Cash Flow to Equity Valuation discounts the Free Cash Flow to Equity, the cash flow left for the shareholders after the debt holders are paid, at the Cost of Equity, which gives the Equity Value directly (Damodaran, Investment Valuation, chapter 14).

The formula for the Free Cash Flow to Equity Valuation is as follows:

$$
\text{Terminal Value} = \frac{\text{FCFE Projection}_{N} \cdot (1 + \text{Perpetual Growth Rate})}{\text{Cost of Equity} - \text{Perpetual Growth Rate}}
$$

$$
\text{Equity Value} = \text{Present Value of FCFE Projections} + \text{Present Value of Terminal Value}
$$

$$
\text{Intrinsic Value} = \frac{\text{Equity Value}}{\text{Weighted Average Shares Diluted}}
$$

Where the FCFE Projections are the projected Free Cash Flows to Equity, discounted at the Cost of Equity, and N is the number of projection periods.

The Free Cash Flow to Equity valuation gives the equity value directly, so its value per share sits beside the share price without subtracting the debt again. Because the free cash flow to equity counts the net borrowing, a company that raises debt to fund its projections shows a higher value, so check the leverage assumption before comparing it with the firm-level value.

**Also known as:** DCF, discounted cash flow, fair value, intrinsic value.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapters 12 to 15.
- paper | Koller, T., Goedhart, M. and Wessels, D. (2020). "Valuation: Measuring and Managing the Value of Companies." Wiley, 7th edition, chapter 14.

**Args:**

- <u>growth_rate (float, list or dict, optional):</u> The growth rate to use for the cash flow projections. Can be
one number to use for all tickers, or a list or dict that contains a growth rate for each ticker.
Defaults to None, which uses the growth the company's reinvestment - <u>supports (Damodaran):</u> the
Reinvestment Rate times the Return on Invested Capital, its reinvestment (NOPAT minus the Free Cash
Flow to Firm) per year as a share of its invested capital (equity plus debt) over the data up to
the period valued: the latest period, or each period with `historical=True`.
- <u>perpetual_growth_rate (float, list or dict, optional):</u> The perpetual growth rate to use for the
terminal value. Can be one number to use for all tickers, or a list or dict that contains a perpetual
growth rate for each ticker. Defaults to None, which uses the company's growth (as for growth_rate)
kept within 0 and the long-run growth rate of 2.5%, and 2.5% where it has none.
- <u>weighted_average_cost_of_capital (float, list or dict, optional):</u> The weighted average cost of capital
used to discount the projected cash flows and to calculate the terminal value. Can be one number to
use for all tickers, or a list or dict that contains a weighted average cost of capital for each
ticker. Defaults to None, which uses the Weighted Average Cost of Capital of each company of the
period valued, calculated over a year (the last 4 quarters with quarterly data, with a beta of
their daily returns). With the Free Cash Flow to Equity it is the cost of equity instead, which
defaults to the Cost of Equity of the weighted average cost of capital (the Capital Asset
Pricing Model) of the period valued. A period can have no rate, such as one with debt and no
interest expense, which has no cost of debt: that period is not valued with `historical=True`,
while the valuation of the latest period then uses the rate of the latest period with one and a
warning names that period and rate.
- <u>periods (int, optional):</u> The number of periods to use for the cash flow projections, at least 1.
Defaults to 5.
- <u>cash_flow_type (str, optional):</u> The type of cash flow to use for the cash flow projections. Both
reported cash flows are after interest, so discounting them at the WACC and subtracting the debt
counts the cost of debt twice. Options are: "Free Cash Flow to Firm", "Free Cash Flow to Equity"
(Free Cash Flow to Equity Valuation, discounted at the cost of equity into the equity value),
"Free Cash Flow" (as reported on the cash flow statement), "Operating Cash Flow" (as reported
on the cash flow statement), "Economic Profit" (the economic profit valuation from the NOPAT
and the invested capital, not historically and with its own continuing value). Defaults to
"Free Cash Flow to Firm".
- <u>trailing (int &#124; None, optional):</u> The number of trailing periods to sum for the base cash flow.
The window counts calendar periods, so a period without a report makes it NaN.
When set, uses the sum of the latest N consecutive calendar periods that are all reported instead
of only the most recent period. Defaults to None, which uses 4 (the trailing twelve months) with
quarterly data and the most recent year with yearly data.
- <u>historical (bool, optional):</u> Whether to value every period instead of only the most recent one,
which gives the intrinsic value per share over time. Each period is valued from the base cash
flow ending in it and the cash, debt and shares reported at its end. Defaults to False.
- <u>terminal_method (str, optional):</u> How the terminal value is calculated. Options are: "perpetuity"
(the growing perpetuity of the last cash flow), "value_driver" (McKinsey's value driver formula
on the NOPAT), "exit_multiple" (a multiple of the EBITDA at the end of the projection). The
last two value the Free Cash Flow to Firm, not historically. Defaults to "perpetuity".
- <u>return_on_new_invested_capital (float, list or dict, optional):</u> The RONIC of the value driver
formula and of the continuing value of the economic profit valuation, one number or one per
ticker. Defaults to None, which uses the WACC: growth beyond
the projection then adds no value, McKinsey's recommendation for companies without a lasting
competitive advantage.
- <u>exit_multiple (float, list or dict, optional):</u> The EV/EBITDA multiple of the exit, one number or
one per ticker. Defaults to None, which uses the company's current Enterprise Value over its
latest (trailing) EBITDA.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: DataFrame containing per ticker the Terminal Value, the Cash Flow
Projection (the last projected cash flow), the Present Value of Cash Flows, the
Present Value of Terminal Value, the Enterprise Value, the Equity Value and the
Intrinsic Value, or for the historical valuation the intrinsic value per share for
each ticker (rows) and period (columns). The economic profit valuation has the Invested
Capital, the Economic Profit Projection (of the last projected year), the Present Value of
Economic Profits, the Continuing Value and its Present Value in place of the cash flow rows.

**Notes:**

- N is the periods argument. The Free Cash Flow to the Firm and to Equity are those of
the free cash flow to firm and the free cash flow to equity.
- The results are highly dependent on the input. Therefore, think carefully about each input parameter to
ensure the results are accurate (given your beliefs)
- The growth rate, perpetual growth rate and WACC are annual rates, so the base cash flow is an annual
one: with quarterly data the four quarters of the latest year with all four reported are summed. A
company reporting half-yearly has no such year and is not valued with quarterly data (use yearly
data). Setting `trailing` with yearly data sums several years into one base cash flow, which logs a
warning.
- The WACC must be greater than the perpetual growth rate; otherwise the terminal value is infinite
and the valuation is not calculated. Within 2 percentage points of it the valuation is calculated
with a warning, as a tenth of a percentage point on either rate then moves it by about 5%.
- The cash flows are discounted at the end of each period and the Terminal Value at the end
of the last projected period, so the Present Value of Cash Flows and the Present Value of
Terminal Value add up to the Enterprise Value and show how much of it the terminal value
carries.
- The Total Debt, Cash and Cash Equivalents and Short Term Investments are those of the most
recent period. Short Term Investments are added back with the cash, the same cash and marketable
securities the enterprise value breakdown deducts, and count as 0 when the balance sheet has no
such row.
- The Equity Value is divided by the Weighted Average Shares Diluted of the most recent period.
- With the Free Cash Flow to Equity no cash, debt, minority interest or preferred stock is added or
deducted: the cash flow is already after the payments to and from the debt holders, and the Net
Income it starts from includes the interest earned on the cash, so adding the cash would count
it twice. Its Net Borrowing makes it lumpy, so a `trailing` sum of several years or a given
growth rate keeps one year's borrowing from driving the projection. The growth rate defaults to
the reinvestment growth of the operating income, as for the other cash flows.
- The economic profit valuation starts from the NOPAT of the latest year (EBIT after the
effective tax rate, as in the economic value added) and the Invested Capital (Total Equity
plus Total Debt) at its end. With the RONIC equal to the WACC, its default, the growth after
the projection adds no value and the continuing value is the next economic profit as a
perpetuity.
- In the historical valuation no period uses figures reported after it, so the series
shows what this DCF gave at each period end, with the growth and WACC known at that
period end when they are not given. A period whose cash flow, cash, debt or shares are
missing is NaN, while the single valuation takes the most recent value of each.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["ADBE", "CRM", "INTU"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_intrinsic_valuation().xs("Intrinsic Value", level=1)
```

Which returns:

|      |   Periods = 5 |
|:-----|--------------:|
| ADBE |      213.31   |
| CRM  |       67.9174 |
| INTU |      172.144  |

---

## get_free_cash_flow_to_firm
Free Cash Flow to the Firm (FCFF) is the cash flow available to all providers of capital, both debt and equity holders.

Free Cash Flow to the Firm (FCFF) is the cash flow available to all providers of capital, both debt and equity holders: what is left after the company has paid all of its operating expenses and taxes and invested in the assets needed to sustain and grow its operations. It answers how much cash the business itself generates, whatever way it is financed. Because it is measured before any financing cash flows, it is the cash flow that a discounted cash flow valuation discounts at the weighted average cost of capital into the enterprise value (Damodaran, 2012).

The formula for the Free Cash Flow to the Firm is as follows:

$$
\text{NOPAT} = \text{EBIT} \cdot (1 - \text{Corporate Tax Rate})
$$

$$
\text{FCFF} = \text{NOPAT} + \text{Depreciation and Amortization} - \text{Capital Expenditure} - \text{Change in Net Working Capital}
$$

Where EBIT is the reported Operating Income, Corporate Tax Rate the effective tax rate (Income Tax Expense over Income Before Tax, kept within 0 and 1), NOPAT the net operating profit after taxes, Depreciation and Amortization the non-cash charge of the income statement, and Capital Expenditure and Change in Net Working Capital the amounts spent on fixed assets and the increase in working capital from the cash flow statement, both as positive amounts. The flows cover one period, or the sum of the trailing periods when a trailing window is given, in the reporting currency.

A positive FCFF means the operations fund their own investment and leave cash for lenders and shareholders; a negative one means the company invests more than it earns and needs financing, which is healthy for a young company investing in returns above its cost of capital and a warning for a mature one. The FCFF is lumpy, as capital spending comes in waves, so read it over several years and against the NOPAT: the gap between the two is the reinvestment, and the reinvestment over the invested capital is the growth it can support. Compare it with the free cash flow to equity, which deducts the payments to lenders, and with the reported free cash flow, which is after interest.

The capital expenditure covers only the purchases of fixed assets, so a company that grows by acquisitions shows a high FCFF while it spends its cash on businesses it buys. The change in working capital of the cash flow statement swings with the timing of payments around the period end, and a company that stretches its suppliers at the year end lifts its FCFF for that year only. Since IFRS 16, lease payments are split into depreciation of the right-of-use assets and interest, and the new leases do not count as capital expenditure, so the FCFF of a lease-heavy company is higher than under the old rules while the lease payments come out of the financing cash flows instead. The effective tax rate of a single year includes one-off tax items, and a year without a pre-tax profit gets a tax rate of 0, so its operating profit counts as untaxed. Share-based compensation is an expense under IFRS 2 that the EBIT includes, so it lowers the FCFF here, unlike in measures that start from the operating cash flow.

**Also known as:** FCFF, unlevered free cash flow.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 15.
- paper | [IFRS Foundation, IFRS 16 Leases](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-16-leases/){:target="_blank"}
- paper | [IFRS Foundation, IFRS 2 Share-based Payment](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-2-share-based-payment/){:target="_blank"}

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window counts
calendar periods, so a period without a report makes it NaN. Defaults to None.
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

pd.DataFrame: DataFrame containing the FCFF and its components.

**Notes:**

- EBIT is the reported Operating Income, as in the Altman Z-Score and Economic Value
Added calculations elsewhere in this module.
- The Corporate Tax Rate is the effective tax rate (Income Tax Expense / Income Before Tax)
kept within 0 and 1, and 0 for a period without a pre-tax profit, the same rate the
Weighted Average Cost of Capital uses.
- The Capital Expenditure and Change in Working Capital line items from the cash flow
statement are stored using a cash-flow-impact sign convention (a use of cash is
negative). This method negates them internally so that they represent positive
magnitudes (amount spent / amount of the increase), matching the FCFF formula above.
See the free cash flow to firm in the Intrinsic module for details.
- FCFF is the default base cash flow of the intrinsic valuation, which discounts it
at the Weighted Average Cost of Capital.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "CVX"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_free_cash_flow_to_firm().xs("Free Cash Flow to Firm", level=1)
```

Which returns:

|     |        2021 |        2022 |        2023 |        2024 |        2025 |
|:----|------------:|------------:|------------:|------------:|------------:|
| CVX | 1.98409e+10 | 3.51075e+10 | 2.2617e+10  | 1.97109e+10 | 1.16812e+10 |
| XOM | 3.08399e+10 | 5.28525e+10 | 2.78286e+10 | 2.68446e+10 | 1.83253e+10 |

---

## get_free_cash_flow_to_equity
Free Cash Flow to Equity (FCFE) is the cash flow available to a company's common equity holders.

Free Cash Flow to Equity (FCFE) is the cash flow available to a company's common equity holders: what is left after all operating expenses, taxes, reinvestment needs, and net payments to (or from) debt holders have been accounted for. It answers how much cash the company could pay out to its shareholders as dividends and buybacks without running down its cash or changing its plans. Damodaran (2012) uses it as the potential dividend: unlike the free cash flow to the firm it is a levered cash flow, after the interest and the debt flows, so it is discounted at the cost of equity, not the weighted average cost of capital, when it values the equity directly.

The formula for the Free Cash Flow to Equity is as follows:

$$
\text{FCFE} = \text{Net Income} + \text{Depreciation and Amortization} - \text{Capital Expenditure} - \text{Change in Net Working Capital} + \text{Net Borrowing}
$$

Where Net Income is the bottom line of the income statement (after interest and taxes), Depreciation and Amortization the non-cash charge of the income statement, Capital Expenditure and Change in Net Working Capital the amounts spent on fixed assets and the increase in working capital from the cash flow statement, both as positive amounts, and Net Borrowing the Net Debt Issued of the cash flow statement, the new debt minus the repayments. The flows cover one period, or the sum of the trailing periods when a trailing window is given, in the reporting currency.

A positive FCFE is cash the company can return to its shareholders; a negative one means it needs new equity or has to draw on its cash. Comparing the FCFE with what the company actually pays out in dividends and buybacks shows whether it hoards cash, pays out what it can afford, or pays more than it generates and funds the difference with debt or its cash balance. Read it over several years, as both the investment and the borrowing come in waves, and next to the free cash flow to the firm, the difference being mainly the after-tax interest and the net borrowing, and the residual income, its accrual-based counterpart for valuing the equity.

The net borrowing makes the FCFE as high as the company chooses to borrow: a year with a large bond issue shows a high FCFE that is not sustainable, and a year of repayments a low one, so a valuation should use the borrowing that keeps the leverage stable rather than that of one year. The net income here includes the preferred dividends, which belong to the preferred shareholders, so the FCFE overstates what the common shareholders can receive where there is preferred stock. The capital expenditure covers only the purchases of fixed assets, so a company that grows by acquisitions shows a high FCFE while it spends its cash on businesses it buys, and one-off gains and losses in the net income that are not cash, such as an impairment under IAS 36, move it without any cash moving. Since IFRS 16 the principal of the lease payments is a financing cash flow that the net borrowing may not include, which overstates the FCFE of lease-heavy companies.

**Also known as:** FCFE, levered free cash flow.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 14.
- paper | [IFRS Foundation, IAS 36 Impairment of Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-36-impairment-of-assets/){:target="_blank"}
- paper | [IFRS Foundation, IFRS 16 Leases](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-16-leases/){:target="_blank"}

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window counts
calendar periods, so a period without a report makes it NaN. Defaults to None.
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

pd.DataFrame: DataFrame containing the FCFE and its components.

**Notes:**

- The Capital Expenditure and Change in Working Capital line items from the cash flow
statement are stored using a cash-flow-impact sign convention (a use of cash is
negative). This method negates them internally so that they represent positive
magnitudes, matching the FCFE formula above. Net Debt Issued (used as
Net Borrowing) is already reported using the cash-flow-impact convention (a positive
value means the company was a net borrower) and is therefore used as-is.
- FCFE is the natural cash-flow-based counterpart to Residual Income
for equity-only valuation, in the same way FCFF is the
counterpart to Economic Value Added for firm-level valuation.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CMCSA", "CHTR", "VZ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_free_cash_flow_to_equity().xs("Free Cash Flow to Equity", level=1)
```

Which returns:

|       |       2021 |       2022 |       2023 |        2024 |       2025 |
|:------|-----------:|-----------:|-----------:|------------:|-----------:|
| CHTR  | 1.5532e+10 | 1.1e+10    | 1.955e+09  | -1.31e+09   | 2.43e+09   |
| CMCSA | 6.168e+09  | 3.618e+09  | 1.1394e+10 |  1.6448e+10 | 2.1732e+10 |
| VZ    | 3.9649e+10 | 1.5507e+10 | 8.042e+09  |  1.0354e+10 | 2.3559e+10 |

---

## get_gordon_growth_model
The Gordon Growth Model shows the intrinsic value of a stock from its expected future dividends.

The intrinsic value of a stock in a dividend discount model is the present value of the cash the stock pays its owners. Compared with the market price, an intrinsic value above the price may indicate that the stock is undervalued.

The Gordon Growth Model, the dividend discount model with constant growth, values a share by its dividends alone. It is named after Gordon (1959), who used it to study how dividends and earnings drive share prices. When the dividends grow at a constant rate forever, the infinite sum of discounted dividends has a closed form: next year's dividend divided by the required rate of return minus the growth rate. The value reacts strongly to both rates when they lie close together, so the model suits mature companies whose payouts grow steadily, and is best used together with other valuation methods.

The formula for the Gordon Growth Model discounts next year's dividend, this year's Dividends Per Share grown once at the Growth Rate, at the Rate of Return (the return investors require) minus the Growth Rate (the rate at which the dividends grow forever):

$$
\text{Intrinsic Value} = \frac{\text{Dividends Per Share} \cdot (1 + \text{Growth Rate})}{\text{Rate of Return} - \text{Growth Rate}}
$$

The assumption of constant dividend growth is often unrealistic: dividends may fluctuate or be suspended, and a company that pays no dividend has no value in the model, so other models suit companies whose dividends are irregular or absent.

The Total Payout Model values the dividends plus the net buybacks per share, Damodaran's augmented dividends, as many companies return much of their cash through buybacks instead of dividends.

The formula for the Total Payout Model first adds to the Dividends Per Share the shares bought back (Common Stock Purchased) less the shares issued (Common Stock Issued), per diluted weighted average share:

$$
\text{Total Payout per Share} = \text{Dividends Per Share} + \frac{\left\lvert \text{Common Stock Purchased}\right\rvert - \text{Common Stock Issued}}{\text{Weighted Average Shares Diluted}}
$$

It then discounts next year's payout, this year's grown once at the Growth Rate, at the Rate of Return (the return investors require) minus the Growth Rate (the rate at which the payout grows forever):

$$
\text{Intrinsic Value} = \frac{\text{Total Payout per Share} \cdot (1 + \text{Growth Rate})}{\text{Rate of Return} - \text{Growth Rate}}
$$

Buybacks vary more from year to year than dividends, so the value moves more with the year it starts from, and a year of net share issuance lowers the payout, which can turn negative.

The Walter Model values the dividend and the retained earnings apart, with the retained earnings earning the company's return on equity forever (Walter, 1956). It has no growth rate: the growth comes from the earnings that are retained and what they earn.

The formula for the Walter Model adds to the Dividends Per Share the retained earnings per share (the EPS less the Dividends Per Share) scaled by the ratio of the return on equity r to the rate of return k, and capitalizes the sum at k:

$$
\text{Intrinsic Value} = \frac{\text{Dividends Per Share} + \left(\frac{r}{k}\right) \cdot (\text{EPS} - \text{Dividends Per Share})}{k}
$$

$$
r = \frac{\text{Net Income}}{\text{Total Equity}}
$$

Retaining earnings adds value when r exceeds k and destroys it when r is below k; when the two are equal the payout does not matter. With a return on equity far above the rate of return the value runs to many times the share price, so the model suits companies whose return on equity is close to the rate of return.

**Also known as:**

- Gordon Growth Model: GGM, dividend discount model, DDM, constant growth dividend discount model
- Total Payout Model: total payout, augmented dividend discount model, augmented dividends
- Walter Model: Walter's model, Walter dividend model

**References:**

- paper | Gordon Growth Model, Total Payout Model: Gordon, M. J. (1959). "Dividends, Earnings, and Stock Prices." The Review of Economics and Statistics, 41(2), 99-105.
- paper | Walter Model: Walter, J. E. (1956). "Dividend Policies and Common Stock Prices." The Journal of Finance, 11(1), 29-41.
- paper | Total Payout Model: Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 13.
- paper | Gordon Growth Model: Hurley, W. J. and Johnson, L. D. (1994). "A Realistic Dividend Valuation Model." Financial Analysts Journal, 50(4), 50-54.

**Args:**

- <u>rate_of_return (float, list or dict, optional):</u> The required rate of return, one
number, or a list or dict with a rate per ticker. Defaults to None, which uses
each company's Cost of Equity of the period - <u>valued (the last one for the
projections):</u> the CAPM with the equity risk premium of its country and a beta
of a year of daily returns, as in the weighted average cost of capital.
- <u>growth_rate (float, list or dict, optional):</u> The growth rate of the dividends,
which holds forever. Defaults to None, which uses the compound annual growth of
the company's Dividends per Share up to the period valued, kept within 0 and the
long-run growth rate of 2.5% (2.5% where it has none).
- <u>project_periods (int, optional):</u> The number of years to project the intrinsic value for, beyond the
last complete period. Defaults to 5.
- <u>method (str, optional):</u> What is discounted. Options are: "dividends" (Gordon Growth Model, the
Dividends per Share), "total_payout" (Total Payout Model, the dividends plus the net buybacks per
share), "walter" (Walter Model, the dividends and retained earnings, with no growth rate and no
projections). Defaults to "dividends".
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

pd.DataFrame: DataFrame containing the intrinsic value for each ticker over time.

**Notes:**

- The results are highly dependent on the input. Therefore, think carefully about each input parameter to
ensure the results are accurate (given your beliefs)
- The rate of return and the growth rate are annual rates, so the model values an annual dividend:
the Dividends per Share of each year, or with quarterly data the sum of the trailing four complete
quarters. The first three quarters of quarterly data lack a full trailing year and are left out.
- Each historical period is valued off that period's *actual* annual Dividends per Share, and only
the years beyond the last complete period are projected forward at the given growth rate, one year
per projection period (four quarters apart with quarterly data). With yearly data the current,
unfinished year is projected as well, since its dividends so far cover only part of it. The first
year of the historical window will often be understated, since it only covers the part of the year
that falls inside the requested date range and so captures only part of the year's dividends. Use a
`start_date` at least one full year before the first period you intend to read.
- The total payout and Walter's model take the buybacks, earnings and equity of the fiscal period
with the same label as the dividends' calendar period (summed over the trailing four quarters with
quarterly data). A year of net share issuance lowers the total payout, which can turn negative.
- Walter's model assumes the retained earnings earn the current return on equity forever. With a return
on equity far above the rate of return, such as that of a company whose buybacks have shrunk its book
equity, the value runs to many times the share price; the model suits companies whose return on
equity is close to the rate of return.
- Hurley and Johnson's (1994) geometric model, in which the dividend grows by g with probability p
and stays flat otherwise, is the Gordon Growth Model at the growth rate p * g.
- The Rate of Return must exceed the growth rate; periods where it doesn't are left out with a
warning. Within 2 percentage points of it the value is calculated with a warning, as a tenth of a
percentage point on either rate then moves it by about 5%.
- The cash flow statement reports the Common Stock Purchased as a negative amount, hence its absolute
value in the total payout.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_gordon_growth_model()
```

Which returns:

|      |       KO |
|:-----|---------:|
| 2021 | 116.3    |
| 2022 |  68.4591 |
| 2023 |  59.3435 |
| 2024 | 102.827  |
| 2025 | 104.764  |
| 2026 | 107.383  |
| 2027 | 110.068  |
| 2028 | 112.819  |
| 2029 | 115.64   |
| 2030 | 118.531  |

---

## get_two_stage_dividend_discount_model
The Two-Stage Dividend Discount Model extends the (single-stage) Gordon Growth Model to companies that are not expected to grow at a constant rate forever.

The Two-Stage Dividend Discount Model extends the (single-stage) Gordon Growth Model to companies that are not expected to grow at a constant rate forever. It explicitly projects and discounts dividends over an initial high-growth phase, and then values everything from the end of that phase onward as a perpetuity growing at a lower, more sustainable stable rate (a Gordon Growth terminal value).

The formula for the Two-Stage Dividend Discount Model is as follows:

$$
\text{Dividend Projection}_{t} = \text{Dividends Per Share} \cdot (1 + \text{High Growth Rate})^{t}
$$

$$
\text{High Growth Phase Present Value} = \sum_{t=1}^{N} \frac{\text{Dividend Projection}_{t}}{(1 + \text{Rate of Return})^{t}}
$$

$$
\text{Terminal Value} = \frac{\text{Dividend Projection}_{N} \cdot (1 + \text{Stable Growth Rate})}{\text{Rate of Return} - \text{Stable Growth Rate}}
$$

$$
\text{Intrinsic Value} = \text{High Growth Phase Present Value} + \frac{\text{Terminal Value}}{(1 + \text{Rate of Return})^{N}}
$$

Where N is the number of high-growth periods and t runs from 1 to N.

With transition periods it becomes the Three-Stage Dividend Discount Model: between the high-growth and the stable phase, the growth rate declines in equal steps from the high to the stable rate, and those dividends are discounted explicitly as well. In transition period k (of n), dividends grow at High Growth Rate - (High Growth Rate - Stable Growth Rate) * k / (n + 1), and the Terminal Value is taken at the end of the transition phase.

The intrinsic value is the present value of the dividends of the high-growth phase plus the terminal value, so the terminal value carries most of the result when the stable growth is close to the rate of return: a small change in the gap between the two moves the value a lot. Read the result as a range over the rate of return and the stable growth, and compare it with the share price. The model values dividends, so a company that pays none gets a value that says little about its cash flows.

**Also known as:** two-stage DDM, two-stage dividend discount model, three-stage DDM, three-stage dividend discount model.

**References:**

- paper | Gordon, M. J. (1959). "Dividends, Earnings, and Stock Prices." The Review of Economics and Statistics, 41(2), 99-105.
- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 13.

**Args:**

- <u>rate_of_return (float, list or dict, optional):</u> The required rate of return
(discount rate) used to discount both phases. Can be one number to use for all
tickers, or a list or dict that contains a rate of return for each ticker. Defaults
to None, which uses the latest Cost of Equity of each company: the CAPM with the
equity risk premium of its country, as in the weighted average cost of capital.
Where the latest period has none, it is that of the latest period with one, and a
warning names that period and rate.
- <u>high_growth_rate (float, list or dict, optional):</u> The constant growth rate applied
to dividends during the explicit high-growth phase. Can be one number to use for all
tickers, or a list or dict that contains a high growth rate for each ticker.
Defaults to None, which uses the compound annual growth of the company's Dividends
per Share up to the latest period.
- <u>stable_growth_rate (float, list or dict, optional):</u> The perpetual (terminal) growth
rate applied to dividends from the end of the high-growth phase onward. Can be one
number to use for all tickers, or a list or dict that contains a stable growth rate
for each ticker. Defaults to None, which uses the company's dividend growth kept
within 0 and the long-run growth rate of 2.5% (2.5% where it has none).
- <u>high_growth_periods (int, optional):</u> The number of years in the explicit
high-growth phase. Defaults to 5.
- <u>transition_periods (int, optional):</u> The number of years in which the growth rate
declines linearly from the high to the stable growth rate (the Three-Stage Dividend
Discount Model). Defaults to 0, no transition phase.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: DataFrame containing the intrinsic value and its components for
each ticker, including the present value of the transition phase when there is
one.

**Notes:**

- N is the `high_growth_periods` argument and n the `transition_periods` argument.
- The results are highly dependent on the input. Therefore, think carefully about
each input parameter to ensure the results are accurate (given your beliefs).
- The Rate of Return must be greater than the Stable Growth Rate, otherwise the
Terminal Value formula divides by a non-positive number. Within 2 percentage points of
it the value is calculated with a warning, as a tenth of a percentage point on either
rate then moves it by about 5%.
- The base dividend used for the projection is the annual Dividends Per Share of the last complete
period for each ticker: the last complete year, or with quarterly data the sum of the last four
complete quarters, since the rates are annual and each projection period is a year. The current,
unfinished period is left out since its dividends so far cover only part of it. For companies that
do not pay a dividend, this model is not meaningful (the projections and resulting intrinsic value
will be zero).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JNJ", "PG", "PEP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_two_stage_dividend_discount_model().xs(
    "Intrinsic Value", level=1
)
```

Which returns:

|     |   High-Growth Periods = 5 |
|:----|--------------------------:|
| JNJ |                   296.488 |
| PEP |                   290.167 |
| PG  |                   208.159 |

---

## get_h_model
The H-Model of Fuller and Hsia (1984) shows the value of a stock whose dividend growth declines linearly to a stable rate.

The H-Model of Fuller and Hsia (1984) values a stock whose dividend growth starts at a high rate and declines linearly over a number of years, after which the dividends grow at the stable rate forever. It is a closed-form approximation of the three-stage dividend discount model: the Gordon Growth Model at the stable rate plus the value of the extra growth during the decline, which is about half the high-growth period (H) times the extra growth. It answers what a dividend payer is worth when its current fast dividend growth is expected to fade towards that of the economy, without the year-by-year projection a multi-stage model needs.

The formula for the H-Model is as follows:

$$
H = \frac{\text{High Growth Periods}}{2}
$$

$$
\text{Intrinsic Value} = \frac{\text{Dividends Per Share} \cdot (1 + \text{Stable Growth Rate})}{\text{Rate of Return} - \text{Stable Growth Rate}} + \frac{\text{Dividends Per Share} \cdot H \cdot (\text{High Growth Rate} - \text{Stable Growth Rate})}{\text{Rate of Return} - \text{Stable Growth Rate}}
$$

Where Dividends Per Share is the dividend per share of the year valued (the dividends of the complete year, or of the trailing four quarters on quarterly data), High Growth Rate the growth at the start of the decline (by default the compound annual growth of the dividends per share so far), Stable Growth Rate the growth the decline ends at and holds forever after it (by default the dividend growth kept between 0 and a long-run growth rate of 0.025), High Growth Periods the number of years of the decline, H its half and Rate of Return the required return on equity (by default the CAPM cost of equity of each period). The rates are yearly decimals, and the value is per share in the currency of the dividends.

The first term is the value of the dividends if they grew at the stable rate from today; the second adds the value of the extra growth while it fades, which grows in proportion with the length of the decline and the gap between the two growth rates. A value above the share price says that the market expects less growth or demands a higher return than the inputs assume; the gap is best read by asking which high growth rate or rate of return would bring the value to the price. Compare it with the Gordon Growth Model, which leaves out the fading growth, and the two-stage dividend discount model, which projects the high growth year by year.

The model values dividends only, so it says little about a company that pays out a small part of its earnings or returns its cash through buybacks, and nothing about one that pays no dividend. The default high growth rate is the growth of the dividends in the past, which for a company that raised its dividend from a low base is far higher than any growth it can keep, and a cut or a special dividend in the history moves it a lot. Both terms divide by the spread between the rate of return and the stable growth rate, so a small change in either rate moves the value strongly.

**Also known as:** H-Model, Fuller-Hsia model, H model dividend discount model.

**References:**

- paper | Fuller, R.J. and Hsia, C.-C. (1984). "A Simplified Common Stock Valuation Model." Financial Analysts Journal, 40(5), 49-56. [https://doi.org/10.2469/faj.v40.n5.49](https://doi.org/10.2469/faj.v40.n5.49){:target="_blank"}
- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 13.

**Args:**

- <u>rate_of_return (float, list or dict, optional):</u> The required rate of return, which
must be greater than the stable growth rate; one number, or a list or dict with a
rate per ticker. Defaults to None, which uses each company's Cost of Equity of
the period valued: the CAPM with the equity risk premium of its country, as in
the weighted average cost of capital.
- <u>high_growth_rate (float, list or dict, optional):</u> The growth rate of the dividends
at the start of the decline. Defaults to None, which uses the compound annual
growth of the company's Dividends per Share up to the period valued.
- <u>stable_growth_rate (float, list or dict, optional):</u> The growth rate the decline ends
at, which holds forever after it. Defaults to None, which uses the company's
dividend growth up to the period valued, kept within 0 and the long-run growth
rate of 2.5% (2.5% where it has none).
- <u>high_growth_periods (int, optional):</u> The number of years over which the growth
rate declines from the high to the stable rate. Defaults to 10.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit (4 unless set
otherwise).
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

pd.DataFrame: The intrinsic value per share for each period (rows) and ticker
(columns).

**Notes:**

- The three-stage dividend discount model is the two stage dividend discount model with
`transition_periods`.
- Like the Gordon Growth Model, each period is valued off that period's actual annual
Dividends per Share, which gives the intrinsic value over time.
- The results depend heavily on the inputs, in particular the high growth rate and
how long it lasts. A rate of return within 2 percentage points of the stable growth
rate is valued with a warning, as a tenth of a percentage point on either rate then
moves the value by about 5%.
- The H-Model is close to the exact value of a linearly declining growth rate when
the high-growth period is short or the gap between the growth rates is small, and
overstates it as either grows.
- The rates are annual, so the model values an annual dividend: the Dividends per
Share of each year, or with quarterly data the sum of the trailing four complete
quarters. The first year of the window often covers only part of the year's
dividends, so start the window a year before the first period you intend to read.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_h_model()
```

Which returns:

|      |       KO |     PEP |
|:-----|---------:|--------:|
| 2021 | 116.3    | 386.963 |
| 2022 |  72.1123 | 207.075 |
| 2023 |  63.4256 | 197.859 |
| 2024 | 111.802  | 373.575 |
| 2025 | 114.789  | 288.183 |

---

## get_justified_multiples
The justified multiples are the Price-to-Earnings, Price-to-Book and Price-to-Sales ratios that a company's fundamentals justify.

A justified multiple is the Price-to-Earnings, Price-to-Book or Price-to-Sales ratio that follows from a company's own fundamentals: the multiple the dividend discount and residual income models imply for a constant payout ratio, Return on Equity and growth rate. Comparing them with the actual multiples shows whether the market prices a company above or below what its profitability, payout and growth justify at a given required rate of return. They turn the constant growth dividend discount model of Gordon (1959) into the multiples investors quote, so that a multiple can be judged by the fundamentals that drive it rather than only by those of peers (Damodaran, 2012).

All of them share the same inputs. The Growth Rate is the sustainable growth rate, the return on equity times the share of the earnings that is retained, unless a growth rate is given:

$$
\text{Growth Rate} = \text{Return on Equity} \cdot (1 - \text{Payout Ratio})
$$

Where Return on Equity is the Net Income over the Total Shareholder Equity at the beginning of the period, Payout Ratio the dividends paid of the cash flow statement over the Net Income, and the flows those of a year (the trailing four quarters on quarterly data). The growth rate holds forever, so by default it is kept between 0 and a long-run growth rate of 0.025, as no company can outgrow the economy forever, and the Rate of Return is the required return on equity, by default the CAPM cost of equity of each period.

The Justified Trailing P/E is the price-to-earnings ratio on the earnings of the past year that the dividend discount model supports: the dividend of next year, the current one grown once, over the spread of the rate of return over the growth rate, per unit of the current earnings.

The formula for the Justified Trailing P/E is as follows:

$$
\text{Justified Trailing PE} = \frac{\text{Payout Ratio} \cdot (1 + \text{Growth Rate})}{\text{Rate of Return} - \text{Growth Rate}}
$$

Where Justified Trailing PE is the Justified Trailing P/E. It compares with the actual price-to-earnings ratio, the share price at the end of the period over the Net Income per weighted average share. A higher payout or growth and a lower rate of return raise it, but growth and payout pull against each other, as a company that pays out more retains less and grows slower at the same return on equity.

The Justified Leading P/E is the same multiple on next year's earnings, so the growth of the current earnings into next year drops out.

The formula for the Justified Leading P/E is as follows:

$$
\text{Justified Leading PE} = \frac{\text{Payout Ratio}}{\text{Rate of Return} - \text{Growth Rate}}
$$

Where Justified Leading PE is the Justified Leading P/E. It is the trailing one divided by one plus the growth rate, and suits a comparison with a price-to-earnings ratio on forecast earnings.

The Justified P/B is the price-to-book ratio the residual income model supports: the book value is worth more than its accounting value only to the extent that the return on equity exceeds the rate of return.

The formula for the Justified P/B is as follows:

$$
\text{Justified PB} = \frac{\text{Return on Equity} - \text{Growth Rate}}{\text{Rate of Return} - \text{Growth Rate}}
$$

Where Justified PB is the Justified P/B. A return on equity equal to the rate of return justifies a price-to-book ratio of exactly one, whatever the growth, as growth at a return equal to the cost of equity adds no value; a return above it justifies a premium to the book value and one below it a discount. It compares with the actual price-to-book ratio, the share price over the Total Shareholder Equity per weighted average share.

The Justified P/S is the justified trailing price-to-earnings ratio scaled by the net profit margin, the price-to-sales ratio a company's profitability supports.

The formula for the Justified P/S starts from the net profit margin over the same year:

$$
\text{Net Profit Margin} = \frac{\text{Net Income}}{\text{Revenue}}
$$

$$
\text{Justified PS} = \frac{\text{Net Profit Margin} \cdot \text{Payout Ratio} \cdot (1 + \text{Growth Rate})}{\text{Rate of Return} - \text{Growth Rate}}
$$

Where Justified PS is the Justified P/S and Revenue the revenue of the income statement. A margin twice as high justifies a price-to-sales ratio twice as high, which is why a price-to-sales ratio means little without the margin behind it. It compares with the actual price-to-sales ratio, the share price over the Revenue per weighted average share.

The justified multiples are only as good as the assumption that the payout, the return on equity and the growth stay as they are forever, and they react strongly to the spread between the rate of return and the growth rate: halving that spread doubles every multiple. A company that returns its cash through buybacks rather than dividends has a low payout ratio and a low justified price-to-earnings ratio that understates its value. A company that pays no dividend or makes a loss has no meaningful justified price-to-earnings or price-to-sales ratio, and one-off items in the net income move the return on equity and the margin. Book values lowered by buybacks, goodwill impairments under IAS 36 or research expensed under IAS 38 lift the return on equity and with it the justified price-to-book ratio.

**Also known as:** justified P/E, justified P/B, justified P/S, fundamental P/E, warranted multiples, justified price-to-sales.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapters 18 to 20.
- paper | Gordon, M. J. (1959). "Dividends, Earnings, and Stock Prices." The Review of Economics and Statistics, 41(2), 99-105. [https://doi.org/10.2307/1927792](https://doi.org/10.2307/1927792){:target="_blank"}
- paper | [IFRS Foundation, IAS 36 Impairment of Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-36-impairment-of-assets/){:target="_blank"}
- paper | [IFRS Foundation, IAS 38 Intangible Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-38-intangible-assets/){:target="_blank"}

**Args:**

- <u>rate_of_return (float, list or dict, optional):</u> The required rate of return on
equity, one number, or a list or dict with a rate per ticker. Defaults to None,
which uses each company's Cost of Equity of each period: the CAPM with the equity
risk premium of its country, as in the weighted average cost of capital.
- <u>growth_rate (float &#124; None, optional):</u> The constant growth rate of the earnings,
dividends and book value. Defaults to None, which uses the sustainable growth
rate of each period kept within 0 and the long-run growth rate of 2.5%, as a
growth rate that holds forever can't exceed the growth of the economy.
- <u>diluted (bool, optional):</u> Whether to use the diluted share count for the actual
multiples. Defaults to True.
- <u>trailing (int &#124; None, optional):</u> Sum the flows over this many periods and measure
the Return on Equity on the equity that many periods back. The window counts
calendar periods, so a period without a report makes it NaN. Defaults to
None, which is 4 for quarterly data (a trailing twelve months) and 1
otherwise.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit (4 unless set
otherwise).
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

pd.DataFrame: Per ticker and period the Payout Ratio, Return on Equity, Growth
Rate, Net Profit Margin, Justified Trailing P/E, Justified Leading P/E, Justified
P/B, Justified P/S and the actual Price-to-Earnings, Price-to-Book and
Price-to-Sales Ratios.

**Notes:**

- The justified multiples are NaN where the growth rate is at or above the rate of
return, since the models then have no finite value, and they mean little for a
company that pays no dividend or makes a loss.
- The Return on Equity is measured on the equity at the beginning of the period, as
in the sustainable growth rate (Higgins), so the first period has none.
- The actual multiples use the share price at the period end and the reported Net
Income and equity per share, without the adjustment for preferred dividends that
`toolkit.ratios.get_price_to_earnings_ratio` makes.
- CFA Institute, "Equity Valuation: Applications and Processes" and "Market-Based
Valuation: Price and Enterprise Value Multiples," CFA Program Curriculum Level II.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP", "PG"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_justified_multiples().loc["KO"]
```

Which returns:

|                         |    2021 |    2022 |    2023 |    2024 |    2025 |
|:------------------------|--------:|--------:|--------:|--------:|--------:|
| Payout Ratio            |  0.7422 |  0.7982 |  0.7422 |  0.7863 |  0.6698 |
| Return on Equity        |  0.5063 |  0.4149 |  0.4445 |  0.4098 |  0.5273 |
| Growth Rate             |  0.025  |  0.025  |  0.025  |  0.025  |  0.025  |
| Net Profit Margin       |  0.2528 |  0.2219 |  0.2342 |  0.2259 |  0.2734 |
| Justified Trailing P/E  | 58.5587 | 31.046  | 23.9376 | 41.6761 | 34.3972 |
| Justified Leading P/E   | 57.1304 | 30.2888 | 23.3537 | 40.6597 | 33.5583 |
| Justified P/B           | 37.0476 | 14.7956 | 13.1988 | 19.8992 | 25.1673 |
| Justified P/S           | 14.8021 |  6.8887 |  5.6053 |  9.4146 |  9.4041 |
| Price-to-Earnings Ratio | 26.2994 | 28.9985 | 23.8657 | 25.2999 | 23.0046 |
| Price-to-Book Ratio     | 11.1732 | 11.4791 |  9.8569 | 10.8209 |  9.3731 |
| Price-to-Sales Ratio    |  6.6478 |  6.4344 |  5.5885 |  5.7152 |  6.2894 |

---

## get_residual_income
Residual Income is a measure of the profit a company generates in excess of the return required by its equity holders.

Residual income is the profit a company generates in excess of the return required by its equity holders: the net income minus a charge for the equity capital the shareholders have tied up in the company. It answers whether the company earned enough on the shareholders' money to justify keeping it invested, which net income alone does not, as net income charges the cost of debt but not the cost of equity. It is the equity-side counterpart to the economic value added, which charges the cost of all capital against the operating profit, and it underpins the residual income model of Ohlson (1995): with clean surplus accounting the value of the equity equals its book value plus the present value of all future residual income. That model also applies when the free cash flows are negative or unpredictable while the accounting earnings are more stable.

The formula for the residual income is as follows:

$$
\text{Residual Income}_{t} = \text{Net Income}_{t} - (\text{Cost of Equity} \cdot \text{Book Value of Equity}_{t-1})
$$

Where Net Income is the bottom line of the income statement over the period, Book Value of Equity(t-1) the Total Shareholder Equity minus the Preferred Stock at the beginning of the period (the end of the previous one) and Cost of Equity the required return of the CAPM over the same period: the risk free rate plus the beta times the market risk premium. On quarterly data both the net income and the cost of equity cover a quarter, or the trailing periods when a trailing window is given, so the residual income is in the reporting currency per period of the flows.

A positive residual income means the company earned more than its shareholders required on the capital they had invested, and a negative one that it fell short of it, even while it reported a profit. Dividing it by the beginning book value gives the spread of the return on equity over the cost of equity, which compares companies of different sizes; its level and its trend over the years show whether the company keeps earning that spread or competition wears it down. Compare it with the economic value added, which measures the same excess return on all the capital, and with the market value added, the market's verdict on the excess returns it expects.

The residual income rests on the book value, so whatever distorts the equity distorts the charge. Share buybacks shrink the book value and with it the charge, which lifts the residual income without any change in the business. Research, brands and other intangibles that IAS 38 requires to be expensed keep the equity of many technology and consumer companies low, so their residual income is high on a capital base that understates what was invested, and a company with negative equity gets a capital charge with the wrong sign. Items that bypass the income statement and go straight to equity as other comprehensive income under IAS 1, such as currency translation differences and pension remeasurements, break the clean surplus relation the model rests on. The cost of equity is an estimate of a beta and a risk premium, so the residual income is only as reliable as those estimates.

**Also known as:** RI, economic profit (equity variant), abnormal earnings.

**References:**

- paper | Ohlson, James A. "Earnings, Book Values, and Dividends in Equity Valuation." Contemporary Accounting Research, Vol. 11, No. 2, 1995, pp. 661-687. [https://doi.org/10.1111/j.1911-3846.1995.tb00461.x](https://doi.org/10.1111/j.1911-3846.1995.tb00461.x){:target="_blank"}
- paper | [IFRS Foundation, IAS 1 Presentation of Financial Statements](https://www.ifrs.org/issued-standards/list-of-standards/ias-1-presentation-of-financial-statements/){:target="_blank"}
- paper | [IFRS Foundation, IAS 38 Intangible Assets](https://www.ifrs.org/issued-standards/list-of-standards/ias-38-intangible-assets/){:target="_blank"}

**Args:**

- <u>rounding (int, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The lag to use for the growth calculation. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window counts
calendar periods, so a period without a report makes it NaN. Defaults to None.
- <u>market_risk_premium (float &#124; None, optional):</u> The annual equity risk premium the Cost of Equity
uses. Defaults to None, which takes the equity risk premium of each company's country
(Damodaran's Total Equity Risk Premium, see the market risk premium) and, where that is
not available, the benchmark's average return above the risk-free rate over the company's periods.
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

pd.DataFrame: DataFrame containing the Residual Income and its components.

**Notes:**

- The Cost of Equity follows from the Capital Asset Pricing Model (CAPM), as in
the weighted average cost of capital: the risk-free rate of the period plus Beta
times the market risk premium, by default the equity risk premium of the company's
country (see `market_risk_premium`). It covers the span of the Net Income: a quarter
with quarterly data, and the per-period rate times `trailing` when the Net Income is a
trailing sum (an annual rate for the trailing twelve months of quarterly data), with
the Beta estimated from the daily returns of the same trailing periods.
- The Book Value of Equity is the Total Shareholder Equity minus Preferred Stock at the
beginning of the period (the previous period's closing balance, or that of `trailing` periods
back with `trailing` set), the capital the shareholders had invested while the Net Income was
earned. Preferred equity is excluded since Residual Income (like Net Income) belongs to common
equity holders only.


**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["V", "MA", "AXP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2022-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_residual_income().xs("Residual Income", level=1)
```

Which returns:

|     |        2022 |        2023 |        2024 |        2025 |
|:----|------------:|------------:|------------:|------------:|
| AXP | 5.62881e+09 | 5.94452e+09 | 7.56109e+09 | 7.62666e+09 |
| MA  | 9.35653e+09 | 1.06972e+10 | 1.23826e+10 | 1.44721e+10 |
| V   | 1.24393e+10 | 1.48221e+10 | 1.71906e+10 | 1.69441e+10 |

---

## get_present_value_of_growth_opportunities
The Present Value of Growth Opportunities (PVGO) is a financial metric that represents the present value of a company's future growth opportunities.

The Present Value of Growth Opportunities (PVGO) is the part of a share price that pays for a company's future growth. It is the difference between the share price and the value of the company's current earnings as a perpetuity without growth, the Earnings per Share divided by the Cost of Equity. It answers how much of what an investor pays rests on growth that has yet to happen, and how much on the earnings the company already makes. Miller and Modigliani (1961) split the value of a share this way, and showed that growth adds value only when the new investments earn more than the cost of capital: a company that reinvests at exactly its cost of capital grows its earnings without adding to its value.

The formula for the Present Value of Growth Opportunities is as follows:

$$
\text{PVGO} = \text{Close Price} - \frac{\text{Earnings per Share}}{\text{Cost of Equity}}
$$

Where Close Price is the share price at the end of the fiscal period (or of every day, applying each period's earnings from its end on), Earnings per Share the Net Income (optionally less the preferred dividends) over the weighted average diluted shares of the same period, and Cost of Equity the CAPM required return over the span of those earnings, a decimal. On quarterly data both cover a quarter, or a year with four trailing quarters, and the PVGO is in the currency of the share price.

A high PVGO, especially as a share of the price, means the market pays mostly for growth to come, which is the case for young and fast-growing companies; a PVGO near zero means the price is about what the current earnings are worth if they never grow, as for a mature company. A negative PVGO means the market values the company below its no-growth value, because it expects the earnings to fall or doubts they will last, or because the cost of equity is set too high. Compare it with the company's own history and with peers, and read it next to the earnings yield, as the share of the price that pays for growth is one minus the earnings yield over the cost of equity, and next to the earnings power value, which asks the same question with normalized operating earnings.

The result depends on the earnings of a single period. A cyclical peak, a one-off gain or a write-down changes the no-growth value and so moves the PVGO the other way without any change in the growth outlook, and a loss makes the no-growth value negative and the PVGO larger than the price, which then means nothing. Diluted earnings per share under IAS 33 count the shares from options and convertibles, which lowers the no-growth value compared with basic earnings. The no-growth value is the earnings divided by the cost of equity, so a cost of equity of 0.08 instead of 0.10 raises it by a quarter and lowers the PVGO by as much; the estimate of the beta and the risk premium matters as much as the earnings.

**Also known as:** PVGO, growth value.

**References:**

- paper | Brealey, R.A., Myers, S.C. and Allen, F. (2020). "Principles of Corporate Finance." McGraw-Hill, 13th edition, chapter 4 (The Value of Common Stocks).
- paper | Miller, M.H. and Modigliani, F. (1961). "Dividend Policy, Growth, and the Valuation of Shares." The Journal of Business, 34(4), 411-433. [https://doi.org/10.1086/294442](https://doi.org/10.1086/294442){:target="_blank"}
- paper | [IFRS Foundation, IAS 33 Earnings per Share](https://www.ifrs.org/issued-standards/list-of-standards/ias-33-earnings-per-share/){:target="_blank"}

**Args:**

- <u>calculate_daily (bool, optional):</u> Whether to calculate the PVGO using daily historical data.
Defaults to False.
- <u>diluted (bool, optional):</u> Whether to use diluted shares in the calculation. Defaults to True.
- <u>include_dividends (bool, optional):</u> Whether to deduct Preferred Dividends Paid from Net
Income when calculating the Earnings per Share, so that the earnings figure reflects what is
attributable to common shareholders only. Defaults to False.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window counts
calendar periods, so a period without a report makes it NaN. Defaults to None.
- <u>market_risk_premium (float &#124; None, optional):</u> The annual equity risk premium the Cost of Equity
uses. Defaults to None, which takes the equity risk premium of each company's country
(Damodaran's Total Equity Risk Premium, see the market risk premium) and, where that is
not available, the benchmark's average return above the risk-free rate over the company's periods.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: DataFrame containing the PVGO values.

**Notes:**

- The no-growth value (Earnings per Share / r) is discounted at the Cost of Equity, since both
the share price and the Earnings per Share are equity-only, per-share quantities (Brealey, Myers
and Allen, "Principles of Corporate Finance"; Bodie, Kane and Marcus, "Investments"). The Cost of
Equity is the CAPM Cost of Equity of the weighted average cost of capital.
- The Cost of Equity uses the same `trailing` as the Earnings per Share, so both cover
the same span (with quarterly data, a quarter without `trailing` and a year with four
trailing quarters).
- When the Earnings per Share is negative, the no-growth value is negative and the PVGO
exceeds the share price, which has no meaningful interpretation.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA", "TXN", "ADI"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2022-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_present_value_of_growth_opportunities()
```

Which returns:

| Date   |      ADI |     NVDA |      TXN |
|:-------|---------:|---------:|---------:|
| 2022   |  84.5011 |  18.9955 |  44.4789 |
| 2023   |  91.829  |  51.8345 |  96.3404 |
| 2024   | 196.881  | 124.329  | 136.656  |
| 2025   | 193.895  |          | 119.909  |

---

## get_graham_number
Calculate the Graham Number, a conservative estimate of a stock's fair value based on its earnings and book value, as devised by Benjamin Graham.

The Graham Number, devised by Benjamin Graham, is a conservative estimate of a stock's fair value based on its earnings and book value. It is intended as an upper bound on the price a defensive investor should pay for a stock, and is most meaningful for stable, profitable companies with positive book value; for companies with negative earnings or negative book value the result is not meaningful.

The formula for the Graham Number is as follows:

$$
\text{Graham Number} = \sqrt{22.5 \cdot \text{Earnings per Share} \cdot \text{Book Value per Share}}
$$

The constant 22.5 is Graham's limit of a price-to-earnings ratio of 15 times a price-to-book ratio of 1.5, so the Graham Number is the price at which the product of the two ratios reaches that limit. For companies whose value lies mostly in intangibles, or that buy back many shares, book value is small and the Graham Number sits far below the market price.

**Also known as:** Graham fair value.

**References:**

- paper | Graham, B. (1973). "The Intelligent Investor." Harper & Row, 4th revised edition, chapter 14 (Stock Selection for the Defensive Investor).

**Args:**

- <u>diluted (bool, optional):</u> Whether to use diluted shares in the calculation. Defaults to True.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window counts
calendar periods, so a period without a report makes it NaN. Defaults to None, which uses 4
(the trailing twelve months of earnings) with quarterly data and a single period with yearly
data.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: DataFrame containing the Graham Number values.

**Notes:**

- With negative earnings or a negative book value the square root of a negative number is
undefined and shows up as NaN.
- Graham's limits of 15 times earnings and 1.5 times book value refer to annual earnings, so
with quarterly data the Earnings per Share are the sum of the last four quarters by default.
- Earnings and Book Value per Share use the Weighted Average Shares Diluted (or the
Weighted Average Shares without dilution).
- Only the Earnings per Share are trailing: the earnings are a flow over the trailing periods,
divided by the average shares over those periods. The Book Value per Share is a stock, the Total
Shareholder Equity minus the Preferred Stock at the end of the period divided by the shares of
that period.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BAC", "C", "WFC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_graham_number()
```

Which returns:

|     |     2021 |     2022 |    2023 |     2024 |     2025 |
|:----|---------:|---------:|--------:|---------:|---------:|
| BAC |  47.9904 |  46.3468 | 47.4941 |  50.4045 |  56.4118 |
| C   | 142.751  | 120.826  | 93.472  | 117.004  | 127.785  |
| WFC |  68.3912 |  55.5576 | 69.7188 |  74.7554 |  85.6834 |

---

## get_graham_intrinsic_value
Calculate the intrinsic value of a share with Benjamin Graham's growth formula.

Benjamin Graham's growth formula values a growth stock from its earnings, their expected growth and the yield of high grade corporate bonds. Graham gave the formula in The Intelligent Investor (fourth revised edition, 1973, chapter 11) as Earnings per Share x (8.5 + 2g), with 8.5 the price-to-earnings ratio of a company without growth and g the growth rate of its earnings expected over the next 7 to 10 years, in percent. In 1974 he scaled it by $$\frac{4.4}{Y}$$, with 4.4 the average yield of AAA corporate bonds in 1962 and Y their current yield, so that the value falls when interest rates rise.

The formula for Graham's intrinsic value is as follows:

$$
\text{Intrinsic Value} = \frac{\text{Earnings per Share} \cdot (8.5 + 2 \cdot g \cdot 100) \cdot 4.4}{Y \cdot 100}
$$

Where g and Y are decimals (0.05 for 5%) multiplied by 100 to the percentages Graham wrote them in, so that his constants apply and the value is Graham's.

Graham meant the formula as a way to compare growth stocks and warned that growth projections are unreliable: a higher g raises the value without limit, so the value of a fast grower rests mostly on the growth assumed. A company with a loss has no value by the formula.

**Also known as:** Graham formula, Graham growth formula, Benjamin Graham intrinsic value, revised Graham formula.

**References:**

- paper | Graham, B. (1973). "The Intelligent Investor." Harper & Row, 4th revised edition, chapter 11 (Security Analysis for the Lay Investor: General Approach).
- paper | Graham, B. (1974). "The Decade 1965-1974: Its Significance for Financial Analysts." In "The Renaissance of Value." Financial Analysts Research Foundation (the $$4.4 / Y$$ adjustment).

**Args:**

- <u>growth_rate (float, list or dict, optional):</u> The expected annual growth rate of the
earnings per share over the next 7 to 10 years, as a decimal: one number, or a
list or dict with a rate per ticker. Defaults to None, which uses the compound
annual growth of the company's Earnings per Share over the 10 years up to each
period (or all the years before it when there are fewer, at least three, NaN
with less history), kept within 0 and 0.20, the range of Graham's own table of
growth rates, and NaN where the earnings at either end are not positive.
- <u>bond_yield (float, list or dict, optional):</u> The yield of AAA corporate bonds, as a
decimal: one number, or a list or dict with a yield per ticker. Defaults to None,
which uses Moody's seasoned Aaa corporate bond yield (FRED series DAAA) on the
last day up to the end of each fiscal period, which needs a FRED API key.
- <u>diluted (bool, optional):</u> Whether to use diluted shares in the calculation. Defaults to True.
- <u>trailing (int &#124; None, optional):</u> The trailing period to use for the calculation. The window counts
calendar periods, so a period without a report makes it NaN. Defaults to None, which uses 4
(the trailing twelve months of earnings) with quarterly data and a single period with yearly
data.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>growth (bool, optional):</u> Whether to calculate the growth of the values. Defaults to False.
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

pd.DataFrame: DataFrame containing the intrinsic value per share.

**Notes:**

- The growth rate and the bond yield are decimals like every rate in the Finance Toolkit.
- The bond yield is Moody's seasoned Aaa corporate bond yield, the yield to maturity of bonds
with 20 years or more to maturity that Moody's publishes on their semi-annual coupon basis,
used as published, as Graham's 4.4 was.
- A company with a loss is NaN.
- Graham's formula takes the earnings of the last twelve months, so with quarterly data
the Earnings per Share are the sum of the last four quarters by default; it is the Net
Income divided by the Weighted Average Shares Diluted (or the Weighted Average Shares
without dilution), as in the Graham number.
- The default growth rate looks back, while Graham's g is the growth expected ahead: pass a
`growth_rate` (e.g. from analyst estimates, see `toolkit.get_analyst_estimates`) to value on a
forecast. Each period only uses the earnings up to it, and the bond yield of the end of that
period, so no period is valued with figures that were only known later. The growth reaches back
as far as the statements the Toolkit holds (a year before the start date) and needs three
years of them, so the first periods are NaN and an earlier `start_date` gives a longer growth
window.
- Compare the value with the share price (`toolkit.get_historical_data`) for Graham's margin of
safety.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP", "JNJ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    fred_api_key="FRED_API_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_graham_intrinsic_value()
```

Which returns:

|     |   2021 |   2022 |    2023 |     2024 |     2025 |
|:----|-------:|-------:|--------:|---------:|---------:|
| JNJ |        |        | 630.081 |  51.9832 | 349.49   |
| KO  |        |        |  72.556 |  50.1366 |  76.9353 |
| PEP |        |        | 160.224 | 138.396  |  74.4379 |

---

## get_adjusted_present_value
Calculate the Adjusted Present Value (APV) of Myers (1974): what a share is worth as the value of the company without debt plus the value its debt adds through the interest tax shields.

The Adjusted Present Value (APV) of Myers (1974) values a company as if it had no debt and then adds the value its debt brings through the interest tax shields. A DCF at the Weighted Average Cost of Capital folds the tax benefit of debt into the discount rate, which assumes the debt stays a constant share of the company's value. The APV values the operations and the financing apart: the Free Cash Flow to Firm is discounted at the unlevered cost of capital, the return required on the assets alone, and the tax savings on the interest at the cost of debt, as they are as risky as the debt. It suits companies whose leverage changes, such as leveraged buyouts.

The formula for the Adjusted Present Value is as follows:

$$
\text{Cash Flow Projection}_{t} = \text{Cash Flow Projection}_{t-1} \cdot (1 + \text{Growth Rate})
$$

$$
\text{Unlevered Firm Value} = \sum_{t=1}^{N} \frac{\text{Cash Flow Projection}_{t}}{(1 + \text{Unlevered Cost of Capital})^{t}} + \frac{\frac{\text{Cash Flow Projection}_{N} \cdot (1 + g)}{\text{Unlevered Cost of Capital} - g}}{(1 + \text{Unlevered Cost of Capital})^{N}}
$$

$$
\text{Tax Shield} = \text{Tax Rate} \cdot \text{Cost of Debt} \cdot \text{Total Debt}
$$

$$
\text{Present Value of Tax Shields} = \sum_{t=1}^{N} \frac{\text{Tax Shield}}{(1 + \text{Cost of Debt})^{t}} + \frac{\frac{\text{Tax Shield} \cdot (1 + g)}{\text{Cost of Debt} - g}}{(1 + \text{Cost of Debt})^{N}}
$$

$$
\text{Adjusted Present Value} = \text{Unlevered Firm Value} + \text{Present Value of Tax Shields}
$$

$$
\text{Equity Value} = \text{Adjusted Present Value} + \text{Cash and Cash Equivalents} + \text{Short Term Investments} - \text{Total Debt} - \text{Minority Interest} - \text{Preferred Stock}
$$

$$
\text{Intrinsic Value} = \frac{\text{Equity Value}}{\text{Weighted Average Shares Diluted}}
$$

$$
\text{Unlevered Cost of Capital} = \text{Risk Free Rate} + \text{Unlevered Beta} \cdot \text{Equity Risk Premium}
$$

Where $$\text{Cash Flow Projection}_{0}$$ is the Free Cash Flow to Firm, N the number of projection periods and g the Perpetual Growth Rate. The debt is kept at its current level over the projection periods and grows at the perpetual growth rate after them, with the company. The rates are yearly rates, annually compounded.

The APV and the WACC valuation differ because the APV keeps the debt at its current level while the WACC keeps the debt ratio fixed. Compare them under the same assumptions and read the gap as the effect of that debt policy on the value, not as an error in either.

**Also known as:** APV, adjusted present value, Myers APV, valuation with tax shields.

**References:**

- paper | Myers, S. C. (1974). "Interactions of Corporate Financing and Investment Decisions: Implications for Capital Budgeting." The Journal of Finance, 29(1), 1-25.
- paper | Luehrman, T. A. (1997). "Using APV: A Better Tool for Valuing Operations." Harvard Business Review, 75(3), 145-154.
- paper | Damodaran, A. (2012). "Investment Valuation." Wiley, 3rd edition, chapter 15.

**Args:**

- <u>growth_rate (float, list or dict, optional):</u> The yearly growth of the Free Cash Flow to
Firm over the projection periods, one number or a list or dict with a rate per
ticker. Defaults to None, which uses the growth the company's reinvestment supports,
as in the intrinsic valuation.
- <u>perpetual_growth_rate (float, list or dict, optional):</u> The growth of the cash flow and the
debt after the projection periods. Defaults to None, which uses the company's growth
kept within 0 and the long-run growth rate of 2.5%, as in the intrinsic valuation.
- <u>unlevered_cost_of_capital (float, list or dict, optional):</u> The return required on the
assets without debt, which discounts the cash flows. Defaults to None, which uses
the risk-free rate plus the latest unlevered beta (over a
year) times the equity risk premium of the Cost of Equity. Where the latest period
has none, it is that of the latest period with one, and a warning names that period
and rate, as it does for the cost of debt of the tax savings.
- <u>market_risk_premium (float &#124; None, optional):</u> The annual equity risk premium of the
unlevered cost of capital. Defaults to None, which takes the equity risk premium of
each company's country, as the Cost of Equity of the weighted average cost of capital.
- <u>periods (int, optional):</u> The number of projection periods, at least 1. Defaults to 5.
- <u>trailing (int &#124; None, optional):</u> The number of trailing periods to sum for the base cash
flow. The window counts calendar periods, so a period without a report makes it NaN.
Defaults to None, which uses 4 (the trailing twelve months) with quarterly data and
the most recent year with yearly data.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults
to None, which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Unlevered Cost of Capital, Cost of Debt, Tax Rate, Unlevered
Firm Value, Present Value of Tax Shields, Adjusted Present Value, Equity Value and
Intrinsic Value.

**Notes:**

- N is the periods argument.
- The Cost of Debt (Interest Expense over Total Debt) and the Tax Rate (the effective rate,
within 0 and 1) are the latest of the weighted average cost of capital, over a year with
quarterly data. The Total Debt, cash, short term investments, minority interest, preferred
stock and diluted shares are the latest reported, as in the intrinsic valuation.
- The expected cost of financial distress, which Damodaran subtracts as the probability of
default times the cost of bankruptcy, is left out: it rests on assumptions the statements do
not give. The APV therefore counts the full tax benefit of debt, which is an upper bound for
highly levered companies.
- The unlevered cost of capital must exceed the perpetual growth rate and the cost of debt
must exceed it while there is debt; otherwise the value is not calculated (NaN for the tax
shields).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP", "T"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_adjusted_present_value()
```

Which returns:

|     |                              |   Periods = 5 |
|:----|:-----------------------------|--------------:|
| KO  | Unlevered Cost of Capital    |   0.0447      |
| KO  | Cost of Debt                 |   0.035       |
| KO  | Tax Rate                     |   0.1788      |
| KO  | Unlevered Firm Value         |   1.74415e+11 |
| KO  | Present Value of Tax Shields |   2.67777e+10 |
| KO  | Adjusted Present Value       |   2.01193e+11 |
| KO  | Equity Value                 |   1.65745e+11 |
| KO  | Intrinsic Value              |  38.4291      |
| PEP | Unlevered Cost of Capital    |   0.0482      |
| PEP | Cost of Debt                 |   0.0225      |
| PEP | Tax Rate                     |   0.1903      |
| PEP | Unlevered Firm Value         |   3.43893e+11 |
| PEP | Present Value of Tax Shields |               |
| PEP | Adjusted Present Value       |               |
| PEP | Equity Value                 |               |
| PEP | Intrinsic Value              |               |
| T   | Unlevered Cost of Capital    |   0.0457      |
| T   | Cost of Debt                 |   0.0391      |
| T   | Tax Rate                     |   0.1341      |
| T   | Unlevered Firm Value         |   5.50618e+11 |
| T   | Present Value of Tax Shields |   2.76518e+10 |
| T   | Adjusted Present Value       |   5.7827e+11  |
| T   | Equity Value                 |   4.04559e+11 |
| T   | Intrinsic Value              |  56.3531      |

---

## get_reverse_discounted_cash_flow
Calculate the growth rate the share price implies, a reverse Discounted Cash Flow (DCF), or the number of years of value-creating growth it implies (the competitive advantage period).

A reverse Discounted Cash Flow (DCF) turns the usual valuation around. Instead of estimating growth to arrive at a value, it takes the current share price as given and solves for the yearly cash flow growth over the projection periods at which the DCF value per share equals that price.

The DCF is the same as that of the intrinsic valuation, by default on the Free Cash Flow to the Firm.

The formula for the reverse Discounted Cash Flow is as follows:

$$
\text{Cash Flow Projection}_{t} = \text{Cash Flow Projection}_{t-1} \cdot (1 + \text{Implied Growth Rate})
$$

$$
\text{Terminal Value} = \frac{\text{Cash Flow Projection}_{N} \cdot (1 + \text{Perpetual Growth Rate})}{\text{WACC} - \text{Perpetual Growth Rate}}
$$

$$
\text{Equity Value} = \sum_{t=1}^{N} \frac{\text{Cash Flow Projection}_{t}}{(1 + \text{WACC})^{t}} + \frac{\text{Terminal Value}}{(1 + \text{WACC})^{N}} + \text{Cash} + \text{Short Term Investments} - \text{Total Debt} - \text{Minority Interest} - \text{Preferred Stock}
$$

$$
\frac{\text{Equity Value}}{\text{Shares Outstanding}} = \text{Share Price}
$$

Where $$\text{Cash Flow Projection}_{0}$$ is the base cash flow, N the number of projection periods and the Implied Growth Rate the growth rate at which the Equity Value per share equals the Share Price.

The market-implied competitive advantage period of Mauboussin and Johnson (1997) asks instead how long the company must keep investing at a return above its cost of capital for the share price to be right. The value of the current operations is the NOPAT as a perpetuity without growth (the steady-state value); every year of the period adds the value of that year's new investments, which earn the return on new invested capital (RONIC) forever. A company with a lasting moat earns a long period; Mauboussin and Johnson found most periods between 0 and 20 years.

The formula for the competitive advantage period is as follows:

$$
\text{Steady State Value} = \frac{\text{NOPAT}}{\text{WACC}}
$$

$$
\text{Investment}_{t} = \frac{\text{NOPAT} \cdot (1 + \text{Growth Rate})^{t - 1} \cdot \text{Growth Rate}}{\text{RONIC}}
$$

$$
\text{Value Created}_{t} = \frac{\text{Investment}_{t} \cdot (\text{RONIC} - \text{WACC})}{\text{WACC} \cdot (1 + \text{WACC})^{t}}
$$

$$
\frac{\text{Steady State Value} + \sum_{t=1}^{T} \text{Value Created}_{t} + \text{Net Cash}}{\text{Shares Outstanding}} = \text{Share Price}
$$

$$
\text{Net Cash} = \text{Cash} + \text{Short Term Investments} - \text{Total Debt} - \text{Minority Interest} - \text{Preferred Stock}
$$

The Competitive Advantage Period is the T at which the value per share equals the Share Price, interpolated within the year in which the value reaches the share price.

The implied growth is the market's expectation for the cash flows, so set it against the growth the company has achieved: an implied growth far above that history means the price assumes more than the company has delivered. The implied growth depends on the WACC and the perpetual growth rate as much as on the cash flows, so test it across a range of those inputs before comparing it with the company's record.

The competitive advantage period is the number of years of returns above the cost of capital that the price already counts on. Read it beside the return on new invested capital that the formula uses: the value a year adds is proportional to the gap between that return and the WACC, so a small gap makes a long period matter little.

**Also known as:** reverse DCF, market-implied growth, expectations investing, market-implied competitive advantage period (MICAP).

**References:**

- paper | Rappaport, A. and Mauboussin, M.J. (2001). "Expectations Investing: Reading Stock Prices for Better Returns." Harvard Business School Press.
- paper | Mauboussin, M. J. and Johnson, P. (1997). "Competitive Advantage Period: The Neglected Value Driver." Financial Management, 26(2), 67-74.

**Args:**

- <u>perpetual_growth_rate (float &#124; dict[str, float], optional):</u> The growth after the
projection periods, one number or a number per ticker. Defaults to the
long-run growth rate of 2.5%.
- <u>weighted_average_cost_of_capital (float &#124; dict[str, float] &#124; None, optional):</u>
The discount rate, one number or a number per ticker. Defaults to None,
which uses the latest Weighted Average Cost of Capital of each company,
calculated over a year (the last 4 quarters with quarterly data) whatever
`trailing` the cash flows use, as the rate is a yearly one. Where the latest
period has none (a period with debt and no interest expense has no cost of
debt), it is that of the latest period with one, and a warning names that
period and rate.
- <u>periods (int, optional):</u> The number of projection periods, at least 1. Defaults to 5.
- <u>cash_flow_type (str, optional):</u> The cash flow to project. The reported cash flows are after interest
(cash flows to equity), so that discounting them at the WACC and subtracting the debt counts the
cost of debt twice. Options are: "Free Cash Flow to Firm" (see the free cash flow to firm, the cash
flow to debt and equity holders that the WACC discounts into an enterprise value), "Free Cash Flow"
(as reported), "Operating Cash Flow" (as reported). Defaults to "Free Cash Flow to Firm".
- <u>trailing (int &#124; None, optional):</u> Sum the cash flow over this many periods (e.g.
4 quarters) instead of taking the latest one. The window counts calendar
periods, so a period without a report makes it NaN. Defaults to None, which
sums the last 4 quarters (a trailing twelve months) for quarterly data and
takes the latest year otherwise, as the projection periods are years.
- <u>method (str, optional):</u> What the share price is solved for. Options are: "growth" (the
implied growth rate of the cash flow), "competitive_advantage_period" (the years of
value-creating growth). Defaults to "growth".
- <u>growth_rate (float &#124; dict[str, float] &#124; None, optional):</u> The yearly growth of the NOPAT
during the competitive advantage period, one number or a number per ticker. Defaults
to None, which uses the growth the company's reinvestment supports, as in
the intrinsic valuation.
- <u>return_on_new_invested_capital (float &#124; dict[str, float] &#124; None, optional):</u> The return on
the investments of the competitive advantage period, one number or a number per
ticker. Defaults to None, which uses the latest Return on Invested Capital (NOPAT over
the Total Shareholder Equity plus the Total Debt).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Share Price, the Cash Flow used, the Weighted
Average Cost of Capital, the Perpetual Growth Rate, the Implied Growth Rate and,
for comparison, the Historical Growth Rate (the compound annual growth of the
cash flow as used, so summed over `trailing` periods where set, from the first
to the latest reported period) with the Historical Growth Period it covers, the
first and latest period such as "2021-2025" (or "2024Q1-2025Q3" with quarterly
data). With the competitive advantage period, per ticker the Share Price, the NOPAT, the
Weighted Average Cost of Capital, the Growth Rate, the Return on New Invested Capital, the
Steady-State Value per share and the Competitive Advantage Period in years.

**Notes:**

- The DCF is calculated as in the intrinsic valuation.
- The column Steady-State Value is the value per share without the competitive advantage
period, (Steady State Value + Net Cash) / Shares Outstanding.
- A negative cash flow, or a discount rate at or below the perpetual growth rate,
has no implied growth rate and gives NaN.
- The Historical Growth Rate counts four quarters as a year with quarterly data and
is NaN when the first or latest cash flow is not positive. The years are those
between the first and the latest cash flow on the calendar, and a trailing sum
that includes a missing period is NaN rather than one over more periods. The
Historical Growth Period is empty (NaN) where the Historical Growth Rate is.
- The competitive advantage period is 0 when the steady-state value already exceeds the
share price, and NaN when the growth creates no value (a RONIC at or below the WACC, or a
growth rate of 0 or less), or when the share price is not reached within 100 years. It is
interpolated within the year in which the value reaches the share price. The NOPAT is
that of the latest year (the trailing four quarters with quarterly data), and the
`periods`, `perpetual_growth_rate` and `cash_flow_type` of the implied growth rate do not
apply to it.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_reverse_discounted_cash_flow(weighted_average_cost_of_capital=0.09)
```

Which returns:

|      |   Share Price |   Cash Flow |   Weighted Average Cost of Capital |   Perpetual Growth Rate |   Implied Growth Rate |   Historical Growth Rate | Historical Growth Period   |
|:-----|--------------:|------------:|-----------------------------------:|------------------------:|----------------------:|-------------------------:|:---------------------------|
| AAPL |        271.86 | 8.62639e+10 |                               0.09 |                   0.025 |                0.3068 |                   0.0545 | 2020-2025                  |
| MSFT |        483.62 | 7.0121e+10  |                               0.09 |                   0.025 |                0.328  |                   0.1183 | 2020-2025                  |
| NVDA |        186.5  | 5.98933e+10 |                               0.09 |                   0.025 |                0.4431 |                   1.0031 | 2020-2024                  |

---

## get_earnings_power_value
Calculate the Earnings Power Value (EPV), the value of a company's current earnings if they never grew.

The Earnings Power Value (EPV) is the value of a company's current earnings if they never grew. Greenwald, Kahn, Sonkin and van Biema (2001) use it to separate what is known (today's earnings power) from what is speculative (growth), and so answer how much of a share price the business as it stands supports: the operating margin is averaged over several years and applied to the latest yearly revenue, taxed, and capitalized at the cost of capital. Averaging the margin over a cycle keeps a peak or a trough year from setting the value, and leaving out growth avoids the least reliable input of a discounted cash flow valuation.

The formula for the Earnings Power Value is as follows:

$$
\text{Normalized Operating Income} = \text{Average Operating Margin} \cdot \text{Latest Revenue}
$$

$$
\text{NOPAT} = \text{Normalized Operating Income} \cdot (1 - \text{Average Tax Rate})
$$

$$
\text{Earnings Power Value} = \frac{\text{NOPAT}}{\text{WACC}}
$$

$$
\text{EPV per Share} = \frac{\text{EPV} + \text{Cash} + \text{Short Term Investments} - \text{Total Debt} - \text{Minority Interest} - \text{Preferred Stock}}{\text{Shares Outstanding}}
$$

Where Average Operating Margin is the mean of the Operating Income over the Revenue of the last five years (by default), Latest Revenue the revenue of the latest year (the trailing four quarters on quarterly data), Average Tax Rate the mean of the Income Tax Expense over the Income Before Tax of the same years, kept within 0 and 1, NOPAT the normalized net operating profit after taxes, WACC the weighted average cost of capital (by default the company's latest one), EPV the Earnings Power Value, and Cash, Short Term Investments, Total Debt, Minority Interest, Preferred Stock and Shares Outstanding (the diluted weighted average shares) the latest figures of the statements. The Price to EPV is the share price over the EPV per share.

A share price well above the EPV per share means the market pays for growth, which only adds value when the company earns more than its cost of capital on it, and so only for a company with a lasting competitive advantage; a price near or below it means the market expects little growth, or doubts that the current earnings will last. Greenwald et al. (2001) compare the EPV with the reproduction value of the assets: an EPV well above it points to a franchise that earns more than its capital costs, an EPV below it to a business that destroys value. Compare it with the discounted cash flow value of the intrinsic valuation, the gap between the two being what the growth assumptions add, and with the present value of growth opportunities, which asks the same question with the reported earnings.

The value is a perpetuity, so it is very sensitive to the cost of capital: a WACC of 0.08 instead of 0.10 raises it by a quarter. The calculation assumes that maintenance capital expenditure equals the depreciation, which overstates the earnings power of a company whose assets cost more to replace than they did to buy, as in times of inflation, and understates it for one whose depreciation includes the amortization of acquired intangibles that need no replacement. Greenwald et al. also add back the part of the research, advertising and other spending that builds the business rather than maintains it, which this calculation leaves in the operating income, so it understates the earnings power of companies that invest heavily through the income statement. Five years can still fall within one phase of the cycle, and a company whose margin changed for good over the period is valued at a margin it no longer earns.

**Also known as:** EPV, no-growth value, Greenwald valuation.

**References:**

- paper | Greenwald, B.C.N., Kahn, J., Sonkin, P.D. and van Biema, M. (2001). "Value Investing: From Graham to Buffett and Beyond." Wiley.

**Args:**

- <u>weighted_average_cost_of_capital (float &#124; dict[str, float] &#124; None, optional):</u>
The discount rate, one number or a number per ticker. Defaults to None,
which uses the latest Weighted Average Cost of Capital of each company,
calculated over a year (the last 4 quarters with quarterly data) whatever
`trailing` the cash flows use, as the rate is a yearly one. Where the latest
period has none (a period with debt and no interest expense has no cost of
debt), it is that of the latest period with one, and a warning names that
period and rate.
- <u>periods (int, optional):</u> The number of periods the operating margin and tax rate
are averaged over; with `trailing`, the number of trailing sums, `trailing`
calendar periods apart so that they do not overlap, counted back from the
latest reported one. A sum that includes a missing period is left out of
the average. At least 1. Defaults to 5.
- <u>trailing (int &#124; None, optional):</u> Sum the revenue, operating income, taxes and
income before tax over this many periods (e.g. 4 quarters), so that the
margin is applied to a year of revenue. The window counts calendar periods,
so a period without a report makes it NaN. Defaults to None, which uses 4 (a
trailing twelve months) for quarterly data and the yearly figures otherwise.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Average Operating Margin, Normalized Operating
Income, Tax Rate, Normalized NOPAT, Weighted Average Cost of Capital, Earnings
Power Value, Equity Value, Earnings Power Value per Share, Share Price and the
Price to EPV ratio.

**Notes:**

- Maintenance capital expenditure is assumed to equal depreciation, so operating
income stands in for the cash the business could pay out without shrinking.
- With quarterly data and the default trailing twelve months, the margins of the
last five years are averaged and applied to the revenue of the last four quarters,
as with yearly data.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_earnings_power_value(weighted_average_cost_of_capital=0.08)
```

Which returns:

|      |   Average Operating Margin |   Normalized Operating Income |   Tax Rate |   Normalized NOPAT |   Weighted Average Cost of Capital |   Earnings Power Value |   Equity Value |   Earnings Power Value per Share |   Share Price |   Price to EPV |
|:-----|---------------------------:|------------------------------:|-----------:|-------------------:|-----------------------------------:|-----------------------:|---------------:|---------------------------------:|--------------:|---------------:|
| AAPL |                     0.3067 |                   1.27656e+11 |     0.1679 |        1.06229e+11 |                               0.08 |            1.32786e+12 |    1.27018e+12 |                          84.652  |        271.86 |         3.2115 |
| KO   |                     0.2534 |                   1.21476e+10 |     0.1861 |        9.88662e+09 |                               0.08 |            1.23583e+11 |    8.81348e+10 |                          20.4347 |         69.91 |         3.4211 |
| MSFT |                     0.4314 |                   1.2153e+11  |     0.1636 |        1.01652e+11 |                               0.08 |            1.27066e+12 |    1.25303e+12 |                         167.853  |        483.62 |         2.8812 |

---

## get_monte_carlo_intrinsic_valuation
Calculate the distribution of the intrinsic value per share when the inputs of the Discounted Cash Flow model are uncertain.

A Monte Carlo valuation shows the distribution of the intrinsic value per share when the inputs of the Discounted Cash Flow (DCF) model are uncertain. A single DCF value hides how sensitive it is to its assumptions, so in every simulation the growth rate, the perpetual growth rate and the discount rate are drawn from normal distributions around their expected values, and the DCF of the intrinsic valuation is calculated for each draw. The spread of the outcomes, and the probability that the value exceeds the share price, show how robust the conclusion is: it answers not only what the company is worth on the central assumptions, but how likely the share price is to be below its value given how uncertain those assumptions are. Damodaran (2012) presents simulations as a way to use the whole distribution of an input instead of its expected value alone.

The formula for the Monte Carlo valuation draws the three rates in every simulation:

$$
g = \text{Normal}(\text{Growth Rate}, \text{Growth Rate Volatility})
$$

$$
g_{p} = \text{Normal}(\text{Perpetual Growth Rate}, \text{Perpetual Growth Rate Volatility})
$$

$$
\text{WACC} = \text{Normal}(\text{Weighted Average Cost of Capital}, \text{Weighted Average Cost of Capital Volatility})
$$

Where Normal is a draw from the normal distribution with that mean and standard deviation, each drawn independently. Draws in which the discount rate does not exceed the perpetual growth rate by at least half a percentage point are redrawn, as the terminal value is undefined there. The DCF then projects the latest yearly cash flow over N years at the growth g, adds a terminal value that grows at $$g_{p}$$ forever, and discounts both at the WACC:

$$
\text{Terminal Value} = \frac{\text{Cash Flow} \cdot (1 + g)^{N} \cdot (1 + g_{p})}{\text{WACC} - g_{p}}
$$

$$
\text{Enterprise Value} = \sum_{t=1}^{N} \frac{\text{Cash Flow} \cdot (1 + g)^{t}}{(1 + \text{WACC})^{t}} + \frac{\text{Terminal Value}}{(1 + \text{WACC})^{N}}
$$

$$
\text{Value per Share} = \frac{\text{Enterprise Value} + \text{Net Cash}}{\text{Shares Outstanding}}
$$

Where Cash Flow is the latest yearly cash flow (by default the free cash flow to the firm, the trailing four quarters on quarterly data), N the number of projection years, the rates yearly and compounded once a year, Net Cash the latest Cash and Cash Equivalents plus Short Term Investments minus the Total Debt, Minority Interest and Preferred Stock, and Shares Outstanding the latest diluted weighted average shares. The result gives the mean, the standard deviation and the percentiles of the value per share over all simulations, and the Probability Undervalued, the share of simulations in which the value per share exceeds the latest share price.

A narrow distribution well above the share price is a robust case for undervaluation, one that straddles the price says the conclusion hangs on the assumptions. The 5th and 95th percentiles show the range the assumptions allow; the median is less affected than the mean by the long right tail the terminal value produces when the discount rate comes close to the perpetual growth rate. Compare the result with the single value of the intrinsic valuation, with the reverse discounted cash flow, which asks what growth the share price implies, and with the earnings power value, which leaves growth out altogether.

The distribution reflects the volatilities that are put in, not the uncertainty of the business: they are judgments, and doubling them widens the range without any new information. The rates are drawn independently, while they are linked in practice (higher inflation raises both the discount rate and the nominal growth), so the spread can be too narrow or too wide. Everything starts from a single year's cash flow, so a peak or a trough year, a large working capital swing or a year of heavy investment shifts the whole distribution. With a few projection years the terminal value makes up most of the value, so the perpetual growth rate and the discount rate then matter more than the growth over the projection years. A probability undervalued of 0.9 is a statement about the model, not the chance that the share price will rise.

**Also known as:** Monte Carlo DCF, probabilistic valuation, DCF simulation.

**References:**

- paper | Damodaran, A. (2012). "Investment Valuation: Tools and Techniques for Determining the Value of Any Asset." Wiley, 3rd edition, chapter 33 (probabilistic approaches).

**Args:**

- <u>growth_rate (float &#124; dict[str, float] &#124; None, optional):</u> The expected yearly
growth over the projection periods, one number or a number per ticker. Defaults
to None, which uses the growth the company's reinvestment supports, as in
the intrinsic valuation.
- <u>growth_rate_volatility (float, optional):</u> The standard deviation of the growth
rate, 0 or more. Defaults to 0.02.
- <u>perpetual_growth_rate (float &#124; dict[str, float] &#124; None, optional):</u> The expected
growth after the projection periods. Defaults to None, which uses the company's
growth kept within 0 and the long-run growth rate of 2.5% (2.5% where it has none).
- <u>perpetual_growth_rate_volatility (float, optional):</u> Its standard deviation, 0 or
more. Defaults to 0.005.
- <u>weighted_average_cost_of_capital (float &#124; dict[str, float] &#124; None, optional):</u>
The expected discount rate. Defaults to None, which uses the latest Weighted
Average Cost of Capital of each company, calculated over a year (the last 4
quarters with quarterly data) whatever `trailing` the cash flows use, as the
rate is a yearly one. Where the latest period has none, it is that of the
latest period with one, and a warning names that period and rate.
- <u>weighted_average_cost_of_capital_volatility (float, optional):</u> Its standard
deviation, 0 or more. Defaults to 0.01.
- <u>periods (int, optional):</u> The number of projection periods, at least 1. Defaults to 5.
- <u>simulations (int, optional):</u> The number of simulations. Defaults to 10,000.
- <u>cash_flow_type (str, optional):</u> The cash flow to project. The reported cash flows are after interest
(cash flows to equity), so that discounting them at the WACC and subtracting the debt counts the
cost of debt twice. Options are: "Free Cash Flow to Firm" (see the free cash flow to firm, the cash
flow to debt and equity holders that the WACC discounts into an enterprise value), "Free Cash Flow"
(as reported), "Operating Cash Flow" (as reported). Defaults to "Free Cash Flow to Firm".
- <u>trailing (int &#124; None, optional):</u> Sum the cash flow over this many periods (e.g.
4 quarters) instead of taking the latest one. The window counts calendar
periods, so a period without a report makes it NaN. Defaults to None, which
sums the last 4 quarters (a trailing twelve months) for quarterly data and
takes the latest year otherwise, as the projection periods are years.
- <u>seed (int &#124; None, optional):</u> The seed of the random numbers, so that results
can be reproduced. Defaults to 0; None gives different draws every time.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker the Mean, Standard Deviation and the 5th, 25th, 50th,
75th and 95th Percentile of the value per share, the Share Price and the
Probability Undervalued (the share of simulations above the share price).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_monte_carlo_intrinsic_valuation()
```

Which returns:

|      |     Mean |   Standard Deviation |   5th Percentile |   25th Percentile |   50th Percentile |   75th Percentile |   95th Percentile |   Share Price |   Probability Undervalued |
|:-----|---------:|---------------------:|-----------------:|------------------:|------------------:|------------------:|------------------:|--------------:|--------------------------:|
| AAPL |  83.9988 |              16.3235 |          62.3819 |           72.7029 |           81.6781 |           92.6049 |           113.888 |        271.86 |                    0.0001 |
| MSFT | 209.732  |              54.4736 |         146.029  |          174.188  |          199.786  |          233.56   |           305.64  |        483.62 |                    0.0026 |

---

## get_peer_comparison
Compare every company with its peers on valuation, profitability, growth and leverage.

A peer comparison sets a company's valuation, profitability, growth and leverage against those of comparable companies. For each metric it places the company's latest value next to the median and mean of its peers and gives the company's percentile among them (the share of peers with a lower value), which tells at a glance whether a company is expensive or cheap, and better or worse run, than its peers.

The metrics are the Price-to-Earnings, EV-to-EBITDA, Price-to-Book and Price-to-Sales ratios, the Gross, Operating and Net Profit Margin, the Return on Equity and on Invested Capital, Revenue Growth, the Debt-to-Equity ratio and the Dividend Yield.

The Peer Mean of the four valuation multiples is the harmonic mean of the positive values, the average of multiples Baker and Ruback (1999) favour: the arithmetic mean is dominated by peers with earnings (or book value, or sales) close to zero, and a negative multiple says nothing about the price paid. The other metrics use the arithmetic mean.

A percentile above 50 means the company is above the median of its peers on that metric. For a valuation multiple a higher percentile means it is more expensive than most of them, while for a margin or a return a higher one means it is better run. Read the company against the median rather than the mean, since a single extreme peer moves the mean, and keep in mind that a small peer group makes every percentile coarse.

**Also known as:** comparable companies analysis, comps, relative valuation, peer group analysis.

**References:**

- paper | Baker, M. and Ruback, R.S. (1999). "Estimating Industry Multiples." Working paper, Harvard University.
- paper | Liu, J., Nissim, D. and Thomas, J. (2002). "Equity Valuation Using Multiples." Journal of Accounting Research, 40(1), 135-172.

**Args:**

- <u>peers (dict[str, list[str]] &#124; None, optional):</u> The peers per ticker, e.g.
{"AAPL": ["MSFT", "GOOGL"]}. Defaults to None, which uses the peers
Financial Modeling Prep lists for each company (same sector and exchange,
similar size).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per ticker and metric the Company value, the Peer Median and Peer
Mean (harmonic for the valuation multiples), the Percentile (0 to 1) and the
number of Peers with a value.

**Notes:**

- Every metric is that of the latest period up to the Toolkit's end date: the fiscal year,
or with quarterly data the quarter, with the ratios over the trailing year and the
Revenue Growth over the same quarter a year earlier. The peers are retrieved with the
Toolkit's settings (quarterly, `point_in_time` and `convert_currency`), so the Company
column equals the Toolkit's own ratios of that period.
- A high percentile is not always good: for valuation ratios it means expensive,
for margins and returns it means strong.
- Retrieving the peers' financial statements takes a few seconds per peer.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.models.get_peer_comparison()
```

Which returns:

|      |                            |   Company |   Peer Median |   Peer Mean |   Percentile |   Peers |
|:-----|:---------------------------|----------:|--------------:|------------:|-------------:|--------:|
| MSFT | Price-to-Earnings          |   36.4636 |       30.6062 |     29.3028 |          0.7 |      10 |
| MSFT | EV-to-EBITDA               |   22.9332 |       20.9841 |     19.0334 |          0.6 |      10 |
| MSFT | Price-to-Book              |   10.8105 |        7.3435 |      6.5553 |          0.7 |      10 |
| MSFT | Price-to-Sales             |   13.1802 |        6.2949 |      4.5172 |          1   |      10 |
| MSFT | Gross Margin               |    0.6882 |        0.6508 |      0.6211 |          0.5 |      10 |
| MSFT | Operating Margin           |    0.4562 |        0.1875 |      0.2187 |          1   |      10 |
| MSFT | Net Profit Margin          |    0.3615 |        0.1602 |      0.1816 |          1   |      10 |
| MSFT | Return on Equity           |    0.3328 |        0.2406 |      0.3172 |          0.6 |      10 |
| MSFT | Return on Invested Capital |    0.2576 |        0.1339 |      0.1691 |          0.8 |      10 |
| MSFT | Revenue Growth             |    0.1493 |        0.0962 |      0.1108 |          0.8 |      10 |
| MSFT | Debt-to-Equity             |    0.3266 |        0.22   |      0.9011 |          0.6 |      10 |
| MSFT | Dividend Yield             |    0.0065 |        0.008  |      0.009  |          0.5 |      10 |

---

