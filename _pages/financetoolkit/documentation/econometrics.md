---
title: Econometrics
seo_title: "Econometrics in Python | Finance Toolkit"
seo_title_suffix: false
excerpt: The Econometrics module contains statistical tests and estimators for financial time series and panel data, including unit root and cointegration tests, regression estimators, causal inference methods, diagnostics, forecasting and event studies.
description: "Run unit root and cointegration tests, regressions and forecasts on financial and economic data in Python with the Finance Toolkit's Econometrics module."
author_profile: false
permalink: /projects/financetoolkit/docs/econometrics
classes: wide-sidebar
layout: single
redirect_from:
    - /econometrics
    - /projects/financetoolkit/econometrics-notebook
sidebar:
    nav: "financetoolkit-docs-econometrics"
---

The Econometrics module contains statistical tests and estimators for financial time series and panel data. With it you can test for [cointegration](/projects/financetoolkit/docs/econometrics/engle-granger-cointegration), [Granger causality](/projects/financetoolkit/docs/econometrics/granger-causality) and unit roots, estimate regressions (OLS, quantile, logit, Fama-MacBeth), measure a causal effect with methods such as [difference-in-differences](/projects/financetoolkit/docs/econometrics/difference-in-differences-did), and forecast with ARIMA, VAR and VECM models.

{% include ft-docs-start.html install='pip install "financetoolkit[econometrics]" -U' note="This module depends on statsmodels and linearmodels, which come with the econometrics extra." %}

{% include financetoolkit-getting-started/econometrics.md %}

## get_iv_2sls
Fit an Instrumental Variables regression by Two-Stage Least Squares (2SLS): the effect of an endogenous ticker on the dependent ticker, isolated with instrument tickers.

Instrumental variables regression estimates the effect of one variable on another where ordinary least squares cannot. That happens when the regressor is endogenous: correlated with the error term, because the two variables determine each other (reverse causality) or because an omitted confounder drives both. Plain OLS of one on the other is then biased.

An instrument solves this. It is a variable that moves the endogenous regressor but reaches the dependent variable, if at all, only through that regressor. Two-Stage Least Squares (2SLS) uses it in two steps: the first stage keeps only the part of the regressor that the instruments explain, and the second regresses the dependent variable on that part, which is free of the feedback.

In a multi-asset return panel, two closely related assets may react to each other intraday, or one asset's return may partly reflect news about the other, so their returns are determined together. A supplier or peer whose moves affect the endogenous asset, but reach the dependent asset only through it, then recovers a cleaner estimate of the causal pass-through.

The formula for the Two-Stage Least Squares estimator is as follows:

$$
\hat{X} = Z \cdot (Z' \cdot Z)^{-1} \cdot Z' \cdot X
$$

$$
\hat{\beta} = (\hat{X}' \cdot X)^{-1} \cdot \hat{X}' \cdot y
$$

$$
\operatorname{cov}\left(\hat{\beta}\right) = \hat{\sigma}^{2} \cdot (\hat{X}' \cdot \hat{X})^{-1}
$$

$$
\hat{\sigma}^{2} = \frac{\sum_{t=1}^{n} (y_{t} - x'_{t} \cdot \hat{\beta})^{2}}{n - k}
$$

Where Z holds a constant (when one is added), the exogenous variables and the instruments, and X the constant, the exogenous variables and the endogenous variables. The first stage fits each endogenous variable on Z, which gives $$\hat{X}$$, and the second regresses y on these fitted values. The covariance is the unadjusted one with the small-sample correction, with n observations and k coefficients.

The coefficient on an endogenous variable is its estimated causal effect on the dependent variable. It is only as good as the instruments: they need to move the endogenous regressor clearly and be unrelated to the error term, and there must be at least as many instruments as endogenous regressors.

Two-Stage Least Squares goes back to Basmann (1957) and, independently, Theil, who derived it for one equation of a system of simultaneous equations. Its slope reads like an OLS slope, the change in the dependent return per unit of the endogenous return, but it is built only from the moves of the endogenous ticker that the instruments cause. With one instrument and one endogenous regressor it is the ratio of two covariances, cov(instrument, y) / cov(instrument, x), which shows where the trouble starts: when the instrument hardly moves the regressor, the denominator is close to zero and a tiny correlation between the instrument and the error is blown up into a large bias. Bound, Jaeger and Baker (1995) showed that weak instruments bias Two-Stage Least Squares towards OLS, the estimate the instruments were meant to correct, and Staiger and Stock (1997) that the usual standard errors and p-values are then misleading even in large samples. The output does not include first-stage diagnostics, so a regression of the endogenous ticker on the instruments (and the exogenous tickers) is the check: a weak fit there makes the second stage unreliable, however significant it looks.

The second requirement, that the instruments reach the dependent ticker only through the endogenous one (the exclusion restriction), cannot be tested with the data at hand when there are as many instruments as endogenous regressors; it is an argument about the economics. A supplier, peer or index that reacts to the same news as the dependent ticker violates it, and the estimate then carries that common reaction. The Hausman-Wu test compares this fit with OLS and says whether the endogeneity correction was needed at all. The standard errors are the unadjusted ones, which assume errors with a constant variance and no correlation over time, an assumption that volatility clustering in returns breaks.

**Also known as:** IV, 2SLS, IV-2SLS.

**References:**

- paper | Basmann, R.L. (1957). "A Generalized Classical Method of Linear Estimation of Coefficients in a Structural Equation." Econometrica, 25(1), 77-83.
- paper | Bound, J., Jaeger, D.A. and Baker, R.M. (1995). "Problems with Instrumental Variables Estimation when the Correlation between the Instruments and the Endogenous Explanatory Variable is Weak." Journal of the American Statistical Association, 90(430), 443-450.
- paper | Staiger, D. and Stock, J.H. (1997). "Instrumental Variables Regression with Weak Instruments." Econometrica, 65(3), 557-586.
- paper | Wooldridge, J.M. (2010). "Econometric Analysis of Cross Section and Panel Data." MIT Press, 2nd edition, chapter 5.
- library | Referenced against linearmodels' [IV2SLS](https://bashtage.github.io/linearmodels/iv/iv/linearmodels.iv.model.IV2SLS.html){:target="_blank"}

**Args:**

- <u>dependent_ticker (str):</u> The dependent (predicted) asset.
- <u>endogenous_ticker (str &#124; list[str]):</u> The endogenous regressor asset(s) --
suspected correlated with the error term.
- <u>instrument_tickers (str &#124; list[str]):</u> The excluded instrument asset(s),
correlated with `endogenous_ticker` but assumed uncorrelated with the error
term. Must supply at least as many instruments as endogenous regressors.
- <u>exogenous_tickers (str &#124; list[str] &#124; None, optional):</u> Other, non-instrumented
control asset(s) included as-is in both stages. Defaults to None.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to
"Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A coefficient table (Coefficient, CORRECTED Standard Error, t-Statistic,
P-Value), indexed by regressor name -- see `causal_inference_model.get_iv_2sls` for
why these standard errors differ from (and correct) what a naive two-OLS-calls
approach would report.

**Notes:**

- Requires linearmodels (`pip install financetoolkit[econometrics]`).
- The model is fitted with linearmodels' IV2SLS on the column (Return by default) of every ticker.
- The model function `causal_inference_model.get_iv_2sls` explains the method in more depth, including why plain
OLS on an asset suspected of reverse causality or omitted-confounder bias against another asset is
unreliable.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SMCI", "NVDA", "TSM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_iv_2sls(
    dependent_ticker="SMCI", endogenous_ticker="NVDA", instrument_tickers="TSM"
)
```

Which returns:

|           |   Coefficient |   Standard Error |   t-Statistic |   P-Value |
|:----------|--------------:|-----------------:|--------------:|----------:|
| Intercept |       -0.0008 |           0.0027 |       -0.2929 |    0.7699 |
| NVDA      |        1.2516 |           0.1094 |       11.4393 |    0      |

---

## get_difference_in_differences
Fit a Difference-in-Differences (DiD) regression: the effect of an event on the treated tickers, as their change in return beyond that of the control tickers.

Difference-in-Differences (DiD) estimates the effect of an event that hits one group, the treated, but not another, the control, at a known date. It compares the change of the treated group from before to after the event with the change of the control group over the same window. The first difference removes the normal gap between the two groups and the second the move they share, such as a market-wide rally, so what remains is the effect of the event.

Events can be an index-inclusion announcement, a regulatory change affecting only some companies or an earnings surprise. The question is whether the treated tickers behaved differently after the event, beyond both their normal average gap with the control tickers and the common market-wide move over the same before and after window.

The formula for the Difference-in-Differences regression is as follows:

$$
y_{i,t} = \beta_{0} + \beta_{1} \cdot \text{Treated}_{i} + \beta_{2} \cdot \text{Post}_{t} + \delta \cdot \text{Treated}_{i} \cdot \text{Post}_{t} + \epsilon_{i,t}
$$

$$
\hat{\delta} = \left(\operatorname{mean}\left(y_{\text{treated},\text{post}}\right) - \operatorname{mean}\left(y_{\text{treated},\text{pre}}\right)\right) - \left(\operatorname{mean}\left(y_{\text{control},\text{post}}\right) - \operatorname{mean}\left(y_{\text{control},\text{pre}}\right)\right)
$$

Where $$y_{i,t}$$ is the return of ticker i on date t, $$\text{Treated}_{i}$$ is 1 for the treated tickers and 0 for the control tickers, and $$\text{Post}_{t}$$ is 1 on or after the event date and 0 before it. The coefficient $$\delta$$ of the Treated x Post interaction is the treatment effect, equal to the change in the average return of the treated tickers from before to after the event minus that of the control tickers.

With returns as the outcome, $$\delta$$ is the change in the average return per period after the event, not the price impact around it, which an event study measures. The estimate rests on parallel trends, so the first check is whether both groups moved alike before the event. The panel stacks tickers observed on the same dates, whose returns are correlated, while the standard errors treat every observation as independent, so the p-value tends to be too low for closely related tickers.

Card and Krueger (1994) made the design known by comparing fast-food employment in New Jersey, which raised its minimum wage, with neighbouring Pennsylvania, which did not. The logic carries over unchanged. $$\beta_{0}$$ is the average of the control tickers before the event, $$\beta_{1}$$ the normal gap of the treated tickers, $$\beta_{2}$$ the change the control tickers went through, and $$\delta$$ the extra change of the treated tickers beyond it. A positive and significant delta says the treated tickers earned more per period after the event than the control tickers' path implies, a negative one less.

The key assumption, parallel trends, is that without the event the treated tickers would have changed as much as the control tickers did. It cannot be tested after the event, only made plausible before it, and it fails whenever the two groups react differently to what else happened in the window: control tickers from another industry respond differently to a rate move, so the treated and control groups need to be alike in what drives their returns, not only in their average. Any other news that hits only the treated tickers in the post period is attributed to the event, and a move that starts before the event date because it was anticipated (a leaked announcement, an expected rule) lands partly in the pre period and shrinks delta. Bertrand, Duflo and Mullainathan (2004) showed that serial correlation of the outcome makes the conventional standard errors of difference-in-differences far too small, so that tests reject far too often even when there is no effect; with returns the cross-correlation of tickers on the same dates adds to this, and a borderline p-value deserves little weight. A long post period also dilutes a short-lived effect into a small change in the average. The event study measures the price impact around the date itself, and the synthetic control replaces parallel trends with a weighted comparison built to track the treated ticker before the event.

**Also known as:** DiD, DD, difference-in-differences estimator.

**References:**

- paper | Bertrand, M., Duflo, E. and Mullainathan, S. (2004). "How Much Should We Trust Differences-In-Differences Estimates?" The Quarterly Journal of Economics, 119(1), 249-275.
- paper | Card, D. and Krueger, A.B. (1994). "Minimum Wages and Employment: A Case Study of the Fast-Food Industry in New Jersey and Pennsylvania." The American Economic Review, 84(4), 772-793.
- paper | Angrist, J.D. and Pischke, J.-S. (2009). "Mostly Harmless Econometrics: An Empiricist's Companion." Princeton University Press, chapter 5.
- library | Referenced against statsmodels' [OLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html){:target="_blank"}

**Args:**

- <u>treated_tickers (str &#124; list[str]):</u> The asset(s) subject to the event/treatment.
- <u>treatment_date (str):</u> The date the event/treatment occurs, in the same format
accepted by `pd.Timestamp`. Observations on or after this date are `Post = 1`; with
periods longer than a day, a period counts from its last day, so the period that holds the
treatment date is the first treated one.
- <u>control_tickers (str &#124; list[str] &#124; None, optional):</u> The untreated comparison
asset(s). Defaults to None, which uses every ticker NOT in `treated_tickers`,
excluding "Benchmark" (pass `control_tickers="Benchmark"` to use the benchmark as
the control group).
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to use as the outcome.
Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A coefficient table (Coefficient, Standard Error, t-Statistic, P-Value)
with rows `Intercept`, `Treated`, `Post` and `Treated x Post` -- the last of
which is the DiD treatment-effect estimate.

**Notes:**

- The regression is fitted by OLS with classical standard errors on a stacked (ticker, date) panel of the
column (Return by default) of every treated and control ticker. Treated is 1 for every observation of a
treated ticker regardless of the date, and Post is 1 for every observation on or after the treatment date
regardless of the ticker.
- Related measures: `get_event_study`.
- The model function `causal_inference_model.get_difference_in_differences` explains the method in more depth,
including why the Treated x Post coefficient is the treatment effect.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_difference_in_differences(
    treated_tickers="NVDA",
    control_tickers="INTC",
    treatment_date="2023-06-01",
    period="monthly",
)
```

Which returns:

|                |   Coefficient |   Standard Error |   t-Statistic |   P-Value |
|:---------------|--------------:|-----------------:|--------------:|----------:|
| Intercept      |       -0.0126 |           0.0262 |       -0.4796 |    0.6324 |
| Treated        |        0.0669 |           0.0371 |        1.8059 |    0.0736 |
| Post           |        0.0291 |           0.0362 |        0.8043 |    0.4229 |
| Treated x Post |       -0.0246 |           0.0511 |       -0.4813 |    0.6312 |

---

## get_regression_discontinuity
Estimate a Sharp Regression Discontinuity (RDD): the jump in the dependent ticker exactly where the running variable ticker crosses a cutoff.

A Regression Discontinuity Design (RDD) estimates the effect of a rule that switches on once a running variable crosses a cutoff. Observations just above and just below the cutoff are alike in almost every other respect, so a jump in the outcome exactly at the cutoff is attributed to crossing it. In a sharp design, crossing the cutoff switches the treatment on for every observation.

In markets, the running variable can be another asset or indicator whose threshold might trigger a discrete change: a psychological round-number price level, an index-inclusion market-cap threshold or a policy-relevant level of a macro indicator. The design fits a separate local linear regression of the dependent return on the centred running variable on each side of the cutoff and reads the gap between the two fitted lines exactly at the cutoff.

The formula for the Sharp Regression Discontinuity is as follows:

$$
d_{t} = x_{t} - \texttt{cutoff}
$$

$$
y_{t} = a + b \cdot d_{t} + e_{t}
$$

$$
w_{t} = 1 - \frac{\left\lvert d_{t}\right\rvert}{h}
$$

$$
\text{Discontinuity} = a_{\text{right}} - a_{\text{left}}
$$

$$
\text{SE} = \sqrt{\text{SE}(a_{\text{right}})^{2} + \text{SE}(a_{\text{left}})^{2}}
$$

$$
t = \frac{\text{Discontinuity}}{\text{SE}}
$$

Where $$x_{t}$$ is the running variable, $$d_{t}$$ its distance to the cutoff, h the bandwidth (only the observations with $$\left\lvert d_{t}\right\rvert < h$$ are kept), a and b the intercept and slope of the local regression on one side, $$a_{\text{right}}$$ and $$a_{\text{left}}$$ the intercepts right and left of the cutoff, and $$w_{t}$$ the weight of the triangular kernel. The t-statistic follows a Student-t distribution with the two sides' residual degrees of freedom combined.

A significant discontinuity means the dependent return behaves differently once the running variable crosses the cutoff, while a gap within its standard error shows no such jump.

Thistlethwaite and Campbell (1960) introduced the design to measure the effect of a merit award given above a test-score cutoff, and Hahn, Todd and Van der Klaauw (2001) set out when the jump identifies a causal effect: everything else that affects the outcome must change smoothly at the cutoff, so that only the treatment jumps there. The Discontinuity is then the effect for observations at the cutoff, in the unit of the dependent column (a return of 0.01 is one percentage point), and says nothing about observations far from it.

The bandwidth decides the result more than any other choice. A wide bandwidth uses more observations and gives a smaller standard error, but lets the curvature of the relation far from the cutoff pass for a jump, as a straight line is fitted to what may be a curve; a narrow one is closer to the cutoff but noisier. Imbens and Kalyanaraman (2012) derive a bandwidth that balances the two, while the default here, half the range of the running variable, is a broad starting point, so a jump that appears only at one bandwidth or disappears when the kernel changes from uniform to triangular is fragile. A jump in a placebo cutoff where nothing should happen points to curvature rather than an effect. The design also assumes the running variable cannot be steered to just one side of the cutoff; McCrary (2008) tests for that with a jump in its density. With a return as the running variable and a cutoff of zero, the comparison is between days the running ticker barely rose and days it barely fell, which is a statement about co-movement on the same day rather than about a rule switching on. The standard errors of each side are the classical OLS or WLS ones, which assume independent errors with a constant variance.

**Also known as:** RDD, sharp RD.

**References:**

- paper | Thistlethwaite, D.L. and Campbell, D.T. (1960). "Regression-Discontinuity Analysis: An Alternative to the Ex Post Facto Experiment." Journal of Educational Psychology, 51(6), 309-317.
- paper | Hahn, J., Todd, P. and Van der Klaauw, W. (2001). "Identification and Estimation of Treatment Effects with a Regression-Discontinuity Design." Econometrica, 69(1), 201-209.
- paper | McCrary, J. (2008). "Manipulation of the Running Variable in the Regression Discontinuity Design: A Density Test." Journal of Econometrics, 142(2), 698-714.
- paper | Imbens, G.W. and Kalyanaraman, K. (2012). "Optimal Bandwidth Choice for the Regression Discontinuity Estimator." The Review of Economic Studies, 79(3), 933-959.
- paper | Imbens, G.W. and Lemieux, T. (2008). "Regression Discontinuity Designs: A Guide to Practice." Journal of Econometrics, 142(2), 615-635.
- paper | Lee, D.S. and Lemieux, T. (2010). "Regression Discontinuity Designs in Economics." Journal of Economic Literature, 48(2), 281-355.
- library | Referenced against statsmodels' [OLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html){:target="_blank"}

**Args:**

- <u>dependent_ticker (str):</u> The outcome asset.
- <u>running_variable_ticker (str):</u> The asset (or column) whose value determines
which side of `cutoff` an observation falls on.
- <u>cutoff (float):</u> The threshold value of `running_variable_ticker` at which the
discontinuity is estimated.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to use for both series.
Defaults to "Return".
- <u>bandwidth (float &#124; None, optional):</u> The maximum distance from `cutoff` an
observation may be to be included in either local regression. Defaults to
None, which uses half of the running variable's observed range -- see
`causal_inference_model.get_regression_discontinuity` for why this is a
deliberately naive default.
- <u>kernel (str, optional):</u> How to weight observations by distance to the cutoff.
Options are: "uniform" (equal weight, OLS), "triangular" (linearly decaying weight,
WLS). Defaults to "uniform".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A one-column results table with the discontinuity estimate, its
standard error/t-statistic/p-value, and the cutoff/bandwidth/sample sizes used.

**Notes:**

- $$x_{t}$$ is the running ticker's column (Return by default), and the bandwidth h defaults to half the range of
$$x_{t}$$.
- Each side ($$d_{t} < 0$$ and $$d_{t} \geq 0$$) is fitted by OLS for the uniform kernel (the default) or by WLS with
the weights $$w_{t}$$ for the triangular kernel.
- The model function `causal_inference_model.get_regression_discontinuity` explains the method in more depth.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["COIN", "BTCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2022-01-01",
    end_date="2025-12-31",
)

# COIN's return on days Bitcoin rises versus days it falls
toolkit.econometrics.get_regression_discontinuity(
    dependent_ticker="COIN", running_variable_ticker="BTCUSD", cutoff=0
)
```

Which returns:

|               |    Value |
|:--------------|---------:|
| Discontinuity |   0.0086 |
| t-Statistic   |   2.0056 |
| P-Value       |   0.0452 |
| Cutoff        |   0      |
| Bandwidth     |   0.1497 |
| N Left        | 512      |
| N Right       | 489      |

---

## get_propensity_score_matching
Estimate the Average Treatment effect on the Treated (ATT) by Propensity Score Matching (PSM): how the dependent ticker's return differs in periods where the treatment ticker moves past a threshold, compared with similar periods where it does not.

Propensity Score Matching (PSM) estimates the effect of a treatment from observational data by comparing each treated observation with an untreated one that looked alike beforehand. Rosenbaum and Rubin (1983) showed that matching on a single number, the propensity score (the probability of being treated given the covariates), balances those covariates just as matching on all of them would. The average gap between the matched pairs is the Average Treatment effect on the Treated (ATT).

Here the treatment is a move of the treatment ticker past a threshold, by default a positive return, and the outcome is the return of the dependent ticker. The question is whether the dependent ticker's return differs in periods with such a move from what it would otherwise be, comparing only periods that look similar on the covariate tickers. The periods are matched on these covariates because the treatment ticker may move in the same periods or regimes that also independently affect the dependent ticker.

The formula for Propensity Score Matching is as follows:

$$
D_{t} = 1 \quad \text{if } \text{Treatment}_{t} > \texttt{treatment\_threshold}
$$

$$
D_{t} = 0 \quad \text{if } \text{Treatment}_{t} \leq \texttt{treatment\_threshold}
$$

$$
e(x_{t}) = \frac{1}{1 + \exp\left(-x'_{t} \cdot \beta\right)}
$$

$$
\ell_{t} = \ln\left(\frac{e(x_{t})}{1 - e(x_{t})}\right)
$$

$$
\text{Default Caliper} = 0.2 \cdot \operatorname{std}\left(\ell\right)
$$

$$
\text{ATT} = \frac{\sum_{j=1}^{m} (y_{\text{treated},j} - y_{\text{control},j})}{m}
$$

$$
\text{SE} = \frac{\operatorname{std}\left(y_{\text{treated}} - y_{\text{control}}\right)}{\sqrt{m}}
$$

Where $$D_{t}$$ is the treatment indicator, $$\text{Treatment}_{t}$$ the treatment ticker's return, $$x_{t}$$ the covariates plus a constant, $$e(x_{t})$$ the propensity score from a logit of $$D_{t}$$ on them, $$\ell_{t}$$ the logit of that score, $$\operatorname{std}\left(\ell\right)$$ its standard deviation and m the number of matched pairs. Matching is on $$\ell_{t}$$: each treated period, in order, takes the nearest unmatched control period (one-to-one, without replacement) if $$\left\lvert \ell_{\text{treated}} - \ell_{\text{control}}\right\rvert$$ is at most the caliper.

A positive ATT means the dependent ticker returned more in treated periods than in comparable untreated ones. Its t-statistic follows a Student-t distribution with $$m - 1$$ degrees of freedom. Matching only balances the covariates it is given, so an influence the covariate tickers do not capture still biases the estimate.

The ATT answers a counterfactual question: in the periods with the move, how much higher or lower was the dependent ticker's return than it would have been without it? Rosenbaum and Rubin (1983) show that this is identified under two conditions. The first, unconfoundedness, is that given the covariates, whether a period is treated is as good as random, so the covariates must include whatever drives both the treatment ticker's move and the dependent ticker's return; a market-wide shock missing from them makes treated periods differ from their matches for reasons other than the treatment. The second, overlap, is that every treated period has untreated periods with a similar score. The caliper enforces it: treated periods without a control within the caliper are dropped, so the ATT then describes the matched treated periods only, and a large gap between N Treated and Matched Pairs signals poor overlap.

The matching itself brings choices that move the result. Matching without replacement in the order of the dates lets early treated periods take the best controls, so later ones get worse matches when controls are scarce. The standard error treats the matched differences as independent and ignores that the propensity score is estimated; Abadie and Imbens (2006) show that the usual variance formulas do not hold for matching estimators, and Abadie and Imbens (2016) that estimating the score changes the variance again, so the t-statistic is a rough guide. Same-day co-movement is the main trap with returns: when the covariates and the treatment ticker move on the same date as the dependent ticker, the ATT mixes the treatment with the common reaction to the day's news, and a dependent ticker that is itself part of what moves the treatment ticker reverses the direction of the effect. Regressing the treatment indicator on the covariates with the binary choice regression shows how well they explain the treatment before relying on the match.

**Also known as:** PSM, nearest-neighbor propensity matching.

**References:**

- paper | Abadie, A. and Imbens, G.W. (2006). "Large Sample Properties of Matching Estimators for Average Treatment Effects." Econometrica, 74(1), 235-267.
- paper | Abadie, A. and Imbens, G.W. (2016). "Matching on the Estimated Propensity Score." Econometrica, 84(2), 781-807.
- paper | Rosenbaum, P.R. and Rubin, D.B. (1983). "The Central Role of the Propensity Score in Observational Studies for Causal Effects." Biometrika, 70(1), 41-55.
- paper | Austin, P.C. (2011). "Optimal Caliper Widths for Propensity-Score Matching When Estimating Differences in Means and Differences in Proportions in Observational Studies." Pharmaceutical Statistics, 10(2), 150-161.
- library | Referenced against statsmodels' [Logit](https://www.statsmodels.org/stable/generated/statsmodels.discrete.discrete_model.Logit.html){:target="_blank"}

**Args:**

- <u>dependent_ticker (str):</u> The outcome asset.
- <u>treatment_ticker (str):</u> The asset whose return, once it exceeds
`treatment_threshold`, defines the treatment indicator.
- <u>covariate_tickers (str &#124; list[str]):</u> The asset(s) used as covariates to
estimate the propensity score -- should include asset(s) believed to drive
selection into "treatment".
- <u>treatment_threshold (float, optional):</u> The return threshold defining
treatment. Defaults to 0.0.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>caliper (float &#124; None, optional):</u> The maximum allowed logit-propensity-score
matching distance. Defaults to None, which uses Austin's (2011) rule of thumb
-- see `causal_inference_model.get_propensity_score_matching`.
- <u>add_constant (bool, optional):</u> Whether to include an intercept in the
propensity score model. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The ATT estimate, its standard error/t-statistic/p-value, and the
number of matched pairs/treated/control observations.

**Notes:**

- Requires statsmodels (`pip install financetoolkit[econometrics]`).
- The treatment indicator is derived the same way `get_binary_choice_regression` derives its binary outcome: 1
when the treatment ticker's column (Return by default) exceeds the treatment threshold (0 by default) and 0
otherwise.
- The standard deviations of the default caliper and of the standard error divide by $$n - 1$$.
- Related measures: `get_binary_choice_regression`.
- The model function `causal_inference_model.get_propensity_score_matching` explains the method in more depth.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "USO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# XOM's return on days USO rises more than 2%, matched on the Benchmark's return
toolkit.econometrics.get_propensity_score_matching(
    dependent_ticker="XOM",
    treatment_ticker="USO",
    covariate_tickers="Benchmark",
    treatment_threshold=0.02,
)
```

Which returns:

|               |     Value |
|:--------------|----------:|
| ATT           |    0.016  |
| t-Statistic   |   10.9445 |
| P-Value       |    0      |
| Matched Pairs |  182      |
| N Treated     |  186      |
| N Control     | 1068      |

---

## get_synthetic_control
Construct a Synthetic Control (Abadie, Diamond & Hainmueller, 2010): a weighted combination of donor tickers that tracks the treated ticker before an event, with the effect of the event as the gap between the two after it.

A synthetic control is a comparison unit built from the data. When a single company or market experiences an event (an acquisition, a regulatory change, an index inclusion) and there is no single obvious comparison, Abadie, Diamond and Hainmueller (2010) combine unaffected "donor" units into a weighted average, with weights chosen so it tracks the treated unit as closely as possible before the event. If that pre-event fit is good, the synthetic control's path after the event estimates what would have happened without it, and the gap between the two is the estimated effect.

Unlike difference-in-differences, this does not require the treated and comparison units to follow parallel trends, as the synthetic control is built to match the treated unit's own pre-event path.

The formula for the Synthetic Control is as follows:

$$
W = \operatorname*{arg\,min}\left(\sum (\text{Treated}_{\text{pre}} - \text{Donors}_{\text{pre}} \cdot W)^{2}\right)
$$

$$
\text{Synthetic}_{t} = \text{Donors}_{t} \cdot W
$$

$$
\text{Gap}_{t} = \text{Treated}_{t} - \text{Synthetic}_{t}
$$

$$
\text{Average Treatment Effect} = \operatorname{mean}\left(\text{Gap}_{\text{post}}\right)
$$

$$
\text{RMSPE Ratio} = \frac{\sqrt{\operatorname{mean}\left(\text{Gap}_{\text{post}}^{2}\right)}}{\sqrt{\operatorname{mean}\left(\text{Gap}_{\text{pre}}^{2}\right)}}
$$

Where Treated is the treated series, Donors the donor series, W the donor weights, subject to $$W \geq 0$$ and $$\sum W = 1$$, "pre" the dates before the event and "post" the dates from it on, and RMSPE the root mean squared prediction error.

Because there is only one treated unit, the p-value comes from placebo tests: the procedure is rerun with each donor as if it were treated, and the treated ticker's post/pre fit ratio is compared with theirs. The p-value is the share of the treated ticker's and every placebo donor's RMSPE ratios that are at least the treated ticker's ratio, so a low p-value means few donors show a break after the event as large as the treated ticker's.

**Also known as:** SCM, synthetic control method.

**References:**

- paper | Abadie, A., Diamond, A., & Hainmueller, J. (2010). "Synthetic Control Methods for Comparative Case Studies: Estimating the Effect of California's Tobacco Control Program." Journal of the American Statistical Association, 105(490), 493-505.
- paper | Abadie, A. (2021). "Using Synthetic Controls: Feasibility, Data Requirements, and Methodological Aspects." Journal of Economic Literature, 59(2), 391-425.

**Args:**

- <u>treated_ticker (str):</u> The asset believed to be affected by an event/
intervention starting at `treatment_period`.
- <u>treatment_period (str):</u> The first post-treatment period -- periods at or
after this value (within `period`'s index) are treated as post-treatment,
everything before as pre-treatment (used to fit the synthetic control's
weights).
- <u>donor_tickers (str &#124; list[str] &#124; None, optional):</u> The ticker(s) forming
the donor pool the synthetic control is built from. Defaults to None,
meaning every other Toolkit ticker (subject to `include_benchmark`).
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default donor pool (has no effect when donor_tickers is given explicitly).
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The average post-treatment effect, pre/post RMSPE and their
ratio, the placebo-based p-value, and the donor pool/period counts.

**Notes:**

- Needs at least 2 donor tickers -- with only 1-2 Toolkit tickers loaded,
pass `donor_tickers` explicitly (e.g. including "Benchmark") or (better)
construct the Toolkit with more tickers, since small donor pools give both a
poorly-identified synthetic control and a very coarse placebo p-value (with
`k` donors, the smallest achievable p-value is `1 / (k + 1)`).
- All series are the tickers' column (Return by default), and the weights W are found with SLSQP.
- Matching is done on the pre-event outcome path only; the original method also matches on other predictors.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BA", "AIR.PA", "LMT", "GD", "RTX", "NOC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2023-01-01",
    end_date="2024-12-31",
)

# Boeing after the 737 MAX 9 grounding, with the other aerospace companies as donors
toolkit.econometrics.get_synthetic_control(treated_ticker="BA", treatment_period="2024-01-08")
```

Which returns:

|                          |    Value |
|:-------------------------|---------:|
| Average Treatment Effect |  -0.0017 |
| Pre-Treatment RMSPE      |   0.0156 |
| Post-Treatment RMSPE     |   0.0204 |
| RMSPE Ratio              |   1.3094 |
| P-Value                  |   0.5    |
| N Donors                 |   5      |
| N Pre-Periods            | 260      |
| N Post-Periods           | 255      |

---

## get_event_study
Perform a market-model event study around a single event date: the return of a stock around an event beyond what its relation with the market explains (the abnormal return).

An event study measures how a stock's price reacts to an event, such as an earnings announcement, a merger or acquisition, an index addition or deletion, a dividend change or a regulatory action. MacKinlay (1997) describes the method with the market model used here.

The market model describes a stock's normal return through its relation with the market. Fitted over a clean estimation window that ends some time before the event, it predicts the expected return on each day of an event window around the event. The abnormal return is the actual return minus that expected return, and its sum over the event window, the Cumulative Abnormal Return (CAR), is the stock-price impact attributable to the event after stripping out what general market movements alone would explain. A t-test shows whether the CAR differs significantly from zero.

The event date is the first trading day on which the news can be priced, so for results released after the close it is the next trading day. The event window opens some days before it, which also captures any leak ahead of the announcement.

The formula for the market-model event study is as follows:

$$
R_{t} = \alpha + \beta \cdot R_{m,t} + \epsilon_{t}
$$

$$
\text{AR}_{t} = R_{t} - (\hat{\alpha} + \hat{\beta} \cdot R_{m,t})
$$

$$
\text{CAR} = \sum_{t=-\texttt{pre\_event\_days}}^{\texttt{post\_event\_days}} \text{AR}_{t}
$$

$$
L = \texttt{pre\_event\_days} + \texttt{post\_event\_days} + 1
$$

$$
\operatorname{var}\left(\text{CAR}\right) = \hat{\sigma}^{2} \cdot \left(L + \frac{L^{2}}{N} + \frac{\left(\sum R_{m,t} - L \cdot \operatorname{mean}\left(R_{m}\right)\right)^{2}}{S_{m}}\right)
$$

$$
t = \frac{\text{CAR}}{\sqrt{\operatorname{var}\left(\text{CAR}\right)}}
$$

$$
\hat{\sigma}^{2} = \frac{\sum \hat{\epsilon}_{t}^{2}}{N - 2}
$$

$$
S_{m} = \sum \left(R_{m,t} - \operatorname{mean}\left(R_{m}\right)\right)^{2}
$$

Where $$R_{t}$$ is the stock's return, $$R_{m,t}$$ the market return, $$\alpha$$ and $$\beta$$ the market model's coefficients, $$\text{AR}_{t}$$ the abnormal return on day t of the event window, L the number of days in the event window, N the number of days in the estimation window, $$\hat{\sigma}^{2}$$ the residual variance of the estimation window and $$S_{m}$$ the sum of squared deviations of the estimation-window market returns. The variance includes the estimation error of alpha and beta, which the abnormal returns of the event window share (MacKinlay, 1997). The t-statistic follows a Student-t distribution with $$N - 2$$ degrees of freedom.

A positive CAR means the stock rose more around the event than its relation with the market explains, a negative CAR that it fell more. The t-test treats the abnormal returns as independent and uses the residual variance of the estimation window, so a single event is weak evidence; studies average the CARs of many events of the same kind.

**Also known as:** CAR analysis, abnormal returns analysis, market model event study.

**References:**

- paper | MacKinlay, A.C. (1997). "Event Studies in Economics and Finance." Journal of Economic Literature, 35(1), 13-39.
- library | Referenced against statsmodels' [OLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html){:target="_blank"}

**Args:**

- <u>event_date (str):</u> The date of the event (e.g. "2023-05-04"). Must fall
within the Toolkit instance's daily historical data; a date without
trading (a weekend or holiday) moves to the next trading day.
- <u>dependent_ticker (str &#124; None, optional):</u> The ticker being studied.
Defaults to the first ticker in the Toolkit instance.
- <u>column (str, optional):</u> The historical data column to use. Defaults to
"Return".
- <u>estimation_window (int, optional):</u> Number of trading days used to
estimate the market model. Defaults to 250 (~one trading year).
- <u>gap_days (int, optional):</u> Number of trading days between the end of the
estimation window and the event date. Defaults to 30.
- <u>pre_event_days (int, optional):</u> Number of trading days before the event
date included in the event window. Defaults to 10.
- <u>post_event_days (int, optional):</u> Number of trading days after the event
date included in the event window. Defaults to 10.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The Cumulative Abnormal Return (CAR), its t-statistic and
p-value, the market-model alpha and beta, and the number of estimation-
window observations used.

**Notes:**

- Always uses daily data -- event windows are measured in trading days, so
quarterly/yearly granularity would not be meaningful here.
- The market/benchmark return series is the Toolkit instance's `"Benchmark"`
column.
- The market model is fitted by OLS on the daily column (Return by default) of the ticker ($$R_{t}$$) and the
Benchmark ($$R_{m,t}$$) over the estimation window of 250 trading days that ends 30 trading days before the
event. The event window runs from 10 trading days before to 10 after the event (21 trading days) by default.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2022-01-01",
    end_date="2023-12-31",
)

# NVDA's abnormal return around its May 2023 earnings release
toolkit.econometrics.get_event_study(event_date="2023-05-25")
```

Which returns:

|                                |    Value |
|:-------------------------------|---------:|
| Cumulative Abnormal Return     |   0.2041 |
| CAR t-statistic                |   1.868  |
| CAR p-value                    |   0.0629 |
| Alpha                          |   0.0018 |
| Beta                           |   2.0762 |
| Estimation Window Observations | 250      |

---

## get_arch_lm_test
Calculate Engle's ARCH-LM test: whether the volatility of every asset's returns clusters, with large squared returns following large ones, or the weighted portmanteau ARCH test of it.

The ARCH-LM test asks whether the volatility of a return series clusters, with large squared returns following large ones: the null hypothesis is that there is no autoregressive conditional heteroskedasticity (ARCH), so the squared returns are not autocorrelated, and the alternative is that they are. Engle (1982) introduced it with the ARCH model, and it shows whether a model of time-varying volatility, such as one of the GARCH family, is needed at all.

The Lagrange Multiplier (LM) test regresses the squared, demeaned returns on q lags of themselves and tests whether the R-squared of that regression is significantly different from zero. The weighted test of Fisher and Gallagher (2012) works from the autocorrelations of the squared returns instead and gives the first lags the most weight, so a test over many lags is not diluted by the later ones and keeps its power.

The formula for the ARCH-LM test is as follows:

$$
\epsilon_{t}^{2} = a_{0} + \sum_{i=1}^{q} a_{i} \cdot \epsilon_{t-i}^{2} + u_{t}
$$

$$
\text{ARCH-LM} = (T - q) \cdot R^{2}
$$

$$
Q_{W} = T \cdot \sum_{k=1}^{q} \left(\frac{q - k + 1}{q}\right) \cdot \rho_{k}^{2}
$$

$$
\text{Shape} = \frac{3 \cdot (q + 1)^{2} \cdot q}{4 \cdot \left(2 \cdot q^{2} + 3 \cdot q + 1\right)}
$$

$$
\text{Scale} = \frac{2 \cdot \left(2 \cdot q^{2} + 3 \cdot q + 1\right)}{3 \cdot q \cdot (q + 1)}
$$

Where $$r_{t}$$ are the returns, $$\epsilon_{t}$$ the returns demeaned by their sample mean, q the number of lags, $$T - q$$ the number of observations in the auxiliary regression and $$R^{2}$$ its R-squared. ARCH-LM is chi-squared with q degrees of freedom, which gives its p-value $$p_{\text{LM}}$$. $$Q_{W}$$ is the weighted test, with $$\rho_{k}$$ the autocorrelation of $$\epsilon_{t}^{2}$$ at lag k; its p-value $$p_{W}$$ is 1 less the distribution function of the Gamma distribution with this Shape and Scale, which give it the mean and variance of $$Q_{W}$$.

A significant result (low p-value) indicates that the returns exhibit volatility clustering, and a GARCH-family model is an appropriate choice for them. A high p-value only means that the test finds no volatility clustering at these lags, not that the volatility is constant: the test may lack the power to detect it, and a GARCH model may still be worth checking on a longer sample.

**Also known as:** ARCH-LM test, Engle's ARCH test, weighted ARCH-LM test.

**References:**

- paper | Engle, R.F. (1982). "Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation." Econometrica, 50(4), 987-1008.
- paper | Fisher, T.J. and Gallagher, C.M. (2012). "New Weighted Portmanteau Statistics for Time Series Goodness of Fit Testing." Journal of the American Statistical Association, 107(498), 777-787.
- library | Referenced against statsmodels' [het_arch](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.het_arch.html){:target="_blank"}
- library | Referenced against rugarch (R)'s [Weighted.LM.test](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L1172){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the test within the specified period or for
the entire period. Thus whether to look at the test within a specific year (if period = 'yearly')
or look at the entirety of all years. Defaults to False. Note that this requires intraday data
when period = 'daily', since a single day only nests observations when intraday data was fetched.
- <u>lags (int, optional):</u> The number of lags to test for ARCH effects. Defaults to 5.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>weighted (bool, optional):</u> Whether to calculate the weighted portmanteau test of
Fisher and Gallagher (2012) instead of Engle's regression. Defaults to False.

**Returns:**

pd.DataFrame: The ARCH-LM (or weighted ARCH-LM) statistic and its p-value per asset.

**Notes:**

- q is the number of lags (5 by default).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BTCUSD", "^GSPC", "EURUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_arch_lm_test()
```

Which returns:

|                   |   BTCUSD |   ^GSPC |   EURUSD |
|:------------------|---------:|--------:|---------:|
| ARCH-LM Statistic |  55.2237 | 143.561 |    82.99 |
| P-Value           |   0      |   0     |     0    |

---

## get_jarque_bera_test
Calculate the Jarque-Bera test: whether every asset's returns are normally distributed, judged by their skewness and kurtosis.

The Jarque-Bera test asks whether returns are normally distributed: the null hypothesis is that they are, the alternative that they are not. It judges this by two moments only, as a normal distribution has a skewness of 0 and a kurtosis of 3. Whether returns are normal matters when choosing between, for example, a Gaussian and a Student-t based Value at Risk model.

The test combines the sample skewness and the excess kurtosis into a single statistic.

The formula for the Jarque-Bera test is as follows:

$$
\text{JB} = \left(\frac{n}{6}\right) \cdot \left(S^{2} + \frac{(K - 3)^{2}}{4}\right)
$$

$$
S = \frac{m_{3}}{m_{2}^{3/2}}
$$

$$
K = \frac{m_{4}}{m_{2}^{2}}
$$

Where n is the number of returns $$r_{t}$$, S their skewness, K their kurtosis and $$m_{k}$$ their (biased) k-th central moment, the mean of $$\left(r_{t} - \operatorname{mean}\left(r\right)\right)^{k}$$ over the n returns. Under the null hypothesis JB is chi-squared with 2 degrees of freedom.

A significant result (low p-value) indicates that the returns are not normally distributed. The skewness and the kurtosis show which of the two departures drives it.

**Also known as:** JB test.

**References:**

- paper | Jarque, C.M. and Bera, A.K. (1987). "A Test for Normality of Observations and Regression Residuals." International Statistical Review, 55(2), 163-172.
- library | Referenced against statsmodels' [jarque_bera](https://www.statsmodels.org/stable/generated/statsmodels.stats.stattools.jarque_bera.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the test within the specified period or for
the entire period. Thus whether to look at the test within a specific year (if period = 'yearly')
or look at the entirety of all years. Defaults to False. Note that this requires intraday data
when period = 'daily', since a single day only nests observations when intraday data was fetched.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Jarque-Bera statistic and its p-value per asset.

**Notes:**

- Related measures: `get_normality_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "BTCUSD", "TLT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_jarque_bera_test(period="monthly")
```

Which returns:

|                       |   ^GSPC |   BTCUSD |    TLT |
|:----------------------|--------:|---------:|-------:|
| Jarque-Bera Statistic |  2.7207 |   1.0825 | 0.7939 |
| P-Value               |  0.2566 |   0.582  | 0.6724 |

---

## get_normality_test
Calculate a normality test of every asset's returns: whether they are normally distributed, by the Shapiro-Wilk, Anderson-Darling, Lilliefors or D'Agostino-Pearson test.

A normality test asks whether a sample could come from a normal distribution: the null hypothesis is that it does, the alternative that it comes from any other distribution. The question matters because the Gaussian Value at Risk, the Black-Scholes model and many statistical tests assume normally distributed returns, while returns can be skewed and fat-tailed. The tests differ in the departure from normality they are most sensitive to. Every one of them reads the same way: a p-value below the chosen significance level (such as 0.05) rejects normality, while a higher p-value only means the sample gives no evidence against it, not that the returns are normal. In a long sample a test rejects even a departure too small to matter, and in a short one it misses a large one.

The Shapiro-Wilk Test (Shapiro and Wilk, 1965) compares the sorted returns with the values a normal sample of the same size is expected to have at each rank: it is the share of the variance of the returns that a straight line through the normal quantile plot explains. It is built for normality with an unknown mean and variance.

The formula for the Shapiro-Wilk Test starts from the returns sorted from small to large, $$y_{1}$$ to $$y_{n}$$, and weights $$a_{i}$$ that Royston (1992) approximates from the normal quantiles at $$\frac{i - \frac{3}{8}}{n + \frac{1}{4}}$$. The statistic W divides the square of the weighted sum of the sorted returns by the sum of the squared deviations of the n returns $$r_{i}$$ from their mean:

$$
W = \frac{\sum_{i=1}^{n} a_{i} \cdot y_{i}^{2}}{\sum_{i=1}^{n} \left(r_{i} - \operatorname{mean}\left(r\right)\right)^{2}}
$$

W lies between 0 and 1 and is close to 1 for a normal sample. Royston's (1992) normalizing transformation for 12 or more observations turns $$\ln\left(1 - W\right)$$ into a standard normal variable z, with $$\mu_{n}$$ and $$\sigma_{n}$$ his functions of the sample size n, and the p-value is its upper tail, with $$\Phi$$ the standard normal distribution function:

$$
z = \frac{\ln\left(1 - W\right) - \mu_{n}}{\sigma_{n}}
$$

$$
\text{P Value} = 1 - \Phi(z)
$$

A W well below 1, with a p-value below the significance level, rejects normality. The test says that the returns are not normal, not how: the skewness and kurtosis show which departure drives it.

The Anderson-Darling Test (Anderson and Darling, 1952 and 1954) measures the distance between the empirical distribution of the standardized returns and the normal distribution, with weights that grow towards the tails. It improves on the Kolmogorov-Smirnov test, which only looks at the largest gap between the two distributions and is least sensitive in the tails.

The formula for the Anderson-Darling Test first standardizes the sorted returns $$y_{1}$$ to $$y_{n}$$ with the mean of the returns r and their sample standard deviation s (with $$n - 1$$ in the denominator):

$$
z_{i} = \frac{y_{i} - \operatorname{mean}\left(r\right)}{s}
$$

The statistic then sums the logarithms of the normal distribution function $$\Phi$$ at the standardized returns, pairing the i-th smallest with the i-th largest so that both tails count:

$$
A^{2} = -n - \frac{\sum_{i=1}^{n} (2 \cdot i - 1) \cdot \left(\ln\left(\Phi(z_{i})\right) + \ln\left(1 - \Phi(z_{n+1-i})\right)\right)}{n}
$$

As the mean and the standard deviation are estimated from the same returns, D'Agostino and Stephens (1986) adjust the statistic for the sample size n:

$$
A_{\text{adj}} = A^{2} \cdot \left(1 + \frac{0.75}{n} + \frac{2.25}{n^{2}}\right)
$$

They give the p-value of the adjusted statistic in four pieces by its size; the piece for an adjusted statistic of at least 0.6 is:

$$
\text{P Value} = \exp\left(1.2937 - 5.709 \cdot A_{\text{adj}} + 0.0186 \cdot A_{\text{adj}}^{2}\right) \quad \text{if } A_{\text{adj}} \geq 0.6
$$

A large statistic, with a p-value below the significance level, rejects normality. Its weight on the tails makes it react to fat tails, so a few extreme returns can decide it.

The Lilliefors Test (Lilliefors, 1967) is the Kolmogorov-Smirnov test for normality when the mean and the variance are estimated from the sample. The Kolmogorov-Smirnov test assumes a fully specified distribution; with estimated parameters the fitted normal lies closer to the data than the true one, its critical values are far too large and it rarely rejects. Lilliefors tabulated the distribution of the statistic for this case by simulation.

The formula for the Lilliefors Test standardizes the sorted returns $$y_{1}$$ to $$y_{n}$$ with the mean of the returns r and their sample standard deviation s (with $$n - 1$$ in the denominator):

$$
z_{i} = \frac{y_{i} - \operatorname{mean}\left(r\right)}{s}
$$

The statistic D is the largest gap between the empirical distribution function, which steps from $$\frac{i - 1}{n}$$ to $$\frac{i}{n}$$ at the i-th smallest return, and the normal distribution function $$\Phi$$:

$$
D = \max\left(\max\left(\frac{i}{n} - \Phi(z_{i})\right), \max\left(\Phi(z_{i}) - \frac{i - 1}{n}\right)\right)
$$

A large D, with a p-value below the significance level, rejects normality. The p-value comes from the approximation of Dallal and Wilkinson (1986) where that is at most 0.10 and from simulated normal samples otherwise. The largest gap tends to lie in the middle of the distribution, so the test gives fat tails no extra weight.

The D'Agostino-Pearson Test (D'Agostino and Pearson, 1973) combines the skewness and the kurtosis of the returns into one omnibus statistic. Like the Jarque-Bera test it asks whether the returns are as symmetric and as thin-tailed as a normal sample, but it first transforms each moment into a standard normal variable, so it stays valid in small samples where the chi-squared approximation of the Jarque-Bera test does not.

The formula for the D'Agostino-Pearson Test starts from the sample skewness $$\sqrt{b_{1}}$$ and the sample kurtosis $$b_{2}$$, with $$m_{k}$$ the k-th central moment of the returns (with n in the denominator):

$$
\sqrt{b_{1}} = \frac{m_{3}}{m_{2}^{3/2}}
$$

$$
b_{2} = \frac{m_{4}}{m_{2}^{2}}
$$

Each moment is then turned into a standard normal variable under normality: the skewness into $$Z_{1}$$ by the transformation of D'Agostino (1970) and the kurtosis into $$Z_{2}$$ by that of Anscombe and Glynn (1983). The statistic $$K^{2}$$ sums their squares:

$$
K^{2} = Z_{1}^{2} + Z_{2}^{2}
$$

Under normality $$K^{2}$$ is chi-squared with 2 degrees of freedom. A large $$K^{2}$$, with a p-value below the significance level, rejects normality, and $$Z_{1}$$ and $$Z_{2}$$ show whether the skewness or the tails cause it. A distribution with the skewness and kurtosis of the normal but another shape passes the test.

**Also known as:**

- Shapiro-Wilk Test: Shapiro-Wilk W test, SW test
- Anderson-Darling Test: AD test, Anderson-Darling A-squared test
- Lilliefors Test: Kolmogorov-Smirnov normality test, KS normality test
- D'Agostino-Pearson Test: D'Agostino K-squared test, omnibus normality test

**References:**

- paper | Shapiro-Wilk Test: Shapiro, S.S. and Wilk, M.B. (1965). "An Analysis of Variance Test for Normality (Complete Samples)." Biometrika, 52(3/4), 591-611.
- paper | Shapiro-Wilk Test: Royston, P. (1992). "Approximating the Shapiro-Wilk W-test for non-normality." Statistics and Computing, 2(3), 117-119.
- paper | Shapiro-Wilk Test: Royston, P. (1995). "Remark AS R94: A Remark on Algorithm AS 181: The W-test for Normality." Journal of the Royal Statistical Society, Series C (Applied Statistics), 44(4), 547-551.
- paper | Anderson-Darling Test: Anderson, T.W. and Darling, D.A. (1952). "Asymptotic Theory of Certain 'Goodness of Fit' Criteria Based on Stochastic Processes." Annals of Mathematical Statistics, 23(2), 193-212.
- paper | Anderson-Darling Test: Anderson, T.W. and Darling, D.A. (1954). "A Test of Goodness of Fit." Journal of the American Statistical Association, 49(268), 765-769.
- paper | Anderson-Darling Test: D'Agostino, R.B. and Stephens, M.A. (1986). "Goodness-of-Fit Techniques." Marcel Dekker, New York.
- paper | Lilliefors Test: Lilliefors, H.W. (1967). "On the Kolmogorov-Smirnov Test for Normality with Mean and Variance Unknown." Journal of the American Statistical Association, 62(318), 399-402.
- paper | Lilliefors Test: Dallal, G.E. and Wilkinson, L. (1986). "An Analytic Approximation to the Distribution of Lilliefors's Test Statistic for Normality." The American Statistician, 40(4), 294-296.
- paper | D'Agostino-Pearson Test: D'Agostino, R.B. and Pearson, E.S. (1973). "Tests for Departure from Normality. Empirical Results for the Distributions of b₂ and √b₁." Biometrika, 60(3), 613-622.
- paper | D'Agostino-Pearson Test: D'Agostino, R.B. (1970). "Transformation to Normality of the Null Distribution of g1." Biometrika, 57(3), 679-681.
- paper | D'Agostino-Pearson Test: Anscombe, F.J. and Glynn, W.J. (1983). "Distribution of the Kurtosis Statistic b₂ for Normal Samples." Biometrika, 70(1), 227-234.
- library | Referenced against scipy's [shapiro](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.shapiro.html){:target="_blank"} (Shapiro-Wilk Test)
- library | Referenced against statsmodels' [normal_ad](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.normal_ad.html){:target="_blank"} (Anderson-Darling Test)
- library | Referenced against scipy's [anderson](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.anderson.html){:target="_blank"} (Anderson-Darling Test)
- library | Referenced against statsmodels' [lilliefors](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.lilliefors.html){:target="_blank"} (Lilliefors Test)
- library | Referenced against scipy's [normaltest](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.normaltest.html){:target="_blank"} (D'Agostino-Pearson Test)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the test within the specified period or for
the entire period. Thus whether to look at the test within a specific year (if period = 'yearly')
or look at the entirety of all years. Defaults to False. Note that this requires intraday data
when period = 'daily', since a single day only nests observations when intraday data was fetched.
- <u>method (str, optional):</u> The test. Options are: "shapiro_wilk" (Shapiro-Wilk Test),
"anderson_darling" (Anderson-Darling Test), "lilliefors" (Lilliefors Test),
"dagostino_pearson" (D'Agostino-Pearson Test). Defaults to "shapiro_wilk".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The statistic of the test and its p-value per asset, and for the
D'Agostino-Pearson test the skewness and kurtosis z-scores.

**Notes:**

- Each asset is tested on its own returns. The Shapiro-Wilk p-value is Royston's
approximation, which he validated up to 5,000 observations; the Lilliefors p-values above
0.10 are simulated with a fixed seed, so they repeat exactly but carry a simulation error
of about 0.005.
- The Jarque-Bera test is `get_jarque_bera_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "BTCUSD", "TLT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_normality_test(period="monthly", method="anderson_darling")
```

Which returns:

|                            |   ^GSPC |   BTCUSD |    TLT |
|:---------------------------|--------:|---------:|-------:|
| Anderson-Darling Statistic |  0.6091 |   0.5914 | 0.2218 |
| P-Value                    |  0.1083 |   0.1174 | 0.8223 |

---

## get_runs_test
Calculate the Wald-Wolfowitz runs test of every asset's returns: whether returns above and below their mean (or median, or zero) follow each other at random.

The runs test of Wald and Wolfowitz asks whether returns above and below a cutoff, such as their mean, their median or zero, follow each other at random: the null hypothesis is that their order is random, the alternative that it is not. A run is a stretch of consecutive returns on the same side of the cutoff. Unlike the Ljung-Box test, the runs test only looks at the side of each return, not its size, so a few large returns do not drive it.

The test compares the number of runs with the number a random order of the same returns is expected to give.

The formula for the runs test is as follows:

$$
n = n_{1} + n_{2}
$$

$$
\mathbb{E}\left[R\right] = \frac{2 \cdot n_{1} \cdot n_{2}}{n} + 1
$$

$$
\operatorname{var}\left(R\right) = \frac{2 \cdot n_{1} \cdot n_{2} \cdot (2 \cdot n_{1} \cdot n_{2} - n)}{n^{2} \cdot (n - 1)}
$$

$$
Z = \frac{R - \mathbb{E}\left[R\right]}{\sqrt{\operatorname{var}\left(R\right)}}
$$

$$
\text{P Value} = 2 \cdot \left(1 - \Phi\left(\left\lvert Z\right\rvert\right)\right)
$$

Where $$n_{1}$$ and $$n_{2}$$ are the numbers of returns above and below the cutoff (returns equal to it are left out) and R is the number of runs. Z is standard normal under the null hypothesis, with $$\Phi$$ its distribution function.

Fewer runs than expected (a negative Z) mean that returns stay on one side for a while (momentum, trends), more runs (a positive Z) that they alternate (mean reversion). A p-value below the chosen significance level rejects a random order.

**Also known as:** Wald-Wolfowitz test, runs test for randomness, sign runs test.

**References:**

- paper | Wald, A. and Wolfowitz, J. (1940). "On a Test Whether Two Samples are from the Same Population." The Annals of Mathematical Statistics, 11(2), 147-162.
- library | Referenced against statsmodels' [runstest_1samp](https://www.statsmodels.org/stable/generated/statsmodels.sandbox.stats.runs.runstest_1samp.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the test within the specified period or for
the entire period. Thus whether to look at the test within a specific year (if period = 'yearly')
or look at the entirety of all years. Defaults to False. Note that this requires intraday data
when period = 'daily', since a single day only nests observations when intraday data was fetched.
- <u>cutoff (str, optional):</u> The value that splits the returns. Options are: "mean" (the
mean return), "median" (the median return), "zero" (up and down moves). Defaults to
"mean".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The runs, the expected runs, the Z-statistic, its p-value and the returns
above and below the cutoff per asset.

**Notes:**

- The statistic has no continuity correction, as R's tseries runs.test; statsmodels
applies one below 50 observations by default.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "BTCUSD", "TLT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_runs_test(cutoff="zero")
```

Which returns:

|                    |    ^GSPC |   BTCUSD |     TLT |
|:-------------------|---------:|---------:|--------:|
| Runs               | 632      | 974      | 647     |
| Expected Runs      | 624.325  | 913.487  | 626.324 |
| Z-Statistic        |   0.4362 |   2.8338 |   1.17  |
| P-Value            |   0.6627 |   0.0046 |   0.242 |
| Observations Above | 675      | 909      | 615     |
| Observations Below | 579      | 916      | 636     |

---

## get_bds_test
Calculate the BDS test of every asset's returns: whether they are independent and identically distributed, against any kind of dependence, linear or nonlinear.

The BDS test of Brock, Dechert, Scheinkman and LeBaron asks whether returns are independent and identically distributed: the null hypothesis is that they are, the alternative is any kind of dependence, linear or nonlinear. Tests of autocorrelation only see linear dependence, and returns with no autocorrelation can still fail this test through volatility clustering, which makes calm and turbulent stretches resemble each other.

The test counts how often two stretches of m consecutive returns are close to each other and compares that with what independent returns would give.

The formula for the BDS test is as follows:

$$
C_{m} = \frac{2}{n_{m} \cdot (n_{m} - 1)} \cdot \sum \left(\prod_{j=0}^{m - 1} I_{s+j,t+j}\right)
$$

$$
K = \frac{\sum_{t=1}^{n} \left(c_{t}^{2} - c_{t}\right)}{n \cdot (n - 1) \cdot (n - 2)}
$$

$$
\sigma_{m}^{2} = 4 \cdot \left(K^{m} + 2 \cdot \sum_{j=1}^{m - 1} K^{m - j} \cdot C^{2 \cdot j} + (m - 1)^{2} \cdot C^{2 \cdot m} - m^{2} \cdot K \cdot C^{2 \cdot m - 2}\right)
$$

$$
W = \frac{\sqrt{n_{m}} \cdot \left(C_{m} - C_{1,m}^{m}\right)}{\sigma_{m}}
$$

$$
\text{P Value} = 2 \cdot \left(1 - \Phi\left(\left\lvert W\right\rvert\right)\right)
$$

Where r are the n returns and m is the embedding dimension, with $$n_{m} = n - m + 1$$ stretches of m returns. $$I_{s,t}$$ is 1 when $$\left\lvert r_{s} - r_{t}\right\rvert < \epsilon$$ and 0 otherwise, so it marks two returns closer than the distance $$\epsilon$$, which is 1.5 times their standard deviation (with $$n - 1$$ in the denominator), the middle of the 0.5 to 2 BDS recommend. The sum of $$C_{m}$$ runs over all pairs $$s < t$$, and $$c_{t}$$ is the number of returns within $$\epsilon$$ of $$r_{t}$$, the sum of $$I_{s,t}$$ over every s other than t. $$C_{1,m}$$ is $$C_{m}$$ for single returns ($$m = 1$$) over the last $$n_{m}$$ returns and C is $$C_{1}$$ over all n returns. W is standard normal under independence, with $$\Phi$$ its distribution function.

A large W (low p-value) rejects independence. Applied to the standardized residuals of a GARCH model, a pass means the model captured the dependence.

**Also known as:** Brock-Dechert-Scheinkman test, BDS independence test.

**References:**

- paper | Brock, W.A., Dechert, W.D., Scheinkman, J.A. and LeBaron, B. (1996). "A Test for Independence Based on the Correlation Dimension." Econometric Reviews, 15(3), 197-235.
- paper | Kanzler, L. (1999). "Very Fast and Correctly Sized Estimation of the BDS Statistic." Working paper, University of Oxford.
- library | Referenced against statsmodels' [bds](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.bds.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the test within the specified period or for
the entire period. Thus whether to look at the test within a specific year (if period = 'yearly')
or look at the entirety of all years. Defaults to False. Note that this requires intraday data
when period = 'daily', since a single day only nests observations when intraday data was fetched.
- <u>dimension (int, optional):</u> The embedding dimension m, the length of the stretches
compared, at least 2. Defaults to 2.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The BDS statistic, its p-value, the correlation integrals of dimension m
and 1 and ε per asset.

**Notes:**

- The test compares every pair of returns, so its memory and time grow with the square of
the number of returns: ten years of daily returns make about 3 million pairs.
- `independence_model.get_bds_test` takes another distance ε.
- The normal approximation needs a few hundred observations; with fewer, the test rejects
too often.
- m is the dimension (2 by default).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "BTCUSD", "TLT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_bds_test(dimension=3)
```

Which returns:

|                                    |   ^GSPC |   BTCUSD |    TLT |
|:-----------------------------------|--------:|---------:|-------:|
| BDS Statistic                      |  7.7837 |   5.9472 | 5.1111 |
| P-Value                            |  0      |   0      | 0      |
| Correlation Integral               |  0.4695 |   0.4688 | 0.3911 |
| Correlation Integral (Dimension 1) |  0.7604 |   0.7646 | 0.7211 |
| Epsilon                            |  0.016  |   0.0462 | 0.0152 |

---

## get_ljung_box_test
Calculate the Ljung-Box test: whether every asset's returns are autocorrelated up to a number of lags, the Box-Pierce test it refines, or their weighted versions of Fisher and Gallagher (2012).

The Ljung-Box Test (Ljung and Box, 1978) is a portmanteau test: it asks whether a series is autocorrelated at any of the first h lags at once. The null hypothesis is that every autocorrelation up to lag h is zero, the alternative that at least one is not. Testing the lags one by one would find a significant one by chance among many; a portmanteau test sums the squared autocorrelations into one statistic instead. Such a test serves both as a test of predictability (whether past returns say anything about the next one, as they would not for a random walk) and as a check of a fitted model, whose residuals should no longer be autocorrelated. A p-value below the chosen significance level (such as 0.05) rejects the absence of autocorrelation; a higher p-value means no autocorrelation is found up to that lag.

The Ljung-Box Test refines the Box-Pierce Test, whose statistic is too small in short samples, so that it rejects too rarely: scaling each lag brings the distribution of the statistic close to its chi-squared limit in moderate samples.

The formula for the Ljung-Box Test starts from the sample autocorrelation $$\rho_{k}$$ of the n returns $$r_{t}$$ at lag k, the covariance of each return with the one k periods earlier divided by the variance:

$$
\rho_{k} = \frac{\sum_{t=k + 1}^{n} \left(r_{t} - \operatorname{mean}\left(r\right)\right) \cdot \left(r_{t-k} - \operatorname{mean}\left(r\right)\right)}{\sum_{t=1}^{n} \left(r_{t} - \operatorname{mean}\left(r\right)\right)^{2}}
$$

The statistic Q sums the squared autocorrelations up to lag h, each scaled by $$\frac{n + 2}{n - k}$$:

$$
Q = n \cdot (n + 2) \cdot \sum_{k=1}^{h} \frac{\rho_{k}^{2}}{n - k}
$$

$$
p_{Q} = 1 - \text{ChiSquaredCDF}(Q, h)
$$

Under the null hypothesis Q is chi-squared with h degrees of freedom, which gives its p-value $$p_{Q}$$. The weighted version of Fisher and Gallagher (2012) gives lag k the weight $$\frac{h - k + 1}{h}$$, so the first lags count most and a test over many lags is not diluted by the later ones:

$$
Q_{W} = n \cdot (n + 2) \cdot \sum_{k=1}^{h} \frac{\left(\frac{h - k + 1}{h}\right) \cdot \rho_{k}^{2}}{n - k}
$$

$$
p_{W} = 1 - \text{GammaCDF}(Q_{W}, \text{Shape}, \text{Scale})
$$

$$
\text{Shape} = \frac{3 \cdot (h + 1)^{2} \cdot h}{4 \cdot \left(2 \cdot h^{2} + 3 \cdot h + 1\right)}
$$

$$
\text{Scale} = \frac{2 \cdot \left(2 \cdot h^{2} + 3 \cdot h + 1\right)}{3 \cdot h \cdot (h + 1)}
$$

Where $$p_{W}$$ is the p-value of $$Q_{W}$$ from the Gamma distribution, whose Shape and Scale give it the mean and the variance of $$Q_{W}$$.

A large Q, with a p-value below the significance level, means the returns are autocorrelated. The result depends on h: a few lags miss a slow pattern and many lags dilute a short one, which the weighted version counters. The test only sees linear dependence: returns without autocorrelation can still cluster in volatility, which shows in the test on squared returns or the ARCH LM test.

The Box-Pierce Test (Box and Pierce, 1970) is the original portmanteau test, introduced to check the residuals of ARIMA models: if the model has captured the dependence, the residual autocorrelations are small and their squared sum behaves like a chi-squared variable.

The formula for the Box-Pierce Test starts from the sample autocorrelation $$\rho_{k}$$ of the n returns $$r_{t}$$ at lag k, the covariance of each return with the one k periods earlier divided by the variance:

$$
\rho_{k} = \frac{\sum_{t=k + 1}^{n} \left(r_{t} - \operatorname{mean}\left(r\right)\right) \cdot \left(r_{t-k} - \operatorname{mean}\left(r\right)\right)}{\sum_{t=1}^{n} \left(r_{t} - \operatorname{mean}\left(r\right)\right)^{2}}
$$

The statistic $$Q_{\text{BP}}$$ is n times the sum of the squared autocorrelations up to lag h:

$$
Q_{\text{BP}} = n \cdot \sum_{k=1}^{h} \rho_{k}^{2}
$$

$$
p_{\text{BP}} = 1 - \text{ChiSquaredCDF}(Q_{\text{BP}}, h)
$$

Under the null hypothesis $$Q_{\text{BP}}$$ is chi-squared with h degrees of freedom, which gives its p-value $$p_{\text{BP}}$$. The weighted version of Fisher and Gallagher (2012) gives lag k the weight $$\frac{h - k + 1}{h}$$, so the first lags count most:

$$
Q_{\text{BP},W} = n \cdot \sum_{k=1}^{h} \left(\frac{h - k + 1}{h}\right) \cdot \rho_{k}^{2}
$$

$$
p_{\text{BP},W} = 1 - \text{GammaCDF}(Q_{\text{BP},W}, \text{Shape}, \text{Scale})
$$

$$
\text{Shape} = \frac{3 \cdot (h + 1)^{2} \cdot h}{4 \cdot \left(2 \cdot h^{2} + 3 \cdot h + 1\right)}
$$

$$
\text{Scale} = \frac{2 \cdot \left(2 \cdot h^{2} + 3 \cdot h + 1\right)}{3 \cdot h \cdot (h + 1)}
$$

Where $$p_{\text{BP},W}$$ is the p-value of $$Q_{\text{BP},W}$$ from the Gamma distribution, whose Shape and Scale give it the mean and the variance of $$Q_{\text{BP},W}$$.

A large $$Q_{\text{BP}}$$, with a p-value below the significance level, means the returns are autocorrelated. In short samples the statistic is smaller than its chi-squared distribution assumes, so the test rejects too rarely; the Ljung-Box Test corrects that and gives nearly the same value in long samples.

**Also known as:**

- Ljung-Box Test: Ljung-Box Q test, LB test, Q statistic, portmanteau test, weighted Ljung-Box test
- Box-Pierce Test: Box-Pierce Q test, weighted Box-Pierce test

**References:**

- paper | Ljung-Box Test: Ljung, G.M., & Box, G.E.P. (1978). "On a Measure of Lack of Fit in Time Series Models." Biometrika, 65(2), 297-303.
- paper | Box-Pierce Test: Box, G.E.P. and Pierce, D.A. (1970). "Distribution of Residual Autocorrelations in Autoregressive-Integrated Moving Average Time Series Models." Journal of the American Statistical Association, 65(332), 1509-1526.
- paper | Ljung-Box Test, Box-Pierce Test: Fisher, T.J. and Gallagher, C.M. (2012). "New Weighted Portmanteau Statistics for Time Series Goodness of Fit Testing." Journal of the American Statistical Association, 107(498), 777-787.
- library | Referenced against statsmodels' [acorr_ljungbox](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.acorr_ljungbox.html){:target="_blank"} (Ljung-Box Test, Box-Pierce Test)
- library | Referenced against rugarch (R)'s [Weighted.Box.test](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L1056){:target="_blank"} (Ljung-Box Test)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the test within the specified period or for
the entire period. Thus whether to look at the test within a specific year (if period = 'yearly')
or look at the entirety of all years. Defaults to False. Note that this requires intraday data
when period = 'daily', since a single day only nests observations when intraday data was fetched.
- <u>lags (int, optional):</u> The number of lags to test for autocorrelation up to. Defaults to 10.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>weighted (bool, optional):</u> Whether to calculate the weighted test of Fisher and
Gallagher (2012). Defaults to False.
- <u>method (str, optional):</u> The statistic. Options are: "ljung_box" (Ljung-Box Test),
"box_pierce" (Box-Pierce Test). Defaults to "ljung_box".

**Returns:**

pd.DataFrame: The Ljung-Box or Box-Pierce statistic (weighted or not) and its p-value
per asset.

**Notes:**

- The weighted Ljung-Box test is the one R's rugarch reports for a fitted GARCH model, and h is
`lags` (10 by default). The degrees of freedom are not reduced for estimated parameters, as the
test runs on the returns rather than on the residuals of a fitted model.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["WMT", "COST", "TGT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_ljung_box_test()
```

Which returns:

|                     |     WMT |    COST |     TGT |
|:--------------------|--------:|--------:|--------:|
| Ljung-Box Statistic | 12.9146 | 10.9639 | 12.0004 |
| P-Value             |  0.2285 |  0.3603 |  0.285  |

---

## get_variance_ratio_test
Calculate the Lo-MacKinlay Variance Ratio test: whether every asset's returns follow a random walk, or trend (momentum) or mean-revert over several periods, or its multiple-horizon (Chow-Denning) and rank and sign (Wright) versions.

A variance ratio test asks whether prices follow a random walk: if returns are uncorrelated, the variance of returns over q periods is q times the variance of single-period returns, and their ratio is 1. The null hypothesis is that random walk, the alternative that returns are autocorrelated over the horizon. A ratio above 1 means that moves tend to continue (momentum, trending), a ratio below 1 that they tend to reverse (mean reversion). The ratio sums up the autocorrelations of all lags up to q in one number, which makes it more powerful against slow, persistent patterns than a test of a single autocorrelation. A p-value below the chosen significance level (such as 0.05) rejects the random walk; a higher p-value means the returns are consistent with it at that horizon.

The Lo-MacKinlay Variance Ratio Test (Lo and MacKinlay, 1988) compares the variance of overlapping q-period returns with q times the variance of single-period returns. Lo and MacKinlay use overlapping sums, which keep more observations than adding up non-overlapping blocks, and give a statistic that stays valid when volatility changes over time, where earlier tests of the random walk assumed a constant variance.

The formula for the Lo-MacKinlay Variance Ratio Test starts from the variance of the n single-period returns $$r_{t}$$ around their mean $$\mu$$:

$$
\sigma_{1}^{2} = \frac{\sum_{t=1}^{n} (r_{t} - \mu)^{2}}{n - 1}
$$

It then takes the variance of the overlapping q-period returns, the sums of q consecutive returns, around q times the mean, with the unbiased divisor m of Lo and MacKinlay:

$$
\sigma_{q}^{2} = \frac{\sum_{t=q}^{n} \left(\sum_{j=0}^{q - 1} r_{t-j} - q \cdot \mu\right)^{2}}{m}
$$

$$
m = q \cdot (n - q + 1) \cdot \left(1 - \frac{q}{n}\right)
$$

The variance ratio divides the two:

$$
\text{VR}(q) = \frac{\sigma_{q}^{2}}{\sigma_{1}^{2}}
$$

Under a constant volatility the statistic $$z(q)$$ divides the distance of the ratio from 1 by its asymptotic standard deviation $$\sqrt{\phi(q)}$$:

$$
z(q) = \frac{\text{VR}(q) - 1}{\sqrt{\phi(q)}}
$$

$$
\phi(q) = \frac{2 \cdot (2 \cdot q - 1) \cdot (q - 1)}{3 \cdot q \cdot n}
$$

The heteroskedasticity-robust statistic z*(q), written $$z_{\text{het}}(q)$$, estimates the variance of each autocorrelation at the lags k below q from the products of squared deviations, $$\delta(k)$$, and weighs them into $$\theta(q)$$, so that it stays valid when volatility clusters:

$$
\delta(k) = \frac{n \cdot \sum_{t=k + 1}^{n} (r_{t} - \mu)^{2} \cdot (r_{t-k} - \mu)^{2}}{\left(\sum_{t=1}^{n} (r_{t} - \mu)^{2}\right)^{2}}
$$

$$
\theta(q) = \sum_{k=1}^{q - 1} 4 \cdot \left(1 - \frac{k}{q}\right)^{2} \cdot \delta(k)
$$

$$
z_{\text{het}}(q) = \frac{\sqrt{n} \cdot (\text{VR}(q) - 1)}{\sqrt{\theta(q)}}
$$

Both statistics are standard normal under the null hypothesis, and each p-value is two-sided, with $$\Phi$$ the standard normal distribution function and z either statistic:

$$
\text{P Value} = 2 \cdot \left(1 - \Phi\left(\left\lvert z\right\rvert\right)\right)
$$

A ratio above 1 with a p-value below the significance level points to momentum, a ratio below 1 to mean reversion. When returns cluster in volatility, $$z(q)$$ rejects the random walk too often; the robust z*(q) is the safer reading for returns. The answer depends on q: returns can be close to a random walk at one horizon and not at another.

The Chow-Denning Test (Chow and Denning, 1993) tests the variance ratios of several horizons at once. Running the Lo-MacKinlay Variance Ratio Test at many horizons and keeping the most significant one overstates the evidence, as one of many tests rejects by chance. The Chow-Denning Test controls for that search: its null hypothesis is that the variance ratio is 1 at every horizon, its alternative that it differs from 1 at one or more of them.

The formula for the Chow-Denning Test takes the heteroskedasticity-robust Lo-MacKinlay statistic $$z_{\text{het}}(q)$$ at the horizons q of 2, 4, 8 and 16 periods, where $$z_{\text{het}}(q)$$ is the distance from 1 of the ratio of the variance of q-period returns to q times the variance of single-period returns, divided by its heteroskedasticity-robust standard deviation. The statistic CD is the largest in absolute value:

$$
\text{CD} = \max\left(\left\lvert z_{\text{het}}(2)\right\rvert, \left\lvert z_{\text{het}}(4)\right\rvert, \left\lvert z_{\text{het}}(8)\right\rvert, \left\lvert z_{\text{het}}(16)\right\rvert\right)
$$

Its p-value comes from the studentized maximum modulus distribution of Chow and Denning (1993) over the four horizons. The horizons overlap, so their statistics are correlated: the correlation comes from the same autocorrelations of the squared deviations that make up the robust statistics (Lo and MacKinlay, 1988). The p-value is one minus the probability that all four statistics lie within plus or minus CD, computed exactly for the multivariate normal distribution with that correlation.

A p-value below the significance level rejects the random walk at one or more of the horizons; the horizon with the largest statistic shows where, and the sign of its variance ratio whether it is momentum or mean reversion.

The Wright Rank Test (R1) of Wright (2000) is the variance ratio test on the ranks of the returns instead of the returns themselves. The Lo-MacKinlay Variance Ratio Test relies on a normal approximation that can be poor in small samples and with fat tails. Under independence every ordering of the ranks is equally likely, so the distribution of the statistic is known exactly in any sample, and a few extreme returns cannot dominate it.

The formula for the Wright Rank Test first replaces each of the n returns $$r_{t}$$ by its rank among them, $$\text{Rank}(r_{t})$$, from 1 for the smallest to n for the largest, and standardizes the ranks to a mean of 0 and a variance of 1:

$$
x_{t} = \frac{\text{Rank}(r_{t}) - \frac{n + 1}{2}}{\sqrt{\frac{(n - 1) \cdot (n + 1)}{12}}}
$$

The statistic $$R_{1}$$ is the variance ratio of these standardized ranks: the variance of the sums of q consecutive values over q times the variance of a single value, minus 1 and divided by its standard deviation $$\sqrt{\phi(q)}$$:

$$
R_{1} = \frac{\frac{\frac{\sum_{t=q}^{n} \sum_{j=0}^{q - 1} x_{t-j}^{2}}{m}}{\frac{\sum_{t=1}^{n} x_{t}^{2}}{n - 1}} - 1}{\sqrt{\phi(q)}}
$$

$$
m = q \cdot (n - q + 1) \cdot \left(1 - \frac{q}{n}\right)
$$

$$
\phi(q) = \frac{2 \cdot (2 \cdot q - 1) \cdot (q - 1)}{3 \cdot q \cdot n}
$$

The variance ratio of the ranks is $$1 + R_{1} \cdot \sqrt{\phi(q)}$$. The p-value is two-sided and comes from the exact distribution of $$R_{1}$$ under independence, simulated by ordering the ranks at random. A positive statistic with a p-value below the significance level points to momentum, a negative one to mean reversion. The ranks keep the order of the returns but not their size, so the test is exact only for independent returns with a constant distribution: volatility clustering on its own can lead it to reject.

The Wright Rank Score Test (R2) of Wright (2000) is the variance ratio test on the normal scores of the ranks of the returns: each rank is mapped to the normal quantile at its position. Like the Wright Rank Test it has an exact distribution in any sample and is robust to extreme returns, and the normal scores make it close to the Lo-MacKinlay Variance Ratio Test in power when returns are close to normal.

The formula for the Wright Rank Score Test first replaces each of the n returns $$r_{t}$$ by its rank among them, $$\text{Rank}(r_{t})$$, from 1 for the smallest to n for the largest, and maps it to the standard normal quantile at that position, with InverseNormal the inverse of the standard normal distribution function:

$$
x_{t} = \text{InverseNormal}\left(\frac{\text{Rank}(r_{t})}{n + 1}\right)
$$

The statistic $$R_{2}$$ is the variance ratio of these scores: the variance of the sums of q consecutive values over q times the variance of a single value, minus 1 and divided by its standard deviation $$\sqrt{\phi(q)}$$:

$$
R_{2} = \frac{\frac{\frac{\sum_{t=q}^{n} \sum_{j=0}^{q - 1} x_{t-j}^{2}}{m}}{\frac{\sum_{t=1}^{n} x_{t}^{2}}{n - 1}} - 1}{\sqrt{\phi(q)}}
$$

$$
m = q \cdot (n - q + 1) \cdot \left(1 - \frac{q}{n}\right)
$$

$$
\phi(q) = \frac{2 \cdot (2 \cdot q - 1) \cdot (q - 1)}{3 \cdot q \cdot n}
$$

The variance ratio of the scores is $$1 + R_{2} \cdot \sqrt{\phi(q)}$$. The p-value is two-sided and comes from the exact distribution of $$R_{2}$$ under independence, simulated by ordering the scores at random. A positive statistic with a p-value below the significance level points to momentum, a negative one to mean reversion. Like the Wright Rank Test, it assumes independent returns with a constant distribution, so volatility clustering on its own can lead it to reject.

The Wright Sign Test (S1) of Wright (2000) is the variance ratio test on the signs of the returns. A sign is +1 or -1 whatever the size of the return, so the test is exact in any sample and, unlike the rank tests, stays valid when volatility clusters: it only needs returns that are as likely to rise as to fall, whatever their past.

The formula for the Wright Sign Test first replaces each return $$r_{t}$$ by its sign:

$$
s_{t} = \operatorname{sign}\left(r_{t} - m_{r}\right)
$$

Where $$m_{r}$$ is the median of the returns; a return equal to the median counts as -1.

The statistic $$S_{1}$$ is the variance ratio of the signs over the n periods: the variance of the sums of q consecutive signs over q times the variance of a single sign, minus 1 and divided by its standard deviation $$\sqrt{\phi(q)}$$:

$$
S_{1} = \frac{\frac{\frac{\sum_{t=q}^{n} \sum_{j=0}^{q - 1} s_{t-j}^{2}}{m}}{\frac{\sum_{t=1}^{n} s_{t}^{2}}{n - 1}} - 1}{\sqrt{\phi(q)}}
$$

$$
m = q \cdot (n - q + 1) \cdot \left(1 - \frac{q}{n}\right),\;\; \text{with the signs centred on their mean}
$$

$$
\phi(q) = \frac{2 \cdot (2 \cdot q - 1) \cdot (q - 1)}{3 \cdot q \cdot n}
$$

The variance ratio of the signs is $$1 + S_{1} \cdot \sqrt{\phi(q)}$$. The p-value is two-sided and comes from the exact distribution of $$S_{1}$$ when every sign is +1 or -1 with equal probability, simulated with random signs. A positive statistic with a p-value below the significance level means rises follow rises and falls follow falls more often than chance. The signs ignore the size of the returns, which costs power. Measuring them against the median keeps a drift from making rises more likely than falls.

**Also known as:**

- Lo-MacKinlay Variance Ratio Test: VR test, Lo-MacKinlay test
- Chow-Denning Test: Chow-Denning multiple variance ratio test, multiple variance ratio test, CD test
- Wright Rank Test: R1 test, Wright's rank test, rank variance ratio test
- Wright Rank Score Test: R2 test, Wright's rank score test
- Wright Sign Test: S1 test, Wright's sign test, sign variance ratio test

**References:**

- paper | Lo-MacKinlay Variance Ratio Test, Chow-Denning Test: Lo, A.W., & MacKinlay, A.C. (1988). "Stock Market Prices Do Not Follow Random Walks: Evidence from a Simple Specification Test." Review of Financial Studies, 1(1), 41-66.
- paper | Chow-Denning Test: Chow, K.V. and Denning, K.C. (1993). "A Simple Multiple Variance Ratio Test." Journal of Econometrics, 58(3), 385-401.
- paper | Wright Rank Test, Wright Rank Score Test, Wright Sign Test: Wright, J.H. (2000). "Alternative Variance-Ratio Tests Using Ranks and Signs." Journal of Business & Economic Statistics, 18(1), 1-9.
- library | Referenced against arch's [VarianceRatio](https://bashtage.github.io/arch/unitroot/generated/arch.unitroot.VarianceRatio.html){:target="_blank"} (Lo-MacKinlay Variance Ratio Test)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the test within the specified period or for
the entire period. Thus whether to look at the test within a specific year (if period = 'yearly')
or look at the entirety of all years. Defaults to False. Note that this requires intraday data
when period = 'daily', since a single day only nests observations when intraday data was fetched.
- <u>q (int, optional):</u> The number of periods to sum returns over (not used by the
Chow-Denning test). Defaults to 2.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>method (str, optional):</u> The test. Options are: "lo_mackinlay" (Lo-MacKinlay Variance Ratio
Test), "chow_denning" (Chow-Denning Test, the horizons 2, 4, 8 and 16 at once), "wright_rank"
(Wright Rank Test, R1), "wright_rank_score" (Wright Rank Score Test, R2), "wright_sign" (Wright
Sign Test, S1). Defaults to "lo_mackinlay".

**Returns:**

pd.DataFrame: The Variance Ratio, the homoskedastic test statistic and its p-value,
and the heteroskedasticity-robust test statistic and its p-value per asset; the
Chow-Denning statistic, its p-value and the horizon behind it; or Wright's variance
ratio, statistic and p-value.

**Notes:**

- q is `q` (2 by default); the Chow-Denning Test always uses the horizons 2, 4, 8 and 16.
- The p-values of the Wright tests are simulated with 2,000 random orderings of the ranks (or random
signs) with a fixed seed, so they repeat exactly.
- `get_arch_lm_test` shows whether a series has the volatility clustering under which the
homoskedastic statistic rejects too often.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XLE", "XLF", "XLK"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_variance_ratio_test()
```

Which returns:

|                                 |    XLE |    XLF |     XLK |
|:--------------------------------|-------:|-------:|--------:|
| Variance Ratio                  | 1.0251 | 1.0249 |  0.961  |
| Variance Ratio Statistic        | 0.8888 | 0.8803 | -1.3798 |
| P-Value                         | 0.3741 | 0.3787 |  0.1677 |
| Robust Variance Ratio Statistic | 0.6243 | 0.6249 | -0.9691 |
| Robust P-Value                  | 0.5325 | 0.532  |  0.3325 |

---

## get_cusum_test
Calculate a CUSUM test: whether the mean of every asset's returns stayed stable over time or broke at some point.

A CUSUM test asks whether a series stayed stable over time: the null hypothesis is that its mean (or its variance) did not change over the sample, the alternative that it changed at some date that is not known in advance. A test at a given date, such as the Chow test, needs that date; a CUSUM test cumulates the deviations from the stable model instead, and a break makes the cumulative sum drift away from where it would stay without one. A break in the mean return, from a change of regime, a merger or a new policy, makes any model fitted over the whole sample describe neither part well.

The OLS-CUSUM Test (Ploberger and Krämer, 1992) cumulates the residuals of the model fitted on the whole sample, here the deviations of the returns from their mean. The CUSUM test of Brown, Durbin and Evans (1975) was built on recursive residuals; Ploberger and Krämer showed that the ordinary least squares residuals give a valid test as well, with the supremum of a Brownian bridge as its limit.

The formula for the OLS-CUSUM Test starts from the residuals of the n returns $$r_{t}$$ around their mean and their standard deviation, with $$n - 1$$ in the denominator for the one estimated mean:

$$
\hat{e}_{t} = r_{t} - \operatorname{mean}\left(r\right)
$$

$$
\hat{\sigma}^{2} = \frac{\sum_{t=1}^{n} \hat{e}_{t}^{2}}{n - 1}
$$

The statistic is the largest absolute value, over the dates j, of the cumulative sum of the residuals up to j, scaled by $$\hat{\sigma} \cdot \sqrt{n}$$:

$$
\text{CUSUM}_{\text{OLS}} = \frac{\max\left(\left\lvert \sum_{t=1}^{j} \hat{e}_{t}\right\rvert\right)}{\hat{\sigma} \cdot \sqrt{n}}
$$

Under a stable mean the scaled path behaves like a Brownian bridge, which starts and ends at zero, and the p-value is the probability that the largest absolute value of a Brownian bridge exceeds the statistic (the Kolmogorov distribution):

$$
\text{P Value} = 2 \cdot \sum_{k=1}^{\infty} (-1)^{k - 1} \cdot \exp\left(-2 \cdot k^{2} \cdot \text{CUSUM}_{\text{OLS}}^{2}\right)
$$

A p-value below the chosen significance level (such as 0.05) rejects a stable mean; so does a statistic above the critical values Ploberger and Krämer (1992) tabulate, 1.63 at 1%, 1.36 at 5% and 1.22 at 10%. The date of the largest deviation points to where the mean shifted. The path returns to zero at the end of the sample, so a break close to the start or the end leaves little trace.

The Recursive CUSUM Test (Brown, Durbin and Evans, 1975) cumulates the recursive residuals: the one-step-ahead forecast errors of the mean return, each made from the returns before it only. Under a stable mean these errors are independent with a constant variance, so their cumulative sum behaves like a Brownian motion; after a break the errors share a sign and the path drifts out of two lines that widen with time. It reacts to a break late in the sample better than the OLS-CUSUM Test, which compares every return with the mean of the whole sample.

The formula for the Recursive CUSUM Test starts from the recursive residual $$w_{t}$$ of every return $$r_{t}$$ from the second on: its distance from $$M_{t-1}$$, the mean of the $$t - 1$$ returns before it, scaled by the standard error of that forecast:

$$
w_{t} = \frac{r_{t} - M_{t-1}}{\sqrt{1 + \frac{1}{t - 1}}}
$$

The path $$W_{j}$$ cumulates the residuals up to date j and divides them by their standard deviation $$\hat{\sigma}_{w}$$ over the $$n - 1$$ residuals:

$$
\hat{\sigma}_{w}^{2} = \frac{\sum_{t=2}^{n} w_{t}^{2}}{n - 1}
$$

$$
W_{j} = \frac{\sum_{t=2}^{j} w_{t}}{\hat{\sigma}_{w}}
$$

The statistic is the largest multiple of the boundary $$\sqrt{n - 1} + \frac{2 \cdot (j - 1)}{\sqrt{n - 1}}$$, two lines that widen with time, that the path reaches:

$$
\text{CUSUM}_{\text{Rec}} = \max\left(\frac{\left\lvert W_{j}\right\rvert}{\sqrt{n - 1} + \frac{2 \cdot (j - 1)}{\sqrt{n - 1}}}\right)
$$

The p-value is the probability that a Brownian motion crosses the boundary at that multiple, with $$\Phi$$ the standard normal distribution function:

$$
\text{P Value} = 2 \cdot \left(1 - \Phi(3 \cdot \text{CUSUM}_{\text{Rec}}) + \exp\left(-4 \cdot \text{CUSUM}_{\text{Rec}}^{2}\right) \cdot \Phi(\text{CUSUM}_{\text{Rec}})\right)
$$

A p-value below the significance level rejects a stable mean; so does a statistic above the critical values of Brown, Durbin and Evans (1975), 1.143 at 1%, 0.948 at 5% and 0.850 at 10%. The first recursive residuals rest on few returns, so the path is noisy at the start of the sample.

The Chu-Stinchcombe-White Test (Chu, Stinchcombe and White, 1996) monitors a series for a structural change as new observations arrive. In the form López de Prado (2018) uses on prices, it asks whether the log price has risen by more since an earlier date than a random walk with the volatility up to now allows. It is one-sided, a test for a rise such as a breakout or a bubble, and as every date only uses the returns up to it, it can be run date by date without look-ahead.

The formula for the Chu-Stinchcombe-White Test starts from the log price $$y_{t}$$, the cumulative sum of the log returns up to date t, with $$r_{i}$$ the returns:

$$
y_{t} = \sum_{i=1}^{t} \ln\left(1 + r_{i}\right)
$$

It compares the rise of the log price since each earlier date n with the rise a random walk would show over the $$t - n$$ periods in between, with $$\hat{\sigma}_{t}^{2}$$ the mean of the squared changes of y up to t:

$$
S_{n,t} = \frac{y_{t} - y_{n}}{\hat{\sigma}_{t} \cdot \sqrt{t - n}}
$$

The statistic at date t is the largest over the earlier dates n:

$$
\text{CUSUM}_{\text{CSW}} = \max\left(S_{n,t}\right)
$$

It is compared with the 5% critical value of Homm and Breitung (2012), which grows slowly with the distance t - n from the earlier date n that gives the maximum:

$$
\text{Critical Value}_{\text{CSW}} = \sqrt{4.6 + \ln\left(t - n\right)}
$$

A statistic above the critical value rejects stability: the log price has risen faster than a random walk allows. The test has no p-value. The 5% holds for each date on its own, so over many dates some cross the critical value by chance.

The CUSUM of Squares Test (Brown, Durbin and Evans, 1975) asks whether the variance, not the mean, stayed stable: the cumulative sum of the squared recursive residuals grows in a straight line when the variance is constant and bends away from it when the variance changes. Brown, Durbin and Evans scale the deviation from that line for normal errors; for fat-tailed returns that version rejects far too often, and the scaling of Sansó, Aragó and Carrion (2004) by the variance of the squared residuals keeps it valid.

The formula for the CUSUM of Squares Test starts from the recursive residual $$w_{t}$$ of every return $$r_{t}$$ from the second on: its distance from $$M_{t-1}$$, the mean of the $$t - 1$$ returns before it, scaled by the standard error of that forecast, which leaves $$m = n - 1$$ residuals:

$$
w_{t} = \frac{r_{t} - M_{t-1}}{\sqrt{1 + \frac{1}{t - 1}}}
$$

The variance of the squared residuals, $$\hat{\eta}^{2}$$, sets the scale:

$$
\hat{\eta}^{2} = \frac{\sum_{t=2}^{n} w_{t}^{4}}{m} - \left(\frac{\sum_{t=2}^{n} w_{t}^{2}}{m}\right)^{2}
$$

The statistic is the largest distance between the cumulative sum of the squared residuals up to the j-th residual and the straight line $$\frac{j}{m}$$ of their total:

$$
\text{CUSUM}_{\text{Sq}} = \frac{\max\left(\left\lvert \sum_{i=2}^{j + 1} w_{i}^{2} - \left(\frac{j}{m}\right) \cdot \sum_{i=2}^{n} w_{i}^{2}\right\rvert\right)}{\sqrt{m \cdot \hat{\eta}^{2}}}
$$

Under a constant variance the scaled path behaves like a Brownian bridge, and the p-value is the probability that the largest absolute value of a Brownian bridge exceeds the statistic:

$$
\text{P Value} = 2 \cdot \sum_{k=1}^{\infty} (-1)^{k - 1} \cdot \exp\left(-2 \cdot k^{2} \cdot \text{CUSUM}_{\text{Sq}}^{2}\right)
$$

A p-value below the significance level rejects a constant variance, and the date of the largest distance points to where it changed. The scaling allows for fat tails but not for volatility clustering, which can still make the test reject more often than the significance level says.

**Also known as:**

- OLS-CUSUM Test: CUSUM test, CUSUM of OLS residuals test, Ploberger-Kramer test
- Recursive CUSUM Test: CUSUM of recursive residuals, Brown-Durbin-Evans test, recursive CUSUM test
- Chu-Stinchcombe-White Test: CSW CUSUM, CSW test
- CUSUM of Squares Test: CUSUMSQ, CUSUM of squares

**References:**

- paper | OLS-CUSUM Test: Ploberger, W., & Kramer, W. (1992). "The CUSUM Test with OLS Residuals." Econometrica, 60(2), 271-285.
- paper | Recursive CUSUM Test, CUSUM of Squares Test: Brown, R.L., Durbin, J. and Evans, J.M. (1975). "Techniques for Testing the Constancy of Regression Relationships over Time." Journal of the Royal Statistical Society, Series B, 37(2), 149-192.
- paper | Chu-Stinchcombe-White Test: Chu, C.-S.J., Stinchcombe, M. and White, H. (1996). "Monitoring Structural Change." Econometrica, 64(5), 1045-1065.
- paper | CUSUM of Squares Test: Sansó, A., Aragó, V. and Carrion, J.L. (2004). "Testing for Changes in the Unconditional Variance of Financial Time Series." Revista de Economía Financiera, 4, 32-53.
- paper | Chu-Stinchcombe-White Test: Homm, U. and Breitung, J. (2012). "Testing for Speculative Bubbles in Stock Markets: A Comparison of Alternative Methods." Journal of Financial Econometrics, 10(1), 198-231.
- paper | Chu-Stinchcombe-White Test: López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, section 17.3 (17.3.2 for the Chu-Stinchcombe-White test).
- library | Referenced against statsmodels' [breaks_cusumolsresid](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.breaks_cusumolsresid.html){:target="_blank"} (OLS-CUSUM Test)
- library | Shares similar logic as statsmodels' [recursive_olsresiduals](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.recursive_olsresiduals.html){:target="_blank"} (Recursive CUSUM Test)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>within_period (bool, optional):</u> Whether to calculate the test within the specified period or for
the entire period. Thus whether to look at the test within a specific year (if period = 'yearly')
or look at the entirety of all years. Defaults to False. Note that this requires intraday data
when period = 'daily', since a single day only nests observations when intraday data was fetched.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>method (str, optional):</u> The CUSUM test.
Options are: "ols" (OLS-CUSUM Test, the OLS residuals), "recursive" (Recursive CUSUM Test,
the recursive residuals), "chu_stinchcombe_white" (Chu-Stinchcombe-White Test, the log
price), "cusum_of_squares" (CUSUM of Squares Test, the variance). Defaults to "ols".
- <u>time_series (bool, optional):</u> Whether to return the statistic, its critical value and
whether stability is rejected per date (method="chu_stinchcombe_white" only, as the
other two scale their path with the whole sample). Defaults to False.

**Returns:**

pd.DataFrame: The CUSUM statistic, its p-value, the number of observations used, the
1%/5%/10% critical values, and whether stability is rejected at the 5% level, per
asset; for the Chu-Stinchcombe-White CUSUM the statistic, its 5% critical value, the
observations and the verdict at the last date, or per date. An
asset with fewer than 10 observations has NaN values.

**Notes:**

- Unlike statsmodels' `recursive_olsresiduals`, which scales the recursive path with the
standard deviation of the recursive residuals around their mean, the path here uses the
residual variance of the full-sample fit, as Brown, Durbin and Evans (1975) do. The Chu-Stinchcombe-White
statistic divides by the volatility σ̂ₜ and σ̂ₜ² averages the t - 1 squared changes, as in
López de Prado (2018, section 17.3.2).
- The critical value of the Chu-Stinchcombe-White test is the 5% value Homm and Breitung
(2012) simulated; it has no p-value.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BA", "AIR.PA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# The critical values are the asymptotic Brownian Bridge boundaries, so they
# are the same constants for every asset.
toolkit.econometrics.get_cusum_test()
```

Which returns:

|                       |        BA |    AIR.PA |
|:----------------------|----------:|----------:|
| CUSUM Statistic       |    0.6789 |    0.4439 |
| P-Value               |    0.746  |    0.9892 |
| Observations          | 1254      | 1280      |
| Critical Value 1%     |    1.63   |    1.63   |
| Critical Value 5%     |    1.36   |    1.36   |
| Critical Value 10%    |    1.22   |    1.22   |
| Reject Stability (5%) |    0      |    0      |

---

## get_sign_bias_test
Calculate the sign bias test of Engle and Ng (1993): whether a fall raises the volatility of every asset by more than its GARCH-family model expects (sign bias), and whether large falls or large rises do (negative and positive size bias).

The sign bias test of Engle and Ng (1993) asks whether a fitted volatility model responds correctly to falls and rises: the null hypothesis is that the squared standardized residuals do not depend on the sign or the size of the shock before them, the alternative that they do. A symmetric GARCH(1, 1) lets a fall and a rise of the same size raise the volatility equally. In equity returns falls tend to raise it by more (the leverage effect), so after a fall the squared standardized residuals stay larger than the model expects.

The test regresses the squared standardized residuals on the sign and the size of the shock before them.

The formula for the sign bias test is as follows:

$$
z_{t} = \frac{e_{t}}{\sigma_{t}}
$$

$$
z_{t}^{2} = c_{0} + c_{1} \cdot S_{\text{neg},t-1} + c_{2} \cdot S_{\text{neg},t-1} \cdot e_{t-1} + c_{3} \cdot S_{\text{pos},t-1} \cdot e_{t-1} + u_{t}
$$

$$
S_{\text{neg},t-1} = 1 \quad \text{if } e_{t-1} < 0
$$

$$
S_{\text{neg},t-1} = 0 \quad \text{if } e_{t-1} \geq 0
$$

$$
S_{\text{pos},t-1} = 1 - S_{\text{neg},t-1}
$$

$$
\text{Joint Statistic} = n \cdot R^{2}
$$

Where $$e_{t}$$ are the residuals of the mean model, $$\sigma_{t}$$ the volatility of the GARCH-family model, $$z_{t}$$ the standardized residuals, $$S_{\text{neg}}$$ and $$S_{\text{pos}}$$ mark a negative and a non-negative shock, and n is the number of observations of the regression, which is fitted by OLS. The Sign Bias, Negative Size Bias and Positive Size Bias are the t-statistics of $$c_{1}$$, $$c_{2}$$ and $$c_{3}$$, with two-sided p-values from the t-distribution with $$n - 4$$ degrees of freedom. The Joint Statistic is chi-squared with 3 degrees of freedom.

A significant sign or negative size bias says the model misses the asymmetry, and an asymmetric model, such as GJR-GARCH or APARCH, fits better.

**Also known as:** Engle-Ng test, Engle-Ng sign bias test.

**References:**

- paper | Engle, R.F. and Ng, V.K. (1993). "Measuring and Testing the Impact of News on Volatility." The Journal of Finance, 48(5), 1749-1778.
- library | Referenced against rugarch (R)'s [signbias](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L195){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>method (str, optional):</u> The GARCH-family model fitted to the returns, as in
`toolkit.risk.get_garch`. Options are: "garch" (GARCH(1, 1)), "gjr" (GJR-GARCH(1, 1, 1)),
"egarch" (EGARCH(1, 1)), "igarch" (IGARCH(1, 1)), "aparch" (APARCH(1, 1)), "tgarch"
(TGARCH), "ngarch" (NGARCH), "avgarch" (AVGARCH), "nagarch" (NAGARCH), "component"
(component GARCH), "figarch" (FIGARCH(1, d, 1)). Defaults to "garch".
- <u>distribution (str, optional):</u> The innovation distribution of the model. Options are:
"normal" (normal), "t" (Student-t), "skewt" (skewed Student-t of Hansen),
"skewt_fernandez_steel" (skewed Student-t of Fernández and Steel), "ged" (generalized
error distribution), "johnson_su" (Johnson SU). Defaults to "normal".
- <u>mean (str, optional):</u> The mean model. Options are: "zero" (the returns themselves are
the shocks), "constant" (constant mean), "arma" (ARMA(1, 1)), "in_mean"
(GARCH-in-mean). Defaults to "zero".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The t-statistic and p-value of the sign bias, negative size bias and
positive size bias, the joint statistic and its p-value, and the observations of the
regression, per asset.

**Notes:**

- Every asset is fitted on its own returns, as in `toolkit.risk.get_garch`; the
fit takes a second or more per asset of daily returns.
- The t-statistics reproduce those of the rugarch vignette.
- Unlike rugarch, which reports the absolute t-statistics and a Wald statistic as the joint
test, the signed t-statistics show the direction (a negative size bias is negative when
larger falls raise the volatility by more) and the joint statistic is the n·R² of
Engle and Ng (1993).
- The model is the chosen GARCH-family model (GARCH(1, 1) by default) with the chosen mean model, fitted to
the returns of the period.
- Related measures: `toolkit.risk.get_garch`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_sign_bias_test()
```

Which returns:

|                                |     ^GSPC |       GLD |
|:-------------------------------|----------:|----------:|
| Sign Bias t-Statistic          |    3.9432 |    0.6116 |
| Sign Bias P-Value              |    0.0001 |    0.5409 |
| Negative Size Bias t-Statistic |   -0.0422 |    1.864  |
| Negative Size Bias P-Value     |    0.9663 |    0.0624 |
| Positive Size Bias t-Statistic |   -0.0965 |    0.066  |
| Positive Size Bias P-Value     |    0.9231 |    0.9474 |
| Joint Statistic                |   27.044  |    3.8098 |
| Joint P-Value                  |    0      |    0.2827 |
| Observations                   | 2512      | 2512      |

---

## get_pearson_goodness_of_fit_test
Calculate the adjusted Pearson goodness of fit test of Palm (1996) and Vlaar and Palm (1993): whether the standardized residuals of every asset's GARCH-family model follow the innovation distribution the model assumes.

The adjusted Pearson goodness of fit test of Palm (1996) and Vlaar and Palm (1993) asks whether the standardized residuals of a GARCH-family model follow the innovation distribution the model assumes: the null hypothesis is that they do, the alternative that they do not. A model can capture the clustering of volatility and still assume the wrong distribution for the shocks, and with it the wrong probability of large moves.

Each standardized residual is turned into the probability of a value at most as large under the fitted distribution, which is uniform between 0 and 1 when the distribution fits. The probabilities are counted in equally wide bins and the counts compared with the equal number every bin should hold.

The formula for the adjusted Pearson goodness of fit test is as follows:

$$
u_{t} = F(z_{t})
$$

$$
\text{Pearson Statistic} = \sum_{i=1}^{g} \frac{\left(n_{i} - \frac{n}{g}\right)^{2}}{\frac{n}{g}}
$$

Where $$z_{t}$$ are the standardized residuals, F the distribution function of the fitted standardized innovation distribution (with its fitted Shape and Skew), n the number of residuals, $$n_{i}$$ the number of $$u_{t}$$ in the bin from $$\frac{i - 1}{g}$$ (included) to $$\frac{i}{g}$$ (excluded) and g the number of bins. The statistic is chi-squared with $$g - 1$$ degrees of freedom.

A large statistic (low p-value) rejects the assumed distribution. When returns have fatter tails than a GARCH model with normal innovations allows, the test rejects the normal distribution; a Student-t or skewed Student-t fits better when its p-value is larger.

**Also known as:** adjusted Pearson goodness of fit test, chi-squared goodness of fit test.

**References:**

- paper | Palm, F.C. (1996). "GARCH Models of Volatility." In Handbook of Statistics, Vol. 14, Elsevier, 209-240.
- paper | Vlaar, P.J.G. and Palm, F.C. (1993). "The Message in Weekly Exchange Rates in the European Monetary System: Mean Reversion, Conditional Heteroscedasticity, and Jumps." Journal of Business & Economic Statistics, 11(3), 351-360.
- library | Referenced against rugarch (R)'s [gof](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L223){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>bins (int, optional):</u> The number of equally wide bins of the probabilities. Defaults to 20.
- <u>method (str, optional):</u> The GARCH-family model fitted to the returns, as in
`toolkit.risk.get_garch`. Options are: "garch" (GARCH(1, 1)), "gjr" (GJR-GARCH(1, 1, 1)),
"egarch" (EGARCH(1, 1)), "igarch" (IGARCH(1, 1)), "aparch" (APARCH(1, 1)), "tgarch"
(TGARCH), "ngarch" (NGARCH), "avgarch" (AVGARCH), "nagarch" (NAGARCH), "component"
(component GARCH), "figarch" (FIGARCH(1, d, 1)). Defaults to "garch".
- <u>distribution (str, optional):</u> The innovation distribution of the model and of the test.
Options are: "normal" (normal), "t" (Student-t), "skewt" (skewed
Student-t of Hansen), "skewt_fernandez_steel" (skewed Student-t of Fernández and
Steel), "ged" (generalized error distribution), "johnson_su" (Johnson SU). Defaults
to "normal".
- <u>mean (str, optional):</u> The mean model. Options are: "zero" (the returns themselves are
the shocks), "constant" (constant mean), "arma" (ARMA(1, 1)), "in_mean"
(GARCH-in-mean). Defaults to "zero".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Pearson statistic, its p-value, the number of bins and the
observations, per asset.

**Notes:**

- Every asset is fitted on its own returns, as in `toolkit.risk.get_garch`; the
fit takes a second or more per asset of daily returns.
- The parameters of the distribution are estimated with the model, which makes the
chi-squared p-value somewhat too large (Palm, 1996); read it as a guide.
- rugarch reports the test for 20, 30, 40 and 50 bins.
- Unlike rugarch, which leaves the empty bins above the highest occupied bin out of the
sum, every empty bin counts here.
- The model is the chosen GARCH-family model (GARCH(1, 1) by default) with the chosen distribution and mean
model, fitted to the returns of the period, and g is the number of bins (20 by default).
- Related measures: `toolkit.risk.get_garch`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_pearson_goodness_of_fit_test(distribution="t")
```

Which returns:

|                   |     ^GSPC |       GLD |
|:------------------|----------:|----------:|
| Pearson Statistic |   82.1532 |   44.302  |
| P-Value           |    0      |    0.0009 |
| Bins              |   20      |   20      |
| Observations      | 2513      | 2513      |

---

## get_nyblom_test
Calculate the parameter stability test of Nyblom (1989) and Hansen (1992): whether the parameters of every asset's GARCH-family model stayed the same over the sample or the volatility process changed (a calmer or more turbulent regime, a change in how quickly shocks fade), or for a linear model whether every asset's Alpha, Beta against the benchmark and residual variance stayed the same.

The parameter stability test of Nyblom (1989) and Hansen (1992) asks whether the parameters of a model stayed the same over the sample: the null hypothesis is that they are constant, the alternative that they changed at some point that is not known in advance. In a GARCH-family model such a change means the volatility process changed, with a calmer or more turbulent regime or a change in how quickly shocks fade. In Hansen's linear model of the returns on the benchmark it is a change in the Alpha, the Beta or the residual variance.

At the maximum of the likelihood the scores of every parameter (the derivatives of the log-likelihood of each return) sum to zero over the whole sample. When a parameter changes during the sample, their running sum wanders far from zero in between. The test measures that wandering for every parameter on its own and for all of them together, relative to the variance of the scores.

The formula for the parameter stability test is as follows:

$$
S_{t} = \sum_{i=1}^{t} s_{i}
$$

$$
V = \sum_{t=1}^{T} s_{t} \cdot s'_{t}
$$

$$
\text{Individual Statistic}_{j} = \frac{\sum_{t=1}^{T} S_{t,j}^{2}}{T \cdot V_{j,j}}
$$

$$
\text{Joint Statistic} = \frac{\sum_{t=1}^{T} S'_{t} \cdot V^{-1} \cdot S_{t}}{T}
$$

Where $$s_{t}$$ are the scores of return t, the derivatives of its log-likelihood with respect to the parameters of the model, $$S_{t}$$ their running sum and T the number of returns in the likelihood. The p-values come from the limiting distribution, the sum of the integrals of $$B_{j}(r)^{2}$$ over k independent Brownian bridges, with $$k = 1$$ for an individual statistic and the number of parameters for the joint statistic, by Imhof's (1961) integral.

The formula for the linear model is as follows:

$$
r_{t} = \alpha + \beta \cdot b_{t} + e_{t}
$$

$$
\text{Score}_{\text{Alpha},t} = e_{t}
$$

$$
\text{Score}_{\text{Beta},t} = b_{t} \cdot e_{t}
$$

$$
\text{Score}_{\text{Variance},t} = e_{t}^{2} - \frac{\sum e_{t}^{2}}{T}
$$

Where $$r_{t}$$ are the returns of the asset, $$b_{t}$$ the benchmark returns and $$e_{t}$$ the residuals of the fit by OLS.

Large statistics (small p-values) say the parameter is not stable. A parameter that the fit leaves on a bound of its search (such as an Omega or Alpha of 0) has scores that do not sum to zero, which inflates its statistic and the joint statistic.

**Also known as:** Nyblom-Hansen test, Hansen stability test, parameter constancy test.

**References:**

- paper | Nyblom, J. (1989). "Testing for the Constancy of Parameters Over Time." Journal of the American Statistical Association, 84(405), 223-230.
- paper | Hansen, B.E. (1992). "Testing for Parameter Instability in Linear Models." Journal of Policy Modeling, 14(4), 517-533.
- paper | Imhof, J.P. (1961). "Computing the Distribution of Quadratic Forms in Normal Variables." Biometrika, 48(3/4), 419-426.
- library | Referenced against statsmodels' [breaks_hansen](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.breaks_hansen.html){:target="_blank"} (linear model)
- library | Shares similar logic as rugarch (R)'s [nyblom](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L110){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>method (str, optional):</u> The model fitted to the returns: a GARCH-family model, as in
`toolkit.risk.get_garch`, or a regression on the benchmark. Options are: "ols"
(linear model on the benchmark returns), "garch" (GARCH(1, 1)), "gjr" (GJR-GARCH(1, 1, 1)),
"egarch" (EGARCH(1, 1)), "igarch" (IGARCH(1, 1)), "aparch" (APARCH(1, 1)), "tgarch"
(TGARCH), "ngarch" (NGARCH), "avgarch" (AVGARCH), "nagarch" (NAGARCH), "component"
(component GARCH), "figarch" (FIGARCH(1, d, 1)). Defaults to "garch".
- <u>distribution (str, optional):</u> The innovation distribution of the model. Options are:
"normal" (normal), "t" (Student-t), "skewt" (skewed Student-t of Hansen),
"skewt_fernandez_steel" (skewed Student-t of Fernández and Steel), "ged" (generalized
error distribution), "johnson_su" (Johnson SU). Defaults to "normal".
- <u>mean (str, optional):</u> The mean model. Options are: "zero" (the returns themselves are
the shocks), "constant" (constant mean), "arma" (ARMA(1, 1)), "in_mean"
(GARCH-in-mean), "arfima" (ARFIMA(1, d, 1)). Defaults to "zero".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The joint statistic, its p-value and 5% critical value, the statistic and
p-value of every parameter, the 5% critical value of one parameter and the observations,
per asset.

**Notes:**

- Every asset is fitted on its own returns, as in `toolkit.risk.get_garch`; the fit takes a
second or more per asset of daily returns.
- The scores are central finite differences of the log-likelihood, as for the robust
standard errors of the diagnostics of `toolkit.risk.get_garch_parameters`.
- Unlike rugarch, which compares the statistics with Hansen's tabulated critical values
(0.470 for one parameter at 5%), the critical values here are those of the limiting
distribution itself (0.461 for one parameter, the 5% point of the Cramér-von Mises
distribution).
- The test is conservative on a fitted GARCH: on 500 simulated GARCH(1, 1) samples of 1,000
observations with normal innovations, refitted each time, the joint test at 5% rejects about 2% of
the time and those of Omega, Alpha and Beta 2% to 2.6%, so a rejection is a strong signal and a
parameter change of moderate size can go unnoticed.
- The realized GARCH needs a realized measure the test does not take, so it is not among
the models.
- The GARCH-family model is the chosen one (GARCH(1, 1) by default) with the chosen distribution and mean
model, fitted to the returns of the period (see `toolkit.risk.get_garch_parameters`). With method="ols" the
test is Hansen's test of the linear model.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_nyblom_test()
```

Which returns:

|                                |     ^GSPC |       GLD |
|:-------------------------------|----------:|----------:|
| Joint Statistic                |    1.2495 |    1.2938 |
| Joint P-Value                  |    0.0164 |    0.0134 |
| Joint Critical Value (5%)      |    1.0002 |    1.0002 |
| Omega Statistic                |    0.4851 |    0.4856 |
| Omega P-Value                  |    0.0435 |    0.0433 |
| Alpha Statistic                |    0.3316 |    0.4274 |
| Alpha P-Value                  |    0.1104 |    0.0612 |
| Beta Statistic                 |    0.682  |    0.3219 |
| Beta P-Value                   |    0.0141 |    0.1174 |
| Individual Critical Value (5%) |    0.4614 |    0.4614 |
| Observations                   | 2513      | 2513      |

---

## get_gmm_moment_test
Calculate the GMM orthogonality test of Hansen (1982): whether the standardized residuals of every asset's GARCH-family model have the mean, variance, skewness and kurtosis of the innovation distribution the model assumes, with squares, cubes and fourth powers free of autocorrelation.

The GMM orthogonality test of Hansen (1982) asks whether the standardized residuals of a GARCH-family model behave as the model assumes: the null hypothesis is that they have the mean, variance, skewness and kurtosis of the innovation distribution and that their squares, cubes and fourth powers are free of autocorrelation, the alternative that at least one of these conditions fails. A correctly specified model leaves standardized residuals that are independent draws from its innovation distribution, so a set of moments has a known value.

Each moment is tested on its own with a t-statistic. The autocorrelations of the squares (Q2), cubes (Q3) and fourth powers (Q4), and all conditions together, are tested with Wald statistics.

The formula for the GMM orthogonality test is as follows:

$$
g_{k,t} = z_{t}^{k} - m_{k}
$$

$$
g_{\text{Qk},j,t} = \left(z_{t}^{k} - m_{k}\right) \cdot \left(z_{t-j}^{k} - m_{k}\right)
$$

$$
S_{a,b} = m_{a+b} - m_{a} \cdot m_{b}
$$

$$
\text{t Statistic}_{i} = \frac{\bar{g}_{i}}{\sqrt{\frac{S_{i,i}}{T}}}
$$

$$
\text{Q Statistic} = T \cdot \bar{g}' \cdot S^{-1} \cdot \bar{g}
$$

Where $$z_{t}$$ are the standardized residuals and $$m_{k} = \mathbb{E}\left[z^{k}\right]$$ the raw moments of the fitted innovation distribution: 0, 1, s and $$\kappa$$ for $$k = 1$$ to 4, with s and $$\kappa$$ its skewness and kurtosis (not excess). The first line gives the Mean, Variance, Skewness and Kurtosis conditions for $$k = 1$$, 2, 3 and 4, and the second the Q2, Q3 and Q4 conditions for $$k = 2$$, 3 and 4 at the lags $$j = 1$$, ..., L. Each condition has expectation 0 under the null. $$g_{t}$$ holds the conditions of return t over the T returns after the first L, and $$\bar{g}$$ is their average over those returns. S is their covariance under the null of independent innovations: $$S_{a,b}$$ between the mean, variance, skewness and kurtosis conditions (powers a and b), $$\mathbb{E}\left[a_{t} \cdot c_{t}\right]^{2}$$ between the products of the centred powers a and c at the same lag, and 0 between different lags and between the moments and the products.

The t Statistic has two-sided p-values from the normal distribution. The Q2, Q3 and Q4 Statistics take their L conditions and are chi-squared with L degrees of freedom; the Joint Statistic takes all $$4 + 3 \cdot L$$ conditions and is chi-squared with $$4 + 3 \cdot L$$ degrees of freedom. A significant moment shows where the residuals depart from the assumed distribution, and a significant Q2 shows volatility clustering the model misses.

**Also known as:** GMM orthogonality test, conditional moment test.

**References:**

- paper | Hansen, L.P. (1982). "Large Sample Properties of Generalized Method of Moments Estimators." Econometrica, 50(4), 1029-1054.
- library | Shares similar logic as rugarch (R)'s [GMMTest](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L534){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>lags (int, optional):</u> The number of lags of the Q2, Q3 and Q4 conditions. Defaults to 1.
- <u>method (str, optional):</u> The GARCH-family model fitted to the returns, as in
`toolkit.risk.get_garch`. Options are: "garch" (GARCH(1, 1)), "gjr" (GJR-GARCH(1, 1, 1)),
"egarch" (EGARCH(1, 1)), "igarch" (IGARCH(1, 1)), "aparch" (APARCH(1, 1)), "tgarch"
(TGARCH), "ngarch" (NGARCH), "avgarch" (AVGARCH), "nagarch" (NAGARCH), "component"
(component GARCH), "figarch" (FIGARCH(1, d, 1)). Defaults to "garch".
- <u>distribution (str, optional):</u> The innovation distribution of the model and of its
skewness and kurtosis. Options are: "normal" (normal), "t" (Student-t), "skewt" (skewed
Student-t of Hansen), "skewt_fernandez_steel" (skewed Student-t of Fernández and
Steel), "ged" (generalized error distribution), "johnson_su" (Johnson SU). Defaults
to "normal".
- <u>mean (str, optional):</u> The mean model. Options are: "zero" (the returns themselves are
the shocks), "constant" (constant mean), "arma" (ARMA(1, 1)), "in_mean"
(GARCH-in-mean), "arfima" (ARFIMA(1, d, 1)). Defaults to "zero".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The t-statistic and p-value of the mean, variance, skewness and kurtosis
conditions, the Q2, Q3, Q4 and Joint statistics with their p-values, the lags and the
observations, per asset.

**Notes:**

- Every asset is fitted on its own returns, as in `toolkit.risk.get_garch`.
- The conditions M1 to M4, Q2 to Q4 and the joint J test are those rugarch's
documentation of GMMTest defines.
- The parameters are estimated, which the covariance of the conditions leaves out (as in
rugarch), so read the p-values as a guide.
- The conditions are correlated (zₜ with zₜ³, zₜ² with zₜ⁴, Q2 with Q4), so the joint test can reject
while none of the individual tests does: a negative skewness without fatter tails is such a
combination.
- The covariance of the conditions is the one the null implies, where rugarch takes the sample covariance
of all conditions. That sample covariance rests on 8th and 16th moments of the residuals: on simulated
normal innovations its joint test at 5% rejects about 20% of the time at 2,500 observations, against
about 5% here (7% at 1,000).
- The Kurtosis condition needs a finite 8th moment of the innovations (a Student-t with a Shape above
8). With a fitted Shape of 8 or less the covariance of the four moments is their sample covariance
(taking only the missing entries from the sample would leave a matrix that is not positive
semi-definite, with a negative joint statistic), and the tests reject too often.
- On the residuals of a fitted GARCH(1, 1) with normal innovations, the variance condition is close to
zero by construction (the score of Omega is a weighted sum of zₜ² - 1), so its test, and the kurtosis
test that moves with it, hardly ever reject.
- A Student-t with a Shape of 4 or less has no kurtosis (3 or less: no skewness); its kurtosis
and Q4 (Skewness and Q3) conditions are then NaN and left out of the joint statistic.
- The model is the chosen GARCH-family model (GARCH(1, 1) by default) with the chosen distribution and mean
model, fitted to the returns of the period (see `toolkit.risk.get_garch`), and L is the number of lags (1 by
default).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_gmm_moment_test(distribution="t")
```

Which returns:

|                      |     ^GSPC |       GLD |
|:---------------------|----------:|----------:|
| Mean t-Statistic     |    2.8654 |    3.2207 |
| Mean P-Value         |    0.0042 |    0.0013 |
| Variance t-Statistic |    0.0574 |   -0.2472 |
| Variance P-Value     |    0.9542 |    0.8048 |
| Skewness t-Statistic |   -3.1205 |   -0.0336 |
| Skewness P-Value     |    0.0018 |    0.9732 |
| Kurtosis t-Statistic |   -0.9192 |   -2.5345 |
| Kurtosis P-Value     |    0.358  |    0.0113 |
| Q2 Statistic         |    0.8941 |    0.3027 |
| Q2 P-Value           |    0.3444 |    0.5822 |
| Q3 Statistic         |    0.0555 |    0.0347 |
| Q3 P-Value           |    0.8137 |    0.8522 |
| Q4 Statistic         |    0.0296 |    0.0019 |
| Q4 P-Value           |    0.8634 |    0.9653 |
| Joint Statistic      |  222.775  |   44.4134 |
| Joint P-Value        |    0      |    0      |
| Lags                 |    1      |    1      |
| Observations         | 2512      | 2512      |

---

## get_markov_regime_switching
Fit a Markov regime switching model to every asset: the hidden regimes, such as calm and turbulent markets, that set the mean and volatility of its returns.

A Markov regime switching model describes a series whose behaviour depends on a regime that is not observed. Hamilton (1989) let that regime switch from one period to the next with fixed probabilities, so the model infers from the data which regime each date most likely belongs to. With two regimes it can separate calm markets (a higher mean and a low volatility) from turbulent ones (a lower mean and a high volatility), and it says which regime the market is most likely in today, how persistent each regime is and how long it lasts on average.

The formula for the Markov regime switching model is as follows:

$$
y_{t} = \mu(S_{t}) + \sigma(S_{t}) \cdot \epsilon_{t}
$$

$$
\text{Expected Duration}_{j} = \frac{1}{1 - p_{j,j}}
$$

Where $$y_{t}$$ is the series, $$\epsilon_{t}$$ is standard normal and $$S_{t}$$ is the regime of date t, one of 1, ..., K, with mean $$\mu(S_{t})$$ and volatility $$\sigma(S_{t})$$; without a switching variance, $$\sigma(S_{t})$$ is the same $$\sigma$$ for every regime. The regime follows a first-order Markov chain with constant transition probabilities $$p_{i,j}$$, the probability of regime j after regime i, so $$p_{j,j}$$ is the probability of staying in regime j. $$\mu$$, $$\sigma$$ and $$p_{i,j}$$ are fitted by Maximum Likelihood with the Hamilton filter.

The formula for the Markov switching autoregression is as follows:

$$
y_{t} - \mu(S_{t}) = \sum_{i=1}^{p} \phi_{i} \cdot (y_{t-i} - \mu(S_{t-i})) + \sigma(S_{t}) \cdot \epsilon_{t}
$$

Where p is the order of the autoregression and $$\phi_{i}$$ its coefficients. The deviations from the mean of the regime of each date follow an AR(p) whose coefficients every regime shares, the model of Hamilton (1989) for the growth of GNP ($$p = 4$$). A shift of the regime moves the mean at once, while a shock fades with the autoregression.

A smoothed probability close to 1 means the model is confident that a date belongs to that regime, while values near 1 divided by the number of regimes mean it cannot tell them apart. A longer Expected Duration means a more persistent regime. Compare the mean and volatility of the regimes before naming one calm or turbulent, and remember that the probabilities are fitted with hindsight over the whole sample.

The regimes are ordered from the lowest to the highest volatility, so Regime 1 is the calmest. Without a switching variance all regimes share one volatility, and they are ordered from the lowest to the highest mean instead, so Regime 1 is the one with the lowest mean. Without a switching variance the fit also tries a wider search for starting values, with the regime means drawn from a window 10 standard deviations wide, and keeps that fit only if its log-likelihood is higher and every regime holds at least 5% of the dates on average (the mean of its smoothed probabilities), so the wider search adds no regime of a few observations (the other fits are not held to this). The smoothed probabilities are those of each regime per date given the whole sample. The Expected Duration is the average length of a regime in periods, the Share the fraction of dates in which the regime has the highest smoothed probability, and the Current Regime that regime on the last date, with its smoothed probability.

**Also known as:** Markov switching model, Hamilton regime-switching model, MS-AR, Markov switching autoregression.

**References:**

- paper | Hamilton, J.D. (1989). "A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle." Econometrica, 57(2), 357-384.

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to model. Defaults to "Return".
- <u>regimes (int, optional):</u> The number of regimes. Defaults to 2.
- <u>switching_variance (bool, optional):</u> Whether the volatility switches with the
regime as well as the mean. Defaults to True.
- <u>ar_order (int, optional):</u> The order p of the autoregression of the deviations from
the regime mean, as in Hamilton (1989), which has p = 4 for quarterly GNP growth.
Defaults to 0, which has none.
- <u>probabilities (bool, optional):</u> Whether to return the smoothed probability of
every regime per date instead of the summary. Defaults to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset the Mean, Volatility, Probability of Staying, Expected
Duration and Share of every regime, the AR coefficients with an autoregression, and
the Current Regime with its probability; or, with probabilities=True, the probability
of every regime per date.

**Notes:**

- Requires statsmodels (`pip install financetoolkit[econometrics]`).
- $$y_{t}$$ is the column series (Return by default) and K the number of regimes (2 by default). The autoregression
applies when the autoregressive order p is above 0.
- The model is fitted with statsmodels' MarkovRegression, or MarkovAutoregression for the autoregression.
- The likelihood of a mixture of regimes has local optima, so the model is fitted from its default starting
values and from the best of 20 random perturbations of them, and the fit with the highest likelihood is
kept. The random perturbations come from NumPy's global random state, so when competing optima are close,
repeated calls can differ slightly; call np.random.seed beforehand for results that can be reproduced.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_markov_regime_switching(period="weekly")
```

Which returns:

|                                 |    AAPL |    MSFT |
|:--------------------------------|--------:|--------:|
| Regime 1 Mean                   |  0.009  |  0.0065 |
| Regime 1 Volatility             |  0.0236 |  0.0217 |
| Regime 1 Probability of Staying |  0.917  |  0.9528 |
| Regime 1 Expected Duration      | 12.0479 | 21.194  |
| Regime 1 Share                  |  0.5436 |  0.6411 |
| Regime 2 Mean                   |  0.0006 |  0.0021 |
| Regime 2 Volatility             |  0.0488 |  0.0455 |
| Regime 2 Probability of Staying |  0.91   |  0.9209 |
| Regime 2 Expected Duration      | 11.1105 | 12.6346 |
| Regime 2 Share                  |  0.4564 |  0.3589 |
| Current Regime                  |  1      |  1      |
| Current Regime Probability      |  0.8877 |  0.8087 |

---

## get_unobserved_components
Decompose every series into a stochastic trend, a cycle and noise with an unobserved components model: where the series is heading, how far it is above or below that path in its cycle, and how certain the trend is.

An unobserved components model, the structural time series model of Harvey (1989), writes a series as the sum of components that are not observed: a trend, a cycle and irregular noise, each a simple stochastic process. The components are estimated with the Kalman filter and smoother. Unlike the Hodrick-Prescott filter, the smoothness of the trend and the length of the cycle are estimated from the data, and the trend comes with a standard error that shows how uncertain it is. A business cycle of GDP or industrial production, or a long swing in an asset price, shows up as the cycle.

The formula for the unobserved components model is as follows:

$$
y_{t} = \mu_{t} + \psi_{t} + \epsilon_{t}
$$

$$
\mu_{t+1} = \mu_{t} + \beta_{t} + \eta_{t}
$$

$$
\beta_{t+1} = \beta_{t} + \zeta_{t}
$$

$$
\psi_{t+1} = \rho \cdot \left(\cos\left(\lambda\right) \cdot \psi_{t} + \sin\left(\lambda\right) \cdot \psi_{\text{star},t}\right) + \kappa_{t}
$$

$$
\psi_{\text{star},t+1} = \rho \cdot \left(-\sin\left(\lambda\right) \cdot \psi_{t} + \cos\left(\lambda\right) \cdot \psi_{\text{star},t}\right) + \kappa_{\text{star},t}
$$

Where $$y_{t}$$ is the series, $$\mu_{t}$$ the trend, $$\psi_{t}$$ the cycle and $$\epsilon_{t}$$ the irregular noise, normal with mean 0. The equations of the level and the slope are the local linear trend, a level and a slope $$\beta_{t}$$ that drift; the local level has no slope ($$\mu_{t+1} = \mu_{t} + \eta_{t}$$) and the smooth trend keeps the drifting slope without the noise $$\eta_{t}$$ ($$\mu_{t+1} = \mu_{t} + \beta_{t}$$, an integrated random walk). The cycle is damped (0 < rho < 1) and stochastic, with frequency $$\lambda$$ and the Cycle Period $$\frac{2 \cdot \pi}{\lambda}$$, and the Irregular is the series less the trend and the cycle. The variances, $$\rho$$ and $$\lambda$$ are fitted by Maximum Likelihood with the Kalman filter, and the components are the smoothed estimates given the whole sample.

The trend shows where the series is heading and the cycle how far it lies above or below that path. The Trend Standard Error is the square root of the smoothed variance of $$\mu_{t}$$, so a band of ±1.96 standard errors around the trend shows how uncertain it is.

**Also known as:** UCM, structural time series model, local level model, local linear trend model.

**References:**

- paper | Harvey, A.C. (1989). "Forecasting, Structural Time Series Models and the Kalman Filter." Cambridge University Press.
- paper | Harvey, A.C. and Jaeger, A. (1993). "Detrending, Stylized Facts and the Business Cycle." Journal of Applied Econometrics, 8(3), 231-247.
- library | Shares similar logic as statsmodels' [UnobservedComponents](https://www.statsmodels.org/stable/generated/statsmodels.tsa.statespace.structural.UnobservedComponents.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to decompose. Defaults to "Adj Close".
- <u>trend (str, optional):</u> The trend. Options are: "local_level" (local level, a random walk),
"local_linear_trend" (local linear trend), "smooth_trend" (smooth trend, an integrated
random walk). Defaults to "local_linear_trend".
- <u>cycle (bool, optional):</u> Whether the model has a cycle. Defaults to True.
- <u>cycle_period_bounds (list[float] &#124; None, optional):</u> The shortest and longest
period of the cycle, in periods. Defaults to None, which takes the business cycle
of 1.5 to 12 years for monthly, quarterly and yearly observations (by the spacing
of the dates), and 2 periods without an upper bound for daily and weekly ones.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and date the Trend, the Trend Standard Error, the Cycle (with a
cycle), the Irregular part and the Cycle Period (in periods, the estimated length of
the cycle, the same on every date).

**Notes:**

- The smoothed components use the whole sample, so the latest values move as new data
arrives.
- A variance estimated at zero makes its component deterministic: a trend whose standard
error is zero follows the data exactly, with nothing left as noise.
- Requires statsmodels (`pip install financetoolkit[econometrics]`).
- $$y_{t}$$ is the column series (Adj Close by default).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XLE", "XLU"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2000-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_unobserved_components(period="quarterly")["XLE"].tail(8)
```

Which returns:

| Date   |   Trend |   Trend Standard Error |   Cycle |   Irregular |   Cycle Period |
|:-------|--------:|-----------------------:|--------:|------------:|---------------:|
| 2024Q1 | 42.8165 |                 0.9451 |  0.4581 |      0.4295 |        17.1341 |
| 2024Q2 | 42.4096 |                 0.9451 |  0.0641 |      0.0601 |        17.1341 |
| 2024Q3 | 41.4776 |                 0.9451 | -0.0871 |     -0.0816 |        17.1341 |
| 2024Q4 | 41.2586 |                 0.9451 | -0.3192 |     -0.2992 |        17.1341 |
| 2025Q1 | 43.6531 |                 0.9451 |  0.531  |      0.4978 |        17.1341 |
| 2025Q2 | 41.7002 |                 0.9451 | -0.423  |     -0.3966 |        17.1341 |
| 2025Q3 | 43.2109 |                 0.9472 |  0.114  |      0.1068 |        17.1341 |
| 2025Q4 | 43.7884 |                 1.021  |  0.0272 |      0.0255 |        17.1341 |

---

## get_structural_breaks
Find the structural breaks of every asset's series: the dates at which its mean shifts.

A structural break is a date at which a series changes character, such as a change in the regime of inflation or of interest rates, or in the average return of an asset. The method of Bai and Perron (1998, 2003) finds multiple breaks in the mean, and unlike the Chow test the break dates do not have to be known in advance. For every number of breaks, the break dates that minimize the sum of squared residuals around a mean per segment are found exactly by dynamic programming, and the number of breaks is chosen by the Bayesian information criterion (BIC). Every segment covers at least a share of the observations, so a break is not fitted to a few outliers.

The formula for the structural breaks is as follows:

$$
y_{t} = \mu_{j} + \epsilon_{t}
$$

$$
\text{SSR}(m) = \min\left(\sum_{j=1}^{m + 1} \sum (y_{t} - \bar{y}_{j})^{2}\right)
$$

$$
\text{BIC}(m) = T \cdot \ln\left(\frac{\text{SSR}(m)}{T}\right) + (2 \cdot m + 1) \cdot \ln\left(T\right)
$$

Where $$y_{t}$$ is the series on the dates of segment $$j = 1$$, ..., $$m + 1$$, m the number of breaks, $$\mu_{j}$$ the mean of segment j and $$\bar{y}_{j}$$ its sample mean, and T the number of observations. The inner sum runs over the dates of segment j and the minimum over the break dates, with every segment at least h observations: the integer part of the minimum share times T, and at least 2, as in Bai and Perron. The number of breaks with the lowest BIC is chosen.

The mean and standard deviation of each segment show how the series behaved between two breaks. The BIC works well for series without serial correlation, such as returns, but tends to choose too many breaks when the series is serially correlated (Bai and Perron, 2003), as levels such as inflation or interest rates are: a persistent swing then looks like a shift in the mean. For such series, compare the segments for a few numbers of breaks rather than relying on the chosen number alone.

**Also known as:** Bai-Perron test, multiple structural break test.

**References:**

- paper | Bai, J. and Perron, P. (1998). "Estimating and Testing Linear Models with Multiple Structural Changes." Econometrica, 66(1), 47-78.
- paper | Bai, J. and Perron, P. (2003). "Computation and Analysis of Multiple Structural Change Models." Journal of Applied Econometrics, 18(1), 1-22.

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to analyze. Defaults to
"Return"; use "Adj Close" (or "Level" with standalone data) for the series
itself, such as an inflation rate.
- <u>max_breaks (int, optional):</u> The most breaks considered. Defaults to 5.
- <u>minimum_segment (float, optional):</u> The smallest segment as a share of the
observations (the trimming). Defaults to 0.15.
- <u>breaks (int &#124; None, optional):</u> The number of breaks to find instead of choosing
it by the BIC. Defaults to None.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and segment the Start, End, Observations, Mean and
Standard Deviation, with the BIC of the chosen number of breaks.

**Notes:**

- $$y_{t}$$ is the column series (Return by default) and the minimum share 0.15 by default. $$\text{BIC}(m)$$ is computed
for m = 0 up to the maximum number of breaks (5 by default), unless a number of breaks is given.
- Per segment come its Start, End, Observations, Mean $$\bar{y}_{j}$$ and Standard Deviation (with $$n - 1$$ in the
denominator).
- Related measures: `get_change_points`, `get_chow_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XLE", "XLU"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2005-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_structural_breaks(period="monthly", column="Adj Close", max_breaks=3)
```

Which returns:

|     |   | Start   | End     |   Observations |    Mean |   Standard Deviation |     BIC |
|:----|:--|:--------|:--------|---------------:|--------:|---------------------:|--------:|
| XLE | 1 | 2005-01 | 2010-11 |             71 | 16.2161 |               3.2243 | 641.067 |
| XLE | 2 | 2010-12 | 2018-11 |             96 | 23.7038 |               2.7388 | 641.067 |
| XLE | 3 | 2018-12 | 2022-01 |             38 | 19.6069 |               4.0916 | 641.067 |
| XLE | 4 | 2022-02 | 2025-12 |             47 | 39.4518 |               3.8767 | 641.067 |
| XLU | 1 | 2005-01 | 2014-02 |            110 |  9.5873 |               1.7161 | 542.323 |
| XLU | 2 | 2014-03 | 2018-10 |             56 | 17.5122 |               2.2678 | 542.323 |
| XLU | 3 | 2018-11 | 2021-11 |             37 | 25.2771 |               2.186  | 542.323 |
| XLU | 4 | 2021-12 | 2025-12 |             49 | 33.5536 |               4.7507 | 542.323 |

---

## get_change_points
Find the change points of every asset's series: the dates at which its mean, its volatility or both change.

A change point is a date at which the mean, the volatility or both of a series change. The PELT (Pruned Exact Linear Time) method of Killick, Fearnhead and Eckley (2012) finds the exact segmentation that minimizes the Gaussian cost of every segment plus a penalty per change, with no upper limit on the number of changes. It prunes the candidate dates that can no longer be the last change, so it runs in about linear time.

Where the method of Bai and Perron looks for shifts in the mean with a common variance and at most a few breaks, PELT with the mean and variance cost also splits the series where the volatility changes, which for returns separates calm and turbulent periods. The variance cost keeps the mean fixed and only lets the volatility change, the mean cost only the mean.

The formula for the change points is as follows:

$$
C(s) = n_{s} \cdot \ln\left(\hat{\sigma}_{s}^{2}\right)
$$

$$
\hat{\sigma}_{s}^{2} = \frac{\sum (y_{t} - \bar{y}_{s})^{2}}{n_{s}}
$$

$$
C(s) = n_{s} \cdot \ln\left(\frac{\sum (y_{t} - \bar{y})^{2}}{n_{s}}\right)
$$

$$
C(s) = \frac{\sum (y_{t} - \bar{y}_{s})^{2}}{\hat{\sigma}^{2}}
$$

$$
\hat{\sigma} = \frac{\text{MAD}(\Delta y)}{0.6745 \cdot \sqrt{2}}
$$

$$
\text{Objective} = \sum C(s) + \beta \cdot N_{\text{changes}}
$$

$$
\beta = (p + 1) \cdot \ln\left(n\right)
$$

Where $$y_{t}$$ is the series of n observations and s a segment of $$n_{s}$$ observations. The costs are, in order, the mean and variance cost, the variance cost and the mean cost, with the sums over the dates t of segment s, $$\bar{y}_{s}$$ the mean of the segment, $$\bar{y}$$ the mean of the whole series and $$\hat{\sigma}$$ the robust standard deviation from the changes of the series. The segmentation minimizes the Objective over the $$N_{\text{changes}}$$ change points. $$\beta$$ is the BIC penalty, with $$p = 2$$ parameters per segment for the mean and variance cost and 1 for the mean or the variance cost, plus 1 for the date of the change.

Every segment is dated after the fact with the whole series, as a description of the past rather than a signal on the day. Its mean and standard deviation show how the series behaved between two changes.

**Also known as:** PELT, pruned exact linear time, change point detection.

**References:**

- paper | Killick, R., Fearnhead, P. and Eckley, I.A. (2012). "Optimal Detection of Changepoints With a Linear Computational Cost." Journal of the American Statistical Association, 107(500), 1590-1598.
- paper | Jackson, B. et al. (2005). "An Algorithm for Optimal Partitioning of Data on an Interval." IEEE Signal Processing Letters, 12(2), 105-108.
- library | Referenced against ruptures' [Pelt](https://github.com/deepcharles/ruptures/blob/v1.1.10/src/ruptures/detection/pelt.py#L11){:target="_blank"}
- library | Referenced against changepoint (R)'s [penalty_decision](https://github.com/cran/changepoint/blob/2.3/R/penalty_decision.R#L1){:target="_blank"}
- library | Shares similar logic as RiskLabAI's [pelt_change_points](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/structural_breaks/pelt_change_points.py#L34){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to analyze. Defaults to
"Return"; use "Adj Close" (or "Level" with standalone data) for the series
itself, such as an inflation rate.
- <u>cost (str, optional):</u> What may change between segments. Options are: "mean_variance"
(both), "variance" (the volatility around the mean of the series), "mean" (the
mean).
Defaults to "mean_variance".
- <u>penalty (float &#124; None, optional):</u> The penalty β per change; a larger one finds
fewer changes. Defaults to None, the BIC (p + 1)·ln(n).
- <u>minimum_segment (int, optional):</u> The fewest observations of a segment. A segment of
two nearly equal values has a variance close to zero, which the Gaussian cost
rewards without bound, so the variance costs need a few more. Defaults to 5.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and segment the Start, End, Observations, Mean and
Standard Deviation, with the Penalty used.

**Notes:**

- When returns have fat tails, the Gaussian cost splits them more often than a
volatility model would: weekly or monthly returns, or a larger penalty, give fewer
and longer segments.
- A variance is floored at 1e-6 times that of the whole series, so a segment of
equal values has a finite cost, unlike ruptures, which adds 1e-6 to it instead.
- The change points equal those of an exhaustive search; RiskLabAI's
`pelt_change_points` calls ruptures.
- $$y_{t}$$ is the column series (Return by default), the mean and variance cost is the default, every segment has
at least 5 observations by default, and a given penalty replaces the BIC penalty.
- Per segment come its Start, End, Observations, Mean and Standard Deviation (with $$n - 1$$ in the denominator).
- Related measures: `get_structural_breaks`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "TLT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_change_points(period="monthly", cost="variance")
```

Which returns:

|     |   | Start   | End     |   Observations |    Mean |   Standard Deviation |   Penalty |
|:----|:--|:--------|:--------|---------------:|--------:|---------------------:|----------:|
| QQQ | 1 | 2016-02 | 2018-09 |             32 |  0.0196 |               0.0319 |    9.5582 |
| QQQ | 2 | 2018-10 | 2025-12 |             87 |  0.0161 |               0.0587 |    9.5582 |
| TLT | 1 | 2016-02 | 2025-12 |            119 | -0.0002 |               0.0393 |    9.5582 |

---

## get_time_varying_beta
Estimate a time-varying regression of every asset with the Kalman filter, or by OLS on a rolling or expanding window: its alpha and beta as they change over time.

A time-varying regression lets the alpha and the beta of an asset against another series, such as the market, change over time. In its state space form, estimated with the Kalman filter, both coefficients take a random step every period; how large those steps are, and how much noise surrounds the regression, is estimated by maximum likelihood. A beta that drifts, such as a stock becoming more sensitive to the market, shows up without choosing the window of a rolling regression, while a beta that is constant stays flat.

The formula for the Kalman filter regression is as follows:

$$
y_{t} = \alpha_{t} + \beta_{t} \cdot x_{t} + \epsilon_{t}
$$

$$
\alpha_{t} = \alpha_{t-1} + \eta_{t}
$$

$$
\beta_{t} = \beta_{t-1} + \zeta_{t}
$$

Where $$y_{t}$$ is the asset's series and $$x_{t}$$ the independent series, on the dates both have, and $$\epsilon_{t}$$, $$\eta_{t}$$ and $$\zeta_{t}$$ are normal with mean 0 and variances $$\sigma_{\epsilon}^{2}$$, $$\sigma_{\alpha}^{2}$$ and $$\sigma_{\beta}^{2}$$, so alpha and beta are random walks. The variances are fitted by Maximum Likelihood with the Kalman filter. Alpha and Beta are the filtered states given $$y_{1}$$, ..., $$y_{t}$$, updated with the observations up to their date only, and the Beta Standard Error is the square root of the filtered variance of $$\beta_{t}$$. The three variances that set how fast the estimates adapt are estimated on the whole sample, however, so the path is not entirely what would have been known at the time.

The rolling and expanding regressions instead fit OLS on the last m dates, or on every date up to t once m dates are available:

$$
(\hat{\alpha}_{t},\; \hat{\beta}_{t})' = (\sum_{s} x_{s}x_{s}')^{- 1} \cdot \sum_{s} x_{s}y_{s} \;\text{over the dates}\; s \;\text{in the window},\;\; \text{with}\;\; x_{s} = (1,\; x_{s})'
$$

$$
\operatorname{SE}(\hat{\beta}_{t}) = \sqrt{\hat{\sigma}_{t}^{2} \cdot \left[(\sum_{s} x_{s}x_{s}')^{- 1}\right] \;\text{}_{22}},\;\; \text{with}\; \hat{\sigma}_{t}^{2} \;\text{the sum of squared residuals in the window over}\; m - 2 \;\text{and}\; m \;\text{its number of dates}
$$

A rolling window forgets the past at a fixed pace and an expanding one never does, while the Kalman filter estimates how fast the coefficients move. Every rolling and expanding estimate only uses the dates up to it.

Read a time-varying Beta as the slope the asset had at each date: a rising path means the asset has become more sensitive to the benchmark, a falling one less so. Compare the Kalman path with the rolling one, since the filter lets the Beta move at a fitted pace, while a window moves only as the old dates drop out. The first dates rest on few observations, so read them with their standard error in mind.

**Also known as:** Kalman filter beta, dynamic beta, rolling regression, recursive regression.

**References:**

- paper | Durbin, J. and Koopman, S.J. (2012). "Time Series Analysis by State Space Methods." Oxford University Press, 2nd edition.
- paper | Zivot, E. and Wang, J. (2006). "Modeling Financial Time Series with S-PLUS." Springer, 2nd edition, chapter 9.
- library | Referenced against statsmodels' [RollingOLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.rolling.RollingOLS.html){:target="_blank"} (rolling and expanding regressions)

**Args:**

- <u>dependent_tickers (str &#124; list[str] &#124; None, optional):</u> The assets whose beta is
estimated. Defaults to None, which uses every asset except the independent one.
- <u>independent_ticker (str &#124; None, optional):</u> The asset the beta is measured
against. Defaults to None, which uses the Benchmark or the second series.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>method (str, optional):</u> The estimator. Options are: "kalman" (Kalman filter),
"rolling" (OLS on a rolling window), "expanding" (OLS on an expanding window).
Defaults to "kalman".
- <u>window (int, optional):</u> The dates in every rolling window, or in the first expanding
one; not used by the Kalman filter. Defaults to 252.

**Returns:**

pd.DataFrame: Per date and asset the Alpha, the Beta and the standard error of
the beta, NaN on the first date(s) where they are not yet identified (before the
first full window for the rolling and expanding regressions).

**Notes:**

- Requires statsmodels (`pip install financetoolkit[econometrics]`).
- By default every asset is regressed on the Benchmark of the Toolkit (or, with standalone data, on the second
series), using the column series (Return by default). The window m is 252 dates by default.
- The model is a statsmodels MLEModel state space model, diffusely initialized and fitted on the series
divided by their standard deviations, and scaled back.
- The filter starts without prior knowledge of the coefficients, so the first date (or the first few, when the
independent series starts with zeros) cannot separate the alpha from the beta and is NaN.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01",
    end_date="2025-12-31",
)

beta = toolkit.econometrics.get_time_varying_beta(period="monthly")

beta.xs("Beta", axis=1, level=1).iloc[12::24]
```

Which returns:

| Date    |   AAPL |   MSFT |
|:--------|-------:|-------:|
| 2016-02 | 1.2708 | 1.5813 |
| 2018-02 | 1.1427 | 1.3183 |
| 2020-02 | 1.3197 | 1.1153 |
| 2022-02 | 1.2496 | 0.9853 |
| 2024-02 | 1.2526 | 0.9525 |

---

## get_dcc_garch
Estimate the dynamic conditional correlation between every pair of assets: how it changes over time, with the DCC-GARCH(1,1) model of Engle (2002).

Dynamic conditional correlation is the correlation between two assets as it changes over time. Longin and Solnik (2001) find that the correlation of international equity markets rises in bear markets, when diversification is needed most. A rolling correlation sees that late and depends on its window, while the DCC-GARCH(1,1) model of Engle (2002) updates the correlation every period. Every asset gets its own GARCH(1,1) volatility, and the correlation of the standardized returns follows a GARCH-like recursion around their long-run correlation, with a (how strongly it reacts to news) and b (how persistent it is) estimated by maximum likelihood.

The formula for the DCC-GARCH model is as follows:

$$
z_{i,t} = \frac{r_{i,t} - \operatorname{mean}\left(r_{i}\right)}{\sigma_{i,t}}
$$

$$
\sigma_{i,t}^{2} = \omega + \alpha \cdot u_{i,t-1}^{2} + \beta \cdot \sigma_{i,t-1}^{2}
$$

$$
\text{GARCH Persistence} = \alpha + \beta
$$

$$
Q_{t} = (1 - a - b) \cdot \bar{Q} + a \cdot z_{t-1} \cdot z'_{t-1} + b \cdot Q_{t-1}
$$

$$
R_{i,j,t} = \frac{Q_{i,j,t}}{\sqrt{Q_{i,i,t} \cdot Q_{j,j,t}}}
$$

$$
\text{Log Likelihood} = -0.5 \cdot \sum_{t=1}^{T} \left(\ln\left(\text{Det}(R_{t})\right) + z'_{t} \cdot R_{t}^{-1} \cdot z_{t}\right)
$$

Where $$r_{i,t}$$ is the return of asset i and $$\sigma_{i,t}^{2}$$ its GARCH(1,1) variance of the demeaned returns u, with the parameters $$\omega$$, $$\alpha$$ and $$\beta$$. $$z_{i,t}$$ is the standardized return, $$\bar{Q}$$ the sample correlation of z and $$Q_{0} = \bar{Q}$$. $$R_{t}$$ holds the conditional correlations and Det is the determinant. a and b maximize the correlation log-likelihood, with $$a \geq 0$$, $$b \geq 0$$ and $$a + b < 1$$.

The a and b read like the alpha and beta of a GARCH model, for the correlation instead of the variance: a large a means the correlation jumps after joint surprises, and $$a + b$$ close to 1 that a change in the correlation lasts long before it reverts to the long-run correlation $$\bar{Q}$$. With a close to 0 the model comes down to a constant correlation. A conditional correlation that rises in a sell-off shows the diversification between two assets fading when it is needed most, which a hedge ratio or a portfolio risk based on the long-run correlation misses. The model gives every pair the same a and b, which keeps it estimable for many assets but makes all correlations react alike.

**Also known as:** DCC, dynamic conditional correlation model.

**References:**

- paper | Engle, R. (2002). "Dynamic Conditional Correlation: A Simple Class of Multivariate Generalized Autoregressive Conditional Heteroskedasticity Models." Journal of Business & Economic Statistics, 20(3), 339-350.
- paper | Longin, F. and Solnik, B. (2001). "Extreme Correlation of International Equity Markets." The Journal of Finance, 56(2), 649-676.

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>parameters (bool, optional):</u> Whether to return the estimated parameters (a, b and
the GARCH persistence of every asset) instead of the correlations. Defaults
to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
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

pd.DataFrame: The conditional correlation of every pair of assets per date, or
the parameters of the model.

**Notes:**

- $$r_{i,t}$$ is the column series (Return by default) on the dates all assets have.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2018-01-01",
    end_date="2025-12-31",
)

correlations = toolkit.econometrics.get_dcc_garch()

correlations.resample("Y").mean().round(4)
```

Which returns:

| Date   |   AAPL / MSFT |   AAPL / XOM |   MSFT / XOM |
|:-------|--------------:|-------------:|-------------:|
| 2018   |        0.6048 |       0.2794 |       0.2725 |
| 2019   |        0.578  |       0.2983 |       0.2641 |
| 2020   |        0.6665 |       0.2883 |       0.2265 |
| 2021   |        0.62   |       0.1383 |       0.0786 |
| 2022   |        0.7084 |       0.2283 |       0.1692 |
| 2023   |        0.5802 |       0.1707 |       0.0388 |
| 2024   |        0.5378 |       0.102  |       0.0238 |
| 2025   |        0.4637 |       0.1994 |       0.1144 |

---

## get_pairs_trading
Calculate the statistics of trading the spread between every pair of assets: how far the spread is from its mean and the position that gives.

Pairs trading bets on the spread between two assets returning to its mean. The hedge ratio follows from regressing one log price on the other; what remains is the spread, and when the two are cointegrated the spread reverts to its mean. Its z-score says how far it is from that mean in standard deviations, and the half-life how many periods the spread takes to close half its gap to the mean.

Threshold rules trade on the z-score: short the spread (sell the first asset, buy the hedge ratio of the second) once the z-score rises above the entry threshold, buy it once it falls below minus the threshold, and close the position once the z-score crosses the exit threshold on its way back (below it for a short, above minus it for a long). A z-score that jumps past the band in one period still closes the position, and one that lands beyond the entry threshold on the other side reverses it.

Gatev, Goetzmann and Rouwenhorst (2006) open a position when the normalized prices of a pair drift two standard deviations (of their formation period) apart and close it when the prices cross, which is an exit threshold of 0; closing at 0.5 takes profits before the spread is fully back at its mean.

The formula for pairs trading is as follows:

$$
y_{t} = c + h \cdot x_{t} + s_{t}
$$

$$
Z_{t} = \frac{s_{t} - \operatorname{mean}\left(s\right)}{\operatorname{std}\left(s\right)}
$$

$$
\text{Signal}_{t} = -1 \quad \text{if } Z_{t} > \texttt{entry\_z\_score}
$$

$$
\text{Signal}_{t} = 1 \quad \text{if } Z_{t} < -\texttt{entry\_z\_score}
$$

$$
\Delta s_{t} = a + \lambda \cdot s_{t-1} + \epsilon_{t}
$$

$$
\text{Half Life} = -\frac{\ln\left(2\right)}{\ln\left(1 + \lambda\right)}
$$

Where $$y_{t}$$ and $$x_{t}$$ are the price levels of the two assets, fitted by OLS, h is the Hedge Ratio, c the Intercept, $$s_{t}$$ the Spread and $$Z_{t}$$ its Z-Score. a and $$\lambda$$ come from the regression of the change in the spread on its previous level. A short signal (-1) holds until the z-score falls below the exit threshold and a long signal (+1) until it rises above minus the exit threshold, with 0 otherwise. The Half-Life is infinite when $$\lambda$$ is (nearly) zero or positive.

The Cointegration P-Value, that of the Engle-Granger test of $$y_{t}$$ on $$x_{t}$$, says whether there is a mean-reverting relationship to trade at all (below 0.05). The hedge ratio and intercept are estimated on the whole period, so the spread, and with it every z-score and signal, uses information from after its date. A rolling window only makes the mean and standard deviation of the z-score backward-looking; a backtest without look-ahead estimates the hedge ratio on a formation period and trades in the period after it.

**Also known as:** spread trading, pairs strategy.

**References:**

- paper | Gatev, E., Goetzmann, W.N. and Rouwenhorst, K.G. (2006). "Pairs Trading: Performance of a Relative-Value Arbitrage Rule." The Review of Financial Studies, 19(3), 797-827.
- paper | Engle, R.F. and Granger, C.W.J. (1987). "Co-Integration and Error Correction: Representation, Estimation, and Testing." Econometrica, 55(2), 251-276.
- library | Referenced against statsmodels' [coint](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.coint.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to "daily".
- <u>column (str, optional):</u> The price column. Defaults to "Adj Close".
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window for the
mean and standard deviation of the z-score, at least 2. Defaults to None, which
uses the full sample.
- <u>entry_z_score (float, optional):</u> The z-score at which a position is opened.
Defaults to 2.0.
- <u>exit_z_score (float, optional):</u> The z-score whose crossing on the way back closes
a position (0 closes when the spread is back at its mean). Defaults to 0.5.
- <u>log_prices (bool, optional):</u> Whether to use log prices, so the hedge ratio is an
elasticity. Defaults to True.
- <u>time_series (bool, optional):</u> Whether to return the Spread, Z-Score and Signal
per date instead of the summary. Defaults to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per pair the Hedge Ratio, Intercept, Half-Life (in periods),
Cointegration P-Value, the latest Z-Score and Signal (1 long, -1 short, 0 flat)
and the Number of Trades (positions opened, a reversal counting as a new one);
or, with time_series=True, the Spread, Z-Score and Signal per date.

**Notes:**

- Requires statsmodels (`pip install financetoolkit[econometrics]`).
- $$y_{t}$$ and $$x_{t}$$ are the (log, by default) column levels (Adj Close by default) on the dates both have, and
the entry and exit thresholds are 2.0 and 0.5 by default.
- The Z-Score uses the standard deviation with $$n - 1$$ in the denominator, over the full sample or a rolling
window.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_pairs_trading(rolling=60)
```

Which returns:

|    |     |   Hedge Ratio |   Intercept |   Half-Life |   Cointegration P-Value |   Z-Score |   Signal |   Number of Trades |
|:---|:----|--------------:|------------:|------------:|------------------------:|----------:|---------:|-------------------:|
| KO | PEP |        0.8683 |     -0.3053 |     290.869 |                  0.7519 |    0.6838 |        0 |                 42 |

---

## get_optimal_trading_rule
Find the optimal trading rule of every asset: the profit-taking and stop-loss levels with the highest Sharpe ratio for a long position.

The optimal trading rule is the pair of a profit-taking and a stop-loss level that gives a long position the highest Sharpe ratio. López de Prado (2018, chapter 13) finds it on synthetic data: the log price follows the mean-reverting Ornstein-Uhlenbeck process fitted to it, and the rules are compared on simulated paths of that process.

The process is fitted to the log prices by a regression of each on the one before it, which gives how persistent the price is ($$\Phi$$), the level it reverts to (the Long-Run Mean) and the size of its shocks ($$\Sigma$$). Thousands of paths of that process are then simulated from the last price, and every pair of a profit-taking and a stop-loss level on a mesh, in units of $$\Sigma$$, is tried on the same paths: a position is closed once the price rises above the profit-taking level, falls below the stop-loss level or has been held for the maximum holding period. The rule with the highest Sharpe ratio of the gains is the optimal one.

The formula for the optimal trading rule is as follows:

$$
p_{t} = c + \phi \cdot p_{t-1} + \sigma \cdot \epsilon_{t}
$$

$$
\text{Long Run Mean} = \frac{c}{1 - \phi}
$$

$$
\text{Half Life} = -\frac{\ln\left(2\right)}{\ln\left(\phi\right)}
$$

$$
\text{Forecast} = \frac{\text{Long Run Mean} - p_{0}}{\sigma}
$$

$$
y_{t} = \frac{p_{t} - p_{0}}{\sigma}
$$

$$
y_{t} = (1 - \phi) \cdot \text{Forecast} + \phi \cdot y_{t-1} + \epsilon_{t}
$$

$$
\text{Sharpe Ratio} = \frac{\operatorname{mean}\left(\text{Gain}\right)}{\operatorname{std}\left(\text{Gain}\right)}
$$

Where $$p_{t}$$ is the log price and the first line is fitted by OLS, with $$\sigma$$ the standard deviation of the residuals ($$n - 2$$ degrees of freedom) and $$p_{0}$$ the last log price. The paths of $$y_{t}$$ start at $$y_{0} = 0$$ with standard normal $$\epsilon_{t}$$, and the profit-taking and stop-loss thresholds run over h, 2h, ... up to the maximum threshold, with the step h the maximum threshold divided by the grid size. The Gain of a path is $$y_{t}$$ at the first t where it is above the profit-taking threshold or below minus the stop-loss, or at the maximum holding period.

A price far below its long-run mean (a positive Forecast) favours a wide profit-taking level, one above it a tight stop-loss. For a price that hardly reverts ($$\Phi$$ close to 1, a long Half-Life) the Sharpe ratios are close to zero and the rule matters little.

**Also known as:** OTR, optimal profit-taking and stop-loss levels.

**References:**

- paper | López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, chapter 13, "Backtesting on Synthetic Data".
- paper | Broadie, M., Glasserman, P., & Kou, S. (1997). "A Continuity Correction for Discrete Barrier Options." Mathematical Finance, 7(4), 325-349.
- library | Referenced against RiskLabAI's [ou_rule_metrics](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/backtest/ou_trading_rules.py#L148){:target="_blank"}
- library | Shares similar logic as RiskLabAI's [fit_ornstein_uhlenbeck](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/backtest/ou_trading_rules.py#L269){:target="_blank"}
- library | Shares similar logic as RiskLabAI's [optimal_ou_trading_rule](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/backtest/ou_trading_rules.py#L198){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to "daily".
- <u>column (str, optional):</u> The price column. Defaults to "Adj Close".
- <u>maximum_threshold (float, optional):</u> The widest profit-taking and stop-loss level,
in units of Sigma. Defaults to 10.0.
- <u>grid_size (int, optional):</u> The number of levels on each side of the mesh, so the
mesh has grid_size² rules. Defaults to 20.
- <u>maximum_holding_period (int, optional):</u> The most periods a position is held.
Defaults to 100.
- <u>simulations (int, optional):</u> The number of simulated paths. Defaults to 10000.
- <u>seed (int, optional):</u> The seed of the simulation. Defaults to 0.
- <u>log_prices (bool, optional):</u> Whether to fit the process to the log prices. Pass False
for a series that can be zero or negative, such as a spread. Defaults to True.
- <u>grid (bool, optional):</u> Whether to return every rule of the mesh instead of the
optimal one. Defaults to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset the Phi, Half-Life (in periods), Sigma, Long-Run Mean (of the
log price), Forecast, the optimal Profit-Taking and Stop-Loss (in Sigma), and the
Mean and Standard Deviation of the gain (in Sigma), its Sharpe Ratio and the Average
Holding Period; with grid=True the Mean, Standard Deviation, Sharpe Ratio and
Average Holding Period of every rule, per asset, Profit-Taking and Stop-Loss.

**Notes:**

- Every rule is tried on the same paths, so the differences between neighbouring rules
are not simulation noise; the paths follow from the seed, so the result is the same
on every run. With a wide stop-loss a few large losses decide the standard deviation,
so the Sharpe ratio of such a rule can move by 0.1 or more with another seed at
10,000 paths; more paths narrow it.
- RiskLabAI's `ou_rule_metrics` gives the closed-form gain and exit time of the continuous
process, which the simulation agrees with once the levels are moved out by $$0.5826 \cdot \Sigma$$
for the discrete monitoring (Broadie, Glasserman and Kou, 1997).
- Unlike here, López de Prado draws new paths for every rule, closes a position one period after the
maximum holding period and takes the standard deviation with n in the denominator.
- The rule is for a long position. For a short position, analyze the negative of the
log prices (`Econometrics(data=...)` without log prices), whose rise is a fall
in the price.
- The simulation takes about a second per asset with the defaults.
- $$p_{t}$$ is the log of the column (Adj Close by default). The simulation runs 10,000 paths by default of at most
100 steps (the maximum holding period), with thresholds from 0.5 to 10 by default.
- The standard deviation divides by $$n - 1$$. The rule with the highest Sharpe Ratio is reported with its Mean
and Standard Deviation (in $$\sigma$$) and Average Holding Period.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["PFE", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_optimal_trading_rule()
```

Which returns:

|                        |      PFE |       KO |
|:-----------------------|---------:|---------:|
| Phi                    |   0.9977 |   0.9969 |
| Half-Life              | 303.568  | 222.457  |
| Sigma                  |   0.0158 |   0.01   |
| Long-Run Mean          |   3.3005 |   4.1335 |
| Forecast               |   9.5111 |  -9.4587 |
| Profit-Taking          |   6      |   0.5    |
| Stop-Loss              |  10      |   0.5    |
| Mean                   |   1.3971 |  -0.0498 |
| Standard Deviation     |   7.018  |   1.2679 |
| Sharpe Ratio           |   0.1991 |  -0.0393 |
| Average Holding Period |  55.5542 |   1.5936 |

---

## get_diebold_mariano_test
Calculate the Diebold-Mariano (1995) test per asset: whether one of two volatility forecasting methods predicts the realized (squared return) Variance more accurately.

The Diebold-Mariano test asks whether two forecasts of the same series are equally accurate: the null hypothesis is that their expected losses are equal, the alternative that one of them is more accurate. Here it compares two ways of forecasting the same asset's next-day variance, the exponentially weighted moving average (EWMA) and a plain rolling-window variance, to find whether one is significantly more accurate than the other for that asset.

The test takes the difference of the losses of the two forecasts in every period and asks whether its mean differs from zero. The squared return is a noisy stand-in for the true variance. Patton (2011) shows that the squared-error loss still ranks two volatility forecasts correctly with such a proxy, while the absolute-error loss can rank them the wrong way round, so the squared-error loss is the safer choice.

The formula for the Diebold-Mariano test is as follows:

$$
\sigma_{t}^{2} = \lambda \cdot \sigma_{t-1}^{2} + (1 - \lambda) \cdot r_{t-1}^{2}
$$

$$
d_{t} = L\left(r_{t}^{2} - f_{a,t}\right) - L\left(r_{t}^{2} - f_{b,t}\right)
$$

$$
\text{DM} = \frac{\operatorname{mean}\left(d\right)}{\sqrt{\frac{\gamma_{0}}{n}}} \cdot \sqrt{\frac{n - 1}{n}}
$$

$$
\gamma_{0} = \frac{\sum_{t=1}^{n} \left(d_{t} - \operatorname{mean}\left(d\right)\right)^{2}}{n}
$$

$$
\text{P Value} = 2 \cdot \left(1 - T_{n-1}\left(\left\lvert \text{DM}\right\rvert\right)\right)
$$

Where $$r_{t}$$ is the return, $$r_{t}^{2}$$ the realized variance and $$\sigma_{t}^{2}$$ the EWMA forecast with the decay $$\lambda$$, so the forecast for t uses returns up to $$t - 1$$. The rolling forecast is the sample variance (with $$n - 1$$ in the denominator) of the returns in a window up to $$t - 1$$. $$f_{a,t}$$ and $$f_{b,t}$$ are the two forecasts, $$d_{t}$$ the difference of their losses over n periods, and the loss L is squared ($$e^{2}$$) or absolute ($$\left\lvert e\right\rvert$$). DM includes the Harvey, Leybourne and Newbold (1997) correction for a one-step horizon, and $$T_{n-1}$$ is the distribution function of the Student-t distribution with $$n - 1$$ degrees of freedom.

The first method, $$f_{a}$$, is the EWMA forecast and the second, $$f_{b}$$, the rolling variance unless chosen otherwise. A negative statistic means the first method had the smaller losses and a positive one the second; a p-value below the significance level says the difference in accuracy is unlikely to be chance. A p-value above it does not make the two forecasts equally good, only indistinguishable on this sample, which with a noisy proxy such as the squared return takes a long history. The test compares the forecasts, not the models behind them, and holds for a fixed pair chosen in advance: picking the best of many forecasts first calls for a correction for data snooping.

**Also known as:** DM test.

**References:**

- paper | Diebold, F.X., & Mariano, R.S. (1995). "Comparing Predictive Accuracy." Journal of Business & Economic Statistics, 13(3), 253-263.
- paper | Patton, A.J. (2011). "Volatility Forecast Comparison Using Imperfect Volatility Proxies." Journal of Econometrics, 160(1), 246-256.
- paper | Harvey, D., Leybourne, S., & Newbold, P. (1997). "Testing the Equality of Prediction Mean Squared Errors." International Journal of Forecasting, 13(2), 281-291.

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily", since `window` is expressed in return observations of this
frequency.
- <u>method_a (str, optional):</u> The first volatility forecasting method. Options are: "ewma"
(RiskMetrics EWMA), "rolling" (rolling sample variance). Defaults to "ewma".
- <u>method_b (str, optional):</u> The second (competing) volatility forecasting method. Options are:
"ewma" (RiskMetrics EWMA), "rolling" (rolling sample variance). Defaults to "rolling".
- <u>window (int, optional):</u> The rolling window size used by the rolling method, at least 2.
Defaults to 22 (approximately one trading month).
- <u>lambda_ (float, optional):</u> The decay factor used by the EWMA method. Defaults to 0.94.
- <u>loss (str, optional):</u> The loss function to compare forecast errors with. Options are:
"squared" (squared error), "absolute" (absolute error). Defaults to "squared".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Diebold-Mariano statistic, its p-value, the mean loss differential (negative
favors `method_a`) and the number of observations used, per asset.

**Notes:**

- Both forecasts for period t use only the returns up to, and including, period $$t - 1$$, so this
is a genuinely out-of-sample forecast comparison rather than an in-sample fit comparison.
- Each asset uses its own return history, so an asset with a shorter history does not shorten
the comparison of the others.
- Like `Risk.get_var_backtest`, this is calculated over the full return history rather than the
`within_period` slices used elsewhere in this module, since the rolling/EWMA forecasts need more
history than a single sub-period provides.
- $$\lambda$$ is 0.94 and the rolling window 22 returns by default.
- Related measures: `Risk.get_ewma_volatility`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "CVX", "SHEL", "BP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_diebold_mariano_test(method_a="ewma", method_b="rolling")
```

Which returns:

|                           |       XOM |       CVX |      SHEL |        BP |
|:--------------------------|----------:|----------:|----------:|----------:|
| Diebold-Mariano Statistic |   -3.8972 |   -4.9425 |   -1.8516 |   -1.2994 |
| P-Value                   |    0.0001 |    0      |    0.0643 |    0.1941 |
| Mean Loss Differential    |    0      |    0      |    0      |    0      |
| Observations              | 1232      | 1232      | 1232      | 1232      |

---

## get_mincer_zarnowitz_test
Calculate the Mincer-Zarnowitz test per asset: whether a volatility forecast is unbiased and efficient, judged by regressing the realized variance on the forecast.

The Mincer-Zarnowitz test asks whether a forecast is unbiased and efficient: the null hypothesis is that a regression of the realized values on the forecast has an intercept of 0 and a slope of 1, so the realized value is on average what was forecast, and the alternative is that it does not. For a volatility forecast, the realized value is the realized variance, measured by the squared return.

The formula for the Mincer-Zarnowitz test is as follows:

$$
\text{Realized Variance}_{t} = r_{t}^{2}
$$

$$
\sigma_{t}^{2} = \lambda \cdot \sigma_{t-1}^{2} + (1 - \lambda) \cdot r_{t-1}^{2}
$$

$$
r_{t}^{2} = a + b \cdot \hat{\sigma}_{t}^{2} + e_{t}
$$

$$
W = D' \cdot \operatorname{cov}\left(\hat{\beta}\right)^{-1} \cdot D
$$

$$
D = \hat{\beta} - \beta_{0}
$$

$$
F = \frac{W}{2}
$$

Where $$r_{t}$$ is the return and $$\sigma_{t}^{2}$$ the EWMA forecast with the decay $$\lambda$$, so the forecast for t uses returns up to $$t - 1$$; the rolling forecast is the sample variance (with $$n - 1$$ in the denominator) of the returns in a window up to $$t - 1$$. The regression is fitted by least squares, with $$\hat{\beta}$$ the fitted a and b and $$\beta_{0}$$ their values 0 and 1, so W is the Wald statistic of $$a = 0$$ and $$b = 1$$, and F is F-distributed with 2 and $$n - 2$$ degrees of freedom. $$\operatorname{cov}\left(\hat{\beta}\right)$$ is the ordinary least squares covariance, or the Newey-West covariance.

A slope below 1 means the forecast moves more than the variance that follows (it overreacts), above 1 that it moves too little. The R-squared shows how much of the variation in the realized variance the forecast explains, the measure Andersen and Bollerslev (1998) judge volatility forecasts of the same asset by. The squared return is a noisy measure of the variance, so the R-squared stays low even for a good forecast.

**Also known as:** MZ regression, Mincer-Zarnowitz regression.

**References:**

- paper | Mincer, J.A. and Zarnowitz, V. (1969). "The Evaluation of Economic Forecasts." In Economic Forecasts and Expectations: Analysis of Forecasting Behavior and Performance, NBER, 3-46.
- paper | Andersen, T.G. and Bollerslev, T. (1998). "Answering the Skeptics: Yes, Standard Volatility Models do Provide Accurate Forecasts." International Economic Review, 39(4), 885-905.
- library | Referenced against statsmodels' [RegressionResults.wald_test](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.RegressionResults.wald_test.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily", since `window` is expressed in return observations of this
frequency.
- <u>method (str, optional):</u> The volatility forecasting method. Options are: "ewma"
(RiskMetrics EWMA), "rolling" (rolling sample variance). Defaults to "ewma".
- <u>window (int, optional):</u> The rolling window size used by the rolling method, at least 2.
Defaults to 22 (approximately one trading month).
- <u>lambda_ (float, optional):</u> The decay factor used by the EWMA method. Defaults to 0.94.
- <u>lags (int, optional):</u> The Newey-West lags of the covariance of the coefficients, 0 for
the ordinary least squares covariance. Defaults to 0.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The intercept, slope, R-squared, F-statistic, its p-value and the number of
observations per asset.

**Notes:**

- The forecasts for period t use only the returns up to period $$t - 1$$, as in
`get_diebold_mariano_test`, which compares two of these forecasts with each other.
- Each asset uses its own return history.
- $$\lambda$$ is 0.94 and the rolling window 22 returns by default; the Newey-West covariance applies with lags
above 0 (0 by default).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "CVX", "SHEL", "BP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_mincer_zarnowitz_test(lags=5)
```

Which returns:

|              |       XOM |       CVX |      SHEL |        BP |
|:-------------|----------:|----------:|----------:|----------:|
| Intercept    |    0.0001 |    0.0001 |    0.0002 |    0.0002 |
| Slope        |    0.4378 |    0.6155 |    0.1938 |    0.2136 |
| R Squared    |    0.0447 |    0.0331 |    0.0218 |    0.0204 |
| F-Statistic  |   18.1866 |    4.1724 |   73.5504 |   75.3465 |
| P-Value      |    0      |    0.0156 |    0      |    0      |
| Observations | 1253      | 1253      | 1253      | 1253      |

---

## get_clark_west_test
Calculate the Clark-West test per asset: whether an autoregressive forecast predicts the next return better than the historical average, the model it nests.

The Clark-West test asks whether a larger forecasting model predicts better than a smaller model nested in it: the null hypothesis is that both are equally accurate, the one-sided alternative that the larger model is more accurate. Here the smaller model is the historical average, the benchmark of return predictability (Welch and Goyal, 2008), and the larger one the AR(1) forecast, which adds yesterday's return as a predictor.

The larger model has to estimate a slope that is zero when returns are unpredictable, which adds noise to its forecasts, so comparing the plain mean squared prediction errors (as the Diebold-Mariano test does) favours the historical average too much. Clark and West correct the larger model's errors for that noise.

The formula for the Clark-West test is as follows:

$$
\hat{y}_{1,t} = \frac{\sum_{i=1}^{\texttt{window}} r_{t-i}}{\texttt{window}}
$$

$$
\hat{y}_{2,t} = a + b \cdot r_{t-1}
$$

$$
f_{t} = (r_{t} - \hat{y}_{1,t})^{2} - \left((r_{t} - \hat{y}_{2,t})^{2} - (\hat{y}_{1,t} - \hat{y}_{2,t})^{2}\right)
$$

$$
\text{CW} = \frac{\operatorname{mean}\left(f\right)}{\text{SE}\left(\operatorname{mean}\left(f\right)\right)}
$$

$$
\text{SE}\left(\operatorname{mean}\left(f\right)\right) = \frac{s}{\sqrt{n}}
$$

$$
\text{P Value} = 1 - \Phi(\text{CW})
$$

Where $$r_{t}$$ is the return, $$\hat{y}_{1,t}$$ the historical average of the returns in the window up to $$t - 1$$ and $$\hat{y}_{2,t}$$ the AR(1) forecast, with a and b fitted by least squares on the pairs of returns in that window. $$f_{t}$$ is the adjusted difference of the squared errors over n forecasts, s its standard deviation (ddof = 1) and $$\Phi$$ the standard normal distribution function.

The p-value is one-sided: a positive statistic above 1.645 (5%) means the AR(1) forecast is better.

**Also known as:** CW test, MSPE-adjusted test, nested forecast comparison.

**References:**

- paper | Clark, T.E. and West, K.D. (2007). "Approximately Normal Tests for Equal Predictive Accuracy in Nested Models." Journal of Econometrics, 138(1), 291-311.
- paper | Welch, I. and Goyal, A. (2008). "A Comprehensive Look at the Empirical Performance of Equity Premium Prediction." The Review of Financial Studies, 21(4), 1455-1508.
- library | Shares similar logic as statsmodels' [OLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily", since `window` is expressed in return observations of this
frequency.
- <u>window (int, optional):</u> The number of returns (or pairs of returns) both forecasts are
estimated on, at least 3. Defaults to 252.
- <u>lags (int, optional):</u> The Newey-West lags of the standard error, 0 for the ordinary one.
Defaults to 0.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Clark-West statistic, its one-sided p-value, the mean squared
prediction errors of the historical average and the AR(1) forecast, the adjusted one of
the AR(1) forecast and the number of observations per asset.

**Notes:**

- Both forecasts are out of sample: the forecast for period t uses the returns up to $$t - 1$$
only. They are the forecasts `get_directional_accuracy_test` evaluates by their sign.
- Each asset uses its own return history.
- The window is 252 returns by default. With lags above 0 (0 by default) the standard error is its Newey-West
version.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "BTCUSD", "TLT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_clark_west_test(period="weekly", window=104)
```

Which returns:

|                            |    ^GSPC |   BTCUSD |      TLT |
|:---------------------------|---------:|---------:|---------:|
| Clark-West Statistic       |  -1.0092 |   1.7101 |  -0.2758 |
| P-Value                    |   0.8436 |   0.0436 |   0.6086 |
| MSPE Restricted            |   0.0007 |   0.0083 |   0.0004 |
| MSPE Unrestricted          |   0.0007 |   0.0082 |   0.0004 |
| MSPE Unrestricted Adjusted |   0.0007 |   0.0081 |   0.0004 |
| Observations               | 416      | 417      | 416      |

---

## get_local_projections
Calculate the impulse response of every ticker to a shock in another by local projections: how much a ticker moves 0, 1, 2, ... periods after a one-unit move in the shock ticker (the independent ticker, the Benchmark by default), with a confidence band.

Local projections (Jordà, 2005) estimate an impulse response, how much a series moves 0, 1, 2, ... periods after a one-unit move in another series, the shock, with a separate regression for each horizon: the series h periods ahead on the shock today, with lags of both as controls. No VAR has to describe the whole system, so a misspecified one does not carry its errors into the later horizons.

The formula for the local projections is as follows:

$$
y_{t+h} = \alpha_{h} + \beta_{h} \cdot s_{t} + \sum_{l=1}^{p} (\gamma_{h,l} \cdot y_{t-l} + \delta_{h,l} \cdot s_{t-l}) + \epsilon_{t+h}
$$

$$
Y_{t+h} = \sum_{j=0}^{h} y_{t+j}
$$

$$
\text{Lower Band}_{h} = \beta_{h} - z \cdot \text{SE}(\beta_{h})
$$

$$
\text{Upper Band}_{h} = \beta_{h} + z \cdot \text{SE}(\beta_{h})
$$

$$
z = \Phi_{\text{inv}}\left(\frac{1 + \texttt{confidence}}{2}\right)
$$

Where y is the series, s the shock, $$h = 0$$, ..., H the horizon and p the number of lags. The cumulative response puts $$Y_{t+h}$$ on the left instead of $$y_{t+h}$$. The response at horizon h is $$\beta_{h}$$, with SE the Newey-West standard error with $$h + 1$$ lags and $$\Phi_{\text{inv}}$$ the standard normal quantile function.

On returns, the response at horizon 0 is close to the beta to the shock ticker, and the later horizons show whether the move continues or reverses. The cumulative response is that of the sum of the returns up to each horizon, close to the response of the price.

**Also known as:** local projection impulse response, LP-IRF, Jordà local projections.

**References:**

- paper | Jordà, Ò. (2005). "Estimation and Inference of Impulse Responses by Local Projections." American Economic Review, 95(1), 161-182.
- library | Referenced against statsmodels' [OLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html){:target="_blank"}

**Args:**

- <u>independent_ticker (str &#124; None, optional):</u> The ticker whose move is the shock.
Defaults to None, which takes "Benchmark" when the data has it and the first
ticker otherwise.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to model. Defaults to "Return".
- <u>periods (int, optional):</u> The last horizon H, the number of periods ahead to trace the
response out to. Defaults to 10.
- <u>lags (int, optional):</u> The lags of the ticker and the shock used as controls. Defaults
to 1.
- <u>cumulative (bool, optional):</u> Whether to trace the cumulative response, the response of
the price for returns. Defaults to False.
- <u>confidence (float, optional):</u> The confidence level of the band. Defaults to 0.95.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The response, its standard error, the lower and upper band and the
observations of every other ticker (columns) per horizon (rows, 0 = impact).

**Notes:**

- Each ticker is paired with the shock ticker on the dates both have.
- The response is to a move of 1 in the shock's units, so for returns to a 100% return;
multiply by a typical move (such as 0.01) to read it as the response to a 1% move.
- y is the ticker's column (Return by default) and s that of the shock ticker, the independent ticker (the
Benchmark by default). H is 10 periods and p 1 lag by default.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XLE", "XLK", "TLT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_local_projections(period="weekly", periods=4)["TLT"]
```

Which returns:

|   Horizon |   Response |   Standard Error |   Lower |   Upper |   Observations |
|----------:|-----------:|-----------------:|--------:|--------:|---------------:|
|         0 |    -0.0408 |           0.0515 | -0.1419 |  0.0602 |            520 |
|         1 |    -0.0201 |           0.0591 | -0.136  |  0.0958 |            519 |
|         2 |     0.0009 |           0.0462 | -0.0896 |  0.0914 |            518 |
|         3 |     0.0125 |           0.039  | -0.064  |  0.0889 |            517 |
|         4 |     0.0031 |           0.0399 | -0.0752 |  0.0814 |            516 |

---

## get_arima_forecast
Fit an ARIMA(p, d, q) model to every ticker's price series and forecast it: the future path of each series from its own past values and past forecast errors.

An ARIMA(p, d, q) model, the Box-Jenkins model, forecasts a series from its own past values and past forecast errors. It differences the series d times to remove a (stochastic) trend, then fits an autoregressive-moving-average model to the result, with p past values and q past errors.

The formula for the ARIMA model is as follows:

$$
y_{t} = \Delta^{d} \cdot Y_{t}
$$

$$
y_{t} - \mu = \sum_{i=1}^{p} \phi_{i} \cdot (y_{t-i} - \mu) + \epsilon_{t} + \sum_{j=1}^{q} \theta_{j} \cdot \epsilon_{t-j}
$$

$$
\hat{Y}_{T+h} = \mathbb{E}\left[Y_{T+h}\right]
$$

Where $$Y_{t}$$ is the level of the series, $$y_{t}$$ that level differenced d times, $$\mu$$ the mean ($$d = 0$$) or drift ($$d \geq 1$$) of $$y_{t}$$ when a constant is added and 0 otherwise, $$\phi_{i}$$ and $$\theta_{j}$$ the autoregressive and moving-average coefficients and $$\epsilon_{t}$$ the forecast error. The model is fitted by exact Maximum Likelihood via the Kalman filter. The forecast is the conditional mean given $$Y_{1}$$, ..., $$Y_{T}$$ for every step h ahead, in levels.

The order can also be chosen for every series with the stepwise search of Hyndman and Khandakar (2008), without seasonality:

- d: the series is differenced until the KPSS test no longer rejects stationarity at 5%, at most twice
- p and q: from the lowest AICc = -2·ln L + 2m + 2m(m + 1) / (n - m - 1), m the parameters, of ARIMA(2, d, 2), (1, d, 0), (0, d, 1) and (1, d, 1), then moving p and/or q by ±1 while that lowers the AICc, with 1 ≤ p + q ≤ 5
- The constant is kept only for d ≤ 1

Box and Jenkins (1970) built the approach as a cycle of identification, estimation and diagnostic checking: difference the series until it looks stationary, pick p and q from the autocorrelations, fit, and check that the residuals are white noise before forecasting. The stepwise search automates the first two steps, with the KPSS test of Kwiatkowski, Phillips, Schmidt and Shin (1992) for d and the small-sample corrected AIC of Hurvich and Tsai (1989) for p and q; the third, the check of the residuals, is still the user's (the Ljung-Box test does it).

The forecast is a conditional mean, the single most likely path, not a range of outcomes. For a price level with $$d = 1$$ the series is a random walk plus short-lived corrections, so the forecast quickly settles into a straight line: the last price plus the drift for every step ahead, with the autoregressive and moving-average terms adding a small adjustment over the first few steps only. That straight line is the honest answer for a price that follows a random walk, not a sign of a fault, and it means ARIMA adds little to a forecast of a liquid asset's price beyond the drift. The drift itself is the average change over the history fitted, so a strong rally in the sample extends into the forecast, which is why removing the constant can give a more cautious forecast of a price level.

The model assumes a constant variance and a linear, stable process. Volatility clustering, structural breaks and regime changes break that, and the fitted coefficients then describe an average of periods that may not resemble the next one. A high order fits the sample closely but forecasts worse, as noisy coefficients compound over the horizon; the information criteria guard against that only within the orders they compare. Forecast accuracy shows only out of sample, which the forecast error measures and the Diebold-Mariano test compare across models; exponential smoothing is the main alternative family for forecasting a single series, and a Vector Autoregression forecasts several series jointly.

**Also known as:** Box-Jenkins model, auto ARIMA.

**References:**

- paper | Box, G.E.P. and Jenkins, G.M. (1970). "Time Series Analysis: Forecasting and Control." Holden-Day.
- paper | Hurvich, C.M. and Tsai, C.-L. (1989). "Regression and Time Series Model Selection in Small Samples." Biometrika, 76(2), 297-307.
- paper | Kwiatkowski, D., Phillips, P.C.B., Schmidt, P. and Shin, Y. (1992). "Testing the Null Hypothesis of Stationarity Against the Alternative of a Unit Root." Journal of Econometrics, 54(1-3), 159-178.
- paper | Hyndman, R.J. and Khandakar, Y. (2008). "Automatic Time Series Forecasting: The forecast Package for R." Journal of Statistical Software, 27(3), 1-22.

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to fit. Defaults to
"Adj Close".
- <u>p (int, optional):</u> The autoregressive order. Defaults to 1.
- <u>d (int, optional):</u> The number of times to difference the series. Defaults
to 1 (the typical choice for a non-stationary price level series).
- <u>q (int, optional):</u> The moving-average order. Defaults to 1.
- <u>forecast_steps (int, optional):</u> The number of periods ahead to forecast.
Defaults to 5.
- <u>add_constant (bool, optional):</u> Whether to estimate the mean of the
differenced series (its drift for `d >= 1`). Defaults to True -- see
`time_series_model.get_arima_forecast` for when to set this to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among
the tickers forecast. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>select_order (bool, optional):</u> Whether to choose p, d and q per ticker with the
Hyndman-Khandakar search, ignoring `p`, `d` and `q`. Defaults to False.

**Returns:**

pd.DataFrame: The `forecast_steps`-ahead forecast, one column per ticker,
indexed `1, ..., forecast_steps` (periods ahead, not a continuation of the
historical date index). Each ticker's ARIMA model is fit independently on
its own history; a ticker without enough data has an empty (NaN) column.

**Notes:**

- See `time_series_model.get_arima_forecast`'s `Notes` for this estimator's
practical limitations (in particular, keep `p + q` small).
- Requires statsmodels (`pip install financetoolkit[econometrics]`).
- The order search fits 10 to 30 models per ticker and takes several seconds per ticker
of daily data; the order chosen for every ticker is logged.
- $$Y_{t}$$ is the column level (Adj Close by default), with $$d = 1$$ and p = q = 1 by default; the stepwise search
runs with `select_order`.
- The model is fitted with statsmodels' ARIMA. The model function `time_series_model.get_arima_forecast`
explains the formula, the estimation and its practical caveats in more depth.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GCUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_arima_forecast(forecast_steps=10)
```

Which returns:

|   Step |   GCUSD |
|-------:|--------:|
|      1 | 4348.31 |
|      2 | 4348.36 |
|      3 | 4350.81 |
|      4 | 4352.45 |
|      5 | 4354.36 |
|      6 | 4356.18 |
|      7 | 4358.03 |
|      8 | 4359.87 |
|      9 | 4361.72 |
|     10 | 4363.56 |

---

## get_exponential_smoothing_forecast
Forecast every asset with exponential smoothing or the Theta method: a weighted average of its past values, with weights that fall off exponentially, extended with a trend and a season, and the prediction interval around it.

Exponential smoothing forecasts a series with a weighted average of its past values whose weights fall off exponentially with their age, so the latest values count most and old ones fade without ever being cut off. It was developed in the 1950s for inventory and sales forecasting, where it needed little computation and adapted to changes in the level of demand. The methods differ in the parts they track: a level, a trend, a trend that fades and a seasonal pattern. Each is fitted here as a state space model with additive errors (Hyndman, Koehler, Ord and Snyder, 2008) by maximum likelihood, which gives the smoothing parameters and a prediction interval around the forecast that widens with the horizon. Exponential smoothing and the Theta Method serve as baselines that a more elaborate model has to beat. For a price that follows a random walk, the forecasts say little beyond the last price: the prediction interval is the more informative part.

The Simple Exponential Smoothing (SES) of Brown (1959) tracks only the level of a series: it suits a series without a trend or season, whose mean wanders over time.

The formula for the Simple Exponential Smoothing updates the level $$\ell_{t}$$, the smoothed value of the series $$y_{t}$$, as a weighted average of the newest value and the previous level, with the smoothing parameter alpha between 0 and 1:

$$
\ell_{t} = \alpha \cdot y_{t} + (1 - \alpha) \cdot \ell_{t-1}
$$

The forecast for every horizon h is the last level:

$$
\hat{y}_{t+h} = \ell_{t}
$$

An alpha close to 1 follows the latest value, so the forecast is close to the last observation; an alpha close to 0 averages over a long history. The forecast is flat, so it lags behind a series with a trend.

The Holt Linear Trend Method of Holt (1957) adds a trend to the level, so that the forecast continues the recent direction of the series instead of staying flat.

The formula for the Holt Linear Trend Method updates the level $$\ell_{t}$$ of the series $$y_{t}$$ as a weighted average of the newest value and the previous level moved on by the previous trend b, with $$\alpha$$ between 0 and 1:

$$
\ell_{t} = \alpha \cdot y_{t} + (1 - \alpha) \cdot (\ell_{t-1} + b_{t-1})
$$

The trend $$b_{t}$$ is a weighted average of the latest change in the level and the previous trend, with beta between 0 and 1:

$$
b_{t} = \beta \cdot (\ell_{t} - \ell_{t-1}) + (1 - \beta) \cdot b_{t-1}
$$

The forecast h periods ahead extends the last level along the last trend:

$$
\hat{y}_{t+h} = \ell_{t} + h \cdot b_{t}
$$

The forecast is a straight line, which suits a series with a steady trend. Trends rarely last indefinitely, so at long horizons the forecast tends to overshoot.

The Damped Trend Method of Gardner and McKenzie (1985) adds a damping parameter $$\phi$$ to the trend of the Holt Linear Trend Method, so that the trend fades with the horizon. It answers the tendency of a linear trend to overshoot at long horizons.

The formula for the Damped Trend Method updates the level $$\ell_{t}$$ of the series $$y_{t}$$ as a weighted average of the newest value and the previous level moved on by the damped previous trend b, with $$\alpha$$ between 0 and 1 and $$\phi$$ between 0 and 1:

$$
\ell_{t} = \alpha \cdot y_{t} + (1 - \alpha) \cdot (\ell_{t-1} + \phi \cdot b_{t-1})
$$

The trend $$b_{t}$$ is a weighted average of the latest change in the level and the damped previous trend, with beta between 0 and 1:

$$
b_{t} = \beta \cdot (\ell_{t} - \ell_{t-1}) + (1 - \beta) \cdot \phi \cdot b_{t-1}
$$

The forecast h periods ahead adds the trend damped by $$\phi$$ for every period ahead:

$$
\hat{y}_{t+h} = \ell_{t} + \sum_{i=1}^{h} \phi^{i} \cdot b_{t}
$$

The forecast follows the trend at short horizons and levels off at $$\ell_{t} + \frac{\phi}{1 - \phi} \cdot b_{t}$$ at long ones. A $$\phi$$ close to 1 gives the Holt Linear Trend Method, a $$\phi$$ close to 0 a flat forecast.

The Holt-Winters Method of Winters (1960) adds a seasonal pattern of m periods to the level and trend of Holt (1957): the season is additive, a fixed amount above or below the trend at each position in the season.

The formula for the Holt-Winters Method updates the level $$\ell_{t}$$ as a weighted average of the newest value of the series $$y_{t}$$ without its seasonal part s and the previous level moved on by the previous trend b, with alpha between 0 and 1:

$$
\ell_{t} = \alpha \cdot (y_{t} - s_{t-m}) + (1 - \alpha) \cdot (\ell_{t-1} + b_{t-1})
$$

The trend $$b_{t}$$ is a weighted average of the latest change in the level and the previous trend, with beta between 0 and 1:

$$
b_{t} = \beta \cdot (\ell_{t} - \ell_{t-1}) + (1 - \beta) \cdot b_{t-1}
$$

The seasonal part $$s_{t}$$ is a weighted average of the newest deviation from the level and trend and the seasonal part one season of m periods earlier, with $$\gamma$$ between 0 and 1:

$$
s_{t} = \gamma \cdot (y_{t} - \ell_{t-1} - b_{t-1}) + (1 - \gamma) \cdot s_{t-m}
$$

The forecast h periods ahead, up to one season, extends the level along the trend and adds the seasonal part of that position in the season:

$$
\hat{y}_{t+h} = \ell_{t} + h \cdot b_{t} + s_{t+h-m}
$$

It suits a series with a stable seasonal pattern, such as monthly sales or energy demand. A season that grows with the level of the series fits better on its logarithm.

The Theta Method of Assimakopoulos and Nikolopoulos (2000) splits a series into lines of different curvature, the theta lines, forecasts each and combines them. Hyndman and Billah (2003) showed that its standard form is the Simple Exponential Smoothing with a drift of half the slope of a straight line fitted to the series. It was the most accurate method of the M3 forecasting competition (Makridakis and Hibon, 2000).

The formula for the Theta Method smooths the series $$y_{t}$$ with Simple Exponential Smoothing into the level $$\ell_{t}$$, with $$\alpha$$ between 0 and 1:

$$
\ell_{t} = \alpha \cdot y_{t} + (1 - \alpha) \cdot \ell_{t-1}
$$

The forecast h periods ahead adds half the slope $$b_{0}$$ of a straight line fitted to the series by least squares, with a correction for the t values the smoothing started from:

$$
\hat{y}_{t+h} = \ell_{t} + \frac{b_{0} \cdot \left(h - 1 + \frac{1}{\alpha} - \frac{(1 - \alpha)^{t}}{\alpha}\right)}{2}
$$

The forecast rises or falls with the average slope of the whole sample, so it continues a long trend but reacts slowly when the trend turns. A seasonal series is deseasonalized before the fit and reseasonalized after.

**Also known as:**

- Simple Exponential Smoothing: SES, ETS(A,N,N)
- Holt Linear Trend Method: Holt's linear trend method, Holt's method, double exponential smoothing, ETS(A,A,N)
- Damped Trend Method: damped trend exponential smoothing, damped Holt method, ETS(A,Ad,N)
- Holt-Winters Method: Holt-Winters additive method, triple exponential smoothing, seasonal exponential smoothing, ETS(A,A,A)
- Theta Method: Theta model, simple exponential smoothing with drift

**References:**

- paper | Simple Exponential Smoothing: Brown, R.G. (1959). "Statistical Forecasting for Inventory Control." McGraw-Hill.
- paper | Holt Linear Trend Method, Holt-Winters Method: Holt, C.C. (1957). "Forecasting Seasonals and Trends by Exponentially Weighted Moving Averages." ONR Memorandum 52, Carnegie Institute of Technology. Reprinted in the International Journal of Forecasting, 20(1), 5-10 (2004).
- paper | Holt-Winters Method: Winters, P.R. (1960). "Forecasting Sales by Exponentially Weighted Moving Averages." Management Science, 6(3), 324-342.
- paper | Damped Trend Method: Gardner, E.S. and McKenzie, E. (1985). "Forecasting Trends in Time Series." Management Science, 31(10), 1237-1246.
- paper | Simple Exponential Smoothing, Holt Linear Trend Method, Damped Trend Method, Holt-Winters Method: Hyndman, R.J., Koehler, A.B., Ord, J.K. and Snyder, R.D. (2008). "Forecasting with Exponential Smoothing: The State Space Approach." Springer.
- paper | Theta Method: Assimakopoulos, V. and Nikolopoulos, K. (2000). "The theta model: a decomposition approach to forecasting." International Journal of Forecasting, 16(4), 521-530.
- paper | Theta Method: Hyndman, R.J. and Billah, B. (2003). "Unmasking the Theta method." International Journal of Forecasting, 19(2), 287-290.
- paper | Theta Method: Makridakis, S. and Hibon, M. (2000). "The M3-Competition: results, conclusions and implications." International Journal of Forecasting, 16(4), 451-476.
- library | Shares similar logic as statsmodels' [ETSModel](https://www.statsmodels.org/stable/generated/statsmodels.tsa.exponential_smoothing.ets.ETSModel.html){:target="_blank"} (Simple Exponential Smoothing, Holt Linear Trend Method, Damped Trend Method, Holt-Winters Method)
- library | Shares similar logic as statsmodels' [ThetaModel](https://www.statsmodels.org/stable/generated/statsmodels.tsa.forecasting.theta.ThetaModel.html){:target="_blank"} (Theta Method)

**Args:**

- <u>method (str, optional):</u> The method. Options are: "simple" (Simple Exponential Smoothing, a
level), "holt" (Holt Linear Trend Method, a level and a trend), "damped" (Damped Trend Method,
a trend that fades), "holt_winters" (Holt-Winters Method, a level, a trend and an additive
season), "theta" (Theta Method, smoothing with drift). Defaults to "simple".
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to forecast. Defaults to "Adj Close".
- <u>forecast_steps (int, optional):</u> The number of periods ahead to forecast. Defaults to 5.
- <u>seasonal_periods (int &#124; None, optional):</u> The periods in a season of the Holt-Winters
and Theta methods. Defaults to None, which takes a year of observations from the
spacing of the dates (252 trading days, 52 weeks, 12 months, 4 quarters).
- <u>confidence (float, optional):</u> The confidence of the prediction interval. Defaults to 0.95.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset the Forecast and the Lower and Upper Bound of its prediction
interval, indexed by the steps ahead 1, ..., `forecast_steps`.

**Notes:**

- Each asset is fitted on its own history; one without enough data (ten values, or two
seasons for Holt-Winters) is logged and left out.
- The series $$y_{t}$$ is `column` (Adj Close by default) and the season m is `seasonal_periods`. The
parameters $$\alpha$$, $$\beta$$, $$\gamma$$ and $$\phi$$ and the initial states are fitted by maximum likelihood
(statsmodels ETSModel and ThetaModel), and the Lower and Upper Bound are the prediction interval
at `confidence` (95% by default). The interval of the Theta Method is that of Simple Exponential
Smoothing with drift.
- The seasonal states of the Holt-Winters Method start from a classical decomposition of the first
years (the heuristic of Hyndman et al., 2008). The Theta Method deseasonalizes the series by a
classical decomposition (multiplicative for positive data) when its autocorrelation at the season is
significant at 10%.
- The exponential smoothing model of `get_out_of_sample_validation` measures how often the prediction interval
held on data the method was not fitted on.
- Requires statsmodels (`pip install financetoolkit[econometrics]`).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_exponential_smoothing_forecast(method="damped")["AAPL"]
```

Which returns:

|   Step |   Forecast |   Lower Bound |   Upper Bound |
|-------:|-----------:|--------------:|--------------:|
|      1 |    270.916 |       264.906 |       276.926 |
|      2 |    270.916 |       262.416 |       279.416 |
|      3 |    270.916 |       260.505 |       281.326 |
|      4 |    270.916 |       258.895 |       282.937 |
|      5 |    270.915 |       257.475 |       284.356 |

---

## get_seasonal_decomposition
Decompose every series into its trend, its seasonal pattern and the remainder, and give the seasonally adjusted series: how much of a move is the usual pattern of the time of year (or week) and how much is news.

A seasonal decomposition splits a series into a trend, the slow movement of its level; a seasonal part, the pattern that repeats every year, quarter or week; and a remainder, what neither explains. The series without its seasonal part is the seasonally adjusted series, the form in which statistical offices publish many macroeconomic series, as it shows whether a change is more than the usual pattern of the time of year. Series published without seasonal adjustment, such as retail sales, employment, energy demand and consumer prices, still hold their seasonal pattern. The decompositions here are additive, the parts add up to the series, so a pattern that grows with the level of the series fits better on its logarithm. The trend and the season near the ends of the sample are the least certain and move as new data arrives.

The Seasonal-Trend Decomposition Based on Loess (STL) of Cleveland, Cleveland, McRae and Terpenning (1990) estimates the trend and the season with local regressions (Loess) in turn. Unlike the Classical Decomposition it lets the seasonal pattern change slowly over the years, gives a trend up to the last date and, in its robust form, keeps outliers from bending the season.

The formula for the Seasonal-Trend Decomposition Based on Loess splits the series $$x_{t}$$ into the trend $$T_{t}$$, the seasonal part $$S_{t}$$ and the remainder $$R_{t}$$:

$$
x_{t} = T_{t} + S_{t} + R_{t}
$$

In an inner loop, the series without its trend is smoothed by Loess separately for every position in the season, which gives $$S_{t}$$, and the series without $$S_{t}$$ is smoothed by Loess into $$T_{t}$$. In the outer, robust loop the observations with a large remainder get lower (bisquare) weights and the inner loop runs again, so outliers end up in the remainder rather than in the season. The seasonally adjusted series is $$x_{t} - S_{t}$$.

The decomposition is descriptive: it shows how large the seasonal swings are and whether they change, and it makes the seasonally adjusted series comparable from one month (or quarter) to the next. The spans of the Loess smoothers set how fast the trend and the season may change, and a different choice gives a different split.

The Multiple Seasonal-Trend Decomposition Based on Loess (MSTL) of Bandara, Hyndman and Bergmeir (2021) extends STL to a series with several seasonal patterns at once, such as daily data with a weekly and a yearly season.

The formula for the Multiple Seasonal-Trend Decomposition Based on Loess splits the series $$x_{t}$$ into the trend $$T_{t}$$, k seasonal parts $$S_{i,t}$$ of $$m_{1}$$ to $$m_{k}$$ periods, from the shortest season to the longest, and the remainder $$R_{t}$$:

$$
x_{t} = T_{t} + \sum_{i=1}^{k} S_{i,t} + R_{t}
$$

It runs STL for each season in turn, from the shortest, on the series without the other seasonal parts, and repeats the round twice so that the seasons settle. The seasonally adjusted series is $$x_{t}$$ minus every seasonal part.

Each season has its own part, which shows how much of the variation each pattern explains. Seasons whose lengths are multiples of each other, or a long season with few repetitions in the sample, are hard to separate.

The Classical Decomposition estimates the trend with a centred moving average over one season and the seasonal part with the average deviation from that trend at each position in the season. It is the oldest form of seasonal adjustment and the base of the methods that followed, such as X-11.

The formula for the Classical Decomposition starts from the trend $$T_{t}$$, the centred moving average of the series $$x_{t}$$ over a season of m periods; for an even $$m = 2 \cdot k$$ it is the 2 x m moving average, which gives the two ends half weight:

$$
T_{t} = \frac{\frac{x_{t-k}}{2} + \sum_{j=1 - k}^{k - 1} x_{t+j} + \frac{x_{t+k}}{2}}{m}
$$

For an odd $$m = 2 \cdot k + 1$$ it is the plain average of the m values around t:

$$
T_{t} = \frac{\sum_{j=-k}^{k} x_{t+j}}{m}
$$

The seasonal part $$S_{t}$$ is the average $$A_{p}$$ of the detrended series $$x_{t} - T_{t}$$ over the dates at the same position p in the season as t, minus the average of those m averages, so the season sums to zero:

$$
S_{t} = A_{p} - \frac{\sum_{q=1}^{m} A_{q}}{m}
$$

The remainder is what the trend and the season leave:

$$
R_{t} = x_{t} - T_{t} - S_{t}
$$

The classical seasonal part repeats the same pattern every year, so a season that changes over time shows up in the remainder rather than in the season. The trend is missing for the first and last k dates, and the moving average bends around outliers, which then end up in the season. Read the seasonal part as an average pattern, not as a forecast of this year's swing.

**Also known as:**

- Seasonal-Trend Decomposition Based on Loess: STL, STL decomposition
- Multiple Seasonal-Trend Decomposition Based on Loess: MSTL, multiple seasonal decomposition
- Classical Decomposition: classical seasonal decomposition, moving average decomposition

**References:**

- paper | Seasonal-Trend Decomposition Based on Loess: Cleveland, R.B., Cleveland, W.S., McRae, J.E. and Terpenning, I. (1990). "STL: A Seasonal-Trend Decomposition Procedure Based on Loess." Journal of Official Statistics, 6(1), 3-73.
- paper | Multiple Seasonal-Trend Decomposition Based on Loess: Bandara, K., Hyndman, R.J. and Bergmeir, C. (2021). "MSTL: A Seasonal-Trend Decomposition Algorithm for Time Series with Multiple Seasonal Patterns." arXiv:2107.13462.
- paper | Classical Decomposition: Hyndman, R.J. and Athanasopoulos, G. (2021). "Forecasting: Principles and Practice." 3rd edition, OTexts, section 3.4.
- library | Shares similar logic as statsmodels' [STL](https://www.statsmodels.org/stable/generated/statsmodels.tsa.seasonal.STL.html){:target="_blank"} (Seasonal-Trend Decomposition Based on Loess)
- library | Shares similar logic as statsmodels' [MSTL](https://www.statsmodels.org/stable/generated/statsmodels.tsa.seasonal.MSTL.html){:target="_blank"} (Multiple Seasonal-Trend Decomposition Based on Loess)
- library | Referenced against statsmodels' [seasonal_decompose](https://www.statsmodels.org/stable/generated/statsmodels.tsa.seasonal.seasonal_decompose.html){:target="_blank"} (Classical Decomposition)

**Args:**

- <u>method (str, optional):</u> The method. Options are: "stl" (Seasonal-Trend Decomposition Based on
Loess, STL), "mstl" (Multiple Seasonal-Trend Decomposition Based on Loess, several seasons),
"classical" (Classical Decomposition, moving averages). Defaults to "stl".
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to decompose. Defaults to "Adj Close".
- <u>seasonal_periods (int &#124; list[int] &#124; None, optional):</u> The periods in the season, or a
list of them for MSTL (such as [5, 21] for a week and a month of trading days).
Defaults to None, which takes a year of observations from the spacing of the
dates (252 trading days, 52 weeks, 12 months, 4 quarters).
- <u>robust (bool, optional):</u> Whether STL and MSTL down-weight outliers. Defaults to True.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and date the Trend, the Seasonal part (a "Seasonal m" column per
season with several MSTL seasons), the Remainder and the Seasonally Adjusted series.

**Notes:**

- A series needs two full seasons; one with fewer values is logged and left out.
- The series $$x_{t}$$ is `column` (Adj Close by default) and the season m is `seasonal_periods`. STL and
MSTL use statsmodels' default spans, and `robust` switches their outer loop on or off.
- The trend and season near the ends of the sample move as new data arrives.
- Requires statsmodels (`pip install financetoolkit[econometrics]`).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XLE", "XLU"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_seasonal_decomposition(period="monthly")["XLE"].tail(12)
```

Which returns:

| Date    |   Trend |   Seasonal |   Remainder |   Seasonally Adjusted |
|:--------|--------:|-----------:|------------:|----------------------:|
| 2025-01 | 42.0379 |    -1.189  |      0.7307 |               42.7686 |
| 2025-02 | 42.0466 |     0.3014 |      0.8258 |               42.8723 |
| 2025-03 | 42.0752 |     2.4826 |      0.1241 |               42.1993 |
| 2025-04 | 42.1088 |    -1.4475 |     -2.1713 |               39.9375 |
| 2025-05 | 42.1428 |    -3.2566 |      0.0963 |               42.2391 |
| 2025-06 | 42.1768 |    -0.805  |     -0.4912 |               41.6856 |
| 2025-07 | 42.2108 |     0.8304 |     -1.0037 |               41.207  |
| 2025-08 | 42.2454 |     1.4042 |     -0.0793 |               42.1661 |
| 2025-09 | 42.2817 |     0.8484 |      0.3015 |               42.5832 |
| 2025-10 | 42.3205 |     0.0777 |      0.4453 |               42.7658 |
| 2025-11 | 42.3625 |     2.0401 |     -0.4313 |               41.9312 |
| 2025-12 | 42.4079 |     0.3568 |      1.0765 |               43.4843 |

---

## get_var_forecast
Fit a Vector Autoregression (VAR) across every ticker and forecast it: how the tickers move together, each driven by the past values of all of them.

A Vector Autoregression (VAR) models several series jointly: each series is regressed on past values of all of them, including its own. Each asset's future can therefore depend on its own history and on the history of the others, without deciding in advance which one drives which.

The formula for the Vector Autoregression is as follows:

$$
Y_{t} = c + \sum_{l=1}^{\texttt{lags}} \Phi_{l} \cdot Y_{t-l} + e_{t}
$$

$$
\hat{Y}_{T+h} = c + \sum_{l=1}^{\texttt{lags}} \Phi_{l} \cdot \hat{Y}_{T+h-l}
$$

$$
\hat{Y}_{s} = Y_{s} \quad \text{if } s \leq T
$$

Where $$Y_{t}$$ holds the values of all tickers at time t, c the constants, each $$\Phi_{l}$$ a matrix of coefficients, $$e_{t}$$ the errors and T the last observation. Each equation is an OLS regression on a constant and the lagged values of all tickers. Because every equation has the same regressors, the model is estimated exactly by a separate OLS regression per ticker. Forecasts are produced by running the fitted equations forward one step at a time, feeding each forecast back in as the most recent lag.

The coefficients show how shocks spread between assets: a significant coefficient of one ticker's lagged return in the equation of another means the first moves ahead of the second. A VAR assumes stationary series, so returns are generally more suitable than prices, and for returns the forecast reverts within a few steps to the average return, as their autocorrelations are small. The value of the model then lies less in the forecast than in the impulse responses and variance decomposition built on it, which trace how a shock to one asset spreads to the others. Every lag adds a coefficient for every pair of tickers, so a few lags on many tickers already spend a lot of observations; the lag order selection weighs that with information criteria. For price levels that are cointegrated, the Vector Error Correction Model keeps the long-run relation a VAR on returns leaves out.

**Also known as:** VAR model, vector autoregressive model.

**References:**

- paper | Sims, C.A. (1980). "Macroeconomics and Reality." Econometrica, 48(1), 1-48.
- library | Referenced against statsmodels' [VAR](https://www.statsmodels.org/stable/generated/statsmodels.tsa.vector_ar.var_model.VAR.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to model. Defaults to
"Return".
- <u>lags (int &#124; str, optional):</u> The VAR order, or the information criterion that
selects it from 1 to - <u>10 (see `get_var_lag_order`):</u> "aic" (Akaike), "bic"
(Schwarz), "hq" (Hannan-Quinn), "fpe" (final prediction error). Defaults to 1.
- <u>forecast_steps (int, optional):</u> The number of periods ahead to forecast.
Defaults to 5.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among
the tickers modeled jointly. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The `forecast_steps`-ahead forecast, one column per ticker,
indexed `1, ..., forecast_steps` (periods ahead).

**Notes:**

- Unlike `get_vecm_forecast`, this operates on `column` directly (typically
"Return", a stationary series) rather than price levels -- a VAR in levels is
misspecified for non-stationary series (see
`cointegration_model.get_johansen_cointegration`); use `get_vecm_forecast`
instead if the assets' price levels are cointegrated.
- $$Y_{t}$$ holds every ticker's column (Return by default), with 1 lag by default.
- Related measures: `get_impulse_response_function`, `get_variance_decomposition`, `get_granger_causality`,
`get_unit_root_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^VIX", "^VIX3M"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_var_forecast(column="Adj Close", forecast_steps=20)
```

Which returns:

|   Step |    ^VIX |   ^VIX3M |
|-------:|--------:|---------:|
|      1 | 15.2738 |  18.3697 |
|      2 | 15.5632 |  18.5402 |
|      3 | 15.8222 |  18.6935 |
|      4 | 16.0539 |  18.8314 |
|      5 | 16.2614 |  18.9557 |
|      6 | 16.4473 |  19.0679 |
|      7 | 16.6141 |  19.1693 |
|      8 | 16.7638 |  19.261  |
|      9 | 16.8983 |  19.3441 |
|     10 | 17.0192 |  19.4196 |
|     11 | 17.1281 |  19.4882 |
|     12 | 17.2262 |  19.5506 |
|     13 | 17.3147 |  19.6077 |
|     14 | 17.3947 |  19.6599 |
|     15 | 17.4671 |  19.7077 |
|     16 | 17.5326 |  19.7517 |
|     17 | 17.5922 |  19.7921 |
|     18 | 17.6463 |  19.8295 |
|     19 | 17.6957 |  19.8641 |
|     20 | 17.7407 |  19.8962 |

---

## get_var_lag_order
Calculate the information criteria of a Vector Autoregression (VAR) across every ticker for every lag order: how many past periods the VAR forecast needs.

The lag order of a Vector Autoregression is the number of past periods each of its equations uses. More lags always fit the sample better but cost k² coefficients each, with k the number of tickers. Information criteria weigh the fit against those coefficients, and the order with the lowest value is the one to use.

The formula for the information criteria is as follows:

$$
\text{AIC}(p) = \ln\left(\text{Det}(\hat{\Sigma}_{p})\right) + \frac{2 \cdot m}{T}
$$

$$
m = p \cdot k^{2} + k
$$

$$
\text{BIC}(p) = \ln\left(\text{Det}(\hat{\Sigma}_{p})\right) + \frac{\ln\left(T\right) \cdot m}{T}
$$

$$
\text{HQ}(p) = \ln\left(\text{Det}(\hat{\Sigma}_{p})\right) + \frac{2 \cdot \ln\left(\ln\left(T\right)\right) \cdot m}{T}
$$

$$
\text{FPE}(p) = \left(\frac{T + k \cdot p + 1}{T - k \cdot p - 1}\right)^{k} \cdot \text{Det}(\hat{\Sigma}_{p})
$$

Where p is the lag order, every order is fitted on the same T observations (those after the largest order tried), Σ̂ₚ = E'E / T is the residual covariance of the VAR(p) with a constant, m the number of coefficients, k the number of tickers and Det the determinant.

The BIC and HQ pick the true order as the sample grows; the AIC and FPE tend to pick longer lags, which can suit forecasting.

**Also known as:** VAR lag selection, VAR order selection.

**References:**

- paper | Lütkepohl, H. (2005). "New Introduction to Multiple Time Series Analysis." Springer, section 4.3.
- paper | Akaike, H. (1974). "A New Look at the Statistical Model Identification." IEEE Transactions on Automatic Control, 19(6), 716-723.
- paper | Schwarz, G. (1978). "Estimating the Dimension of a Model." Annals of Statistics, 6(2), 461-464.
- paper | Hannan, E.J. and Quinn, B.G. (1979). "The Determination of the Order of an Autoregression." Journal of the Royal Statistical Society, Series B, 41(2), 190-195.
- library | Referenced against statsmodels' [VAR.select_order](https://www.statsmodels.org/stable/generated/statsmodels.tsa.vector_ar.var_model.VAR.select_order.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to model. Defaults to "Return".
- <u>max_lag (int, optional):</u> The largest lag order. Defaults to 10.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the tickers
modeled jointly. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The AIC, BIC, HQ and FPE per lag order from 0 to `max_lag`.

**Notes:**

- The VAR is fitted on every ticker's column (Return by default) for every order up to `max_lag`, and
`get_var_forecast(lags="bic")` picks the order directly.
- Related measures: `get_var_forecast`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^VIX", "^VIX3M"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_var_lag_order(column="Adj Close", max_lag=5)
```

Which returns:

|   Lags |     AIC |     BIC |      HQ |     FPE |
|-------:|--------:|--------:|--------:|--------:|
|      0 |  3.7466 |  3.7549 |  3.7497 | 42.3787 |
|      1 | -1.6974 | -1.6728 | -1.6882 |  0.1832 |
|      2 | -1.7054 | -1.6644 | -1.69   |  0.1817 |
|      3 | -1.7018 | -1.6443 | -1.6802 |  0.1824 |
|      4 | -1.6974 | -1.6235 | -1.6696 |  0.1832 |
|      5 | -1.6945 | -1.6042 | -1.6605 |  0.1837 |

---

## get_var_diagnostics
Calculate the diagnostics of a Vector Autoregression (VAR) across every ticker: whether the VAR forecast is stable and whether its residuals are free of autocorrelation, normal and without volatility clustering.

The diagnostics of a Vector Autoregression check whether the fitted model can be trusted: whether it is stable, and whether its residuals are free of autocorrelation, normal and without volatility clustering. Each residual test has the absence of its problem as the null hypothesis. The stability check takes the moduli of the eigenvalues of the companion matrix of the coefficient matrices $$A_{1}$$, ..., $$A_{p}$$: the VAR is stable when the largest is below 1.

The formula for the residual tests is as follows:

$$
Q = T^{2} \cdot \sum_{j=1}^{h} \frac{\text{Tr}\left(C'_{j} \cdot C_{0}^{-1} \cdot C_{j} \cdot C_{0}^{-1}\right)}{T - j}
$$

$$
w_{t} = P^{-1} \cdot (u_{t} - \bar{u})
$$

$$
b_{1} = \frac{\sum_{t=1}^{T} w_{t}^{3}}{T}
$$

$$
b_{2} = \frac{\sum_{t=1}^{T} w_{t}^{4}}{T} - 3
$$

$$
\text{JB} = \frac{T \cdot b'_{1} \cdot b_{1}}{6} + \frac{T \cdot b'_{2} \cdot b_{2}}{24}
$$

$$
R_{m}^{2} = 1 - \frac{2 \cdot \text{Tr}\left(\hat{\Omega} \cdot \hat{\Omega}_{0}^{-1}\right)}{k \cdot (k + 1)}
$$

$$
\text{LM} = \frac{T_{a} \cdot k \cdot (k + 1) \cdot R_{m}^{2}}{2}
$$

Where k is the number of tickers, T the observations of the fit, p its lags, uₜ its residuals and Cⱼ = Σₜ uₜuₜ₋ⱼ' / T their autocovariances. Q is the portmanteau (Hosking) statistic, chi-squared with $$k^{2} \cdot (h - p)$$ degrees of freedom up to the lag h, and Tr the trace. The normality (Lütkepohl) test uses P with $$P \cdot P'$$ the residual covariance and $$b_{1}$$ and $$b_{2}$$ the skewness and excess kurtosis of every component of $$w_{t}$$, the powers taken element by element; JB is chi-squared with 2k degrees of freedom. The ARCH (multivariate LM) test regresses the distinct elements of $$u_{t} \cdot u'_{t}$$ (vech) on a constant and its $$q = 5$$ lags, with $$\hat{\Omega}$$ and $$\hat{\Omega}_{0}$$ the residual covariances of that regression and of the constant only; LM is over its $$T_{a}$$ observations and chi-squared with $$\frac{q \cdot k^{2} \cdot (k + 1)^{2}}{4}$$ degrees of freedom.

A VAR whose largest root reaches 1 explodes or wanders instead of returning to its mean, so its forecasts and impulse responses do not settle. Autocorrelated residuals say it needs more lags. Non-normal residuals and volatility clustering leave the coefficients valid but make the classical standard errors and forecast intervals too narrow.

**Also known as:** VAR residual diagnostics, VAR stability check.

**References:**

- paper | Lütkepohl, H. (2005). "New Introduction to Multiple Time Series Analysis." Springer, sections 2.1.1, 4.4, 4.5 and 16.5.
- paper | Hosking, J.R.M. (1980). "The Multivariate Portmanteau Statistic." Journal of the American Statistical Association, 75(371), 602-608.
- library | Referenced against statsmodels' [VARResults.is_stable, test_whiteness and test_normality](https://www.statsmodels.org/stable/generated/statsmodels.tsa.vector_ar.var_model.VARResults.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to model. Defaults to "Return".
- <u>lags (int &#124; str, optional):</u> The VAR order, or the information criterion that selects
it, as in `get_var_forecast`. Defaults to 1.
- <u>max_lag (int, optional):</u> The autocorrelation lags h of the portmanteau test, more
than the VAR order. Defaults to 10.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the tickers
modeled jointly. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The largest root modulus and whether the VAR is stable, then the statistic,
degrees of freedom and p-value of the portmanteau, normality and ARCH tests.

**Notes:**

- The ARCH test has 5·k²(k + 1)² / 4 degrees of freedom, 45 for two tickers, so it needs a long
sample; without enough observations for the regression it is NaN.
- The VAR is the one of `get_var_forecast`, and h is `max_lag` (10 by default).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^VIX", "^VIX3M"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_var_diagnostics(lags="bic")
```

Which returns:

|                                |         Value |
|:-------------------------------|--------------:|
| Largest Root Modulus           |     0.1361    |
| Stable                         |     1         |
| Portmanteau Statistic          |    50.7538    |
| Portmanteau Degrees of Freedom |    36         |
| Portmanteau P-Value            |     0.0524    |
| Normality Statistic            | 18869.1       |
| Normality Degrees of Freedom   |     4         |
| Normality P-Value              |     0         |
| ARCH Statistic                 |   465.623     |
| ARCH Degrees of Freedom        |    45         |
| ARCH P-Value                   |     2.797e-71 |

---

## get_impulse_response_function
Calculate the Impulse Response Function (IRF) of a Vector Autoregression across every ticker: how a shock to each ticker propagates through the whole system over the periods ahead.

An Impulse Response Function (IRF) traces how a shock to one series of a Vector Autoregression propagates through the whole system over the periods ahead: the response of every ticker to a shock in every ticker, including itself. Rather than forecasting the levels forward, it shows the dynamics the VAR has estimated. The shock is one standard deviation of the orthogonalized innovation by default and a unit shock to the reduced-form residual otherwise.

The formula for the Impulse Response Function is as follows:

$$
\Psi_{n} = \sum_{l=1}^{\min\left(n, p\right)} \Phi_{l} \cdot \Psi_{n-l}
$$

$$
\Sigma_{u} = \frac{\hat{U}' \cdot \hat{U}}{T - k \cdot p - 1}
$$

$$
\Sigma_{u} = P \cdot P'
$$

$$
\Theta_{n} = \Psi_{n} \cdot P
$$

$$
\text{Response}_{i,j}(n) = \Theta_{n,i,j}
$$

Where $$\Psi_{n}$$ are the moving-average matrices of the VAR(p), starting from the identity matrix, $$\Phi_{l}$$ its coefficient matrices, $$\hat{U}$$ its residuals over T observations of k tickers, $$\Sigma_{u}$$ their covariance and P its lower-triangular Cholesky factor. $$\Theta_{n} = \Psi_{n} \cdot P$$ is orthogonalized (a one-standard-deviation shock); without orthogonalization $$\Theta_{n} = \Psi_{n}$$ (a unit reduced-form shock). The response of ticker i, n periods after a shock to ticker j, is the (i, j) element of $$\Theta_{n}$$.

Because the orthogonalized shocks come from a Cholesky factor, the order of the tickers is an identifying assumption.

Sims (1980) put impulse responses at the centre of the analysis of Vector Autoregressions: the coefficient matrices of a VAR are hard to read on their own, while the response of every series to a shock shows what the system as a whole implies. Each response is in the unit of the column modelled, so with returns a response of 0.002 at horizon 1 says that one period after a typical shock to ticker j, ticker i's return is 0.2 percentage points higher than it would otherwise have been. The impact response at horizon 0 shows how the tickers move together within the period, and responses that die out quickly mark a system whose shocks are absorbed fast, as returns of liquid assets tend to be; summing the responses gives the cumulative effect on the price.

The Cholesky ordering is the main way the function misleads. The first ticker's shock moves every other ticker within the period, while the last ticker's shock moves none of the others on impact, so the same data can show a strong spillover from one ticker to another in one ordering and almost none in the reverse; Lütkepohl (2005) discusses this choice. With returns of tickers that trade at the same time there is usually no economic ordering, so a conclusion that only holds in one ordering is fragile. The generalized impulse responses of Pesaran and Shin (1998) do not depend on the ordering; the Diebold-Yilmaz connectedness builds on them. The responses also inherit the VAR: too few lags leave dynamics in the residuals, a VAR on price levels rather than returns makes the responses persist almost indefinitely, and without standard errors a small response is not distinguishable from zero.

**Also known as:** IRF.

**References:**

- paper | Sims, C.A. (1980). "Macroeconomics and Reality." Econometrica, 48(1), 1-48.
- paper | Lütkepohl, H. (2005). "New Introduction to Multiple Time Series Analysis." Springer.
- paper | Pesaran, H.H. and Shin, Y. (1998). "Generalized Impulse Response Analysis in Linear Multivariate Models." Economics Letters, 58(1), 17-29.
- library | Referenced against statsmodels' [VARResults.irf](https://www.statsmodels.org/stable/generated/statsmodels.tsa.vector_ar.var_model.VARResults.irf.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to model. Defaults to
"Return".
- <u>lags (int, optional):</u> The VAR order. Defaults to 1.
- <u>periods (int, optional):</u> The number of periods ahead to trace the response
out to. Defaults to 10.
- <u>orthogonalized (bool, optional):</u> Whether to orthogonalize the shocks via a
Cholesky decomposition of the residual covariance matrix -- see
`time_series_model.get_impulse_response_function`. Defaults to True.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among
the tickers modeled jointly. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Each shock ticker's response table, one column per response
ticker, concatenated side by side under a top-level column per shock
ticker, indexed `0, ..., periods` (horizon, `0` = impact response).

**Notes:**

- The ordering of the tickers modeled determines which ticker is treated as
contemporaneously prior to the others. That ordering follows the Toolkit
instance's own ticker order and is not configurable here -- reorder the
Toolkit instance's tickers themselves to change the Cholesky identification
order -- see `time_series_model.get_impulse_response_function`'s `Notes`.
- The VAR is fitted on every ticker's column (Return by default) with $$p = 1$$ lag by default, and n runs from 0
to the number of periods.
- The model function `time_series_model.get_impulse_response_function` explains the formula and the Cholesky
orthogonalization in more depth.
- Related measures: `get_var_forecast`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^VIX", "^OVX"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_impulse_response_function(column="Adj Close", periods=20)
```

Which returns:

|   Horizon |   ^VIX ^VIX        |   ^VIX ^OVX        |   ^OVX ^VIX        |   ^OVX ^OVX        |
|----------:|-------------------:|-------------------:|-------------------:|-------------------:|
|         0 |             1.8147 |             1.122  |             0      |             2.4283 |
|         1 |             1.6949 |             1.1722 |             0.0222 |             2.2316 |
|         2 |             1.5841 |             1.209  |             0.0411 |             2.0525 |
|         3 |             1.4816 |             1.2343 |             0.0569 |             1.8894 |
|         4 |             1.3867 |             1.2495 |             0.0702 |             1.7408 |
|         5 |             1.2987 |             1.2561 |             0.0811 |             1.6053 |
|         6 |             1.2171 |             1.2554 |             0.09   |             1.4815 |
|         7 |             1.1414 |             1.2483 |             0.0971 |             1.3685 |
|         8 |             1.071  |             1.2359 |             0.1026 |             1.2652 |
|         9 |             1.0055 |             1.2191 |             0.1069 |             1.1707 |
|        10 |             0.9446 |             1.1985 |             0.1099 |             1.0842 |
|        11 |             0.8879 |             1.1749 |             0.112  |             1.0049 |
|        12 |             0.835  |             1.1488 |             0.1132 |             0.9322 |
|        13 |             0.7856 |             1.1207 |             0.1136 |             0.8655 |
|        14 |             0.7396 |             1.091  |             0.1134 |             0.8042 |
|        15 |             0.6965 |             1.0601 |             0.1126 |             0.7479 |
|        16 |             0.6563 |             1.0284 |             0.1114 |             0.6961 |
|        17 |             0.6187 |             0.9961 |             0.1098 |             0.6483 |
|        18 |             0.5835 |             0.9635 |             0.1078 |             0.6043 |
|        19 |             0.5505 |             0.9309 |             0.1056 |             0.5638 |
|        20 |             0.5195 |             0.8983 |             0.1032 |             0.5263 |

---

## get_variance_decomposition
Calculate the (orthogonalized) Forecast Error Variance Decomposition (FEVD) of a Vector Autoregression across every ticker: which share of each ticker's forecast error variance comes from the shock of each ticker.

The Forecast Error Variance Decomposition (FEVD) of a Vector Autoregression splits the variance of each ticker's forecast error at every horizon into the shares that come from the shock of each ticker. It is built from the orthogonalized impulse responses: the share of a shock is the part of the squared responses it accounts for.

The formula for the Forecast Error Variance Decomposition is as follows:

$$
\Theta_{n} = \Psi_{n} \cdot P
$$

$$
\omega_{i,j}(h) = \frac{\sum_{n=0}^{h - 1} \Theta_{n,i,j}^{2}}{\sum_{m=1}^{k} \sum_{n=0}^{h - 1} \Theta_{n,i,m}^{2}}
$$

Where $$\Theta_{n}$$ are the orthogonalized moving-average matrices of the impulse response function, from the moving-average matrices $$\Psi_{n}$$ of the VAR(p) and the Cholesky factor P of its residual covariance, $$\Theta_{n,i,j}$$ their (i, j) element and k the number of tickers. $$\omega_{i,j}(h)$$ is the share of ticker j's shock in ticker i's h-step forecast error variance.

A large own-shock share at short horizons that decays as the horizon grows marks a ticker that is self-driven at first and increasingly explained by the rest of the system over time.

Sims (1980) introduced the decomposition alongside the impulse responses as a way to read a Vector Autoregression. The shares are decimals that sum to 1 for every ticker and horizon, so 0.3 for ticker j in ticker i's row at horizon 5 says that 30% of the uncertainty of ticker i's five-step forecast comes from ticker j's shocks. They answer which tickers matter for which, rather than in which direction, as squared responses lose their sign.

The shares depend on the Cholesky ordering in the same way the orthogonalized impulse responses do: the common part of two tickers' shocks within a period is credited entirely to the ticker ordered first, so a ticker that comes first looks more influential and one that comes last more dependent than the data alone says (Lütkepohl, 2005). For returns that move together on the same day this can dominate the result. The generalized decomposition of Pesaran and Shin (1998), on which the Diebold-Yilmaz connectedness rests, avoids the ordering at the cost of shares that need rescaling to sum to 1. With returns the shares usually settle after a few periods, as the responses die out, so long horizons add little beyond the first ones.

**Also known as:** FEVD, variance decomposition.

**References:**

- paper | Sims, C.A. (1980). "Macroeconomics and Reality." Econometrica, 48(1), 1-48.
- paper | Lütkepohl, H. (2005). "New Introduction to Multiple Time Series Analysis." Springer.
- paper | Pesaran, H.H. and Shin, Y. (1998). "Generalized Impulse Response Analysis in Linear Multivariate Models." Economics Letters, 58(1), 17-29.
- library | Referenced against statsmodels' [VARResults.fevd](https://www.statsmodels.org/stable/generated/statsmodels.tsa.vector_ar.var_model.VARResults.fevd.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to model. Defaults to
"Return".
- <u>lags (int, optional):</u> The VAR order. Defaults to 1.
- <u>periods (int, optional):</u> The forecast horizon to decompose out to.
Defaults to 10.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among
the tickers modeled jointly. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Each response ticker's variance-share table (one column per
shock ticker, rows summing to 1), concatenated side by side under a
top-level column per response ticker, indexed `1, ..., periods` (horizon).

**Notes:**

- See `get_impulse_response_function`'s `Notes` on the Cholesky ordering --
the same identifying assumption applies here.
- The VAR is fitted on every ticker's column (Return by default) with $$p = 1$$ lag by default, and the shares are
calculated for every horizon $$h = 1$$ up to the number of periods.
- The model function `time_series_model.get_variance_decomposition` explains the formula in more depth.
- Related measures: `get_impulse_response_function`, `get_var_forecast`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^VIX", "^GVZ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_variance_decomposition(column="Adj Close", periods=20)
```

Which returns:

|   Horizon |   ^VIX ^VIX        |   ^VIX ^GVZ        |   ^GVZ ^VIX        |   ^GVZ ^GVZ        |
|----------:|-------------------:|-------------------:|-------------------:|-------------------:|
|         1 |             1      |             0      |             0.1846 |             0.8154 |
|         2 |             1      |             0      |             0.194  |             0.806  |
|         3 |             0.9999 |             0.0001 |             0.2031 |             0.7969 |
|         4 |             0.9998 |             0.0002 |             0.2119 |             0.7881 |
|         5 |             0.9997 |             0.0003 |             0.2205 |             0.7795 |
|         6 |             0.9996 |             0.0004 |             0.2288 |             0.7712 |
|         7 |             0.9994 |             0.0006 |             0.2369 |             0.7631 |
|         8 |             0.9992 |             0.0008 |             0.2446 |             0.7554 |
|         9 |             0.9991 |             0.0009 |             0.2521 |             0.7479 |
|        10 |             0.9988 |             0.0012 |             0.2593 |             0.7407 |
|        11 |             0.9986 |             0.0014 |             0.2661 |             0.7339 |
|        12 |             0.9984 |             0.0016 |             0.2727 |             0.7273 |
|        13 |             0.9981 |             0.0019 |             0.279  |             0.721  |
|        14 |             0.9979 |             0.0021 |             0.285  |             0.715  |
|        15 |             0.9976 |             0.0024 |             0.2907 |             0.7093 |
|        16 |             0.9974 |             0.0026 |             0.2961 |             0.7039 |
|        17 |             0.9971 |             0.0029 |             0.3012 |             0.6988 |
|        18 |             0.9969 |             0.0031 |             0.3061 |             0.6939 |
|        19 |             0.9966 |             0.0034 |             0.3107 |             0.6893 |
|        20 |             0.9963 |             0.0037 |             0.3151 |             0.6849 |

---

## get_connectedness
Calculate the Diebold-Yilmaz connectedness of the tickers: how much of each ticker's forecast error variance comes from shocks to the other tickers, in total, from and to each ticker and between each pair.

Connectedness, as Diebold and Yilmaz define it, measures how much of each series' forecast error variance comes from shocks to the other series: in total, from and to each series and between each pair. A Vector Autoregression is fitted on the series, and its Generalized Forecast Error Variance Decomposition (Pesaran and Shin, 1998) at a horizon is read as a network: the share in row i and column j is how much ticker j transmits to ticker i. Unlike the orthogonalized variance decomposition, the generalized decomposition does not depend on the order of the tickers. On returns it measures return spillovers, on volatilities volatility spillovers.

The formula for the connectedness is as follows:

$$
\theta_{i,j}(H) = \frac{\sum_{h=0}^{H - 1} (e'_{i} \cdot \Psi_{h} \cdot \Sigma \cdot e_{j})^{2}}{\sigma_{j,j} \cdot \sum_{h=0}^{H - 1} e'_{i} \cdot \Psi_{h} \cdot \Sigma \cdot \Psi'_{h} \cdot e_{i}}
$$

$$
S_{i,j}(H) = \frac{\theta_{i,j}(H)}{\sum_{j=1}^{N} \theta_{i,j}(H)}
$$

$$
\text{From Others}_{i} = \sum_{j=1}^{N} S_{i,j}(H) - S_{i,i}(H)
$$

$$
\text{To Others}_{j} = \sum_{i=1}^{N} S_{i,j}(H) - S_{j,j}(H)
$$

$$
\text{Net}_{i} = \text{To Others}_{i} - \text{From Others}_{i}
$$

$$
\text{Total Connectedness} = \frac{\sum_{i=1}^{N} \text{From Others}_{i}}{N}
$$

Where $$\Psi_{h}$$ are the moving-average matrices of the VAR ($$\Psi_{0} = I$$), $$\Sigma$$ the residual covariance matrix with diagonal $$\sigma_{j,j}$$, $$e_{i}$$ the i-th unit vector, $$S_{i,j}(H)$$ the normalized share, H the horizon and N the number of tickers.

Every value is a decimal: a total connectedness of 0.45 means 45% of the forecast error variance comes from shocks to other tickers. A total connectedness that rises sharply marks a crisis, when shocks travel between markets; a positive net connectedness marks a transmitter of shocks and a negative one a receiver.

**Also known as:** spillover index, Diebold-Yilmaz spillover table.

**References:**

- paper | Diebold, F.X. and Yilmaz, K. (2009). "Measuring Financial Asset Return and Volatility Spillovers, with Application to Global Equity Markets." The Economic Journal, 119(534), 158-171.
- paper | Diebold, F.X. and Yilmaz, K. (2012). "Better to Give than to Receive: Predictive Directional Measurement of Volatility Spillovers." International Journal of Forecasting, 28(1), 57-66.
- paper | Diebold, F.X. and Yilmaz, K. (2014). "On the Network Topology of Variance Decompositions: Measuring the Connectedness of Financial Firms." Journal of Econometrics, 182(1), 119-134.
- paper | Pesaran, H.H. and Shin, Y. (1998). "Generalized Impulse Response Analysis in Linear Multivariate Models." Economics Letters, 58(1), 17-29.
- library | Shares similar logic as statsmodels' [VARResults.ma_rep](https://www.statsmodels.org/stable/generated/statsmodels.tsa.vector_ar.var_model.VARResults.ma_rep.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to model. Defaults to "Return".
- <u>lags (int, optional):</u> The VAR order. Defaults to 1.
- <u>periods (int, optional):</u> The forecast horizon H. Defaults to 10.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the tickers modeled
jointly. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The connectedness table of Diebold and Yilmaz: the pairwise shares (receiving ticker
in the rows, transmitting ticker in the columns) with a "From Others" column and "To Others" and
"Net" rows. The total connectedness is where the "To Others" row meets the "From Others" column.

**Notes:**

- The VAR uses the dates every ticker has a value on, and is the one of `get_var_forecast`.
- The generalized decomposition is checked against one built from statsmodels' VAR moving-average
matrices and residual covariance, which agree to machine precision.
- The VAR is fitted on every ticker's column (Return by default) with 1 lag by default, and H is the number of
periods (10 by default).
- Related measures: `get_variance_decomposition`, `get_rolling_connectedness`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JPM", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_connectedness()
```

Which returns:

|           |   AAPL |    MSFT |     JPM |     XOM |   From Others |
|:----------|-------:|--------:|--------:|--------:|--------------:|
| AAPL      | 0.6385 |  0.2579 |  0.0771 |  0.0265 |        0.3615 |
| MSFT      | 0.2691 |  0.6597 |  0.0644 |  0.0068 |        0.3403 |
| JPM       | 0.0893 |  0.0725 |  0.7402 |  0.0979 |        0.2598 |
| XOM       | 0.0314 |  0.0061 |  0.1124 |  0.8501 |        0.1499 |
| To Others | 0.3898 |  0.3365 |  0.2539 |  0.1312 |        0.2778 |
| Net       | 0.0283 | -0.0038 | -0.0058 | -0.0187 |               |

---

## get_rolling_connectedness
Calculate the Diebold-Yilmaz connectedness of the tickers over a rolling window: how the total connectedness and each ticker's net connectedness move over time.

Rolling connectedness follows the Diebold-Yilmaz connectedness of the tickers over time: how the total connectedness and each ticker's net connectedness move. Every window of observations gets its own Vector Autoregression and its own Generalized Forecast Error Variance Decomposition, dated by the last observation of the window, so a value only uses data up to its date. Diebold and Yilmaz (2012) use 200-day windows and a 10-day horizon.

The formula for the rolling connectedness is as follows:

$$
\text{Total Connectedness}_{t} = \frac{\sum_{i=1}^{N} \left(\sum_{j=1}^{N} S_{i,j,t}(H) - S_{i,i,t}(H)\right)}{N}
$$

$$
\text{Net}_{i,t} = \sum_{j=1}^{N} (S_{j,i,t}(H) - S_{i,j,t}(H))
$$

Where $$S_{i,j,t}(H)$$ is the normalized generalized variance share of ticker i's H-step forecast error variance due to shocks to ticker j, from the VAR fitted on the window of observations up to t, and N the number of tickers. The Total Connectedness and the Net Connectedness are decimals.

A total connectedness that jumps marks a period in which shocks travel between the tickers (2008 in Diebold and Yilmaz, 2012); a ticker whose net connectedness turns positive becomes a transmitter of shocks.

**Also known as:** rolling spillover index, dynamic connectedness.

**References:**

- paper | Diebold, F.X. and Yilmaz, K. (2012). "Better to Give than to Receive: Predictive Directional Measurement of Volatility Spillovers." International Journal of Forecasting, 28(1), 57-66.
- paper | Pesaran, H.H. and Shin, Y. (1998). "Generalized Impulse Response Analysis in Linear Multivariate Models." Economics Letters, 58(1), 17-29.
- library | Shares similar logic as statsmodels' [VARResults.ma_rep](https://www.statsmodels.org/stable/generated/statsmodels.tsa.vector_ar.var_model.VARResults.ma_rep.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to model. Defaults to "Return".
- <u>lags (int, optional):</u> The VAR order. Defaults to 1.
- <u>periods (int, optional):</u> The forecast horizon H. Defaults to 10.
- <u>window (int, optional):</u> The number of observations of every VAR fit. Defaults to 200.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the tickers modeled
jointly. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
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

pd.DataFrame: The total connectedness in the "Total" column and each ticker's net connectedness in
a column named after it, one row per window end date.

**Notes:**

- Every date fits a VAR and decomposes it, which takes a few thousandths of a second, so five years of
daily data take about ten seconds.
- Every window holds 200 observations by default, and its VAR is fitted on every ticker's column (Return by
default) with 1 lag by default, with H the number of periods (10 by default).
- Related measures: `get_connectedness`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JPM", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_rolling_connectedness().tail()
```

Which returns:

|            |   Total |   AAPL |   MSFT |    JPM |     XOM |
|:-----------|--------:|-------:|-------:|-------:|--------:|
| 2025-12-24 |  0.4027 | 0.0403 | 0.0093 | 0.0237 | -0.0734 |
| 2025-12-26 |  0.4015 | 0.041  | 0.0083 | 0.0233 | -0.0726 |
| 2025-12-29 |  0.3938 | 0.0409 | 0.0066 | 0.0225 | -0.0699 |
| 2025-12-30 |  0.3948 | 0.0408 | 0.0098 | 0.0223 | -0.0728 |
| 2025-12-31 |  0.3954 | 0.0401 | 0.0097 | 0.0233 | -0.0731 |

---

## get_vecm_forecast
Fit a Vector Error Correction Model (VECM) across every (cointegrated) ticker and forecast it: how the prices move back towards their long-run equilibrium while following their short-run dynamics.

A Vector Error Correction Model (VECM) describes prices that are cointegrated: each wanders on its own, but a combination of them returns to a long-run equilibrium. It keeps a VAR's short-run dynamics while also letting each asset's price change react to how far the system sits from that equilibrium, the cointegrating relationships among the tickers.

The formula for the Vector Error Correction Model is as follows:

$$
\Delta Y_{t} = \alpha \cdot \beta' \cdot Y_{t-1} + \sum_{i=1}^{k} \Gamma_{i} \cdot \Delta Y_{t-i} + c + \epsilon_{t}
$$

Where $$Y_{t}$$ holds every ticker's level and $$\Delta Y_{t}$$ its change, $$\beta' \cdot Y_{t-1}$$ are the deviations from the cointegrating relations, $$\alpha$$ how strongly each price reacts to them, $$\Gamma_{i}$$ the short-run coefficients of k lags and c a constant outside the cointegrating relation (an unrestricted constant), fitted by Maximum Likelihood. The rank r, the number of columns of alpha and beta, is the number of leading Johansen trace statistics (with a constant and the lagged differences) that exceed their critical value at the significance level, at least one. The forecast runs the fitted recursion forward, in levels.

Engle and Granger (1987) showed that cointegrated series always have such an error-correction form, and Johansen (1988, 1991) gave the maximum likelihood estimates of alpha and beta and the trace test that sets the rank. Reading the result starts from alpha: a ticker with a large adjustment coefficient does the correcting when the system is away from equilibrium, while one with an adjustment close to zero leads and the others follow it. A forecast from a VECM therefore bends back towards the equilibrium relation, unlike a forecast of each price on its own, and the further the latest prices sit from that relation, the stronger the pull in the first steps.

The model stands or falls with the cointegration. The trace test has low power in short samples and is sensitive to the lag length and the deterministic terms, so the rank, and with it the forecast, can change with a few more observations or one more lag; a relation found in one window can break in the next, as when a merger, index change or change in business model separates two stocks that moved together before. With the rank r, any r combinations of the cointegrating vectors describe the same equilibrium, so the individual coefficients of beta are only meaningful after a normalization. The model is fitted on price levels, not returns, so the input needs to be the levels of series that are themselves non-stationary; for tickers that are not cointegrated, a Vector Autoregression on their returns is the model to use.

**Also known as:** VECM, vector error correction model.

**References:**

- paper | Johansen, S. (1988). "Statistical Analysis of Cointegration Vectors." Journal of Economic Dynamics and Control, 12(2-3), 231-254.
- paper | Engle, R.F. and Granger, C.W.J. (1987). "Co-integration and Error Correction: Representation, Estimation, and Testing." Econometrica, 55(2), 251-276.
- paper | Johansen, S. (1991). "Estimation and Hypothesis Testing of Cointegration Vectors in Gaussian Vector Autoregressive Models." Econometrica, 59(6), 1551-1580.
- library | Referenced against statsmodels' [VECM](https://www.statsmodels.org/stable/generated/statsmodels.tsa.vector_ar.vecm.VECM.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to model. Defaults to
"Adj Close" -- a VECM needs price LEVELS (non-stationary, cointegrated
series), not returns, the same input `get_johansen_cointegration` expects.
- <u>lags (int, optional):</u> The number of lagged first differences to
include as short-run dynamics. Defaults to 1.
- <u>forecast_steps (int, optional):</u> The number of periods ahead to forecast.
Defaults to 5.
- <u>significance (float, optional):</u> The significance level (one of 0.01, 0.05,
0.10) at which the Johansen trace test determines the cointegrating rank.
Defaults to 0.05.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among
the tickers modeled jointly. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The `forecast_steps`-ahead forecast, on the price-level
scale, one column per ticker, indexed `1, ..., forecast_steps` (periods
ahead).

**Raises:**

ValueError: If the Johansen test does not reject a cointegrating rank of 0
for the Toolkit instance's tickers at `significance` -- a VECM is not
appropriate for non-cointegrated assets; use `get_var_forecast` on their
returns instead.

**Notes:**

- Requires statsmodels (`pip install financetoolkit[econometrics]`).
- $$Y_{t}$$ is every ticker's column level (Adj Close by default), with $$k = 1$$ lag and a significance level of 5%
by default.
- The model is fitted with statsmodels' VECM. The model function `time_series_model.get_vecm_forecast` explains
the formula, the estimation and its verification in more depth, and the cointegrating relationships come
from `cointegration_model.get_johansen_cointegration`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GOOGL", "GOOG"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# The two share classes of Alphabet are cointegrated: their prices cannot drift apart.
toolkit.econometrics.get_vecm_forecast()
```

Which returns:

|   Step |   GOOGL |    GOOG |
|-------:|--------:|--------:|
|      1 | 312.569 | 313.359 |
|      2 | 312.75  | 313.56  |
|      3 | 312.929 | 313.753 |
|      4 | 313.109 | 313.948 |
|      5 | 313.288 | 314.142 |

---

## get_forecast_error
Calculate the forecast error between every pair of tickers: how far apart the two series are in a typical period, as the Root Mean Squared Error or the Mean Absolute Error.

A forecast error measure sums up how far a forecast lies from the values it forecasts in one number, in the units of the series itself. Here it compares two tickers directly, one taken as the forecast of the other: a simple, tracking-error style measure of how closely two series move together, such as a fund and its index or two listings of the same asset. A lower value means the two series track each other more closely. On returns the measure is per period, so a daily value is multiplied by the square root of 252 to annualize it, as a tracking error is; on prices it stays in price units and has no annual equivalent.

The Root Mean Squared Error (RMSE) is the square root of the average squared difference between a series and its forecast, here a second ticker. It is the forecast error measure that least squares minimizes.

The formula for the Root Mean Squared Error is as follows:

$$
\text{RMSE} = \sqrt{\frac{\sum_{t=1}^{n} (a_{t} - b_{t})^{2}}{n}}
$$

Where $$a_{t}$$ and $$b_{t}$$ are the values of the two series on the n dates where both have one. For a fund against its index it comes close to the tracking error but is not the same: the tracking error is the standard deviation of the return differences, which leaves out their average, while the Root Mean Squared Error includes it.

A lower Root Mean Squared Error means the two series stayed closer together in the typical period, and zero means they were identical over the dates. Because the differences are squared, a few large gaps can dominate it: the RMSE is never smaller than the MAE, and a gap well above the MAE shows that.

The Mean Absolute Error (MAE) is the average absolute difference between a series and its forecast, here a second ticker: every difference counts in proportion to its size.

The formula for the Mean Absolute Error is as follows:

$$
\text{MAE} = \frac{\sum_{t=1}^{n} \left\lvert a_{t} - b_{t}\right\rvert}{n}
$$

Where $$a_{t}$$ and $$b_{t}$$ are the values of the two series on the n dates where both have one.

A lower Mean Absolute Error means the two series stayed closer together, as the average gap in the units of the series, and it is less sensitive to occasional outliers than the RMSE. Read it as the typical gap between the two series, and read the RMSE next to it, since the gap between the two shows how uneven the differences are.

**Also known as:**

- Root Mean Squared Error: RMSE, RMSD, root mean squared deviation
- Mean Absolute Error: MAE

**References:**

- paper | Root Mean Squared Error, Mean Absolute Error: Hyndman, R.J. and Koehler, A.B. (2006). "Another Look at Measures of Forecast Accuracy." International Journal of Forecasting, 22(4), 679-688.
- library | Referenced against statsmodels' [rmse](https://www.statsmodels.org/stable/generated/statsmodels.tools.eval_measures.rmse.html){:target="_blank"} (Root Mean Squared Error)
- library | Referenced against statsmodels' [meanabs](https://www.statsmodels.org/stable/generated/statsmodels.tools.eval_measures.meanabs.html){:target="_blank"} (Mean Absolute Error)

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to compare. Defaults to
"Return".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
tickers paired up. Defaults to False.
- <u>method (str, optional):</u> The error measure. Options are: "rmse" (Root Mean Squared
Error), "mae" (Mean Absolute Error). Defaults to "rmse".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The RMSE or the MAE (named "RMSE" or "MAE"), indexed by unordered
`(Ticker A, Ticker B)` pair.

**Notes:**

- The series $$a_{t}$$ and $$b_{t}$$ are the two tickers' `column` (Return by default).
- The tracking error is `Performance.get_tracking_error`. To evaluate a forecasting model (ARIMA,
VAR or exponential smoothing) rather than one asset as a naive forecast of another, use
`get_out_of_sample_validation`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["IVV", "VOO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_forecast_error(include_benchmark=True)
```

Which returns:

|     |           |   RMSE |
|:----|:----------|-------:|
| IVV | VOO       | 0.0004 |
| IVV | Benchmark | 0.0009 |
| VOO | Benchmark | 0.001  |

---

## get_out_of_sample_validation
Calculate the out-of-sample forecast error of an ARIMA, VAR or exponential smoothing forecast of every ticker: its RMSE and MAE on a holdout the model was not fitted on, next to those of the naive forecast, and for exponential smoothing how often its prediction interval held.

Out-of-sample validation measures how well a model forecasts data it was not fitted on. The model is fitted only on a training portion of the history and forecasts the held-out remainder, and the forecast is scored against what actually happened with the Root Mean Squared Error (RMSE) and the Mean Absolute Error (MAE). The same holdout is also forecast with the naive forecast, the last value of the training sample for every step, and the errors of the model are divided by those of the naive forecast.

The model is either an ARIMA fitted on each ticker's own training series, a VAR fitted on the training series of each ticker together with the other tickers, of which only the ticker's own forecast is scored against its holdout, or one of the exponential smoothing methods or the Theta method, fitted on each ticker's own training series.

The exponential smoothing methods and the Theta method also give a prediction interval, which is meant to contain the realized value with a given confidence. Two more rows say whether it did: the Coverage, the share of the holdout within the interval, and the Interval Score, the average width of the interval plus a penalty for every value outside it.

The formula for the out-of-sample validation is as follows:

$$
\text{Training Size} = \left\lfloor \texttt{train\_fraction} \cdot n\right\rfloor
$$

$$
\text{RMSE} = \sqrt{\frac{\sum (Y_{t} - \hat{Y}_{t})^{2}}{H}}
$$

$$
\text{MAE} = \frac{\sum \left\lvert Y_{t} - \hat{Y}_{t}\right\rvert}{H}
$$

$$
\text{Naive RMSE} = \sqrt{\frac{\sum (Y_{t} - Y_{T})^{2}}{H}}
$$

$$
\text{Naive MAE} = \frac{\sum \left\lvert Y_{t} - Y_{T}\right\rvert}{H}
$$

$$
\text{Relative RMSE} = \frac{\text{RMSE}}{\text{Naive RMSE}}
$$

$$
\text{Relative MAE} = \frac{\text{MAE}}{\text{Naive MAE}}
$$

$$
\text{Miss}_{t} = \max\left(L_{t} - Y_{t}, Y_{t} - U_{t}, 0\right)
$$

$$
\text{Coverage} = \frac{\sum \left(1 - \operatorname{sign}\left(\text{Miss}_{t}\right)\right)}{H_{b}}
$$

$$
\text{Interval Score} = \frac{\sum \left(U_{t} - L_{t} + \frac{2 \cdot \text{Miss}_{t}}{1 - c}\right)}{H_{b}}
$$

Where n is the number of observations, the training sample the first of them, $$Y_{t}$$ the level of the series, $$Y_{T}$$ its last value in the training sample and $$\hat{Y}_{t}$$ the H-step forecast of the model fitted on the training sample only, over the remaining H observations of the holdout, over which all sums run. $$L_{t}$$ and $$U_{t}$$ are the lower and upper bound of the prediction interval, $$\text{Miss}_{t}$$ is how far the level lies outside them and c is the confidence of the interval. The Coverage and Interval Score run over the $$H_{b}$$ observations of the holdout that have both bounds.

The errors are in the units of the series, and a lower value means a more accurate forecast.

The Relative RMSE and Relative MAE say whether the model was worth using here: below 1 it was closer to the holdout than the naive forecast, above 1 it was further away, and 1 means it did equally well. It is one test on one holdout, forecast from a single date, so a ratio below 1 does not prove that the model forecasts better in general: for a random walk no forecast is better on average than its last value, yet a single holdout can still favour a model. The ratio is not the Mean Absolute Scaled Error (MASE), which divides by the average one-step error of the naive forecast within the training sample.

For a price the naive forecast says that the price stays as it is, the forecast of a random walk without a drift. For returns it repeats the last return of the training sample, which is mostly noise and an easy forecast to beat: when returns are independent, its mean squared error is on average about twice that of forecasting their average. A ratio below 1 on returns therefore says little.

The Coverage is a fraction to hold against the confidence of the interval: well below it the interval was too narrow, so the model was too sure of itself, and well above it the interval was wider than needed. A wide interval always holds, which the Interval Score corrects for: it is in the units of the series and lower is better. A miss weighs more the higher the confidence, so compare scores only at the same confidence. The steps of one holdout are not independent, as a price that leaves the interval tends to stay outside it for a while, so the Coverage of a single holdout can be far from the confidence by chance.

**Also known as:** hold-out validation, train/test split validation.

**References:**

- paper | Tashman, L.J. (2000). "Out-of-Sample Tests of Forecasting Accuracy: An Analysis and Review." International Journal of Forecasting, 16(4), 437-450.
- paper | Hyndman, R.J. and Koehler, A.B. (2006). "Another Look at Measures of Forecast Accuracy." International Journal of Forecasting, 22(4), 679-688.
- paper | Hyndman, R.J. and Athanasopoulos, G. (2021). "Forecasting: Principles and Practice." 3rd edition, OTexts. [https://otexts.com/fpp3/toolbox.html](https://otexts.com/fpp3/toolbox.html){:target="_blank"}
- paper | Gneiting, T. and Raftery, A.E. (2007). "Strictly Proper Scoring Rules, Prediction, and Estimation." Journal of the American Statistical Association, 102(477), 359-378.
- library | Referenced against statsmodels' [VAR](https://www.statsmodels.org/stable/generated/statsmodels.tsa.vector_ar.var_model.VAR.html){:target="_blank"}
- library | Referenced against statsmodels' [rmse](https://www.statsmodels.org/stable/generated/statsmodels.tools.eval_measures.rmse.html){:target="_blank"}
- library | Referenced against statsmodels' [meanabs](https://www.statsmodels.org/stable/generated/statsmodels.tools.eval_measures.meanabs.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to validate. Defaults
to "Adj Close".
- <u>model (str, optional):</u> The forecasting model. Options are: "arima" (ARIMA), "var"
(Vector Autoregression), "exponential_smoothing" (exponential smoothing or the
Theta method, see `method`). Defaults to "arima".
- <u>train_fraction (float, optional):</u> The fraction of observations used for
training; the remainder is the holdout. Defaults to 0.8.
- <u>p (int, optional):</u> The ARIMA autoregressive order (`model="arima"` only).
Defaults to 1.
- <u>d (int, optional):</u> The ARIMA differencing order (`model="arima"` only).
Defaults to 1.
- <u>q (int, optional):</u> The ARIMA moving-average order (`model="arima"` only).
Defaults to 1.
- <u>add_constant (bool, optional):</u> Whether the ARIMA model estimates a
free intercept (`model="arima"` only). Defaults to True.
- <u>lags (int, optional):</u> The VAR order (`model="var"` only). Defaults to 1.
- <u>other_tickers (list[str] &#124; None, optional):</u> The other assets to include in
the VAR system alongside the ticker being validated (`model="var"` only).
Defaults to None, meaning every other ticker in the Toolkit instance.
- <u>method (str, optional):</u> The smoothing method (`model="exponential_smoothing"` only), as in
`get_exponential_smoothing_forecast`. Options are: "simple", "holt", "damped",
"holt_winters", "theta". Defaults to "simple".
- <u>seasonal_periods (int &#124; None, optional):</u> The periods in a season of the "holt_winters"
and "theta" methods (`model="exponential_smoothing"` only). Defaults to None, which
takes a year of observations from the spacing of the dates.
- <u>confidence (float, optional):</u> The confidence of the prediction interval
(`model="exponential_smoothing"` only). Defaults to 0.95.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among
the tickers validated (and, for `model="var"`, among the default
`other_tickers`). Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: `RMSE`, `MAE`, `Holdout Observations`, `Naive RMSE`, `Naive MAE`,
`Relative RMSE` and `Relative MAE`, one column per ticker. The relative errors
are NaN when the naive error is 0. With `model="exponential_smoothing"` the rows
`Coverage` and `Interval Score` follow. With that model and `model="arima"` each ticker
uses its own history and a ticker without enough data has an empty (NaN) column.

**Raises:**

ValueError: If `model` or `method` is not one of its options, `confidence` is not
between 0 and 1, or (for `model="var"`) fewer than 2 tickers are available to form
a VAR system.

**Notes:**

- Requires statsmodels for the ARIMA model, the default, and exponential smoothing; the VAR model does not
(`pip install financetoolkit[econometrics]`).
- The training sample is the first 80% by default of the column level (Adj Close by default). The ARIMA model
(`time_series_model.get_arima_forecast`) is an ARIMA(1, 1, 1) by default, with p, d, q and `add_constant` as in
`get_arima_forecast`. The VAR model (`time_series_model.get_var_forecast`) has the order lags and uses
`other_tickers`, by default every other ticker in the Toolkit instance. The exponential smoothing model
(`smoothing_model.get_exponential_smoothing_forecast`) uses `method`, `seasonal_periods` and `confidence`.
- The ARIMA and VAR forecasts come without a prediction interval, so they have no Coverage or Interval Score.
- The model function `forecast_evaluation_model.get_out_of_sample_validation` is the general harness. It takes a
Python callable, which cannot pass through the MCP-facing tool layer, so the choice between the models
is fixed here.
- With the VAR model the training sample, and so its last value, is taken from the dates all its series have.
- Related measures: `get_arima_forecast`, `get_var_forecast`, `get_exponential_smoothing_forecast`,
`get_forecast_error`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BTCUSD", "ETHUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_out_of_sample_validation()
```

Which returns:

|                      |     BTCUSD |    ETHUSD |
|:---------------------|-----------:|----------:|
| RMSE                 | 11424.9    | 1003.11   |
| MAE                  |  9896.95   |  842.368  |
| Holdout Observations |   366      |  366      |
| Naive RMSE           | 14784.8    |  913.136  |
| Naive MAE            | 12430.4    |  777.438  |
| Relative RMSE        |     0.7727 |    1.0985 |
| Relative MAE         |     0.7962 |    1.0835 |

---

## get_berkowitz_test
Calculate Berkowitz's likelihood ratio test of the one-period-ahead density forecasts of a return model: whether the forecast distributions match the returns in mean, variance and independence.

Berkowitz's test asks whether the one-period-ahead density forecasts of a return model are right: the null hypothesis is that the forecast distributions match the returns in mean, variance and independence, the alternative that they do not. A Value at Risk backtest only looks at one quantile, while a density forecast says how likely every return is.

The test transforms each realized return with the distribution function of its forecast (the probability integral transform, PIT), which is uniform and independent over time when the forecasts are right. It takes the normal quantile of the PITs and tests with a likelihood ratio whether those are independent standard normal. With a tail probability, only the tail below that quantile is tested, the part a Value at Risk at that level depends on.

The formula for the Berkowitz test, with the default GARCH model and daily returns, for which the window is 504, is as follows:

$$
\text{PIT}_{t} = F\left(\frac{\text{Return}_{t} - \text{Mu}}{\text{Volatility}_{t}}\right)
$$

$$
z_{t} = \Phi_{\text{inv}}(\text{PIT}_{t})
$$

$$
z_{t} - \mu = \rho \cdot (z_{t-1} - \mu) + \epsilon_{t}
$$

$$
\text{Berkowitz Statistic} = -2 \cdot \left(\ln\left(L(0, 1, 0)\right) - \ln\left(L(\hat{\mu}, \hat{\sigma}, \hat{\rho})\right)\right)
$$

$$
\text{Berkowitz Statistic}_{\alpha} = -2 \cdot \left(\ln\left(L(0, 1)\right) - \ln\left(L(\hat{\mu}, \hat{\sigma})\right)\right)
$$

Where F is the distribution function of the standardized innovations with their fitted Shape and Skew, Mu the mean and $$\text{Volatility}_{t}$$ the volatility forecast, $$\Phi_{\text{inv}}$$ the standard normal quantile function, $$\epsilon_{t}$$ normal with mean 0 and variance $$\sigma^{2}$$, L the exact Gaussian AR(1) likelihood and $$\alpha$$ the tail probability. The PITs come from a GARCH(1, 1) with normal innovations fitted on the 504 returns before t, refitted every 21 returns. The Berkowitz Statistic is compared with a chi-squared distribution with 3 degrees of freedom. With alpha, every $$z_{t}$$ above $$q = \Phi_{\text{inv}}(\alpha)$$ is censored at q, the AR(1) term is left out and the statistic is compared with a chi-squared distribution with 2 degrees of freedom.

A low p-value rejects the forecasts: a mean away from 0 means they are biased, a standard deviation above 1 that they understate the risk and an autocorrelation that they miss its dynamics.

**Also known as:** density forecast test, PIT test, Berkowitz LR test.

**References:**

- paper | Berkowitz, J. (2001). "Testing Density Forecasts, With Applications to Risk Management." Journal of Business & Economic Statistics, 19(4), 465-474.
- paper | Diebold, F.X., Gunther, T.A. and Tay, A.S. (1998). "Evaluating Density Forecasts with Applications to Financial Risk Management." International Economic Review, 39(4), 863-883.
- library | Referenced against statsmodels' [ARIMA](https://www.statsmodels.org/stable/generated/statsmodels.tsa.arima.model.ARIMA.html){:target="_blank"}
- library | Shares similar logic as rugarch (R)'s [BerkowitzTest](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L327){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly or yearly).
Defaults to "daily".
- <u>model (str, optional):</u> The density forecast. Options are: "garch" (GARCH-family model),
"gaussian" (rolling normal), "ewma" (RiskMetrics EWMA). Defaults to "garch".
- <u>alpha (float &#124; None, optional):</u> The tail probability of the tail test. Defaults to None, which tests
the whole density.
- <u>window (int &#124; None, optional):</u> The number of returns of every window or GARCH fit, at least 100
for the GARCH model (a GARCH fit needs at least 100 returns) and 2 otherwise. Defaults to None,
which uses two years of observations with a minimum of 100 for "garch" (504 daily returns) and
a year with a minimum of 20 for "gaussian".
- <u>lambda_ (float, optional):</u> The decay factor of model="ewma". Defaults to 0.94.
- <u>refit_every (int, optional):</u> The number of returns between two GARCH fits. Defaults to 21.
- <u>garch_method (str, optional):</u> The GARCH variance model. Options are: "garch" (GARCH(1, 1)), "gjr"
(GJR-GARCH(1, 1, 1)), "egarch" (EGARCH(1, 1)), "igarch" (IGARCH(1, 1)), "aparch" (APARCH(1, 1)),
"tgarch" (TGARCH), "ngarch" (NGARCH), "avgarch" (AVGARCH), "nagarch" (NAGARCH), "component"
(component GARCH), "figarch" (FIGARCH(1, d, 1)). Defaults to "garch".
- <u>garch_distribution (str, optional):</u> The GARCH innovation distribution. Options are: "normal"
(normal), "t" (Student-t), "skewt" (skewed Student-t of Hansen), "skewt_fernandez_steel" (skewed
Student-t of Fernández and Steel), "ged" (generalized error distribution), "johnson_su" (Johnson
SU). Defaults to "normal".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets tested. Defaults
to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Berkowitz statistic, its p-value, the fitted Mean, Standard Deviation and
Autocorrelation (NaN for the tail test) of z, the number of observations and, with `alpha`, of
tail observations, per asset.

**Notes:**

- Every forecast only uses the returns before it, and each asset uses its own return history.
- Unlike rugarch's BerkowitzTest, which fits the AR(1) by least squares, conditional on the first
observation, the statistic here maximizes the exact likelihood of the paper, which differs by about 1%
of the statistic on 800 observations.
- A GARCH fit takes one to five seconds per asset and every refit a fraction of a second.
- The Gaussian model uses a normal distribution with the mean and standard deviation (with $$n - 1$$ in the
denominator) of the window of returns before t, and the EWMA model a normal distribution with mean zero and the
RiskMetrics variance with the decay lambda_.
- The model function `forecast_evaluation_model.get_berkowitz_test` gives the exact Gaussian AR(1) likelihood L.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "TLT", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2019-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_berkowitz_test()
```

Which returns:

|                     |       QQQ |       TLT |       GLD |
|:--------------------|----------:|----------:|----------:|
| Berkowitz Statistic |    4.4634 |    4.3325 |    3.7421 |
| P-Value             |    0.2156 |    0.2277 |    0.2907 |
| Mean                |   -0.0436 |   -0.0164 |    0.0396 |
| Standard Deviation  |    1.0289 |    0.9626 |    1.0267 |
| Autocorrelation     |   -0.0018 |   -0.0193 |    0.0017 |
| Observations        | 1255      | 1255      | 1255      |

---

## get_hong_li_test
Calculate the nonparametric density forecast test of Hong and Li: whether the one-period-ahead forecast densities of a return model have the right shape and capture the dependence of the returns.

The nonparametric density forecast test of Hong and Li asks whether the one-period-ahead forecast densities of a return model have the right shape and capture the dependence of the returns: the null hypothesis is that the probability integral transforms (PITs) of the returns are independent and uniform on (0, 1), the alternative that they are not. Where the Berkowitz test checks the mean, variance and first autocorrelation of the normal quantiles of the PITs, this test looks at their whole joint density.

Under correct density forecasts every pair of a PIT and the PIT j periods before it is spread evenly over the unit square. The test estimates the joint density of those pairs with a kernel and measures how far it is from flat, for every lag: a forecast density of the wrong shape (too thin tails, a missed skew) and dependence the model misses (volatility clustering it does not follow) both move it away.

The formula for the Hong-Li test, with the default GARCH model and daily returns, for which the window is 504, is as follows:

$$
\text{PIT}_{t} = F\left(\frac{\text{Return}_{t} - \text{Mu}}{\text{Volatility}_{t}}\right)
$$

$$
g_{j}(x_{1}, x_{2}) = \frac{\sum \left(K_{h}(x_{1}, \text{PIT}_{t}) \cdot K_{h}(x_{2}, \text{PIT}_{t-j})\right)}{n - j}
$$

$$
h = S \cdot n^{-1/6}
$$

$$
M(j) = \text{Integral}\left((g_{j}(x_{1}, x_{2}) - 1)^{2}\right)
$$

$$
Q(j) = \frac{h \cdot ((n - j) \cdot M(j) - A_{h})}{\sqrt{V_{0}}}
$$

$$
W = \frac{\sum_{j=1}^{\texttt{lags}} Q(j)}{\sqrt{\texttt{lags}}}
$$

Where the PITs come from a GARCH(1, 1) with normal innovations fitted on the 504 returns before t and refitted every 21 returns, as in the Berkowitz test. $$g_{j}$$ is the kernel estimate of the joint density at lag j over n PITs, $$K_{h}$$ the boundary-modified quartic kernel with the bandwidth h and S the standard deviation of the PITs. $$M(j)$$ is the double integral over $$x_{1}$$ and $$x_{2}$$ on the unit square, and $$A_{h}$$ and $$V_{0}$$ are the centring and scaling constants of Hong and Li (2005). $$Q(j)$$ is computed for every lag j and W is the portmanteau statistic.

Only large values reject. The statistics are standard normal under the null only as the sample grows, and slowly, so the p-values come from their distribution simulated under the null (independent uniform PITs) for the same number of PITs and lags.

**Also known as:** Hong-Li portmanteau test.

**References:**

- paper | Hong, Y. and Li, H. (2005). "Nonparametric Specification Testing for Continuous-Time Models with Applications to Term Structure of Interest Rates." The Review of Financial Studies, 18(1), 37-84.
- paper | Diebold, F.X., Gunther, T.A. and Tay, A.S. (1998). "Evaluating Density Forecasts with Applications to Financial Risk Management." International Economic Review, 39(4), 863-883.
- library | Shares similar logic as rugarch (R)'s [HLTest](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L607){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly or yearly).
Defaults to "daily".
- <u>model (str, optional):</u> The density forecast. Options are: "garch" (GARCH-family model),
"gaussian" (rolling normal), "ewma" (RiskMetrics EWMA). Defaults to "garch".
- <u>lags (int, optional):</u> The number of lags of the portmanteau statistic. Defaults to 4.
- <u>window (int &#124; None, optional):</u> The number of returns of every window or GARCH fit, at least 100
for the GARCH model (a GARCH fit needs at least 100 returns) and 2 otherwise. Defaults to None,
which uses two years of observations with a minimum of 100 for "garch" (504 daily returns) and
a year with a minimum of 20 for "gaussian".
- <u>lambda_ (float, optional):</u> The decay factor of model="ewma". Defaults to 0.94.
- <u>refit_every (int, optional):</u> The number of returns between two GARCH fits. Defaults to 21.
- <u>garch_method (str, optional):</u> The GARCH variance model. Options are: "garch" (GARCH(1, 1)), "gjr"
(GJR-GARCH(1, 1, 1)), "egarch" (EGARCH(1, 1)), "igarch" (IGARCH(1, 1)), "aparch" (APARCH(1, 1)),
"tgarch" (TGARCH), "ngarch" (NGARCH), "avgarch" (AVGARCH), "nagarch" (NAGARCH), "component"
(component GARCH), "figarch" (FIGARCH(1, d, 1)). Defaults to "garch".
- <u>garch_distribution (str, optional):</u> The GARCH innovation distribution. Options are: "normal"
(normal), "t" (Student-t), "skewt" (skewed Student-t of Hansen), "skewt_fernandez_steel" (skewed
Student-t of Fernández and Steel), "ged" (generalized error distribution), "johnson_su" (Johnson
SU). Defaults to "normal".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets tested. Defaults
to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The statistic Q(j) and its p-value for every lag, the portmanteau W and its p-value,
the bandwidth and the number of observations, per asset.

**Notes:**

- Every forecast only uses the returns before it, and each asset uses its own return history.
- The statistic follows rugarch's HLTest as its documentation defines it. Unlike HLTest, which compares
the statistics with the standard normal distribution, the p-values come from the simulated null
distribution.
- The asymptotic normal distribution is reached slowly: on simulated independent uniform PITs every $$Q(j)$$
has a mean of about 0 and a standard deviation of about 1.2 at 500 to 2,000 observations, and as the
$$Q(j)$$ share the estimate of the marginal density of the PITs (a correlation of about 0.45), W has one of
about 1.8 with 4 lags. Compared with the standard normal distribution W would reject a correct model at
5% about 16% to 20% of the time; with the simulated null distribution about 4.4% (1,000 PITs). The
simulation treats the PITs as those of a known model: estimating the model parameters does not change
the asymptotic distribution (Hong and Li, 2005), and the GARCH parameters here come from the returns
before each forecast.
- A GARCH fit takes one to five seconds per asset and every refit a fraction of a second.
- The lags run from 1 to 4 by default. The Gaussian and EWMA models give the density forecasts of
`get_berkowitz_test`.
- The model functions `forecast_evaluation_model.get_hong_li_test` and
`forecast_evaluation_model.get_hong_li_p_value` give the constants $$A_{h}$$ and $$V_{0}$$ and the simulated
p-values.
- Related measures: `get_berkowitz_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "TLT", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2019-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_hong_li_test()
```

Which returns:

|                |       QQQ |       TLT |       GLD |
|:---------------|----------:|----------:|----------:|
| Q(1) Statistic |    7.1087 |    4.3487 |    4.4467 |
| Q(1) P-Value   |    0      |    0.0015 |    0.0012 |
| Q(2) Statistic |    4.7446 |    2.5909 |    3.3997 |
| Q(2) P-Value   |    0.0007 |    0.0268 |    0.0076 |
| Q(3) Statistic |    3.6464 |    2.7648 |    2.4594 |
| Q(3) P-Value   |    0.005  |    0.0207 |    0.0325 |
| Q(4) Statistic |    4.7813 |    2.3009 |    5.6916 |
| Q(4) P-Value   |    0.0006 |    0.0407 |    0.0001 |
| W Statistic    |   10.1405 |    6.0026 |    7.9987 |
| W P-Value      |    0.0001 |    0.0049 |    0.0007 |
| Bandwidth      |    0.0855 |    0.0854 |    0.0847 |
| Observations   | 1255      | 1255      | 1255      |

---

## get_directional_accuracy_test
Calculate a directional accuracy test: whether a return forecast predicts the direction of the next return better than chance, with the Pesaran-Timmermann or the Anatolyev-Gerko test.

A directional accuracy test asks whether a return forecast predicts the direction of the next return better than chance: the null hypothesis is that the forecast and the return are independent, the one-sided alternative that the forecast gets the direction right more often (or, weighted by size, earns more) than chance. A forecast that is right about the sign more than half of the time is not necessarily useful: in a rising market a forecast that is always positive is right on most days. A directional accuracy test compares the forecast with what an uninformed forecast with the same share of positive calls would achieve. The forecast is by default time-series momentum (Moskowitz, Ooi and Pedersen, 2012), the average of the w returns before period t, a year of returns by default:

$$
\text{Forecast}_{t} = \frac{\sum_{i=1}^{w} \text{Return}_{t-i}}{w}
$$

Every forecast only uses the returns before it. A p-value below the chosen significance level (such as 0.05) means the forecast predicts the direction better than chance; a higher p-value means no such skill is found.

The Pesaran-Timmermann Test (Pesaran and Timmermann, 1992) compares the share of correctly predicted signs with the share expected if the forecasts and the returns were independent. It improves on a plain hit rate, which rewards a forecast for agreeing with the trend of the market, and needs no assumption on the distribution of the returns.

The formula for the Pesaran-Timmermann Test starts from whether each forecast $$\text{Forecast}_{t}$$ has the sign of the return $$\text{Return}_{t}$$ that follows:

$$
I_{t} = 1 \quad \text{if } \text{Forecast}_{t} \cdot \text{Return}_{t} > 0
$$

$$
I_{t} = 0 \quad \text{if } \text{Forecast}_{t} \cdot \text{Return}_{t} \leq 0
$$

The share of correct signs P over the n periods is compared with $$P^{*}$$, the share expected if forecasts and returns were independent, with $$P_{y}$$ and $$P_{x}$$ the shares of positive returns and of positive forecasts:

$$
P = \frac{\sum_{t=1}^{n} I_{t}}{n}
$$

$$
P^{*} = P_{y} \cdot P_{x} + (1 - P_{y}) \cdot (1 - P_{x})
$$

The variances of the two shares under independence are:

$$
V(P) = \frac{P^{*} \cdot (1 - P^{*})}{n}
$$

$$
V(P^{*}) = \frac{(2 \cdot P_{y} - 1)^{2} \cdot P_{x} \cdot (1 - P_{x})}{n} + \frac{(2 \cdot P_{x} - 1)^{2} \cdot P_{y} \cdot (1 - P_{y})}{n} + \frac{4 \cdot P_{y} \cdot P_{x} \cdot (1 - P_{y}) \cdot (1 - P_{x})}{n^{2}}
$$

The statistic divides the excess share of correct signs by the standard deviation of the difference:

$$
\text{Pesaran Timmermann Statistic} = \frac{P - P^{*}}{\sqrt{V(P) - V(P^{*})}}
$$

It is standard normal under the null hypothesis, and the p-value is one-sided, with $$\Phi$$ the standard normal distribution function:

$$
\text{P Value} = 1 - \Phi(\text{Pesaran Timmermann Statistic})
$$

A positive statistic with a p-value below the significance level means the forecast calls the direction better than chance. Every correct sign counts the same, so a forecast can pass the test by getting many small moves right while missing the large ones that decide its profit.

The Anatolyev-Gerko Test (Anatolyev and Gerko, 2005) weighs every sign by the size of the return: it is the excess return of going long when the forecast is positive and short when it is negative over that of the same share of long positions held at random. It asks whether the forecast would have made money, which the Pesaran-Timmermann Test does not.

The formula for the Anatolyev-Gerko Test starts from the average return A of a position that is long when the forecast $$\text{Forecast}_{t}$$ is positive and short when it is negative, over the n periods with returns $$\text{Return}_{t}$$:

$$
A = \frac{\sum_{t=1}^{n} \operatorname{sign}\left(\text{Forecast}_{t}\right) \cdot \text{Return}_{t}}{n}
$$

B is the return expected from the same share of long positions held at random, the average position times the average return:

$$
B = \operatorname{mean}\left(\operatorname{sign}\left(\text{Forecast}\right)\right) \cdot \operatorname{mean}\left(\text{Return}\right)
$$

The variance of the difference under the null hypothesis follows from the share of long positions p and the variance of the returns:

$$
p = \frac{1 + \operatorname{mean}\left(\operatorname{sign}\left(\text{Forecast}\right)\right)}{2}
$$

$$
V = \frac{4 \cdot p \cdot (1 - p) \cdot \sum_{t=1}^{n} \left(\text{Return}_{t} - \operatorname{mean}\left(\text{Return}\right)\right)^{2}}{n^{2}}
$$

The statistic is the excess return over its standard deviation:

$$
\text{Anatolyev Gerko Statistic} = \frac{A - B}{\sqrt{V}}
$$

It is standard normal under the null hypothesis, and the p-value is one-sided, with $$\Phi$$ the standard normal distribution function:

$$
\text{P Value} = 1 - \Phi(\text{Anatolyev Gerko Statistic})
$$

A positive statistic with a p-value below the significance level means the forecast's long and short positions earned more than random positions would have. The excess return is before trading costs, and a few large returns can decide it.

**Also known as:**

- Pesaran-Timmermann Test: PT test, directional accuracy test
- Anatolyev-Gerko Test: AG test, excess profitability test

**References:**

- paper | Pesaran-Timmermann Test: Pesaran, M.H. and Timmermann, A. (1992). "A Simple Nonparametric Test of Predictive Performance." Journal of Business & Economic Statistics, 10(4), 461-465.
- paper | Anatolyev-Gerko Test: Anatolyev, S. and Gerko, A. (2005). "A Trading Approach to Testing for Predictability." Journal of Business & Economic Statistics, 23(4), 455-461.
- paper | Pesaran-Timmermann Test, Anatolyev-Gerko Test: Moskowitz, T.J., Ooi, Y.H. and Pedersen, L.H. (2012). "Time Series Momentum." Journal of Financial Economics, 104(2), 228-250.
- library | Referenced against rugarch (R)'s [DACTest](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L384){:target="_blank"} (Pesaran-Timmermann Test, Anatolyev-Gerko Test)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly or yearly).
Defaults to "daily".
- <u>method (str, optional):</u> The test. Options are: "pesaran_timmermann" (Pesaran-Timmermann Test,
the share of correct signs), "anatolyev_gerko" (Anatolyev-Gerko Test, the excess return of trading
the signs). Defaults to "pesaran_timmermann".
- <u>forecast (str, optional):</u> The return forecast. Options are: "momentum" (the mean of the previous
`window` returns), "autoregressive" (the rolling AR(1)). Defaults to "momentum".
- <u>window (int &#124; None, optional):</u> The number of returns of every forecast window, at least 2.
Defaults to None, which uses a year of observations with a minimum of 20 (252 daily, 52 weekly and 20 monthly,
quarterly or yearly returns).
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets tested. Defaults
to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The statistic, its one-sided p-value, the Directional Accuracy (the share of correctly
predicted signs) and the number of observations, per asset.

**Notes:**

- Every forecast only uses the returns before it, and each asset uses its own return history.
- A return or forecast of exactly zero counts as a wrong sign in P and as no position in A.
- The window w is `window` (a year of returns by default, 252 for daily returns). The
autoregressive forecast predicts each return with $$a + b \cdot \text{Return}_{t-1}$$, the least-squares AR(1)
over the `window` pairs of returns before it.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "TLT", "GLD", "USO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2010-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_directional_accuracy_test(period="monthly", window=12)
```

Which returns:

|                              |      QQQ |      TLT |      GLD |      USO |
|:-----------------------------|---------:|---------:|---------:|---------:|
| Pesaran-Timmermann Statistic |   0.7683 |  -1.195  |   1.307  |  -0.8086 |
| P-Value                      |   0.2211 |   0.8839 |   0.0956 |   0.7906 |
| Directional Accuracy         |   0.6313 |   0.4581 |   0.5475 |   0.4693 |
| Observations                 | 179      | 179      | 179      | 179      |

---

## get_model_confidence_set
Calculate the Model Confidence Set (MCS) of Hansen, Lunde and Nason: the volatility forecasting models that cannot be told apart from the best one.

The Model Confidence Set (MCS) of Hansen, Lunde and Nason holds the forecasting models that cannot be told apart from the best one. The Diebold-Mariano test compares two forecasts; the MCS compares any number of them. Starting from all models, it tests whether they are equally good, the null hypothesis, and if not eliminates the worst and tests again, until the remaining models cannot be told apart. The models left over form a set that contains the best model with a probability of at least $$1 - \alpha$$.

Here every model forecasts the next period's variance of each asset from the returns before it, and its loss against the squared return is recorded. The squared-error loss and QLIKE rank volatility forecasts correctly with the squared return as a noisy proxy of the true variance (Patton, 2011); QLIKE (written without the terms that do not depend on the forecast) is less sensitive to the largest returns.

The formula for the Model Confidence Set, with the default max statistic, QLIKE loss and daily returns, is as follows:

$$
\text{Loss}_{i,t} = \frac{\text{Return}_{t}^{2}}{\text{Forecast}_{i,t}} + \ln\left(\text{Forecast}_{i,t}\right)
$$

$$
d_{i} = \operatorname{mean}\left(\text{Loss}_{i}\right) - \frac{\sum_{j=1}^{m} \operatorname{mean}\left(\text{Loss}_{j}\right)}{m}
$$

$$
t_{i} = \frac{d_{i}}{\sqrt{\operatorname{var}\left(d_{i}\right)}}
$$

$$
T = \max\left(t_{i}\right)
$$

$$
I_{b} = 1 \quad \text{if } T_{b} \geq T
$$

$$
I_{b} = 0 \quad \text{if } T_{b} < T
$$

$$
\text{P Value} = \frac{\sum_{b=1}^{B} I_{b}}{B}
$$

Where $$\text{Loss}_{i,t}$$ is the loss of model i in period t, m the number of models still in the set, $$\operatorname{var}\left(d_{i}\right)$$ the bootstrap variance of $$d_{i}$$ and $$T_{b}$$ the statistic of the b-th of B stationary bootstrap resamples, centred at the full sample. The squared loss is $$\left(\text{Return}_{t}^{2} - \text{Forecast}_{i,t}\right)^{2}$$ instead, and the range statistic takes the largest $$\left\lvert t_{i,j}\right\rvert$$ of all pairs. While the p-value is below alpha, the model with the largest $$t_{i}$$ is eliminated and the test repeated.

The forecasts of the models are:

- EWMA: the RiskMetrics variance λ·σₜ₋₁² + (1 - λ)·rₜ₋₁² with λ the decay
- Rolling: the sample variance (with $$n - 1$$ in the denominator) of a window of returns before t
- GARCH, GJR-GARCH and the other GARCH-family models of the risk module: the one-step variance of the model with a constant mean and normal innovations (quasi-maximum likelihood), refitted at a fixed interval on a window of returns before t

The MCS P-Value of a model is the largest p-value of the steps up to its elimination (1 for the last model): it says at which size the model would leave the set. A high value means the model stays in the set at most sizes, so the data cannot tell it apart from the best forecast, while a low one means it is eliminated early. The set is the models the data cannot reject rather than a ranking, so several models can remain, and every model is compared on the dates all of them have a forecast.

**Also known as:** MCS, Hansen-Lunde-Nason procedure.

**References:**

- paper | Hansen, P.R., Lunde, A. and Nason, J.M. (2011). "The Model Confidence Set." Econometrica, 79(2), 453-497.
- paper | Patton, A.J. (2011). "Volatility Forecast Comparison Using Imperfect Volatility Proxies." Journal of Econometrics, 160(1), 246-256.
- library | Referenced against arch's [MCS](https://bashtage.github.io/arch/multiple-comparison/generated/arch.bootstrap.MCS.html){:target="_blank"}
- library | Referenced against rugarch (R)'s [mcsTest](https://github.com/cran/rugarch/blob/1.5-6/R/rugarch-tests.R#L919){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency for returns (daily, weekly, monthly, quarterly or yearly).
Defaults to "daily".
- <u>models (list[str] &#124; None, optional):</u> The forecasting models to compare, at least two. Options are:
"ewma" (RiskMetrics EWMA), "rolling" (rolling sample variance), "garch", "gjr", "egarch", "igarch",
"aparch", "tgarch", "ngarch", "avgarch", "nagarch", "component", "figarch" (the GARCH-family models
of `Risk.get_garch`). Defaults to None, which compares "ewma", "rolling", "garch" and "gjr".
- <u>loss (str, optional):</u> The loss of a forecast. Options are: "qlike" (QLIKE), "squared" (squared
error). Defaults to "qlike". The squared
losses of daily variances are of the order of 1e-7, so they need a larger `rounding` to show.
- <u>statistic (str, optional):</u> The test statistic. Options are: "max" (the largest t_i), "range" (the
largest &#124;t_ij&#124;). Defaults to "max".
- <u>alpha (float, optional):</u> The size of the test. Defaults to 0.1, the 90% model confidence set.
- <u>n_bootstrap (int, optional):</u> The number of bootstrap resamples. Defaults to 1000.
- <u>block_size (int &#124; None, optional):</u> The average block length of the stationary bootstrap. Defaults to
None, which uses the cube root of the number of periods, rounded.
- <u>window (int, optional):</u> The window of the "rolling" model, at least 2. Defaults to 22 (about a
month).
- <u>lambda_ (float, optional):</u> The decay factor of the "ewma" model. Defaults to 0.94.
- <u>garch_window (int &#124; None, optional):</u> The number of returns of every GARCH fit, at least 100, as a
GARCH fit on fewer returns is not reliable. Defaults to None, which uses two years of observations
with a minimum of 100 (504 daily returns).
- <u>refit_every (int, optional):</u> The number of returns between two GARCH fits. Defaults to 21.
- <u>seed (int, optional):</u> The seed of the bootstrap. Defaults to 0.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets. Defaults to
False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and model the Average Loss, the MCS P-Value, whether the model is In
Confidence Set and its Rank (1 for the last model standing).

**Notes:**

- Every forecast only uses the returns before it, and each asset uses its own return history.
- A GARCH fit takes one to five seconds per asset and every refit a fraction of a second.
- In samples of a few hundred periods the range statistic eliminates a model too often (about 14% of
the time at an alpha of 0.1 with four equally good models over 250 periods, against 8% for the max
statistic), a property of the range statistic with the stationary bootstrap that arch's MCS shares;
prefer the max statistic for short samples.
- alpha is 0.1 and B 1,000 by default.
- The model function `forecast_evaluation_model.get_model_confidence_set` explains the max and range statistics
in more depth.
- Related measures: `get_diebold_mariano_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "TLT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2019-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_model_confidence_set()
```

Which returns:

|     |         |   Average Loss |   MCS P-Value | In Confidence Set   |   Rank |
|:----|:--------|---------------:|--------------:|:--------------------|-------:|
| QQQ | gjr     |        -7.7142 |         1     | True                |      1 |
| QQQ | garch   |        -7.68   |         0.115 | True                |      2 |
| QQQ | ewma    |        -7.67   |         0.115 | True                |      3 |
| QQQ | rolling |        -7.6442 |         0.088 | False               |      4 |
| TLT | ewma    |        -8.2518 |         1     | True                |      1 |
| TLT | gjr     |        -8.2426 |         0.598 | True                |      2 |
| TLT | garch   |        -8.2414 |         0.598 | True                |      3 |
| TLT | rolling |        -8.2155 |         0.095 | False               |      4 |

---

## get_data_snooping_test
Calculate a data-snooping test of the tickers against the benchmark: whether the best of them beats the benchmark once the search for the best is taken into account, with White's Reality Check, Hansen's test for Superior Predictive Ability (SPA) or the stepwise test (StepM) of Romano and Wolf.

A data-snooping test asks whether the best of many strategies, funds or trading rules beats a benchmark once the search for the best is taken into account. Picking the best of many and testing it on its own overstates its significance: among enough strategies without any edge, one beats the benchmark by chance. These tests treat the tickers as the strategies searched and judge the best one against the bootstrapped distribution of the best of all of them. The null hypothesis is that no ticker beats the benchmark on average, the alternative that at least one does. The bootstrap draws B resamples of the periods with the stationary bootstrap of Politis and Romano (1994), blocks of consecutive periods of a random length, which keeps the dependence of the returns over time. A p-value below the chosen significance level (such as 0.05) means the best ticker still beats the benchmark after the search; the result only covers the tickers tested, not the strategies tried and discarded before.

The Superior Predictive Ability Test (SPA) of Hansen (2005) refines the Reality Check in two ways: it divides every average excess return by its standard deviation, so a volatile ticker does not dominate the maximum, and it leaves out the tickers that are clearly worse than the benchmark, which would otherwise widen the distribution of the best one and make the test conservative.

The formula for the Superior Predictive Ability Test starts from the excess return $$d_{k,t}$$ of every ticker k over the benchmark in period t and its average over the n periods:

$$
d_{k,t} = \text{Return}_{k,t} - \text{Benchmark Return}_{t}
$$

$$
\bar{d}_{k} = \frac{\sum_{t=1}^{n} d_{k,t}}{n}
$$

The variance of $$\sqrt{n} \cdot \bar{d}_{k}$$ under the stationary bootstrap, $$\hat{\omega}_{k}^{2}$$, weighs the autocovariances $$\gamma_{i}$$ of the excess returns at lag i with the weights $$\kappa(n, i)$$ the bootstrap gives them, with q one over the average block length:

$$
\hat{\omega}_{k}^{2} = \gamma_{0} + 2 \cdot \sum_{i=1}^{n - 1} \kappa(n, i) \cdot \gamma_{i}
$$

$$
\kappa(n, i) = \left(1 - \frac{i}{n}\right) \cdot (1 - q)^{i} + \left(\frac{i}{n}\right) \cdot (1 - q)^{n - i}
$$

The statistic T is the largest studentized average excess return over the tickers k, and 0 when none is positive:

$$
T = \max\left(\max\left(\frac{\sqrt{n} \cdot \bar{d}_{k}}{\hat{\omega}_{k}}\right), 0\right)
$$

Each bootstrap resample b gives the average excess return $$\bar{d}_{k,b}$$ of every ticker, recentered by $$\hat{\mu}_{k}$$ to impose the null hypothesis:

$$
T_{b} = \max\left(\max\left(\frac{\sqrt{n} \cdot (\bar{d}_{k,b} - \hat{\mu}_{k})}{\hat{\omega}_{k}}\right), 0\right)
$$

The consistent p-value recenters a ticker at its average unless that lies clearly below zero, where it is recentered at 0, which keeps a clearly worse ticker out of the maximum:

$$
\hat{\mu}_{k} = \bar{d}_{k} \quad \text{if } \bar{d}_{k} \geq -\sqrt{\frac{\hat{\omega}_{k}^{2}}{n} \cdot 2 \cdot \ln\left(\ln\left(n\right)\right)}
$$

$$
\hat{\mu}_{k} = 0 \quad \text{if } \bar{d}_{k} < -\sqrt{\frac{\hat{\omega}_{k}^{2}}{n} \cdot 2 \cdot \ln\left(\ln\left(n\right)\right)}
$$

The lower and upper p-values bound it, with the recentering at $$\max\left(\bar{d}_{k}, 0\right)$$ for the lower and at $$\bar{d}_{k}$$ for the upper:

$$
\hat{\mu}_{k} = \max\left(\bar{d}_{k}, 0\right)
$$

$$
\hat{\mu}_{k} = \bar{d}_{k}
$$

Each p-value is the share of the B resamples whose statistic exceeds T:

$$
I_{b} = 1 \quad \text{if } T_{b} > T
$$

$$
I_{b} = 0 \quad \text{if } T_{b} \leq T
$$

$$
\text{P Value} = \frac{\sum_{b=1}^{B} I_{b}}{B}
$$

The consistent p-value is the one to read: below the significance level, the best ticker beats the benchmark after the search. The test says whether one does, not which ones; the Stepwise Multiple Testing Procedure names them.

The Reality Check of White (2000) tests the best of many strategies in a way that accounts for the search: it compares the largest average excess return with its bootstrapped distribution when every strategy is exactly as good as the benchmark.

The formula for the Reality Check starts from the excess return $$d_{k,t}$$ of every ticker k over the benchmark in period t and its average over the n periods:

$$
d_{k,t} = \text{Return}_{k,t} - \text{Benchmark Return}_{t}
$$

$$
\bar{d}_{k} = \frac{\sum_{t=1}^{n} d_{k,t}}{n}
$$

The statistic V is the largest scaled average excess return over the tickers k:

$$
V = \max\left(\sqrt{n} \cdot \bar{d}_{k}\right)
$$

Each bootstrap resample b gives the average excess return $$\bar{d}_{k,b}$$ of every ticker, recentered at its own average, as if every ticker were exactly as good as the benchmark:

$$
V_{b} = \max\left(\sqrt{n} \cdot (\bar{d}_{k,b} - \bar{d}_{k})\right)
$$

The p-value is the share of the B resamples whose statistic exceeds V:

$$
I_{b} = 1 \quad \text{if } V_{b} > V
$$

$$
I_{b} = 0 \quad \text{if } V_{b} \leq V
$$

$$
\text{P Value} = \frac{\sum_{b=1}^{B} I_{b}}{B}
$$

A p-value below the significance level means the best ticker beats the benchmark after the search. Recentering every ticker at its average treats a ticker far worse than the benchmark as if it were as good, which widens the distribution of the best one: the test is conservative, and a few poor tickers make it miss a good one. The averages are not studentized, so the most volatile tickers dominate the maximum.

The Stepwise Multiple Testing Procedure (StepM) of Romano and Wolf (2005) names every ticker that beats the benchmark, not only whether the best one does, while holding the probability of naming any ticker that does not (the familywise error rate) at alpha. Each step tests the tickers not yet found and removes the ones found, which makes it more powerful than testing every ticker against the same critical value.

The formula for the Stepwise Multiple Testing Procedure starts from the excess return $$d_{k,t}$$ of every ticker k over the benchmark in period t and its average over the n periods:

$$
d_{k,t} = \text{Return}_{k,t} - \text{Benchmark Return}_{t}
$$

$$
\bar{d}_{k} = \frac{\sum_{t=1}^{n} d_{k,t}}{n}
$$

The statistic $$T_{k}$$ of each ticker is its studentized average excess return, with $$\hat{\omega}_{k}$$ the standard deviation of $$\sqrt{n} \cdot \bar{d}_{k}$$ under the stationary bootstrap:

$$
T_{k} = \frac{\sqrt{n} \cdot \bar{d}_{k}}{\hat{\omega}_{k}}
$$

In every step the critical value c is the $$1 - \alpha$$ quantile $$Q_{1-\alpha}$$, over the B bootstrap resamples with averages $$\bar{d}_{k,b}$$, of the largest recentered statistic among the tickers not yet found:

$$
c = Q_{1-\alpha}\left(\max\left(\frac{\sqrt{n} \cdot (\bar{d}_{k,b} - \bar{d}_{k})}{\hat{\omega}_{k}}\right)\right)
$$

Every ticker not yet found with $$T_{k}$$ above c outperforms the benchmark; the step repeats on the remaining tickers until it finds no further one. The tickers found are those that beat the benchmark at the familywise error rate alpha, and the step at which each was found shows how clear its lead is. A ticker not found may still beat the benchmark by too little to tell apart from chance.

**Also known as:**

- Superior Predictive Ability Test: SPA test, Hansen's SPA test
- Reality Check: White's Reality Check, RC test
- Stepwise Multiple Testing Procedure: StepM, Romano-Wolf stepdown procedure

**References:**

- paper | Reality Check: White, H. (2000). "A Reality Check for Data Snooping." Econometrica, 68(5), 1097-1126.
- paper | Superior Predictive Ability Test: Hansen, P.R. (2005). "A Test for Superior Predictive Ability." Journal of Business & Economic Statistics, 23(4), 365-380.
- paper | Stepwise Multiple Testing Procedure: Romano, J.P. and Wolf, M. (2005). "Stepwise Multiple Testing as Formalized Data Snooping." Econometrica, 73(4), 1237-1282.
- paper | Superior Predictive Ability Test, Reality Check, Stepwise Multiple Testing Procedure: Politis, D.N. and Romano, J.P. (1994). "The Stationary Bootstrap." Journal of the American Statistical Association, 89(428), 1303-1313.
- library | Referenced against arch's [SPA](https://bashtage.github.io/arch/multiple-comparison/generated/arch.bootstrap.SPA.html){:target="_blank"} (Superior Predictive Ability Test)
- library | Referenced against arch's [StepM](https://bashtage.github.io/arch/multiple-comparison/generated/arch.bootstrap.StepM.html){:target="_blank"} (Stepwise Multiple Testing Procedure)

**Args:**

- <u>period (str, optional):</u> The data frequency for returns. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>method (str, optional):</u> The test. Options are: "spa" (Superior Predictive Ability Test, Hansen),
"reality_check" (Reality Check, White), "stepm" (Stepwise Multiple Testing Procedure, Romano and
Wolf's StepM). Defaults to "spa".
- <u>alpha (float, optional):</u> The familywise error rate of the StepM test: the probability of naming a
ticker that does not beat the benchmark. Defaults to 0.05.
- <u>n_bootstrap (int, optional):</u> The number of bootstrap resamples B. Defaults to 1000.
- <u>block_size (int &#124; None, optional):</u> The average block length of the stationary bootstrap, in periods.
Defaults to None, which uses the cube root of the number of periods, rounded.
- <u>studentize (bool, optional):</u> Whether the SPA and StepM tests divide every average by ω̂ₖ, as Hansen
and Romano and Wolf recommend. The Reality Check is never studentized. Defaults to True.
- <u>seed (int, optional):</u> The seed of the bootstrap. Defaults to 0.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None,
which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: For the SPA test and the Reality Check one column with the Best Strategy (the ticker with the
largest statistic), its Average Excess Return and Statistic, the P-Value (the Lower, Consistent and
Upper P-Value of the SPA test), the number of Strategies and Observations. For the StepM test a row per
ticker, the largest statistic first, with its Average Excess Return, Statistic, whether it Outperforms
the benchmark and the Step at which it was found.

**Notes:**

- The tickers are compared on the periods all of them and the benchmark have a return, so a ticker with
a short history shortens the sample of every ticker; a ticker without any return in the range is left out.
- The Average Excess Return is per period (per day with daily returns), not annualized.
- B is `n_bootstrap` and the average block length of the stationary bootstrap is `block_size`, so
q = 1 / `block_size`; $$\hat{\omega}_{k}$$ is the stationary bootstrap variance of the average excess return.
With `studentize=False` the SPA and StepM tests do not divide by $$\hat{\omega}_{k}$$.
- The upper p-value of the unstudentized SPA test is the Reality Check. arch's SPA and StepM do not divide
by ω̂ₖ, so they match `studentize=False`; arch's StepM also recenters the consistent way where Romano and
Wolf recenter every ticker at its average, which gives the same tickers when no ticker is clearly worse
than the benchmark.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_data_snooping_test()
```

Which returns:

|                       | SPA    |
|:----------------------|:-------|
| Best Strategy         | XLK    |
| Average Excess Return | 0.0003 |
| Statistic             | 3.0024 |
| Lower P-Value         | 0.003  |
| Consistent P-Value    | 0.005  |
| Upper P-Value         | 0.005  |
| Strategies            | 9      |
| Observations          | 2513   |

---

## get_ols
Fit an Ordinary Least Squares (OLS) regression: how the dependent ticker moves with the independent tickers, such as a beta against an index, on the returns by default, or a robust (M-estimation) regression that outliers do not dominate.

Ordinary least squares (OLS) regression explains one series, the dependent ticker, with the straight line (or plane) through one or more other series, the independent tickers, that has the smallest sum of squared residuals. Each coefficient is the expected change in the dependent ticker for a one-unit change in that independent ticker, holding the others fixed, and the intercept is what remains when all of them are zero. With returns this estimates how strongly one asset moves with others, such as a beta against an index. Least squares squares every residual, so a single observation can pull the line far; the robust M-estimators instead weight an observation down once its residual is large.

The Ordinary Least Squares (OLS) regression chooses the coefficients that minimize the sum of squared residuals. Under the classical assumptions (linearity, no perfect multicollinearity, homoskedastic and uncorrelated errors) it is the best linear unbiased estimator (the Gauss-Markov theorem).

The formula for the Ordinary Least Squares estimate solves the normal equations, with y the dependent series and X the independent series plus a constant column:

$$
\hat{\beta} = (X' \cdot X)^{-1} \cdot X' \cdot y
$$

The residuals $$e = y - X \cdot \hat{\beta}$$ give the residual variance with k coefficients over n observations, and with it the classical covariance of the coefficients:

$$
\hat{\sigma}^{2} = \frac{e' \cdot e}{n - k}
$$

$$
\operatorname{cov}\left(\hat{\beta}\right) = \hat{\sigma}^{2} \cdot (X' \cdot X)^{-1}
$$

The heteroskedasticity-robust (sandwich) covariances of White (1980) replace the constant variance by a weight $$\omega_{t}$$ per observation, with $$x_{t}$$ the regressors of observation t. HC0 to HC3 use the four weights below in that order, the last two with the leverage $$h_{t}$$ of the observation (MacKinnon and White, 1985):

$$
\operatorname{cov}\left(\hat{\beta}\right) = (X' \cdot X)^{-1} \cdot \sum_{t=1}^{n} \omega_{t} \cdot x_{t} \cdot x'_{t} \cdot (X' \cdot X)^{-1}
$$

$$
\omega_{t} = e_{t}^{2}
$$

$$
\omega_{t} = \frac{e_{t}^{2} \cdot n}{n - k}
$$

$$
\omega_{t} = \frac{e_{t}^{2}}{1 - h_{t}}
$$

$$
\omega_{t} = \frac{e_{t}^{2}}{(1 - h_{t})^{2}}
$$

$$
h_{t} = x'_{t} \cdot (X' \cdot X)^{-1} \cdot x_{t}
$$

The HAC covariance of Newey and West (1987) also allows for autocorrelation up to L lags, from the products $$g_{t}$$ of the regressors and the residuals with weights that fall off linearly with the lag (Bartlett):

$$
g_{t} = x_{t} \cdot e_{t}
$$

$$
\operatorname{cov}\left(\hat{\beta}\right) = (X' \cdot X)^{-1} \cdot \left(\sum_{t=1}^{n} g_{t} \cdot g'_{t} + \sum_{j=1}^{L} \left(1 - \frac{j}{L + 1}\right) \cdot \sum_{t=j + 1}^{n} (g_{t} \cdot g'_{t-j} + g_{t-j} \cdot g'_{t})\right) \cdot (X' \cdot X)^{-1}
$$

The cluster-robust covariance sums $$g_{t}$$ within each of G clusters and scales the sandwich by G / (G - 1) * (n - 1) / ($$n - k$$). Each coefficient's t-statistic divides it by its standard error, and the $$R^{2}$$ is the share of the variance of y the regression explains:

$$
t = \frac{\hat{\beta}_{j}}{\text{SE}(\hat{\beta}_{j})}
$$

$$
R^{2} = 1 - \frac{e' \cdot e}{\sum_{t=1}^{n} \left(y_{t} - \operatorname{mean}\left(y\right)\right)^{2}}
$$

The p-values come from a Student-t distribution with $$n - k$$ degrees of freedom for the classical covariance and from the standard normal distribution for the robust ones, which are asymptotic results. A p-value below the chosen significance level (such as 0.05) means the coefficient differs from zero. The coefficients stay unbiased when the errors are heteroskedastic, but the classical standard errors do not: a robust covariance such as HC1 (or HC3 in small samples) fixes them, and HAC when the errors are also autocorrelated. Squaring the residuals lets a few extreme returns, such as those of a crash, set the line.

The Huber M-Estimator of Huber (1964) is a robust regression: it minimizes a loss that is quadratic for small residuals, like least squares, and linear for large ones, so that a few extreme returns do not dominate the coefficients.

The formula for the Huber M-Estimator starts from the residuals $$e_{t}$$ of the current fit and their robust scale s, the median absolute residual scaled to a standard deviation for normal errors:

$$
s = \frac{\text{Median}\left(\left\lvert e_{t}\right\rvert\right)}{0.6745}
$$

Each observation gets a weight $$w_{t}$$ from Huber's psi function of its scaled residual $$u_{t}$$, which leaves residuals within 1.345 scales untouched and caps larger ones at that bound:

$$
u_{t} = \frac{e_{t}}{s}
$$

$$
\psi(u_{t}) = u_{t} \quad \text{if } \left\lvert u_{t}\right\rvert \leq 1.345
$$

$$
\psi(u_{t}) = 1.345 \cdot \operatorname{sign}\left(u_{t}\right) \quad \text{if } \left\lvert u_{t}\right\rvert > 1.345
$$

$$
w_{t} = \frac{\psi(u_{t})}{u_{t}}
$$

The coefficients are the weighted least squares fit with the weights in the diagonal matrix W, with y the dependent series and X the independent series plus a constant column, repeated from the OLS fit until the sum of the Huber losses of the scaled residuals stops changing:

$$
\hat{\beta} = (X' \cdot W \cdot X)^{-1} \cdot X' \cdot W \cdot y
$$

The covariance is Huber's (1981) first covariance, with k coefficients, n observations and $$\psi_{d}$$ the derivative of $$\psi$$, and every coefficient's z-statistic divides it by its standard error:

$$
K = 1 + \frac{\left(\frac{k}{n}\right) \cdot \operatorname{var}\left(\psi_{d}(u)\right)}{\operatorname{mean}\left(\psi_{d}(u)\right)^{2}}
$$

$$
\operatorname{cov}\left(\hat{\beta}\right) = \frac{K^{2} \cdot s^{2} \cdot \left(\frac{\sum_{t=1}^{n} \psi(u_{t})^{2}}{n - k}\right)}{\left(\frac{\sum_{t=1}^{n} \psi_{d}(u_{t})}{n}\right)^{2}} \cdot (X' \cdot X)^{-1}
$$

$$
z = \frac{\hat{\beta}_{j}}{\text{SE}(\hat{\beta}_{j})}
$$

The z-statistics have p-values from the standard normal distribution. The bound of 1.345 keeps 95% of the efficiency of least squares when the errors are normal. Huber's weights never reach zero, so an extreme outlier keeps some pull, and like every M-estimator it does not protect against an extreme value of an independent ticker (a leverage point).

Read the Huber coefficients against the Ordinary Least Squares ones: where they differ, a few large residuals pull the least squares fit, and the Huber fit shows the slope that the bulk of the observations supports. The z-statistics are the usual ones for a robust fit, so a coefficient can be significant in one fit and not in the other, which says more about the outliers than about the relation.

The Tukey Bisquare M-Estimator of Beaton and Tukey (1974) is a robust regression whose weights fall smoothly to zero: an observation whose residual lies beyond about 4.7 standard deviations is ignored entirely.

The formula for the Tukey Bisquare M-Estimator starts from the residuals $$e_{t}$$ of the current fit and their robust scale s, the median absolute residual scaled to a standard deviation for normal errors:

$$
s = \frac{\text{Median}\left(\left\lvert e_{t}\right\rvert\right)}{0.6745}
$$

Each observation gets a weight $$w_{t}$$ from Tukey's bisquare $$\psi$$ function of its scaled residual $$u_{t}$$, which shrinks residuals more the larger they are and sets those beyond 4.685 scales to zero:

$$
u_{t} = \frac{e_{t}}{s}
$$

$$
\psi(u_{t}) = u_{t} \cdot \left(1 - \left(\frac{u_{t}}{4.685}\right)^{2}\right)^{2} \quad \text{if } \left\lvert u_{t}\right\rvert \leq 4.685
$$

$$
\psi(u_{t}) = 0 \quad \text{if } \left\lvert u_{t}\right\rvert > 4.685
$$

$$
w_{t} = \frac{\psi(u_{t})}{u_{t}}
$$

The coefficients are the weighted least squares fit with the weights in the diagonal matrix W, with y the dependent series and X the independent series plus a constant column, repeated from the OLS fit until the sum of the bisquare losses of the scaled residuals stops changing:

$$
\hat{\beta} = (X' \cdot W \cdot X)^{-1} \cdot X' \cdot W \cdot y
$$

The covariance is Huber's (1981) first covariance, with k coefficients, n observations and $$\psi_{d}$$ the derivative of $$\psi$$, and every coefficient's z-statistic divides it by its standard error:

$$
K = 1 + \frac{\left(\frac{k}{n}\right) \cdot \operatorname{var}\left(\psi_{d}(u)\right)}{\operatorname{mean}\left(\psi_{d}(u)\right)^{2}}
$$

$$
\operatorname{cov}\left(\hat{\beta}\right) = \frac{K^{2} \cdot s^{2} \cdot \left(\frac{\sum_{t=1}^{n} \psi(u_{t})^{2}}{n - k}\right)}{\left(\frac{\sum_{t=1}^{n} \psi_{d}(u_{t})}{n}\right)^{2}} \cdot (X' \cdot X)^{-1}
$$

$$
z = \frac{\hat{\beta}_{j}}{\text{SE}(\hat{\beta}_{j})}
$$

The z-statistics have p-values from the standard normal distribution. The bound of 4.685 keeps 95% of the efficiency of least squares when the errors are normal. Ignoring the largest residuals makes it the most resistant to outliers of these estimators, but its loss is not convex, so the fit depends on its start and can settle on another solution when the data are far from a straight line.

**Also known as:**

- Ordinary Least Squares: OLS, least squares regression
- Huber M-Estimator: Huber regression, M-estimation
- Tukey Bisquare M-Estimator: Tukey bisquare regression, Tukey biweight, biweight regression

**References:**

- paper | Ordinary Least Squares: White, H. (1980). "A Heteroskedasticity-Consistent Covariance Matrix Estimator and a Direct Test for Heteroskedasticity." Econometrica, 48(4), 817-838.
- paper | Ordinary Least Squares: MacKinnon, J.G. and White, H. (1985). "Some Heteroskedasticity-Consistent Covariance Matrix Estimators with Improved Finite Sample Properties." Journal of Econometrics, 29(3), 305-325.
- paper | Ordinary Least Squares: Newey, W.K. & West, K.D. (1987). "A Simple, Positive Semi-Definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix." Econometrica, 55(3), 703-708.
- paper | Huber M-Estimator: Huber, P.J. (1964). "Robust Estimation of a Location Parameter." Annals of Mathematical Statistics, 35(1), 73-101.
- paper | Tukey Bisquare M-Estimator: Beaton, A.E. and Tukey, J.W. (1974). "The Fitting of Power Series, Meaning Polynomials, Illustrated on Band-Spectroscopic Data." Technometrics, 16(2), 147-185.
- paper | Huber M-Estimator, Tukey Bisquare M-Estimator: Huber, P.J. (1981). "Robust Statistics." Wiley, section 7.6.
- library | Referenced against statsmodels' [OLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html){:target="_blank"} (Ordinary Least Squares)
- library | Referenced against statsmodels' [RLM](https://www.statsmodels.org/stable/generated/statsmodels.robust.robust_linear_model.RLM.html){:target="_blank"} (Huber M-Estimator, Tukey Bisquare M-Estimator)

**Args:**

- <u>dependent_ticker (str &#124; None, optional):</u> The dependent (predicted) asset.
Defaults to None, meaning the Toolkit instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The independent
(predictor) asset(s). Defaults to None, meaning every other ticker in
the Toolkit instance besides `dependent_ticker`.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default independent ticker(s) (has no effect when independent_tickers is given
explicitly). Defaults to False.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept. Defaults to True.
- <u>cov_type (str, optional):</u> Which covariance estimator to use for the standard errors.
Options are: "nonrobust" (classical, assumes homoskedastic errors), "HC0", "HC1",
"HC2", "HC3" (heteroskedasticity-robust), "cluster" (cluster-robust, requires
`clusters`), "HAC" (Newey-West, heteroskedasticity-and-autocorrelation-consistent,
uses `lags`).
Use `get_heteroskedasticity_test` to check for heteroskedasticity and
`get_ljung_box_test` to check for autocorrelation first. Defaults to "nonrobust".
- <u>clusters (pd.Series &#124; None, optional):</u> The cluster label for each observation
(e.g. a coarser time bucket derived from the return index, to correct for
within-period correlation), required when `cov_type="cluster"`. Aligned to the
regression's own index before use, so it may be indexed by the full period
index even though the regression drops periods with missing data. Defaults
to None.
- <u>lags (int &#124; None, optional):</u> The maximum lag to include when estimating the
HAC (Newey-West) covariance matrix, only used when `cov_type="HAC"`. Defaults to
None, meaning the Newey & West (1994) rule of thumb `floor(4 * (n / 100)^(2/9))`
with `n` the number of observations.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>method (str, optional):</u> The estimator. Options are: "ols" (Ordinary Least Squares, the
least squares fit), "huber" (Huber M-Estimator, robust regression with Huber's weights),
"bisquare" (Tukey Bisquare M-Estimator, robust regression with Tukey's bisquare weights). The
robust regressions take the default cov_type only. Defaults to "ols".

**Returns:**

pd.DataFrame: A coefficient table (Coefficient, Standard Error, t-Statistic, P-Value),
indexed by regressor name.

**Notes:**

- The dependent series y is the `column` (Return by default) of `dependent_ticker` and X the
`column` of `independent_tickers`, plus a constant column when `add_constant` is True.
- `cov_type` selects the covariance of the Ordinary Least Squares fit, and L is `lags` for HAC.
The HAC covariance has no small-sample degrees-of-freedom correction (statsmodels' default), so
its standard errors are slightly smaller than those of software that scales them by n / (n - k).
- The robust regressions iterate until the sum of the losses changes by less than 1e-8, and their
z-statistics are reported in the t-Statistic column.
- `get_heteroskedasticity_test` checks for heteroskedasticity and `get_ljung_box_test` for
autocorrelation of the residuals.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "USO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# XOM (the first ticker) is dependent; USO and the Benchmark are independent.
# dependent_ticker and independent_tickers choose others, cov_type='HC1' gives
# heteroskedasticity-robust and cov_type='HAC' (with lags) Newey-West standard errors.
toolkit.econometrics.get_ols(include_benchmark=True)
```

Which returns:

|           |   Coefficient |   Standard Error |   t-Statistic |   P-Value |
|:----------|--------------:|-----------------:|--------------:|----------:|
| Intercept |        0.0005 |           0.0004 |        1.5073 |     0.132 |
| USO       |        0.4877 |           0.0172 |       28.4182 |     0     |
| Benchmark |        0.3659 |           0.0333 |       10.9953 |     0     |

---

## get_wls
Fit a Weighted Least Squares (WLS) regression: OLS of the dependent ticker on the independent tickers that gives noisier periods less weight.

Weighted Least Squares (WLS) is a regression that gives every observation its own weight. When the error variance differs across observations (heteroskedasticity) with a known or estimable structure, $$\operatorname{var}\left(e_{i}\right) = \frac{\sigma^{2}}{w_{i}}$$, ordinary least squares remains unbiased but is no longer the most efficient estimator. WLS restores efficiency by minimising the weighted sum of squared residuals, so noisier observations (low weight) count less than precise ones (high weight).

One use is down-weighting periods of high volatility, so that a few turbulent periods do not dominate the estimated relationship. By default the weights are estimated from the regression itself with the feasible GLS procedure of Wooldridge (2016): the logarithm of the squared OLS residuals is regressed on the independent tickers, and each period's weight is one over the exponential of its fitted value, the inverse of its estimated error variance.

The formula for the Weighted Least Squares regression is as follows:

$$
\hat{\beta} = (X' \cdot W \cdot X)^{-1} \cdot X' \cdot W \cdot y
$$

$$
\operatorname{cov}\left(\hat{\beta}\right) = \hat{\sigma}^{2} \cdot (X' \cdot W \cdot X)^{-1}
$$

$$
\hat{\sigma}^{2} = \frac{\sum_{t=1}^{n} w_{t} \cdot e_{t}^{2}}{n - k}
$$

$$
t = \frac{\hat{\beta}_{j}}{\text{SE}(\hat{\beta}_{j})}
$$

Where y is the dependent series, X the independent series plus a constant, W the diagonal matrix of the weights $$w_{t}$$, $$e_{t}$$ the residuals, n the number of observations and k the number of coefficients. This is the same as OLS of $$\sqrt{w_{t}} \cdot y_{t}$$ on $$\sqrt{w_{t}} \cdot x_{t}$$. With the non-robust covariance, the t-statistics have p-values from a Student-t distribution with $$n - k$$ degrees of freedom.

With equal weights WLS reduces to OLS. A heteroskedasticity test shows whether heteroskedasticity is present before choosing WLS over OLS.

**Also known as:** weighted regression, feasible WLS.

**References:**

- paper | Wooldridge, J.M. (2016). "Introductory Econometrics: A Modern Approach", 6th edition, Section 8.4. Cengage Learning.
- library | Referenced against statsmodels' [WLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.WLS.html){:target="_blank"}

**Args:**

- <u>weights (pd.Series &#124; str, optional):</u> The (positive) weight of each observation,
aligned to the same period index as the return data (e.g. `1 / rolling_variance`),
or "feasible" to estimate them from the regression's own residuals with the
feasible GLS procedure of Wooldridge (2016). Defaults to "feasible".
- <u>dependent_ticker (str &#124; None, optional):</u> The dependent (predicted) asset.
Defaults to None, meaning the Toolkit instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The independent
(predictor) asset(s). Defaults to None, meaning every other ticker in
the Toolkit instance besides `dependent_ticker`.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default independent ticker(s) (has no effect when independent_tickers is given
explicitly). Defaults to False.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept. Defaults to True.
- <u>cov_type (str, optional):</u> Which covariance estimator to use, applied to the weighted/
transformed problem -- see `get_ols`'s `cov_type` for the full list of options.
Defaults to "nonrobust".
- <u>clusters (pd.Series &#124; None, optional):</u> The cluster label for each observation,
required when `cov_type="cluster"`. Defaults to None.
- <u>lags (int &#124; None, optional):</u> The maximum lag to include when estimating the
HAC (Newey-West) covariance matrix, only used when `cov_type="HAC"`. Defaults to
None, meaning the Newey & West (1994) rule of thumb (see `get_ols`).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A coefficient table (Coefficient, Standard Error, t-Statistic, P-Value),
indexed by regressor name.

**Notes:**

- y is the dependent ticker's column (Return by default) and X the independent tickers' column plus a
constant, on the dates where the returns and the weights all have data.
- The covariance is the non-robust one by default. The robust estimators have p-values from the standard
normal distribution, and HAC is the Newey-West estimator without a small-sample correction.
- Related measures: `get_heteroskedasticity_test`, `get_ols`, `get_gls`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# AAPL (the first ticker) is dependent, MSFT is independent; the weights are estimated
toolkit.econometrics.get_wls(period="weekly")
```

Which returns:

|           |   Coefficient |   Standard Error |   t-Statistic |   P-Value |
|:----------|--------------:|-----------------:|--------------:|----------:|
| Intercept |        0.0012 |           0.0019 |        0.6252 |    0.5324 |
| MSFT      |        0.636  |           0.0597 |       10.6573 |    0      |

---

## get_gls
Fit a Generalized Least Squares (GLS) regression: least squares of the dependent ticker on the independent tickers that accounts for errors that are correlated over time.

Generalized Least Squares (GLS) is a regression that accounts for errors that are correlated with each other. It generalises weighted least squares to an arbitrary error covariance matrix, $$\text{Var}(e) = \sigma^{2} \cdot \Omega$$. Where weighted least squares only corrects for heteroskedasticity (a diagonal Omega), GLS also corrects for correlation between the errors of different observations, such as autocorrelation over time (a non-diagonal Omega). Aitken (1935) showed that under a correctly specified Omega it is the most efficient linear unbiased estimator.

By default Omega is estimated from the regression itself as an AR(1) error structure, eₜ = ρ·eₜ₋₁ + uₜ: ρ is the slope of the OLS residuals on their own lag and Ωᵢⱼ = ρ^&#124;i - j&#124;, which makes this the Prais-Winsten estimator. Any other structure can be supplied.

The formula for the Generalized Least Squares regression is as follows:

$$
\hat{\beta} = \left(X' \cdot \Omega^{-1} \cdot X\right)^{-1} \cdot X' \cdot \Omega^{-1} \cdot y
$$

$$
\operatorname{cov}\left(\hat{\beta}\right) = \hat{\sigma}^{2} \cdot \left(X' \cdot \Omega^{-1} \cdot X\right)^{-1}
$$

$$
\hat{\sigma}^{2} = \frac{e' \cdot \Omega^{-1} \cdot e}{n - k}
$$

Where y is the dependent series, X the independent series plus a constant (when a constant is added), e the residuals, n the number of observations and k the number of coefficients.

Read the GLS coefficients as the same quantities as the Ordinary Least Squares ones: autocorrelated errors leave both estimators unbiased for the same coefficients, and what changes is their standard error. A Durbin-Watson test helps establish whether the residuals are autocorrelated in the first place. The AR(1) correction is estimated from the OLS residuals, so a large gap between the GLS and OLS coefficients means the correction moved the estimates, and the fit should be checked before either is trusted.

**Also known as:** GLS, Prais-Winsten.

**References:**

- paper | Aitken, A.C. (1935). "On Least Squares and Linear Combinations of Observations." Proceedings of the Royal Society of Edinburgh, 55, 42-48.
- paper | Prais, S.J. and Winsten, C.B. (1954). "Trend Estimators and Serial Correlation." Cowles Commission Discussion Paper No. 383.
- library | Referenced against statsmodels' [GLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.GLS.html){:target="_blank"}

**Args:**

- <u>omega (pd.DataFrame &#124; str, optional):</u> The (symmetric, positive-definite) error
covariance structure, up to a scalar, shape `(n, n)`, or "ar1" to estimate an
AR(1) structure from the regression's own residuals (Prais-Winsten). Defaults
to "ar1".
- <u>dependent_ticker (str &#124; None, optional):</u> The dependent (predicted) asset.
Defaults to None, meaning the Toolkit instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The independent
(predictor) asset(s). Defaults to None, meaning every other ticker in
the Toolkit instance besides `dependent_ticker`.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default independent ticker(s) (has no effect when independent_tickers is given
explicitly). Defaults to False.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A coefficient table (Coefficient, Standard Error, t-Statistic, P-Value),
indexed by regressor name.

**Notes:**

- y is the dependent ticker's column (Return by default) and X the independent tickers' column, plus a
constant when one is added. A covariance structure other than the AR(1) is passed as omega.
- Related measures: `get_durbin_watson_test`, `get_wls`, `get_ols`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# AAPL (the first ticker) is dependent, MSFT is independent; Omega is estimated (AR(1))
toolkit.econometrics.get_gls(period="weekly")
```

Which returns:

|           |   Coefficient |   Standard Error |   t-Statistic |   P-Value |
|:----------|--------------:|-----------------:|--------------:|----------:|
| Intercept |        0.0012 |           0.0017 |        0.7273 |    0.4677 |
| MSFT      |        0.6313 |           0.0576 |       10.9572 |    0      |

---

## get_binary_choice_regression
Fit a binary choice regression: how the probability that the dependent ticker's return is positive depends on the independent tickers, with the Logistic or the Probit Regression.

A binary choice regression explains an outcome that is either 1 or 0, here whether the dependent ticker's return is positive, with one or more other series. A linear regression on such an outcome can predict probabilities below 0 or above 1; a binary choice model passes the linear combination of the independent tickers through a distribution function, which maps any value onto the range from 0 to 1. A binary choice model is fitted by maximum likelihood. It answers whether an asset tends to be up when the others move a certain way, rather than by how much, which is what a linear regression estimates. The coefficients are per unit of the independent ticker's return, and a unit is a return of 100%. With returns of the same period as regressors the model describes co-movement and predicts nothing; a forecast needs regressors known in advance, such as the returns of the previous period.

The Logit Model, introduced by Berkson (1944), uses the logistic function as its link: the log-odds of a positive return, $$\ln\left(\frac{p}{1 - p}\right)$$ for a probability p, are linear in the independent tickers.

The formula for the Logit Model first turns the dependent ticker's return $$r_{t}$$ into the binary outcome $$y_{t}$$:

$$
y_{t} = 1 \quad \text{if } r_{t} > 0
$$

$$
y_{t} = 0 \quad \text{if } r_{t} \leq 0
$$

The probability $$p_{t}$$ that $$y_{t}$$ is 1 is the logistic function of the independent tickers $$x_{t}$$ (plus a constant) times the coefficients beta:

$$
p_{t} = \frac{1}{1 + \exp\left(-x'_{t} \cdot \beta\right)}
$$

The coefficients maximize the log-likelihood of the observed outcomes:

$$
\hat{\beta} = \operatorname*{arg\,max}\left(\sum \left(y_{t} \cdot \ln\left(p_{t}\right) + (1 - y_{t}) \cdot \ln\left(1 - p_{t}\right)\right)\right)
$$

McFadden's Pseudo $$R^{2}$$ compares the log-likelihood of the fit, $$\ln\left(L(\hat{\beta})\right)$$, with that of a model with a constant only, $$\ln\left(L_{0}\right)$$:

$$
\text{Pseudo R}^{2} = 1 - \frac{\ln\left(L(\hat{\beta})\right)}{\ln\left(L_{0}\right)}
$$

The coefficients are changes in the log-odds: a one-unit increase in an independent ticker changes the log-odds of a positive return by its coefficient, holding the others fixed, so a positive coefficient means a higher probability of a positive return. A Logit coefficient of 90 on the benchmark means the log-odds of an up period rise by about 0.9 for every 1% the benchmark moves. A p-value below the chosen significance level (such as 0.05) means the coefficient differs from zero. The Pseudo $$R^{2}$$ is not on the scale of the $$R^{2}$$ of a linear regression.

The Probit Model, introduced by Bliss (1934), uses the standard normal distribution function as its link: the outcome is 1 when a latent normal variable, linear in the independent tickers, is positive.

The formula for the Probit Model first turns the dependent ticker's return $$r_{t}$$ into the binary outcome $$y_{t}$$:

$$
y_{t} = 1 \quad \text{if } r_{t} > 0
$$

$$
y_{t} = 0 \quad \text{if } r_{t} \leq 0
$$

The probability $$p_{t}$$ that $$y_{t}$$ is 1 is the standard normal distribution function $$\Phi$$ of the independent tickers $$x_{t}$$ (plus a constant) times the coefficients beta:

$$
p_{t} = \Phi(x'_{t} \cdot \beta)
$$

The coefficients maximize the log-likelihood of the observed outcomes:

$$
\hat{\beta} = \operatorname*{arg\,max}\left(\sum \left(y_{t} \cdot \ln\left(p_{t}\right) + (1 - y_{t}) \cdot \ln\left(1 - p_{t}\right)\right)\right)
$$

McFadden's Pseudo $$R^{2}$$ compares the log-likelihood of the fit, $$\ln\left(L(\hat{\beta})\right)$$, with that of a model with a constant only, $$\ln\left(L_{0}\right)$$:

$$
\text{Pseudo R}^{2} = 1 - \frac{\ln\left(L(\hat{\beta})\right)}{\ln\left(L_{0}\right)}
$$

A positive coefficient means a higher probability of a positive return, but its size is a shift of the latent normal variable, not a change in the log-odds, $$\ln\left(\frac{p}{1 - p}\right)$$ for a probability p, that a Logit coefficient measures. A p-value below the chosen significance level (such as 0.05) means the coefficient differs from zero. The logistic and the standard normal distribution functions have a similar shape, so the Probit and Logit Model give similar fitted probabilities and their coefficients differ mainly in scale (the logistic distribution has a standard deviation of $$\frac{\pi}{\sqrt{3}}$$, about 1.8). The Probit Model underlies two-step estimators such as the selection correction of Heckman (1979).

**Also known as:**

- Logit Model: logistic regression, logit regression, binary response model
- Probit Model: probit regression, binary response model

**References:**

- paper | Logit Model: Berkson, J. (1944). "Application of the Logistic Function to Bio-Assay." Journal of the American Statistical Association, 39(227), 357-365.
- paper | Probit Model: Bliss, C.I. (1934). "The Method of Probits." Science, 79(2037), 38-39.
- paper | Probit Model: Heckman, J.J. (1979). "Sample Selection Bias as a Specification Error." Econometrica, 47(1), 153-161.

**Args:**

- <u>dependent_ticker (str &#124; None, optional):</u> The dependent asset (whose
up/down direction is predicted). Defaults to None, meaning the Toolkit
instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The independent
(predictor) asset(s). Defaults to None, meaning every other ticker in
the Toolkit instance besides `dependent_ticker`.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default independent ticker(s) (has no effect when independent_tickers is given
explicitly). Defaults to False.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to derive returns from. Defaults to
"Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept. Defaults to True.
- <u>method (str, optional):</u> The link function. Options are: "logit" (Logit Model, the logistic
function), "probit" (Probit Model, the standard normal distribution function). Defaults to
"logit".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A coefficient table (Coefficient, Standard Error, z-Statistic, P-Value),
indexed by regressor name.

**Notes:**

- The dependent variable is derived as `1` if the dependent ticker's return in the given
period is positive, `0` otherwise -- this method predicts the *direction*, not the
magnitude, of the dependent asset's return.
- The return $$r_{t}$$ is the `column` (Return by default) of `dependent_ticker` and $$x_{t}$$ the `column` of
`independent_tickers`, plus a constant when `add_constant` is True. The coefficients are solved by
Newton-Raphson (statsmodels Logit and Probit).
- Requires statsmodels (`pip install financetoolkit[econometrics]`).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

# AAPL (the first ticker) is dependent; the Benchmark is independent
toolkit.econometrics.get_binary_choice_regression(include_benchmark=True)
```

Which returns:

|           |   Coefficient |   Standard Error |   z-Statistic |   P-Value |
|:----------|--------------:|-----------------:|--------------:|----------:|
| Intercept |       -0.0273 |           0.15   |       -0.1819 |    0.8556 |
| Benchmark |      164.812  |          25.4105 |        6.486  |    0      |

---

## get_quantile_regression
Fit a Quantile Regression: how a quantile of the dependent ticker, such as its worst 5% of returns, depends on the independent tickers.

Quantile Regression (Koenker and Bassett, 1978) estimates how a chosen quantile of the dependent series, such as its worst 5% of returns, depends on the independent series, where ordinary least squares estimates how its average (conditional mean) does. It minimises an asymmetric ("pinball") loss that is smallest at the conditional tau-quantile.

At the median (a quantile of 0.5) this is the median regression, which is far less sensitive to outliers than OLS. Fitting at several quantiles (for example 0.05, 0.5 and 0.95) shows how the whole distribution of returns responds to the independent tickers, for example whether an asset's sensitivity to the market is larger in sell-offs (low quantiles) than in normal periods, which is directly relevant for downside risk.

The formula for the Quantile Regression is as follows:

$$
\hat{\beta}_{\tau} = \operatorname*{arg\,min}\left(\sum_{t=1}^{n} \left(\tau \cdot \max\left(u_{t}, 0\right) + (1 - \tau) \cdot \max\left(-u_{t}, 0\right)\right)\right)
$$

$$
u_{t} = y_{t} - x'_{t} \cdot \beta
$$

Where $$\tau$$ is the quantile, $$y_{t}$$ the dependent series, $$x_{t}$$ the independent series plus a constant (when a constant is added), $$\beta$$ the coefficients and $$u_{t}$$ the residuals over n observations.

Comparing the coefficients at a low quantile with those at the median, or with the OLS betas, shows whether the sensitivity to the market rises in sell-offs. Read the significance of a coefficient from its standard error: one more than about two standard errors from zero is significant at the 5% level.

**Also known as:** QR.

**References:**

- paper | Koenker, R., & Bassett, G. (1978). "Regression Quantiles." Econometrica, 46(1), 33-50.

**Args:**

- <u>dependent_ticker (str &#124; None, optional):</u> The dependent (predicted) asset.
Defaults to None, meaning the Toolkit instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The independent
(predictor) asset(s). Defaults to None, meaning every other ticker in
the Toolkit instance besides `dependent_ticker`.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default independent ticker(s) (has no effect when independent_tickers is given
explicitly). Defaults to False.
- <u>tau (float, optional):</u> The quantile to fit, in (0, 1). Defaults to 0.5 (the median).
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept. Defaults to True.
- <u>n_bootstrap (int, optional):</u> The number of bootstrap resamples used for coefficient
standard errors, overriding `statsmodels`' default analytic (kernel density-based)
standard errors. Defaults to 0 (use the analytic standard errors).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A coefficient table (Coefficient, Standard Error), indexed by regressor name.

**Notes:**

- Requires statsmodels (`pip install financetoolkit[econometrics]`).
- $$\tau$$ is 0.5 by default, y is the dependent ticker's column (Return by default) and X the independent tickers'
column.
- The standard errors come from statsmodels' kernel sandwich estimator (Epanechnikov kernel, Hall-Sheather
bandwidth), or, with bootstrap replicates, are the standard deviation (with $$n - 1$$ in the denominator) of
$$\hat{\beta}_{\tau}$$ over the B resampled-pairs fits.
- Related measures: `get_ols`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["BAC", "KRE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# BAC (the first ticker) is dependent; KRE and the Benchmark are independent.
# tau=0.05 describes how the worst 5% of days respond.
toolkit.econometrics.get_quantile_regression(include_benchmark=True, tau=0.05)
```

Which returns:

|           |   Coefficient |   Standard Error |
|:----------|--------------:|-----------------:|
| Intercept |       -0.0146 |           0.0006 |
| KRE       |        0.5291 |           0.0485 |
| Benchmark |        0.3949 |           0.1133 |

---

## get_fama_macbeth_regression
Fit a Fama-MacBeth (1973) two-pass cross-sectional regression: the risk premium of every factor ticker, and whether it is priced across the asset tickers.

The Fama-MacBeth (1973) regression estimates the risk premium of a factor: how much investors are paid per unit of exposure to it, and whether it is priced across a cross-section of test assets. It runs in two passes. The time-series pass regresses each asset's returns on the factors to estimate its factor loadings (betas). The cross-sectional pass then regresses every period's returns of all assets on those betas, which gives one estimate of each factor's risk premium per period.

The risk premium is the average of the per-period estimates, and its standard error comes from how much those estimates vary over time, which accounts for correlation between the assets' residuals without having to model it.

The formula for the Fama-MacBeth regression is as follows:

$$
R_{i,t} = \alpha_{i} + \beta'_{i} \cdot F_{t} + e_{i,t}
$$

$$
R_{i,t} = \gamma_{0,t} + \gamma'_{t} \cdot \beta_{i} + u_{i,t}
$$

$$
\hat{\gamma} = \operatorname{mean}\left(\gamma_{t}\right)
$$

$$
\text{SE}(\hat{\gamma}) = \frac{\operatorname{std}\left(\gamma_{t}\right)}{\sqrt{T}}
$$

$$
t = \frac{\hat{\gamma}}{\text{SE}(\hat{\gamma})}
$$

Where $$R_{i,t}$$ is the return of asset i in period t and $$F_{t}$$ the factors. The first pass runs for each asset i over the full sample, the second for each period t ($$\gamma_{0,t}$$ only when a constant is added). The risk premium $$\hat{\gamma}$$ and its standard error (with $$n - 1$$ in the denominator) are taken over the T periods, with p-values from a Student-t distribution with $$T - 1$$ degrees of freedom.

A significant positive premium means investors are compensated for exposure to the factor. The returns are not in excess of the risk-free rate, so the intercept is the return of a zero-beta asset, which should be close to the risk-free rate if the factors price the assets. The first-pass betas are estimates, which makes the second-pass standard errors too small; the Shanken (1992) correction, not applied here, widens them.

**Also known as:** two-pass regression, Fama-MacBeth procedure.

**References:**

- paper | Fama, E.F. & MacBeth, J.D. (1973). "Risk, Return, and Equilibrium: Empirical Tests." Journal of Political Economy, 81(3), 607-636.
- paper | Shanken, J. (1992). "On the Estimation of Beta-Pricing Models." Review of Financial Studies, 5(1), 1-33.
- paper | Cochrane, J.H. (2005). "Asset Pricing." Princeton University Press, Chapter 12.

**Args:**

- <u>factor_tickers (str &#124; list[str] &#124; None, optional):</u> The ticker(s) whose
returns are used as the risk factor(s) (e.g. "Benchmark" for a
single-factor/CAPM-style test). Defaults to None, meaning `["Benchmark"]`.
- <u>asset_tickers (str &#124; list[str] &#124; None, optional):</u> The ticker(s) forming the
cross-section of test assets. Defaults to None, meaning every Toolkit
ticker (including "Benchmark") not already used as a factor.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept in the
second-pass cross-sectional regression. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A coefficient table (Risk Premium, Standard Error, t-Statistic,
P-Value), indexed by factor name (plus "Intercept" if present).

**Notes:**

- The cross-sectional second pass needs strictly more assets than factors
(plus an intercept, when a constant is added) to be identified -- with only a
couple of Toolkit tickers loaded, either leave out the constant or (better)
construct the Toolkit with many tickers, since Fama-MacBeth is fundamentally a
many-asset cross-sectional technique, not a limitation of this method's implementation.
- The asset tickers are the cross-section of test assets and the factor tickers the risk factors, with R the
asset tickers' column (Return by default) and F the factor tickers' column (the Benchmark by default).
- The first pass uses a single full-sample set of betas (the textbook variant), not the original
rolling-window betas.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JPM", "XOM", "JNJ", "PG", "KO", "WMT", "CAT", "NEE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# The Benchmark (the default factor) is the single risk factor and the ten
# stocks are the test assets.
toolkit.econometrics.get_fama_macbeth_regression(period="monthly")
```

Which returns:

|           |   Risk Premium |   Standard Error |   t-Statistic |   P-Value |
|:----------|---------------:|-----------------:|--------------:|----------:|
| Intercept |         0.0066 |           0.0058 |        1.1514 |    0.2543 |
| Benchmark |         0.0101 |           0.008  |        1.2661 |    0.2105 |

---

## get_fixed_effects
Fit a Fixed Effects ("within") estimator: how a panel of dependent tickers moves with a regressor within every ticker, after removing what is specific to each ticker or date.

The Fixed Effects ("within") estimator fits a regression on a panel: many entities, such as every stock in the Toolkit, observed over time. It removes any purely entity-specific, time-invariant characteristic, such as a stock's typical risk premium, by demeaning every variable by its entity's mean before estimating the coefficients. What remains is how each entity moves with the regressor within its own history. Two-way fixed effects also remove what is specific to each date.

The regressor is either a common factor applied identically to every entity at each date, such as a market benchmark, mirroring a Fama-French-style factor regression, or a regressor per entity: each entity's own value of a different historical data column, such as whether the volume explains the return across the panel.

The formula for the Fixed Effects estimator is as follows:

$$
Y_{i,t} = y_{i,t} - \bar{y}_{i}
$$

$$
X_{i,t} = x_{i,t} - \bar{x}_{i}
$$

$$
\hat{\beta}_{\text{FE}} = (X' \cdot X)^{-1} \cdot X' \cdot Y
$$

$$
\alpha_{i} = \bar{y}_{i} - \bar{x}_{i}' \cdot \hat{\beta}_{\text{FE}}
$$

$$
\lambda_{t} = \operatorname{mean}\left(y_{i,t} - x'_{i,t} \cdot \hat{\beta}_{\text{FE}}\right)
$$

Where $$y_{i,t}$$ and $$x_{i,t}$$ are the dependent series and the regressor of entity i on date t, and $$\bar{y}_{i}$$ and $$\bar{x}_{i}$$ their means over the dates of entity i (entity effects); time effects also remove each date's mean. The estimate has no separate constant. $$\alpha_{i}$$ is the Entity Effect and $$\lambda_{t}$$ the Time Effect, the mean over the entities of date t. Without a regressor given, the common factor is the Benchmark's column, so the slope is a beta shared by every ticker of the panel.

$$\hat{\beta}_{\text{FE}}$$ is identified only by how each ticker moves around its own average, so it answers a within-ticker question (when this ticker's volume is above its usual level, is its return higher too?) rather than a cross-sectional one (do tickers with a high volume earn more?). The Entity Effects are each ticker's average level once the regressor is accounted for; with returns as the dependent series they read as the average return per period that the regressor does not explain, much like the alpha of a regression of one ticker. Mundlak (1978) showed that the Fixed Effects estimate is what Random Effects gives once the entity means of the regressors are added as controls. Fixed Effects therefore stays consistent when the entity effects are related to the regressor, which Random Effects does not, at the price of a larger standard error; the Hausman test weighs the two.

The demeaning has its costs. Anything constant within a ticker, such as its sector, country or listing, is absorbed by the entity effects and cannot be estimated, and a regressor that hardly varies within the tickers leaves the slope resting on little variation, with a wide standard error. The standard errors are the unadjusted ones, which treat every observation as independent. Tickers observed on the same dates share the same news, so their errors are correlated across the panel, and a ticker's errors can be correlated over time; Petersen (2009) shows that standard errors that ignore either correlation are biased downwards in finance panels, so the t-statistic tends to overstate the significance. Time effects absorb the part of that common news that hits every ticker alike.

**Also known as:** within estimator, FE, least squares dummy variable (LSDV) estimator.

**References:**

- paper | Mundlak, Y. (1978). "On the Pooling of Time Series and Cross Section Data." Econometrica, 46(1), 69-85.
- paper | Petersen, M.A. (2009). "Estimating Standard Errors in Finance Panel Data Sets: Comparing Approaches." The Review of Financial Studies, 22(1), 435-480.
- paper | Wooldridge, J.M. (2010). "Econometric Analysis of Cross Section and Panel Data." MIT Press, 2nd edition, chapter 10.
- library | Referenced against linearmodels' [PanelOLS](https://bashtage.github.io/linearmodels/panel/panel/linearmodels.panel.model.PanelOLS.html){:target="_blank"}

**Args:**

- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The factor
ticker(s), whose `column` values are broadcast identically to every
entity at each date. Mutually exclusive with `independent_column`. Defaults to None,
which uses the Benchmark unless `independent_column` is given.
- <u>independent_column (str &#124; None, optional):</u> A different historical data
column, taken per-entity from each of `dependent_tickers`' own data, to
use as the regressor. Mutually exclusive with `independent_tickers`. Defaults to None.
- <u>dependent_tickers (str &#124; list[str] &#124; None, optional):</u> The panel of
entity tickers to explain. Defaults to None, meaning every ticker in
the `Toolkit` instance (other than `independent_tickers`, if given).
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly,
quarterly, or yearly). Defaults to "daily".
- <u>column (str, optional):</u> The dependent variable's historical data
column. Defaults to "Return".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
entities. Defaults to False.
- <u>entity_effects (bool, optional):</u> Whether to control for time-invariant
entity-specific characteristics. Defaults to True.
- <u>time_effects (bool, optional):</u> Whether to control for entity-invariant,
time-specific shocks. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A coefficient table (Coefficient, Standard Error,
t-Statistic, P-Value) for the regressor(s), indexed by name, with the
recovered entity (and/or time) fixed-effect intercepts appended as
additional rows (only the Coefficient column is populated for those).

**Raises:**

ValueError: If both `independent_tickers` and `independent_column` are
given, or (see `panel_data_model.
get_fixed_effects`) if there are not enough observations for the
requested fixed effects, or the fixed effects absorb the regressor: the
common factor of `independent_tickers` is identical for every entity at
each date, so it cannot be combined with `time_effects=True`.

**Notes:**

- Requires linearmodels (`pip install financetoolkit[econometrics]`).
- $$y_{i,t}$$ is each dependent ticker's column (Return by default). The common factor is given with
`independent_tickers` and the per-entity regressor with `independent_column`; exactly one of the two is
provided. Entity effects are on and time effects off by default.
- The model is fitted with linearmodels' PanelOLS with the unadjusted covariance. The model function
`panel_data_model.get_fixed_effects` explains the formula and its references in more depth.
- Related measures: `get_random_effects`, `get_hausman_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "CVX", "SHEL", "BP", "TTE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_fixed_effects(independent_tickers="Benchmark")
```

Which returns:

|                     |   Coefficient |   Standard Error |   t-Statistic |   P-Value |
|:--------------------|--------------:|-----------------:|--------------:|----------:|
| Benchmark           |        0.5798 |           0.0183 |       31.6869 |         0 |
| Entity Effect: BP   |        0.0004 |                  |               |           |
| Entity Effect: CVX  |        0.0004 |                  |               |           |
| Entity Effect: SHEL |        0.0005 |                  |               |           |
| Entity Effect: TTE  |        0.0004 |                  |               |           |
| Entity Effect: XOM  |        0.0008 |                  |               |           |

---

## get_random_effects
Fit a Random Effects estimator: how a panel of dependent tickers moves with a regressor when every ticker's own effect is random and unrelated to it, by Swamy-Arora feasible Generalized Least Squares.

The Random Effects estimator fits a regression on a panel of entities observed over time, treating every entity's own effect as random and unrelated to the regressor. Unlike Fixed Effects, it keeps and estimates a single, population-average intercept rather than one intercept per entity. It is more efficient than Fixed Effects if the entity effects are indeed uncorrelated with the regressors. The Swamy-Arora feasible Generalized Least Squares estimator only partly demeans every variable, by a share $$\theta_{i}$$ that grows with the variance of the entity effects.

The formula for the Random Effects estimator is as follows:

$$
\theta_{i} = 1 - \sqrt{\frac{\sigma_{\epsilon}^{2}}{\sigma_{\epsilon}^{2} + T_{i} \cdot \sigma_{u}^{2}}}
$$

$$
Y_{i,t} = y_{i,t} - \theta_{i} \cdot \bar{y}_{i}
$$

$$
X_{i,t} = x_{i,t} - \theta_{i} \cdot \bar{x}_{i}
$$

$$
\text{Constant}_{i} = 1 - \theta_{i}
$$

$$
\hat{\beta}_{\text{RE}} = (X' \cdot X)^{-1} \cdot X' \cdot Y
$$

Where $$\sigma_{\epsilon}^{2}$$ and $$\sigma_{u}^{2}$$ are the Swamy-Arora estimates of the idiosyncratic and the entity variance components, $$y_{i,t}$$ and $$x_{i,t}$$ the dependent series and the regressor of entity i on date t, and $$\bar{y}_{i}$$ and $$\bar{x}_{i}$$ their means over its $$T_{i}$$ dates. The constant column becomes $$\text{Constant}_{i}$$, and $$\hat{\beta}_{\text{RE}}$$ is the OLS fit on the quasi-demeaned data.

With $$\theta_{i}$$ close to 0 the estimate approaches pooled OLS, with $$\theta_{i}$$ close to 1 the Fixed Effects estimate. Random Effects uses both the variation within each ticker over time and the variation between the tickers' averages, which is where its smaller standard errors come from. The Intercept is the average level of the dependent series across the panel once the regressor is accounted for; with returns, the average return per period that the regressor does not explain.

Everything rests on the entity effects being unrelated to the regressors. When a ticker's own effect moves with the regressor (tickers with a high volume also being those with a high average return, say), the between variation mixes that link into the slope and Random Effects is inconsistent, while Fixed Effects, which uses only the within variation, is not (Mundlak, 1978). The Hausman test checks exactly this assumption. The variance of the entity effects is estimated from the spread of the tickers' averages, so a panel of a handful of tickers gives an imprecise $$\sigma_{u}^{2}$$. When the estimate comes out negative it is set to zero, $$\theta_{i}$$ becomes 0 and the result is pooled OLS. A common factor on a common calendar has the same average for every ticker and gives the between step nothing to work with, which is why a regressor per ticker suits this estimator better. The standard errors are the unadjusted ones and treat every observation as independent; returns of tickers on the same dates share news, which makes such standard errors too small in finance panels (Petersen, 2009).

**Also known as:** RE, GLS panel estimator, Swamy-Arora estimator.

**References:**

- paper | Mundlak, Y. (1978). "On the Pooling of Time Series and Cross Section Data." Econometrica, 46(1), 69-85.
- paper | Petersen, M.A. (2009). "Estimating Standard Errors in Finance Panel Data Sets: Comparing Approaches." The Review of Financial Studies, 22(1), 435-480.
- paper | Swamy, P.A.V.B. and Arora, S.S. (1972). "The Exact Finite Sample Properties of the Estimators of Coefficients in the Error Components Regression Models." Econometrica, 40(2), 261-275.
- paper | Wooldridge, J.M. (2010). "Econometric Analysis of Cross Section and Panel Data." MIT Press, 2nd edition, chapter 10.
- library | Referenced against linearmodels' [RandomEffects](https://bashtage.github.io/linearmodels/panel/panel/linearmodels.panel.model.RandomEffects.html){:target="_blank"}

**Args:**

- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The factor
ticker(s), whose `column` values are broadcast identically to every
entity at each date. Mutually exclusive with `independent_column`, one of the two is required. Defaults to None.
Since this `Toolkit` instance's historical data is aligned onto a
common calendar across tickers, a broadcast factor's entity mean is
identical for every entity, leaving no between-entity variation to
identify Random Effects' between-regression step -- prefer
`independent_column` here unless `dependent_tickers` genuinely differ
in their date coverage (e.g. different listing histories).
- <u>independent_column (str &#124; None, optional):</u> A different historical data
column, taken per-entity from each of `dependent_tickers`' own data, to
use as the regressor. Mutually exclusive with `independent_tickers`, one of the two is required. Defaults to None.
- <u>dependent_tickers (str &#124; list[str] &#124; None, optional):</u> The panel of
entity tickers to explain. Defaults to None, meaning every ticker in
the `Toolkit` instance (other than `independent_tickers`, if given).
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly,
quarterly, or yearly). Defaults to "daily".
- <u>column (str, optional):</u> The dependent variable's historical data
column. Defaults to "Return".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
entities. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A coefficient table (Coefficient, Standard Error,
t-Statistic, P-Value), indexed by regressor name plus "Intercept".

**Raises:**

ValueError: If both or neither of `independent_tickers`/
`independent_column` are given, or (see `panel_data_model.
get_random_effects`) if there are not enough entities or observations
to estimate the model.

**Notes:**

- Requires linearmodels (`pip install financetoolkit[econometrics]`).
- $$y_{i,t}$$ is each dependent ticker's column (Return by default), and the panel is shaped from the dependent
tickers and `independent_tickers` or `independent_column` as in `get_fixed_effects`.
- The model is fitted with linearmodels' RandomEffects. The model function `panel_data_model.get_random_effects`
explains the formula, its references and how it compares to Fixed Effects in more depth.
- Related measures: `get_fixed_effects`, `get_hausman_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["JPM", "BAC", "C", "WFC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_random_effects(independent_tickers="Benchmark")
```

Which returns:

|           |   Coefficient |   Standard Error |   t-Statistic |   P-Value |
|:----------|--------------:|-----------------:|--------------:|----------:|
| Intercept |        0.0003 |           0.0002 |        1.7193 |    0.0856 |
| Benchmark |        0.9788 |           0.0183 |       53.4928 |    0      |

---

## get_hausman_test
Calculate the Hausman specification test: whether the Fixed Effects and Random Effects fits of a panel of dependent tickers differ by more than chance, so that Random Effects is inconsistent.

The Hausman specification test asks whether the Fixed Effects and Random Effects fits of a panel differ by more than chance: the null hypothesis is that the entity effects are uncorrelated with the regressors, so both estimators are consistent and Random Effects is the efficient one, the alternative that they are correlated, so Random Effects is inconsistent while Fixed Effects remains consistent. It decides which of the two estimators to use.

The formula for the Hausman test is as follows:

$$
H = D' \cdot \left(\operatorname{var}\left(\hat{\beta}_{\text{FE}}\right) - \operatorname{var}\left(\hat{\beta}_{\text{RE}}\right)\right)^{-1} \cdot D
$$

$$
D = \hat{\beta}_{\text{FE}} - \hat{\beta}_{\text{RE}}
$$

$$
V_{\text{FE},\text{efficient}} = \frac{\operatorname{var}\left(\hat{\beta}_{\text{FE}}\right) \cdot s_{\text{RE}}^{2}}{s_{\text{FE}}^{2}}
$$

$$
V_{\text{RE},\text{consistent}} = \frac{\operatorname{var}\left(\hat{\beta}_{\text{RE}}\right) \cdot s_{\text{FE}}^{2}}{s_{\text{RE}}^{2}}
$$

Where $$\hat{\beta}_{\text{FE}}$$ and $$\hat{\beta}_{\text{RE}}$$ are the Fixed Effects (with entity effects only) and Random Effects estimates of the k slope coefficients the two models share, var their covariances and $$s_{\text{FE}}^{2}$$ and $$s_{\text{RE}}^{2}$$ their disturbance variances (a pseudo-inverse is used when the difference is singular). With the efficient variance, $$\operatorname{var}\left(\hat{\beta}_{\text{FE}}\right)$$ is replaced by $$V_{\text{FE},\text{efficient}}$$, and with the consistent variance $$\operatorname{var}\left(\hat{\beta}_{\text{RE}}\right)$$ by $$V_{\text{RE},\text{consistent}}$$, so both rest on one disturbance variance (Stata's sigmamore and sigmaless). H is chi-squared with k degrees of freedom.

Random Effects is rejected when the p-value is below 0.05. A negative H means that the difference of the variances is not positive definite in the sample: the P-Value and the preference are then NaN, and the efficient or consistent variance gives a statistic.

The idea of Hausman (1978) is general: when one estimator is consistent under both the null and the alternative and another is consistent and efficient only under the null, their difference is close to zero under the null, and its variance is simply the difference of the two variances. A large H therefore means the two slopes disagree by more than their sampling error allows. Mundlak (1978) gives the reason they disagree: Random Effects mixes the variation between the tickers' averages into the slope, and when the entity effects are correlated with the regressor that between variation is contaminated, while the within variation that Fixed Effects uses is not.

A rejection says that Random Effects is inconsistent and the Fixed Effects slope is the one to read. A non-rejection does not prove the entity effects are unrelated to the regressor: it only says the data cannot tell the two slopes apart, which is also what happens when both are estimated imprecisely, so a short or narrow panel rarely rejects. The test inherits the assumptions of both fits, among them errors that are independent across tickers and dates; returns of tickers on the same dates share news, and the unadjusted variances then understate the uncertainty of both slopes (Petersen, 2009). A small difference of the variances can also make H very large or negative from noise alone, which is why the efficient and the consistent variance, both resting on one disturbance variance, exist. A common factor on a common calendar gives Random Effects no variation between the tickers, so a regressor per ticker gives the more meaningful test.

**Also known as:** fixed versus random effects test.

**References:**

- paper | Hausman, J.A. (1978). "Specification Tests in Econometrics." Econometrica, 46(6), 1251-1271.
- paper | Mundlak, Y. (1978). "On the Pooling of Time Series and Cross Section Data." Econometrica, 46(1), 69-85.
- paper | Petersen, M.A. (2009). "Estimating Standard Errors in Finance Panel Data Sets: Comparing Approaches." The Review of Financial Studies, 22(1), 435-480.
- library | Referenced against linearmodels' [PanelOLS](https://bashtage.github.io/linearmodels/panel/panel/linearmodels.panel.model.PanelOLS.html){:target="_blank"}
- library | Referenced against linearmodels' [RandomEffects](https://bashtage.github.io/linearmodels/panel/panel/linearmodels.panel.model.RandomEffects.html){:target="_blank"}

**Args:**

- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The factor
ticker(s), whose `column` values are broadcast identically to every
entity at each date. Mutually exclusive with `independent_column`, one of the two is required. Defaults to None.
- <u>independent_column (str &#124; None, optional):</u> A different historical data
column, taken per-entity from each of `dependent_tickers`' own data, to
use as the regressor. Mutually exclusive with `independent_tickers`, one of the two is required. Defaults to None.
- <u>dependent_tickers (str &#124; list[str] &#124; None, optional):</u> The panel of
entity tickers to explain. Defaults to None, meaning every ticker in
the `Toolkit` instance (other than `independent_tickers`, if given).
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly,
quarterly, or yearly). Defaults to "daily".
- <u>column (str, optional):</u> The dependent variable's historical data
column. Defaults to "Return".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
entities. Defaults to False.
- <u>variance (str, optional):</u> The variances compared. Options are: "separate" (each
model's own), "efficient" (both based on the residual variance of Random Effects),
"consistent" (both based on the residual variance of Fixed Effects). Defaults to
"separate".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the
results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The Hausman statistic, its degrees of freedom, its p-value,
and whether Fixed Effects is preferred over Random Effects at the 5%
level (NaN with the P-Value when the statistic is negative).

**Raises:**

ValueError: If both or neither of `independent_tickers`/
`independent_column` are given, or (see `panel_data_model.
get_hausman_test`) if there are not enough observations or entities to
fit either model, or the two estimators share no common regressors to
compare.

**Notes:**

- Requires linearmodels (`pip install financetoolkit[econometrics]`).
- $$\hat{\beta}_{\text{FE}}$$ comes from `get_fixed_effects` with entity effects only and $$\hat{\beta}_{\text{RE}}$$ from
`get_random_effects`, with the panel shaped by `independent_tickers` or `independent_column` as there;
`independent_column` is generally the more reliable choice for this test.
- The model function `panel_data_model.get_hausman_test` explains the formula and its references in more depth.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "AMZN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_hausman_test(independent_column="Volume", period="weekly")
```

Which returns:

|                           |   Value |
|:--------------------------|--------:|
| Hausman Statistic         |  0.5866 |
| Degrees of Freedom        |  1      |
| P-Value                   |  0.4438 |
| Prefer Fixed Effects (5%) |  0      |

---

## get_level_significance
Calculate how unusual the latest value of every series is: its percentile in the series' own history and the last dates the series was at least as high ("the highest since") and at least as low ("the lowest since"), next to its change since the first observation and the highest and lowest values of the range with their dates and the change from them.

The significance of a level is how unusual the latest value of a series is against its own history: its percentile among the earlier values, the last date the series was at least as high ("the highest since") or at least as low ("the lowest since"), and how far it has come from the start, the peak and the trough of the range. It suits rates and macroeconomic series, where the level can matter more than any single move: a 10-year yield of 5.13% is "the highest since May 2002" when no month since then was as high, and an unemployment rate can be the lowest in decades without any single large move.

The formula for the level significance is as follows:

$$
\text{Percentile} = \frac{N_{\text{below}} + 0.5 \cdot N_{\text{equal}}}{N}
$$

$$
\text{Change Since Start} = \frac{x(T) - x(0)}{\left\lvert x(0)\right\rvert}
$$

$$
\text{Annualised Change} = \left(\frac{x(T)}{x(0)}\right)^{\frac{1}{\text{Years}}} - 1
$$

$$
\text{Largest Drawdown} = \min\left(\frac{x_{t} - \text{Peak}_{t}}{\left\lvert \text{Peak}_{t}\right\rvert}\right)
$$

Where $$x(T)$$ is the latest value of a series, $$x(0)$$ its first observation and s runs over its earlier observations. N is the number of earlier observations s < T, and $$N_{\text{below}}$$, $$N_{\text{equal}}$$ and $$N_{\text{above}}$$ are those below, equal to and above $$x(T)$$. The Rank is $$1 + N_{\text{above}}$$, so it is 1 for the highest of the history. The Change From Highest and the Change From Lowest are the Change Since Start with $$\max\left(x\right)$$ and $$\min\left(x\right)$$ in place of $$x(0)$$, and the Multiple Since Start is $$\frac{x(T)}{x(0)}$$. Years are the years between the first and the latest date, $$\text{Peak}_{t}$$ is the highest value up to t ($$s \leq t$$) and the Largest Drawdown is the lowest over every t. The dates and counts are defined as follows:

$$
\text{Highest Since:}\;\; \text{the last date}\; s < T \;\text{with} \;x(s) \geq x(T)
$$

$$
\text{Lowest Since:}\;\; \text{the last date}\; s < T \;\text{with} \;x(s) \leq x(T)
$$

$$
\text{Recovery Date:}\;\; \text{the first date after the trough with}\; x \geq \text{the peak before it}
$$

- First Above Level: the first date s with x(s) > level.

- Above Level Since: the first date of the run above the level the latest value is in.

- Last Above Level: the last date s < T with x(s) > level.

$$
\text{Last At Or Below Level:}\;\; \text{the last date}\; s < T \;\text{with} \;x(s) \leq \text{level}
$$

$$
\text{Observations Above Level:}\;\; \text{the number of}\; s \leq T \;\text{with} \;x(s) > \text{level}
$$

$$
\text{Observations At Or Below Level:}\;\; \text{the number of}\; s \leq T \;\text{with} \;x(s) \leq \text{level}
$$

An earlier value equal to the latest one counts as half (the percentile rank), so a policy rate that has not changed for years sits in the middle of its own ties. Highest Since is NaN when no earlier value was as high, which makes the latest value the highest of the history; Lowest Since likewise.

The Change Since Start is the change between the first and the latest observation in the range, so the start and end date choose the two dates to compare (housing starts from January 2021 to their latest month, in monthly data). The Highest and Lowest are the peak and trough of the range, the latest value included, with the first dates they were reached, so the start date works as the anchor of an event window: the rise from the start to the peak, the date of the peak and the fall from it to the latest value.

**Also known as:** historical percentile, highest since, lowest since.

**References:**

- library | Referenced against scipy's [percentileofscore](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.percentileofscore.html){:target="_blank"} (kind="mean")

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly); the weekly to yearly periods take the last value of each period. Defaults to
None, which is "daily": the series at the dates they are observed, so a monthly
series is compared month by month.
- <u>column (str, optional):</u> The historical data column to measure. Defaults to "Close", the
traded close of the tickers and the series themselves with data=.
- <u>spread_over (str &#124; None, optional):</u> The name of a series to subtract from every
other series, so the spreads over it are measured instead (named "<series> -
<spread_over>"), e.g. producer price inflation over consumer price inflation.
The spread exists on the dates both series have, so with period="daily" a weekly
series minus a daily one is measured on the weekly dates. Defaults to None, which
measures the series themselves.
- <u>ratio (bool, optional):</u> Whether to divide every other series by the spread_over
series instead of subtracting it (named "<series> / <spread_over>"), e.g.
exports over GDP or one country's yield over another's. Defaults to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
- <u>level (float &#124; None, optional):</u> A level to compare every series with, such as an
earlier peak, which adds the Level, the First Above Level (the first date the
series exceeded it), Above Level Since (the date it has been above it since
without a break, empty when the latest value is not above it), the Last Above
Level and Last At Or Below Level (the last date before the latest observation
on either side of it, empty when there is none) and the Observations Above
Level and Observations At Or Below Level (how many observations of the range,
the latest included, are on either side of it: "6 weeks at or below 203,000
between 1970 and 2020"). Defaults to None, which leaves them out.
- <u>bins (list[float] &#124; str &#124; None, optional):</u> The edges of ranges to count the
observations in, a list or comma-separated text such as "0,0.5,1", which adds
the Observations At Or Below 0, Above 0 To 0.5, Above 0.5 To 1 and Above 1: the
distribution of the series over the ranges, the latest observation included, so
the counts add up to the Observations. A value at an edge counts in the range
below it. Defaults to None, which leaves them out.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per series the Start Date, Start Value and number of Observations of its
history, the Latest Date and Latest Value, the Change Since Start (decimal), the
Multiple Since Start and Annualised Change (decimal, the compound annual rate, NaN
unless both values are positive), the Percentile (decimal), the Rank (1 for the
highest of the history: "the 3rd highest since" the Start Date), the Highest Since and
Lowest Since dates, the Highest and Lowest with their Highest Date and Lowest Date
and the Change From Highest and Change From Lowest (decimals), and the Largest
Drawdown (decimal) with its Drawdown Peak Date (the last date at the peak before the
trough), Drawdown Trough Date and Recovery Date (NaN while it has not recovered),
and with a level the Level, First Above
Level, Above Level Since, Last Above Level, Last At Or Below Level, Observations
Above Level and Observations At Or Below Level, and with bins the observations per
range between them. The dates are text: the dates of the observations, e.g.
2002-05-31 for a monthly series, or the periods, e.g. 2002-05 with period="monthly".

**Notes:**

- The answer depends on the history it is measured against: the history starts at the start
date of the data, so "the highest since" can at most reach back to that date, and a
later start date gives a higher percentile for a value near the top. Choose a start date
far enough back, and read the Start Date column to see where each history begins.
- Each series uses its own history, so a series that starts later has a shorter one.
- The latest value is the last observation up to the end date, which can be older than the
end date for a series published with a lag; Latest Date says which it is.
- Through the Toolkit it measures the prices of the tickers ("the highest close since"); with
Econometrics(data=...) any series, such as the interest rates, inflation or unemployment of Economics and
the yield curves of FixedIncome.
- The changes are relative to the absolute first value, peak or trough, so a rise from a negative value is
positive, and they are NaN when that value is zero. When the Econometrics data takes differences as its
changes, every change, the Largest Drawdown included, is a difference in the unit of the series instead
(percentage points for a rate: a 10-year yield from 5.29% to 4.94% is -0.0035), and the Multiple Since Start
and Annualised Change are NaN.
- A value within 1e-9 times max(1, &#124;y&#124;) of a value y it is compared with (the level, the latest value or the
peak to recover) counts as equal to it, so an inflation rate that reaches the model as 3.7 / 100 =
0.037000000000000005 is at the level 0.037 and not above it.
- Related measures: `get_move_significance`, `get_window_change_by_year`, `get_streaks`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "GLD", "TLT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2005-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_level_significance().T
```

Which returns:

|                      | QQQ        | GLD        | TLT        |
|:---------------------|:-----------|:-----------|:-----------|
| Start Date           | 2005-01-03 | 2005-01-03 | 2005-01-03 |
| Start Value          | 39.5       | 43.02      | 88.74      |
| Observations         | 5283       | 5283       | 5283       |
| Latest Date          | 2025-12-31 | 2025-12-31 | 2025-12-31 |
| Latest Value         | 614.31     | 396.31     | 87.16      |
| Change Since Start   | 14.5522    | 8.2122     | -0.0178    |
| Multiple Since Start | 15.5522    | 9.2122     | 0.9822     |
| Annualised Change    | 0.1397     | 0.1116     | -0.0009    |
| Percentile           | 0.9945     | 0.9979     | 0.051      |
| Rank                 | 30         | 12         | 5013       |
| Highest Since        | 2025-12-30 | 2025-12-30 | 2025-12-30 |
| Lowest Since         | 2025-12-18 | 2025-12-16 | 2025-09-03 |
| Highest              | 635.77     | 416.74     | 171.57     |
| Highest Date         | 2025-10-29 | 2025-12-26 | 2020-08-04 |
| Change From Highest  | -0.0338    | -0.049     | -0.492     |
| Lowest               | 25.56      | 41.26      | 82.35      |
| Lowest Date          | 2008-11-20 | 2005-02-08 | 2007-06-12 |
| Change From Lowest   | 23.034     | 8.6052     | 0.0584     |
| Largest Drawdown     | -0.5355    | -0.4556    | -0.5176    |
| Drawdown Peak Date   | 2007-10-31 | 2011-08-22 | 2020-08-04 |
| Drawdown Trough Date | 2008-11-20 | 2015-12-17 | 2023-10-19 |
| Recovery Date        | 2011-01-03 | 2020-07-29 |            |

---

## get_move_significance
Calculate how unusual each move of every series is: the change in units of its trailing volatility and of its trailing Value at Risk, its percentile among the earlier moves and the date of the last move at least as large in the same direction ("the largest one-day rise since"), for a move of one period or of several ("the largest five-day fall since").

The significance of a move is how unusual a change of a series is for that series. A return only says how far a price moved, not whether that is a lot for the asset: a 3% day can be ordinary for a volatile stock and exceptional for a calm one. Dividing the change by the volatility of the changes before it (the "$$\sigma$$" of a move) makes moves comparable across series and across calm or turbulent markets, and dividing it by the trailing Value at Risk does the same against the size of a bad move. The percentile says how many earlier moves were smaller, and "largest since" gives the familiar headline ("the biggest one-day fall since March 2020"). Where the significance of a level asks how unusual a level is, this asks how unusual a change is.

The formula for the move significance is as follows:

$$
\text{Volatility Multiple}_{t} = \frac{\text{Change}_{t}}{\sigma_{t}}
$$

$$
\text{VaR Multiple}_{t} = \frac{\text{Change}_{t}}{\left\lvert \text{VaR}_{t}\right\rvert}
$$

$$
\text{Percentile}_{t} = \frac{N_{\text{smaller},t} + 0.5 \cdot N_{\text{equal},t}}{N_{t}}
$$

Where $$\text{Change}_{t}$$ is the change of the series in period t, $$\sigma_{t}$$ the sample standard deviation ($$n - 1$$ degrees of freedom) and $$\text{VaR}_{t}$$ the historic Value at Risk, the alpha quantile interpolated linearly, both of the w changes Change(t - w), ..., Change(t - 1). $$N_{t}$$ is the number of earlier changes $$s < t$$, and $$N_{\text{smaller},t}$$ and $$N_{\text{equal},t}$$ are those with an absolute change below and equal to $$\left\lvert \text{Change}_{t}\right\rvert$$. Largest $$\text{Since}_{t}$$ is the last $$s < t$$ with $$\text{Change}(s) \leq \text{Change}_{t}$$ when $$\text{Change}_{t} < 0$$, and with $$\text{Change}(s) \geq \text{Change}_{t}$$ when $$\text{Change}_{t} > 0$$.

Each measure only uses the changes before the period itself (no look-ahead), and Largest Since compares falls with falls and rises with rises, as a headline does. An earlier change of the same size counts as half in the percentile (the mid-rank), so a rate that is unchanged on most days puts an unchanged day in the middle of its ties. The VaR Multiple is NaN when the trailing $$\alpha$$ quantile is zero or positive, as there is no loss to scale the change by.

**Also known as:** $$sigma$$ move, standardized move.

**References:**

- library | Referenced against scipy's [percentileofscore](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.percentileofscore.html){:target="_blank"} (kind="mean")

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly
or yearly). Defaults to None, which is daily.
- <u>window (int &#124; None, optional):</u> The number of earlier changes the volatility is
measured over, which the percentile also needs at least. Defaults to None, which
uses a year of observations with a minimum of 20 (252 daily, 52 weekly and 20
monthly, quarterly or yearly changes). With `Econometrics(data=...)` and the
"daily" period, a year is counted in each series' own observations, from the
median spacing of its dates: 20 changes for a monthly or quarterly series and
52 for a weekly one.
- <u>alpha (float, optional):</u> The tail probability of the trailing historic Value at Risk
the VaR Multiple divides by (0.05 for the 95% VaR). Defaults to 0.05.
- <u>horizon (int, optional):</u> The number of periods a move spans: 5 with daily data measures
the change over the last five observations of each series on every date, against the
earlier five-day changes. The change follows the data's own definition (the
difference, percentage or log change of the levels, the total return over the
periods through the Toolkit). Defaults to 1, the change from one period to the next.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark of a Toolkit.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Return (the change), Volatility Multiple, VaR Multiple, Percentile and
Largest Since (the date as text, NaN when there is none) per series, with time as the
index and the measures and series as the column levels.

**Notes:**

- The history a move is compared with starts at the start of the data: the volatility,
the VaR and the percentile are NaN until `window` changes are available, and Largest
Since is NaN when no earlier move was as large, which makes the move the largest since
the start. Choose an early start date for a long history.
- Each series uses its own history and only the dates it has a value for, so a market
holiday is not a move of zero.
- The Change is the series' change as the Econometrics data defines it: a percentage change by default, or the
difference or the series itself. Through the Toolkit the changes are the returns of its tickers (total
returns from Adj Close, compounded within each period for a period other than daily), and of the benchmark
when it is included. With Econometrics(data=...) it measures any series, and when the data takes differences
as its changes a yield, rate or spread moves in points, so a rise of the 2-year Treasury yield from 4.56% to
4.73% is a move of 0.0017, measured against the earlier daily moves of the same yield.
- With a horizon of h periods, $$\text{Change}_{t}$$ is the change from $$t - h$$ to t and the moves overlap, one per
date: the volatility, the VaR and the percentile compare it with the earlier h-period changes, and
Largest Since names the end date of the last h-period move at least as large. A horizon needs the
levels, so data given as changes (changes=None) only take a horizon of 1.
- w is the window and $$\alpha$$ the quantile of the Value at Risk.
- Related measures: `get_level_significance`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "IWM", "XLE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_move_significance().loc["2025-04-09"].unstack(level=0)
```

Which returns:

|     |   Return |   Volatility Multiple |   VaR Multiple |   Percentile | Largest Since   |
|:----|---------:|----------------------:|---------------:|-------------:|:----------------|
| QQQ |   0.12   |                8.9602 |         4.6648 |       1      |                 |
| IWM |   0.085  |                6.143  |         3.9147 |       0.9985 | 2020-03-24      |
| XLE |   0.0774 |                5.4919 |         3.1663 |       0.9946 | 2020-11-09      |

---

## get_window_change_by_year
Calculate the change of every series over the same months of every year, such as February to October, with the rank of every year's change and the last earlier year with a change at least as large ("the largest since").

The change over the same window of every year, such as from February to October, compares one stretch of the calendar across years. It answers a headline such as "US consumer prices rose 3.3% from February to October, the most since 2022", which is the Change, Rank and Largest Since of the latest year. Where the significance of a level measures one window, from the start date to the latest value, this compares the same window across years, which also shows a seasonal pattern, such as the return from May to October.

The formula for the window change is as follows:

$$
\text{Change}(y) = \frac{x(\texttt{to\_month}, y) - x(\texttt{from\_month}, y)}{\left\lvert x(\texttt{from\_month}, y)\right\rvert}
$$

Where $$x(m, y)$$ is the value of month m in year y, the last value of the month for a daily series. Rank (y) is the position of $$\text{Change}(y)$$ among the changes of every year, 1 for the largest, and Largest Since (y) the last year $$s < y$$ with $$\text{Change}(s) \geq \text{Change}(y)$$, empty (<NA>) when no earlier year had a change as large.

A window that ends in an earlier month than it starts (November to February) runs into the next year and is labelled by the year it ends; the same month for both gives the change over twelve months. A year without the value of either month has no change, so the current year is empty until its last month is published.

A higher Change means the series rose more over the same window in that year, measured against the size of its starting value, and the Rank and Largest Since show whether that year stands out among the others.

**Args:**

- <u>from_month (int, optional):</u> The month the window starts, 1 (January) to 12
(December). Defaults to 1.
- <u>to_month (int, optional):</u> The month the window ends, 1 to 12. Defaults to 12,
which with from_month=1 is the change from January to December.
- <u>column (str, optional):</u> The historical data column to measure. Defaults to
"Close", the traded close of the tickers and the series themselves with data=.
- <u>spread_over (str &#124; None, optional):</u> The name of a series to subtract from every
other series, so the spreads over it are measured instead. Defaults to None.
- <u>ratio (bool, optional):</u> Whether to divide every other series by the spread_over
series instead of subtracting it (named "<series> / <spread_over>"). Defaults
to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class (4 unless set
otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per year (rows) and series the Start Value, End Value, Change
(decimal), Rank and Largest Since (columns, a level per series); the Rank and
Largest Since are whole numbers, <NA> when there is none.

**Notes:**

- The ranks and "largest since" depend on the history: start the data early enough,
as a year before the start date is not compared.
- The change uses the levels, so the series should be an index or a price, not a
rate: the change in an inflation rate is a relative change of a rate.
- Through the Toolkit it measures the prices of the tickers; with Econometrics(data=...) any series, such as
the consumer price indices of Economics.
- When the Econometrics data takes differences as its changes, the Change is the value in `to_month` less the
value in `from_month` of year y, in percentage points for a rate.
- Related measures: `get_level_significance`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "IWM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2010-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_window_change_by_year(from_month=5, to_month=10)["QQQ"]
```

Which returns:

|   Year |   Start Value |   End Value |   Change |   Rank | Largest Since   |
|-------:|--------------:|------------:|---------:|-------:|:----------------|
|   2010 |         45.6  |       52.18 |   0.1443 |      4 | <NA>            |
|   2011 |         58.36 |       57.95 |  -0.007  |     15 | 2010            |
|   2012 |         62.06 |       64.95 |   0.0466 |     11 | 2010            |
|   2013 |         73.25 |       82.79 |   0.1302 |      6 | 2010            |
|   2014 |         91.31 |      101.4  |   0.1105 |      7 | 2013            |
|   2015 |        110.05 |      113.33 |   0.0298 |     12 | 2014            |
|   2016 |        110.34 |      116.99 |   0.0603 |     10 | 2014            |
|   2017 |        141.29 |      152.15 |   0.0769 |      8 | 2014            |
|   2018 |        170.07 |      169.82 |  -0.0015 |     14 | 2017            |
|   2019 |        173.95 |      197.08 |   0.133  |      5 | 2010            |
|   2020 |        233.36 |      269.38 |   0.1544 |      3 | <NA>            |
|   2021 |        333.93 |      386.11 |   0.1563 |      2 | <NA>            |
|   2022 |        308.28 |      277.95 |  -0.0984 |     16 | 2021            |
|   2023 |        347.99 |      350.87 |   0.0083 |     13 | 2021            |
|   2024 |        450.71 |      483.85 |   0.0735 |      9 | 2021            |
|   2025 |        519.11 |      629.07 |   0.2118 |      1 | <NA>            |

---

## get_streaks
Calculate the streak every series is on: whether its latest value is positive, negative or zero, since when it has been without a break and how long that is, the run before it, and the longest earlier run of the same sign, or with runs every run of the history.

A streak is how long a series has been on one side of zero, or of a level, without a break. Streaks answer questions about inflation, growth and spreads: producer prices that fell year over year for 41 months in a row, a spread between two series that turned positive after three years, or a yield curve that has been inverted since a given month. On the changes of a series a streak counts rises and falls: a price that rose for eight days in a row, or an unemployment rate that rose for six months in a row.

A run is a stretch of consecutive observations with the same sign (positive, negative or zero, or above, below or at a level), counted in observations: months for a monthly series. The current run is the one the latest observation belongs to, the previous run the one just before it and the longest earlier run the longest run of the current sign before the current one (the most recent of them when several are as long). The full list of runs gives every run of the history, the most recent last, with the furthest value each reached from the level: every stretch of euro area inflation above 3.7% since 1997, and how high it went.

The formula for the streaks is as follows:

$$
\text{Sign}_{t} = 1 \quad \text{if } x_{t} - \text{Level} > \text{Tolerance}
$$

$$
\text{Sign}_{t} = -1 \quad \text{if } x_{t} - \text{Level} < -\text{Tolerance}
$$

$$
\text{Sign}_{t} = 0 \quad \text{if } \left\lvert x_{t} - \text{Level}\right\rvert \leq \text{Tolerance}
$$

$$
\text{Tolerance} = 1e-9 \cdot \max\left(1, \left\lvert \text{Level}\right\rvert\right)
$$

$$
\text{Run Length} = \text{End} - \text{Start} + 1
$$

Where $$x_{t}$$ is the value of a series at date t, T its latest date and Level the level, 0 without one. A run is a maximal stretch of consecutive t with the same $$\text{Sign}_{t}$$, and its length is in observations. The Longest Earlier Run is the longest run with the sign of T that ended before the current one started. The Peak is the highest $$x_{t}$$ over a positive or above-level run, the lowest over a negative or below-level run and the level (0 without one) for a run at it; the Peak Date is the first date of the run the Peak was reached.

A value within a rounding error of the level counts as equal to it, so an inflation rate of 3.7% is "At Level" for a level of 3.7% even when converting it to a decimal leaves a tiny difference.

**Also known as:** run length, spells.

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly); the weekly to yearly periods take the last value of each period. Defaults to
None, which is "daily": the series at the dates they are observed, so a monthly
series is counted month by month.
- <u>column (str &#124; None, optional):</u> The historical data column to measure, such as "Close"
for the traded close of the tickers or "Return" for their changes. Defaults to None,
which is "Return" for the tickers of a Toolkit (their rises and falls, as a price
is always positive) and "Close" (the series themselves) with data=.
- <u>spread_over (str &#124; None, optional):</u> The name of a series to subtract from every
other series, so the streaks of the spreads over it are measured instead (named
"<series> - <spread_over>"), e.g. producer price inflation over consumer price
inflation. The spread exists on the dates both series have, so with
period="daily" a weekly series minus a daily one is measured on the weekly dates.
Defaults to None, which measures the series themselves.
- <u>ratio (bool, optional):</u> Whether to divide every other series by the spread_over
series instead of subtracting it (named "<series> / <spread_over>"). Defaults
to False.
- <u>level (float &#124; None, optional):</u> The level the runs are measured against, so the
runs are above or below it ("27 years below 2%") with the signs "Above Level",
"Below Level" and "At Level". Defaults to None, which is zero: the sign of the
values.
- <u>runs (bool, optional):</u> Whether to return every run of every series instead of
the current, previous and longest earlier run: per run its Sign, Start, End,
Length, Peak and Peak Date. Defaults to False.
- <u>sign (str &#124; None, optional):</u> The sign of the runs to keep, which returns the runs
as runs=True does. Options are: "Positive", "Negative", "Zero" without a
level, and "Above Level", "Below Level", "At Level" with one. Defaults to None,
which keeps every run.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per series the Start Date and number of Observations of its history,
the Latest Date and Latest Value, the Sign of the current run with its Run Start and
Run Length, the Previous Sign, Previous Run Start, Previous Run End and Previous Run
Length, and the Longest Earlier Run Start, End and Length. With runs (or a sign),
per series and run, numbered from 1 for the earliest of each series, the Sign, Start,
End, Length, Peak and Peak Date, the most recent run last. The dates are text (the
dates of the observations, or the periods, e.g. 2022-10 with period="monthly"), the
lengths are numbers of observations and a run that does not exist is NaN.

**Notes:**

- The runs are counted within the history, which starts at the start date of the data:
a run that began before it is counted from the first observation, which the Run Start
or Previous Run Start then equals.
- A value at zero or at the level is a run of its own, so it ends a run above or below.
- Each series uses its own history, and the latest value is the last observation up to
the end date, which Latest Date shows.
- Through the Toolkit it measures the returns of the tickers, their rises and falls (column="Close" gives the
sign of the prices, which is always positive); with
Econometrics(data=...) any series, such as the inflation rates of Economics or the yield curves of
FixedIncome. When the Econometrics data takes differences as its changes, the runs of the changes are rises
and falls in the unit of the series.
- With runs=True the answer lists every run of the history instead of the current streak.
- Related measures: `get_level_significance`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "GLD", "TLT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2005-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_streaks(column="Return").T
```

Which returns:

|                            | QQQ        | GLD        | TLT        |
|:---------------------------|:-----------|:-----------|:-----------|
| Start Date                 | 2005-01-04 | 2005-01-04 | 2005-01-04 |
| Observations               | 5282       | 5282       | 5282       |
| Latest Date                | 2025-12-31 | 2025-12-31 | 2025-12-31 |
| Latest Value               | -0.0083    | -0.0065    | -0.008     |
| Sign                       | Negative   | Negative   | Negative   |
| Run Start                  | 2025-12-26 | 2025-12-31 | 2025-12-30 |
| Run Length                 | 4          | 1          | 2          |
| Previous Sign              | Positive   | Positive   | Positive   |
| Previous Run Start         | 2025-12-18 | 2025-12-30 | 2025-12-29 |
| Previous Run End           | 2025-12-24 | 2025-12-30 | 2025-12-29 |
| Previous Run Length        | 5          | 1          | 1          |
| Longest Earlier Run Start  | 2016-10-25 | 2023-09-25 | 2024-03-07 |
| Longest Earlier Run End    | 2016-11-04 | 2023-10-05 | 2024-03-18 |
| Longest Earlier Run Length | 9          | 9          | 8          |

---

## get_unit_root_test
Calculate a unit root test per asset: whether the prices wander like a random walk or are stationary and revert to their mean.

A unit root test asks whether a series wanders like a random walk, where every shock moves its level for good, or is stationary and returns to its mean or trend after a shock. The tests share the same null hypothesis, a unit root (a random walk, not mean-reverting), against the alternative that the series is stationary. Testing for it matters before modelling a price, spread or rate with mean-reverting methods, which assume stationarity, and before regressing one trending series on another, where a unit root in both makes the regression spurious. The tests differ in how they handle autocorrelated errors, structural breaks and the constant and trend, and in their power against a series that reverts only slowly. Not rejecting the unit root does not prove it: on a short sample a slowly reverting series and a random walk are hard to tell apart. The KPSS test swaps the null and the alternative and so complements them.

The Augmented Dickey-Fuller Test (ADF) builds on Dickey and Fuller (1979), who derived the distribution of the t-statistic of the lagged level in a regression of the change of a series on its level, which under a unit root is not the Student-t distribution but lies further to the left. Said and Dickey (1984) augmented that regression with lagged changes, so that the test stays valid when the errors are autocorrelated.

The formula for the Augmented Dickey-Fuller Test starts from a regression, fitted by OLS, of the change of the series on its lagged level, a constant and p lagged changes:

$$
\Delta Y_{t} = \alpha + \gamma \cdot Y_{t-1} + \sum_{i=1}^{p} \delta_{i} \cdot \Delta Y_{t-i} + \epsilon_{t}
$$

The statistic is the t-statistic of gamma, the coefficient of the lagged level, which is 0 under a unit root and negative when the series reverts to its mean:

$$
\text{ADF} = \frac{\hat{\gamma}}{\text{SE}(\hat{\gamma})}
$$

The number of lagged changes p minimises the Akaike information criterion (AIC), searched from 0 up to a maximum that grows with the number of observations n (Schwert, 1989), capped for short samples:

$$
\text{Max Lag} = \min\left(\left\lceil 12 \cdot \left(\frac{n}{100}\right)^{1/4}\right\rceil, \left\lfloor \frac{n - 5}{3}\right\rfloor\right)
$$

Where $$Y_{t}$$ is the level of the series, $$\Delta Y_{t}$$ its change from the period before, $$\alpha$$ the constant (the trend version adds $$\beta \cdot t$$, the version without deterministic terms drops alpha), $$\delta_{i}$$ the coefficients of the lagged changes, $$\epsilon_{t}$$ the error and SE the standard error. ADF is compared with the critical values and p-values of MacKinnon (1994, 2010). The more negative the statistic, the stronger the evidence of mean reversion: the unit root is rejected when the p-value is below the significance level, which is when ADF lies below the critical value. The test has little power against a stationary series close to a unit root, such as a slowly reverting spread, and including a trend the series does not have, or leaving out one it has, distorts it.

The Phillips-Perron Test (PP) tests the same null hypothesis as the Augmented Dickey-Fuller Test but treats autocorrelated errors differently. Phillips and Perron (1988) keep the plain Dickey-Fuller regression without lagged changes and correct its t-statistic afterwards with a nonparametric estimate of the long-run variance of the errors, which makes the test robust to general forms of autocorrelation and heteroskedasticity without a choice of lagged changes.

The formula for the Phillips-Perron Test starts from the Dickey-Fuller regression of the level on its own lagged level and a constant, fitted by OLS, and the t-statistic of its slope against 1:

$$
Y_{t} = \alpha + \rho \cdot Y_{t-1} + u_{t}
$$

$$
t_{\rho} = \frac{\hat{\rho} - 1}{\text{SE}(\hat{\rho})}
$$

It then measures the variance of the residuals $$\hat{u}_{t}$$ in three ways: the short-run variance $$\gamma_{0}$$, the variance $$s^{2}$$ corrected for the k coefficients, and the long-run variance $$\lambda^{2}$$, which adds the autocovariances $$\gamma_{j}$$ up to the truncation lag l with weights that decline linearly (Newey and West, 1987):

$$
\gamma_{0} = \frac{\sum_{t=1}^{n} \hat{u}_{t}^{2}}{n}
$$

$$
s^{2} = \frac{\sum_{t=1}^{n} \hat{u}_{t}^{2}}{n - k}
$$

$$
\gamma_{j} = \frac{\sum_{t=j + 1}^{n} \hat{u}_{t} \cdot \hat{u}_{t-j}}{n}
$$

$$
\lambda^{2} = \gamma_{0} + 2 \cdot \sum_{j=1}^{l} \left(1 - \frac{j}{l + 1}\right) \cdot \gamma_{j}
$$

The truncation lag follows the same rule as the maximum lag of the Augmented Dickey-Fuller Test:

$$
l = \min\left(\left\lceil 12 \cdot \left(\frac{n}{100}\right)^{1/4}\right\rceil, \left\lfloor \frac{n - 5}{3}\right\rfloor\right)
$$

The statistic corrects $$t_{\rho}$$ for the gap between the long-run and the short-run variance, which autocorrelation in the errors opens:

$$
Z_{t} = \sqrt{\frac{\gamma_{0}}{\lambda^{2}}} \cdot t_{\rho} - \frac{\lambda^{2} - \gamma_{0}}{2 \cdot \lambda \cdot s} \cdot n \cdot \text{SE}(\hat{\rho})
$$

Where $$Y_{t}$$ is the level of the series, $$\alpha$$ the constant (the trend version adds $$\beta \cdot t$$), $$\rho$$ the autoregressive coefficient, SE the standard error and n the number of observations. Under the null $$Z_{t}$$ has the same distribution as the ADF statistic: its p-value is the approximation of MacKinnon (1994), its critical values those of MacKinnon (2010), and the unit root is rejected when the p-value is below the significance level, the more negative $$Z_{t}$$ the stronger the evidence of mean reversion. The Phillips-Perron Test and the Augmented Dickey-Fuller Test should broadly agree on the same series. It shares the low power of the Augmented Dickey-Fuller Test near a unit root, and with strongly negatively autocorrelated errors (a large negative moving-average term) it rejects the unit root far too often (Schwert, 1989).

The Zivot-Andrews Test (ZA) is the Augmented Dickey-Fuller Test with room for one structural break at an unknown date. The ordinary test assumes that the constant and trend of a series stay the same throughout the sample. A series that is stationary around a level or trend that shifted once, through a stock split, a spin-off or a change in the business, then looks like a random walk, and the test is biased towards not rejecting the unit root (Perron, 1989). Perron allowed for a break at a known date; Zivot and Andrews (1992) let the data choose the date, the one most favourable to the stationary alternative, which is why the test has its own, more negative, critical values.

The formula for the Zivot-Andrews Test adds a break dummy to the ADF regression with a constant and a trend, for a break date $$T_{B}$$:

$$
\Delta Y_{t} = \mu + \theta \cdot \text{DU}_{t} + \beta \cdot t + \alpha \cdot Y_{t-1} + \sum_{i=1}^{p} c_{i} \cdot \Delta Y_{t-i} + \epsilon_{t}
$$

It runs this regression for every candidate break date and keeps the smallest t-statistic of alpha, the date most favourable to the stationary alternative:

$$
\text{ZA} = \min\left(\frac{\hat{\alpha}}{\text{SE}(\hat{\alpha})}\right)
$$

Where $$Y_{t}$$ is the level of the series, $$\Delta Y_{t}$$ its change, $$\mu$$ the constant, $$\text{DU}_{t}$$ a dummy that is 1 after the break date $$T_{B}$$ and 0 up to it (a break in the level), $$\beta \cdot t$$ the trend, $$c_{i}$$ the coefficients of the p lagged changes, $$\epsilon_{t}$$ the error and SE the standard error. A break in the trend replaces $$\theta \cdot \text{DU}_{t}$$ by $$\gamma \cdot \text{DT}_{t}$$, with $$\text{DT}_{t} = t - T_{B}$$ after the break and 0 up to it, and a break in both includes both. The minimum runs over every break date outside the first and last 15% of the sample. The unit root is rejected when ZA lies below the critical value of Zivot and Andrews (1992), or its p-value below the significance level, and the selected date estimates where the break happened. Its null hypothesis is a unit root without a break, so a random walk whose level jumped once can also lead it to reject.

The DF-GLS Test of Elliott, Rothenberg and Stock (1996) is the Augmented Dickey-Fuller Test on a series whose constant and trend were removed by generalised least squares (GLS) instead of OLS. The ordinary tests have little power against a stationary series that is close to a unit root, such as a slowly reverting spread or rate. Elliott, Rothenberg and Stock showed that estimating the constant and trend on quasi-differences, at a nearby stationary alternative, raises that power close to the best attainable.

The formula for the DF-GLS Test starts from the quasi-differences of the series at the local alternative $$\bar{\alpha}$$, with $$\bar{c} = -7$$ with a constant and -13.5 with a constant and trend:

$$
\bar{\alpha} = 1 + \frac{\bar{c}}{T}
$$

$$
y_{\alpha,1} = y_{1}
$$

$$
y_{\alpha,t} = y_{t} - \bar{\alpha} \cdot y_{t-1}
$$

The deterministic terms $$z_{t}$$ (1, or 1 and t with a trend) are quasi-differenced alike into $$Z_{\alpha}$$, the OLS regression of the quasi-differenced series $$Y_{\alpha}$$ on them estimates their coefficients, and the detrended series is the series minus these terms:

$$
\hat{\delta} = (Z'_{\alpha} \cdot Z_{\alpha})^{-1} \cdot Z'_{\alpha} \cdot Y_{\alpha}
$$

$$
y_{d,t} = y_{t} - z'_{t} \cdot \hat{\delta}
$$

The statistic is the t-statistic of the ADF regression without deterministic terms on the detrended series:

$$
\Delta y_{d,t} = \gamma \cdot y_{d,t-1} + \sum_{i=1}^{p} \delta_{i} \cdot \Delta y_{d,t-i} + \epsilon_{t}
$$

$$
\text{DF GLS} = \frac{\hat{\gamma}}{\text{SE}(\hat{\gamma})}
$$

Where $$y_{t}$$ is the level of the series, T the number of observations, $$\delta_{i}$$ the coefficients of the p lagged changes, chosen by the AIC as in the Augmented Dickey-Fuller Test, $$\epsilon_{t}$$ the error and SE the standard error. The unit root is rejected when the statistic lies below the critical value, or its p-value below the significance level. With a constant the p-value and critical values are those of MacKinnon (1994, 2010) for the Dickey-Fuller test without deterministic terms; with a trend the critical values come from Elliott, Rothenberg and Stock (1996), Table I, and there is no p-value. Its power gain is largest for a series that is only just stationary; like the Augmented Dickey-Fuller Test it rejects too often when the errors have a large negative moving-average term.

The ERS Point Optimal Test of Elliott, Rothenberg and Stock (1996) compares how well a random walk and a nearby stationary alternative fit the series. Where the other tests measure the coefficient of the lagged level, it takes the ratio of the residual variances of the two fits, the test that is most powerful against that one alternative, and close to the most powerful against the others.

The formula for the ERS Point Optimal Test starts from the quasi-differences of the series at the local alternative $$\bar{\alpha}$$, with $$\bar{c} = -7$$ with a constant and -13.5 with a constant and trend:

$$
\bar{\alpha} = 1 + \frac{\bar{c}}{T}
$$

$$
y_{\alpha,1} = y_{1}
$$

$$
y_{\alpha,t} = y_{t} - \bar{\alpha} \cdot y_{t-1}
$$

The deterministic terms $$z_{t}$$ (1, or 1 and t with a trend) are quasi-differenced alike into $$Z_{\alpha}$$, and the OLS regression of the quasi-differenced series $$Y_{\alpha}$$ on them gives the residual sum of squares $$S(\bar{\alpha})$$; $$S(1)$$ is the same at $$\bar{\alpha} = 1$$, the random walk:

$$
\hat{\delta} = (Z'_{\alpha} \cdot Z_{\alpha})^{-1} \cdot Z'_{\alpha} \cdot Y_{\alpha}
$$

$$
S(\bar{\alpha}) = U' \cdot U
$$

$$
U = Y_{\alpha} - Z_{\alpha} \cdot \hat{\delta}
$$

The long-run variance $$\omega^{2}$$ of the errors comes from an autoregression of the changes, fitted by OLS with k lagged changes:

$$
\Delta y_{t} = \mu + \beta \cdot t + b_{0} \cdot y_{t-1} + \sum_{j=1}^{k} b_{j} \cdot \Delta y_{t-j} + e_{t}
$$

$$
\hat{\sigma}^{2} = \frac{\sum \hat{e}_{t}^{2}}{n - m}
$$

$$
\hat{\omega}^{2} = \frac{\hat{\sigma}^{2}}{\left(1 - \sum_{j=1}^{k} \hat{b}_{j}\right)^{2}}
$$

The statistic compares the two residual sums of squares, scaled by that long-run variance:

$$
P_{T} = \frac{S(\bar{\alpha}) - \bar{\alpha} \cdot S(1)}{\hat{\omega}^{2}}
$$

Where $$y_{t}$$ is the level of the series, T and n the number of observations, $$\beta \cdot t$$ the trend (only in the trend version), k the lagged changes, chosen by the AIC as in the Augmented Dickey-Fuller Test, and m the number of coefficients of the autoregression. A small $$P_{T}$$ means the stationary alternative fits nearly as well as the random walk: the unit root is rejected when $$P_{T}$$ lies below the critical value of Elliott, Rothenberg and Stock (1996), Table I. Only critical values are published, so there is no p-value. Like the DF-GLS Test it has high power for a series that is only just stationary, and its long-run variance estimate makes it sensitive to the lag choice.

The Ng-Perron Test of Ng and Perron (2001) is a set of four statistics, $$\text{MZ}_{\alpha}$$, $$\text{MZ}_{t}$$, MSB and $$\text{MP}_{T}$$, that modify the Phillips-Perron statistics and apply them to the GLS-detrended series of Elliott, Rothenberg and Stock (1996). The unit root tests with good power reject far too often when the errors have a large negative moving-average term; Ng and Perron combined GLS detrending with a modified information criterion for the lag length, which keeps the size close to the nominal level in that case while keeping the power.

The formula for the Ng-Perron Test starts from the GLS-detrended series $$y_{d}$$: the series minus its constant (and trend), estimated on quasi-differences at the local alternative $$\bar{\alpha}$$, with $$\bar{c} = -7$$ with a constant and -13.5 with a constant and trend:

$$
\bar{\alpha} = 1 + \frac{\bar{c}}{T}
$$

$$
y_{\alpha,t} = y_{t} - \bar{\alpha} \cdot y_{t-1}
$$

$$
\hat{\delta} = (Z'_{\alpha} \cdot Z_{\alpha})^{-1} \cdot Z'_{\alpha} \cdot Y_{\alpha}
$$

$$
y_{d,t} = y_{t} - z'_{t} \cdot \hat{\delta}
$$

An autoregression of the changes of the detrended series with k lagged changes gives the long-run variance $$s_{\text{AR}}^{2}$$, and $$\kappa$$ sums the squared lagged levels:

$$
\Delta y_{d,t} = b_{0} \cdot y_{d,t-1} + \sum_{j=1}^{k} b_{j} \cdot \Delta y_{d,t-j} + e_{t}
$$

$$
s_{\text{AR}}^{2} = \frac{\hat{\sigma}_{k}^{2}}{\left(1 - \sum_{j=1}^{k} \hat{b}_{j}\right)^{2}}
$$

$$
\kappa = \frac{\sum_{t=2}^{T} y_{d,t-1}^{2}}{T^{2}}
$$

The four statistics combine the last detrended value, $$\kappa$$ and $$s_{\text{AR}}^{2}$$ (the first $$\text{MP}_{T}$$ with a constant, the second with a trend):

$$
\text{MZ}_{\alpha} = \frac{\frac{y_{d,T}^{2}}{T} - s_{\text{AR}}^{2}}{2 \cdot \kappa}
$$

$$
\text{MSB} = \sqrt{\frac{\kappa}{s_{\text{AR}}^{2}}}
$$

$$
\text{MZ}_{t} = \text{MZ}_{\alpha} \cdot \text{MSB}
$$

$$
\text{MP}_{T} = \frac{\bar{c}^{2} \cdot \kappa - \frac{\bar{c} \cdot y_{d,T}^{2}}{T}}{s_{\text{AR}}^{2}}
$$

$$
\text{MP}_{T} = \frac{\bar{c}^{2} \cdot \kappa + \frac{(1 - \bar{c}) \cdot y_{d,T}^{2}}{T}}{s_{\text{AR}}^{2}}
$$

The lag length k minimises the modified AIC, with every k up to the maximum $$k_{\text{max}}$$ fitted on the same sample:

$$
\tau(k) = \frac{\hat{b}_{0}^{2} \cdot \sum y_{d,t-1}^{2}}{\hat{\sigma}_{k}^{2}}
$$

$$
\text{MAIC}(k) = \ln\left(\hat{\sigma}_{k}^{2}\right) + \frac{2 \cdot (\tau(k) + k)}{T - k_{\text{max}}}
$$

Where $$y_{t}$$ is the level of the series, T the number of observations, $$z_{t}$$ the deterministic terms (1, or 1 and t with a trend) and $$Z_{\alpha}$$ and $$Y_{\alpha}$$ their quasi-differences and those of the series, $$b_{j}$$ the coefficients and $$\hat{\sigma}_{k}^{2}$$ the residual variance of the autoregression with k lags. All four statistics reject the unit root when they lie below the asymptotic critical values of Ng and Perron (2001), Table 1, and only critical values are published, so there are no p-values. $$\text{MZ}_{t}$$ is the counterpart of the ADF statistic.

**Also known as:**

- Augmented Dickey-Fuller Test: ADF test, Said-Dickey test
- Phillips-Perron Test: PP test, $$Z_{t}$$ test
- Zivot-Andrews Test: ZA test, structural break unit root test
- DF-GLS Test: DFGLS, ERS DF-GLS test, GLS-detrended Dickey-Fuller test
- ERS Point Optimal Test: ERS test, point-optimal test, $$P_{T}$$ test
- Ng-Perron Test: Ng-Perron M tests, MZa, MZt, MSB, MPT

**References:**

- paper | Augmented Dickey-Fuller Test: Dickey, D.A. and Fuller, W.A. (1979). "Distribution of the Estimators for Autoregressive Time Series with a Unit Root." Journal of the American Statistical Association, 74(366a), 427-431.
- paper | Augmented Dickey-Fuller Test: Said, S.E. and Dickey, D.A. (1984). "Testing for Unit Roots in Autoregressive-Moving Average Models of Unknown Order." Biometrika, 71(3), 599-607.
- paper | Augmented Dickey-Fuller Test, Phillips-Perron Test: MacKinnon, J.G. (1994). "Approximate Asymptotic Distribution Functions for Unit-Root and Cointegration Tests." Journal of Business & Economic Statistics, 12(2), 167-176.
- paper | Augmented Dickey-Fuller Test, Phillips-Perron Test: Schwert, G.W. (1989). "Tests for Unit Roots: A Monte Carlo Investigation." Journal of Business & Economic Statistics, 7(2), 147-159.
- paper | Phillips-Perron Test: MacKinnon, J.G. (2010). "Critical Values for Cointegration Tests." Queen's Economics Department Working Paper No. 1227.
- paper | Phillips-Perron Test: Phillips, P.C.B., & Perron, P. (1988). "Testing for a Unit Root in Time Series Regression." Biometrika, 75(2), 335-346.
- paper | Phillips-Perron Test: Newey, W.K. and West, K.D. (1987). "A Simple, Positive Semi-Definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix." Econometrica, 55(3), 703-708.
- paper | Zivot-Andrews Test: Zivot, E., & Andrews, D.W.K. (1992). "Further Evidence on the Great Crash, the Oil-Price Shock, and the Unit-Root Hypothesis." Journal of Business & Economic Statistics, 10(3), 251-270.
- paper | Zivot-Andrews Test: Perron, P. (1989). "The Great Crash, the Oil Price Shock, and the Unit Root Hypothesis." Econometrica, 57(6), 1361-1401.
- paper | DF-GLS Test, ERS Point Optimal Test, Ng-Perron Test: Elliott, G., Rothenberg, T.J. and Stock, J.H. (1996). "Efficient Tests for an Autoregressive Unit Root." Econometrica, 64(4), 813-836.
- paper | Ng-Perron Test: Ng, S. and Perron, P. (2001). "Lag Length Selection and the Construction of Unit Root Tests with Good Size and Power." Econometrica, 69(6), 1519-1554.
- library | Referenced against statsmodels' [adfuller](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html){:target="_blank"} (Augmented Dickey-Fuller Test)
- library | Referenced against arch's [PhillipsPerron](https://bashtage.github.io/arch/unitroot/generated/arch.unitroot.PhillipsPerron.html){:target="_blank"} (Phillips-Perron Test)
- library | Referenced against arch's [DFGLS](https://bashtage.github.io/arch/unitroot/generated/arch.unitroot.DFGLS.html){:target="_blank"} (DF-GLS Test)

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to test. Defaults to "Adj Close".
- <u>method (str, optional):</u> The test. Options are: "augmented_dickey_fuller" (Augmented
Dickey-Fuller Test), "phillips_perron" (Phillips-Perron Test), "zivot_andrews"
(Zivot-Andrews Test, with a structural break), "dickey_fuller_gls" (DF-GLS Test),
"ers_point_optimal" (ERS Point Optimal Test), "ng_perron" (Ng-Perron Test, four
statistics). Defaults to "augmented_dickey_fuller".
- <u>regression (str, optional):</u> Which deterministic terms to include. For
"augmented_dickey_fuller" one of "n" (none), "c" (constant) or "ct" (constant and trend);
for "phillips_perron", "dickey_fuller_gls", "ers_point_optimal" and "ng_perron" one of
"c" or "ct" ("n" is not supported, see
`econometrics.unitroot_model.get_phillips_perron_test` for why); for "zivot_andrews"
which break to allow for, one of "c" (a break in the level/intercept), "t" (a break in
the trend slope) or "ct" (both). Defaults to "c".
- <u>max_lag (int, optional):</u> The maximum number of lagged differences to consider in the AIC
lag search of "augmented_dickey_fuller", "zivot_andrews" (which selects a single lag
length and reuses it for every break date), "dickey_fuller_gls" and
"ers_point_optimal", and in the modified AIC search of "ng_perron". Not used with
"phillips_perron". Defaults to the Schwert (1989) rule of thumb, capped at (n - 5) // 3
for short samples.
- <u>lags (int, optional):</u> The truncation lag for the Newey-West long-run variance estimate of
"phillips_perron", or a fixed number of lagged differences instead of the AIC search for
"dickey_fuller_gls" and "ers_point_optimal"; not used by the other methods. Defaults to
None, meaning the Schwert (1989) rule ceil(12 * (n / 100) ** 0.25), capped for short
samples as the ADF lag search is, for "phillips_perron" and the AIC search for the
other two.
- <u>trim (float, optional):</u> The fraction of observations excluded from the candidate break
date search at the start and end of the sample, for "zivot_andrews" only. Must be in
[0, 1/3). Defaults to 0.15.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The test statistic ("ADF Statistic", "Phillips-Perron Statistic",
"Zivot-Andrews Statistic", "DF-GLS Statistic" or "Point-Optimal Statistic"), its p-value,
the lags used (the Newey-West truncation lag for Phillips-Perron), the observations used,
the 1%/5%/10% critical values, and whether the unit root is rejected at the 5% level, per
asset. The Zivot-Andrews test adds the (0-indexed) position of the selected break date
within the used sample ("Break Index"). The point-optimal test has no p-value row, and
the DF-GLS test with a trend a NaN p-value, as only critical values are published. The
Ng-Perron tests give MZa, MZt, MSB and MPT with their 5% critical values instead. An
asset with fewer than 10 observations or a constant price has NaN values.

**Notes:**

- `regression` sets the deterministic terms: a constant by default, a constant and trend with
"ct", and none with "n" (the Augmented Dickey-Fuller Test only). For the Zivot-Andrews Test it
sets the break instead: the level ("c"), the trend ("t") or both ("ct").
- The lag searches run up to `max_lag`, or the rule above when it is not given; `lags` sets the
Phillips-Perron truncation lag, or a fixed number of lagged changes for the DF-GLS Test and the
ERS Point Optimal Test.
- The Zivot-Andrews break search leaves out the first and last `trim` (0.15 by default) of the
sample, and selects the lag length once, reusing it for every break date. Its p-value is the
approximation that statsmodels' `zivot_andrews` gives.
- The Ng-Perron Test reports MZa, MZt, MSB and MPT with their 5% critical values, and its
rejection flag follows MZt.
- The Phillips-Perron p-value is MacKinnon's (1994) approximation and its critical values the
finite-sample MacKinnon (2010) ones.
- The DF-GLS lag search follows the ADF test (the AIC on the sample of the largest lag), so
its lag can differ from arch's DFGLS search; with the same lag the statistics are equal.
- The DF-GLS critical values and p-value with a constant come from our own simulation of random walks
with no lagged differences (1,000,000 per sample size, from 10 to 2,000 observations), fitted in $$\frac{1}{T}$$.
They agree with arch's DFGLS critical values within about 0.01 at 200 observations; the lag search can
change the sample size, so the lagged cases use the same distribution as the simulation.
- The point-optimal critical values are interpolated linearly in $$\frac{1}{T}$$ between the sample
sizes of Table I of Elliott, Rothenberg and Stock (1996) (50, 100, 200, 500 and infinity).
- Requires statsmodels (`pip install financetoolkit[econometrics]`).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["EURUSD", "USDJPY", "GBPUSD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_unit_root_test()
```

Which returns:

|                       |    EURUSD |    USDJPY |    GBPUSD |
|:----------------------|----------:|----------:|----------:|
| ADF Statistic         |   -2.0711 |   -1.6878 |   -1.8861 |
| P-Value               |    0.2563 |    0.4374 |    0.3386 |
| Lags Used             |    2      |    0      |    0      |
| Observations          | 1336      | 1351      | 1343      |
| Critical Value 1%     |   -3.4353 |   -3.4352 |   -3.4352 |
| Critical Value 5%     |   -2.8637 |   -2.8637 |   -2.8637 |
| Critical Value 10%    |   -2.5679 |   -2.5679 |   -2.5679 |
| Reject Unit Root (5%) |    0      |    0      |    0      |

---

## get_kpss_test
Calculate the Kwiatkowski-Phillips-Schmidt-Shin (KPSS) test per asset: whether the prices are stationary, around a constant or a trend, rather than having a unit root.

The Kwiatkowski-Phillips-Schmidt-Shin (KPSS) test asks whether a series is stationary, around a constant or a trend: the null hypothesis is that it is, the alternative that it has a unit root. It reverses the hypotheses of the Augmented Dickey-Fuller test, whose null hypothesis is the unit root, and Kwiatkowski et al. (1992) propose using the two together: the ADF test rejecting a unit root and the KPSS test failing to reject stationarity together point to stationarity, while the two tests disagreeing flags an ambiguous case.

The test regresses the series on a constant, or a constant and a trend, and asks whether the cumulative sums of the residuals wander further than a stationary series allows.

The formula for the KPSS test is as follows:

$$
Y_{t} = \alpha + e_{t}
$$

$$
Y_{t} = \alpha + \beta \cdot t + e_{t}
$$

$$
S_{t} = \sum_{i=1}^{t} \hat{e}_{i}
$$

$$
\text{KPSS} = \frac{\sum_{t=1}^{n} S_{t}^{2}}{n^{2} \cdot \lambda^{2}}
$$

$$
\lambda^{2} = \frac{\sum_{t=1}^{n} \hat{e}_{t}^{2}}{n} + \left(\frac{2}{n}\right) \cdot \sum_{s=1}^{l} \left(1 - \frac{s}{l + 1}\right) \cdot \sum_{t=s + 1}^{n} \hat{e}_{t} \cdot \hat{e}_{t-s}
$$

Where $$Y_{t}$$ is the level of the series, fitted by OLS with a constant (the default, the first line) or with a constant and a trend (the second line), $$\hat{e}_{t}$$ are the residuals, $$S_{t}$$ their cumulative sum over n observations and $$\lambda^{2}$$ the long-run variance with l lags.

A large statistic rejects stationarity. The p-value is interpolated from the KPSS (1992) critical value table, so it is bounded between 0.01 and 0.10.

**Also known as:** Kwiatkowski-Phillips-Schmidt-Shin test.

**References:**

- paper | Kwiatkowski, D., Phillips, P.C.B., Schmidt, P., & Shin, Y. (1992). "Testing the Null Hypothesis of Stationarity against the Alternative of a Unit Root." Journal of Econometrics, 54(1-3), 159-178.
- paper | Hobijn, B., Franses, P.H. and Ooms, M. (2004). "Generalizations of the KPSS-test for Stationarity." Statistica Neerlandica, 58(4), 483-502.

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to test. Defaults to "Adj Close".
- <u>regression (str, optional):</u> Which deterministic term to remove before testing. Options
are: "c" (constant, level-stationarity), "ct" (constant and trend, trend-stationarity).
Defaults to "c".
- <u>lags (int, optional):</u> The truncation lag for the long-run variance estimate. Defaults
to `statsmodels`' automatic (Hobijn, Franses & Ooms, 2004) bandwidth selection.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The KPSS statistic, its p-value, truncation lag used, observations used,
1%/2.5%/5%/10% critical values, and whether stationarity is rejected at the 5% level,
per asset. An asset with fewer than 10 observations has NaN values.

**Notes:**

- Requires statsmodels (`pip install financetoolkit[econometrics]`).
- $$Y_{t}$$ is the column level (Adj Close by default). l is the number of lags given or, by default, the Hobijn,
Franses and Ooms (2004) automatic bandwidth.
- The test runs statsmodels' kpss.
- Related measures: `get_unit_root_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["^GSPC", "^N225"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_kpss_test()
```

Which returns:

|                          |      ^GSPC |      ^N225 |
|:-------------------------|-----------:|-----------:|
| KPSS Statistic           |    4.73448 |    4.79639 |
| P-Value                  |    0.01    |    0.01    |
| Lags Used                |   21       |   21       |
| Observations             | 1299       | 1298       |
| Critical Value 1%        |    0.739   |    0.739   |
| Critical Value 2.5%      |    0.574   |    0.574   |
| Critical Value 5%        |    0.463   |    0.463   |
| Critical Value 10%       |    0.347   |    0.347   |
| Reject Stationarity (5%) |    1       |    1       |

---

## get_engle_granger_cointegration
Calculate the Engle-Granger test for every ordered pair of tickers: whether the two prices are cointegrated, held together by a long-run equilibrium so that the spread reverts.

The Engle-Granger Test (EG) is the two-step test of Engle and Granger (1987) for cointegration. Two individually non-stationary series, such as two stock prices that each follow a random walk, are cointegrated if some linear combination of them is stationary: they share a long-run equilibrium even though each wanders on its own in the short run. If two assets are cointegrated, the spread between them reverts to its equilibrium level, so the spread itself can be traded, with the slope of the regression of one price on the other as the hedge ratio. A residual-based test of cointegration asks whether the residual of that regression, the spread, has a unit root (no cointegration, the null hypothesis) or is stationary (cointegration, the alternative). The result depends on which ticker is the dependent one, so the two orderings of a pair can disagree; the Johansen test treats the pair without that choice. Cointegration found in one window can break down in the next; testing again on a later sample shows whether the relation holds.

The first step estimates the long-run relation by OLS, the second runs an Augmented Dickey-Fuller test on its residuals. Because the residuals come from a fitted regression, which makes them look as stationary as possible, the statistic needs its own, more negative, critical values instead of those of the ordinary unit root test.

The formula for the Engle-Granger Test starts with the OLS regression of the dependent price on the independent one, whose residual $$u_{t}$$ is the spread:

$$
A_{t} = \alpha + \beta \cdot B_{t} + u_{t}
$$

It then runs an ADF regression without a constant on these residuals and takes the t-statistic of their lagged level:

$$
\Delta u_{t} = \gamma \cdot u_{t-1} + \sum_{i=1}^{p} \delta_{i} \cdot \Delta u_{t-i} + \epsilon_{t}
$$

$$
\text{EG} = \frac{\hat{\gamma}}{\text{SE}(\hat{\gamma})}
$$

Where $$A_{t}$$ and $$B_{t}$$ are the prices of the dependent and the independent ticker, $$\alpha$$ the constant, $$\beta$$ the hedge ratio, $$\Delta u_{t}$$ the change of the residual, $$\delta_{i}$$ the coefficients of the p lagged changes (chosen by the Akaike information criterion, AIC), $$\epsilon_{t}$$ the error and SE the standard error. EG is compared with the cointegration critical values and p-values of MacKinnon (1994, 2010) for two variables. The more negative EG, the stronger the evidence of cointegration: no cointegration is rejected when the p-value is below the significance level. How fast the spread reverts follows from gamma itself, not from the statistic: with no lagged changes its half-life is $$\frac{\ln\left(0.5\right)}{\ln\left(1 + \gamma\right)}$$ periods. The test inherits the low power of the unit root test, so a slowly reverting spread is often not recognised as cointegrated on a short sample, and the hedge ratio's OLS standard errors are not valid for inference.

The Phillips-Ouliaris Test (PO) is the residual-based test of Phillips and Ouliaris (1990), which corrects the autocorrelation of the residuals nonparametrically, with a long-run variance, as the Phillips-Perron test does for a single series, instead of with lagged differences. It adds two statistics, $$P_{u}$$ and $$P_{z}$$, that compare the variance of the spread with its long-run variance; $$P_{z}$$ does not depend on which ticker is the dependent one.

The formula for the Phillips-Ouliaris Test starts from the residuals $$u_{t}$$ of the OLS regression of the dependent on the independent price, $$A_{t} = \alpha + \beta \cdot B_{t} + u_{t}$$, and fits a first-order autoregression to them by OLS:

$$
u_{t} = \hat{\rho} \cdot u_{t-1} + k_{t}
$$

$$
s_{k}^{2} = \frac{\sum k_{t}^{2}}{T}
$$

The statistics $$Z_{t}$$ and $$Z_{\alpha}$$ correct the t-statistic and the normalised coefficient of that autoregression with the long-run variance $$s_{l}^{2}$$ of its residuals $$k_{t}$$:

$$
Z_{t} = \frac{(\hat{\rho} - 1) \cdot \sqrt{\sum u_{t-1}^{2}}}{s_{l}} - \frac{0.5 \cdot \left(s_{l}^{2} - s_{k}^{2}\right)}{s_{l} \cdot \sqrt{\frac{\sum u_{t-1}^{2}}{T^{2}}}}
$$

$$
Z_{\alpha} = n \cdot (\hat{\rho} - 1) - \frac{0.5 \cdot \left(s_{l}^{2} - s_{k}^{2}\right)}{\frac{\sum u_{t-1}^{2}}{T^{2}}}
$$

The variance ratio statistics take the long-run covariance $$\hat{\Omega}$$ of the residuals $$\xi_{t}$$ of a first-order vector autoregression of the pair $$z_{t}$$:

$$
z_{t} = c + \Pi \cdot z_{t-1} + \xi_{t}
$$

$$
\omega_{c} = \hat{\omega}_{1,1} - \frac{\hat{\omega}_{1,2}^{2}}{\hat{\omega}_{2,2}}
$$

$$
M = \frac{\sum \left(z_{d,t} \cdot z'_{d,t}\right)}{T}
$$

$$
P_{u} = \frac{n \cdot \omega_{c}}{\frac{\sum u_{t}^{2}}{T}}
$$

$$
P_{z} = n \cdot \text{Tr}\left(\hat{\Omega} \cdot M^{-1}\right)
$$

Where $$A_{t}$$ and $$B_{t}$$ are the two prices, $$z_{t}$$ the pair of both, $$z_{d,t}$$ the pair demeaned, T the number of observations and $$n = T - 1$$, $$s_{l}^{2}$$ the Newey-West long-run variance of $$k_{t}$$ with truncation lag l (its sums divided by T, as $$s_{k}^{2}$$), $$\hat{\omega}_{i,j}$$ the elements of $$\hat{\Omega}$$, $$\omega_{c}$$ the long-run variance of the dependent price given the independent one, c and Pi the coefficients of the vector autoregression and Tr the trace. $$Z_{t}$$ takes the MacKinnon p-value and critical values of the Engle-Granger Test. $$Z_{\alpha}$$ rejects no cointegration below, $$P_{u}$$ and $$P_{z}$$ above the asymptotic critical values of Phillips and Ouliaris (1990) for one regressor with a constant.

A $$Z_{t}$$ or $$Z_{\alpha}$$ below its critical value, or a $$P_{u}$$ or $$P_{z}$$ above its own, rejects the null of no cointegration, so the two prices share a long-run relation. $$P_{z}$$ does not depend on which ticker is the dependent one, so it is the statistic to read when the order of the pair is arbitrary. Like the Phillips-Perron test, the statistics are robust to general autocorrelation of the spread but sensitive to strongly negative autocorrelation and to the choice of the truncation lag.

The Gregory-Hansen Test is the residual-based test of Gregory and Hansen (1996) that allows the long-run relation to shift once at an unknown date. A pair whose level or hedge ratio changed, through a merger, a change in index weights or a new regime, looks not cointegrated to the Engle-Granger Test, while it is cointegrated before and after the shift. The test searches every candidate date for the break that makes the residuals most stationary.

The formula for the Gregory-Hansen Test defines, for a break date $$T_{B}$$, a dummy $$\phi_{t}$$ that switches on from the break:

$$
\phi_{t} = 1 \quad \text{if } t \geq T_{B}
$$

$$
\phi_{t} = 0 \quad \text{if } t < T_{B}
$$

It fits one of three regressions by OLS, a level shift, a level shift with a trend or a regime shift of both the level and the hedge ratio:

$$
A_{t} = \mu_{1} + \mu_{2} \cdot \phi_{t} + \alpha \cdot B_{t} + e_{t}
$$

$$
A_{t} = \mu_{1} + \mu_{2} \cdot \phi_{t} + \beta \cdot t + \alpha \cdot B_{t} + e_{t}
$$

$$
A_{t} = \mu_{1} + \mu_{2} \cdot \phi_{t} + \alpha_{1} \cdot B_{t} + \alpha_{2} \cdot B_{t} \cdot \phi_{t} + e_{t}
$$

For every break date it computes the ADF statistic and the Phillips-Ouliaris $$Z_{t}$$ and $$Z_{\alpha}$$ of the residuals $$e_{t}$$ and keeps the smallest of each:

$$
\text{ADF}^{*} = \min\left(\text{ADF}(T_{B})\right)
$$

$$
Z_{t,\text{star}} = \min\left(Z_{t}(T_{B})\right)
$$

$$
Z_{\alpha,\text{star}} = \min\left(Z_{\alpha}(T_{B})\right)
$$

Where $$A_{t}$$ and $$B_{t}$$ are the two prices, $$\mu_{1}$$ the level before the break and $$\mu_{2}$$ its shift, alpha the hedge ratio ($$\alpha_{1}$$ before and $$\alpha_{1} + \alpha_{2}$$ after the break in the regime shift), $$\beta \cdot t$$ the trend and $$e_{t}$$ the residual. The minimum runs over every break date outside the first and last 15% of the sample. $$\text{ADF}^{*}$$, $$Z_{t,\text{star}}$$ and $$Z_{\alpha,\text{star}}$$ (ADF*, Zt* and Z alpha*) reject no cointegration below the critical values of Gregory and Hansen (1996), and the date of the minimum estimates the break. Only critical values are published, so there are no p-values. A rejection does not by itself show that a break occurred: the test also rejects for a pair that is cointegrated without a break, where the Engle-Granger Test suffices.

**Also known as:**

- Engle-Granger Test: EG test, Engle-Granger cointegration test, residual-based cointegration test
- Phillips-Ouliaris Test: PO test, Phillips-Ouliaris cointegration test, Pu, Pz
- Gregory-Hansen Test: GH test, cointegration with a structural break, regime shift cointegration

**References:**

- paper | Engle-Granger Test: Engle, R.F. and Granger, C.W.J. (1987). "Co-integration and Error Correction: Representation, Estimation, and Testing." Econometrica, 55(2), 251-276.
- paper | Engle-Granger Test, Phillips-Ouliaris Test: MacKinnon, J.G. (1994). "Approximate Asymptotic Distribution Functions for Unit-Root and Cointegration Tests." Journal of Business & Economic Statistics, 12(2), 167-176.
- paper | Engle-Granger Test, Phillips-Ouliaris Test: MacKinnon, J.G. (2010). "Critical Values for Cointegration Tests." Queen's Economics Department Working Paper No. 1227.
- paper | Engle-Granger Test: Schwert, G.W. (1989). "Tests for Unit Roots: A Monte Carlo Investigation." Journal of Business & Economic Statistics, 7(2), 147-159.
- paper | Phillips-Ouliaris Test: Phillips, P.C.B. and Ouliaris, S. (1990). "Asymptotic Properties of Residual Based Tests for Cointegration." Econometrica, 58(1), 165-193.
- paper | Gregory-Hansen Test: Gregory, A.W. and Hansen, B.E. (1996). "Residual-Based Tests for Cointegration in Models with Regime Shifts." Journal of Econometrics, 70(1), 99-126.
- library | Referenced against statsmodels' [coint](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.coint.html){:target="_blank"} (Engle-Granger Test)
- library | Referenced against arch's [phillips_ouliaris](https://bashtage.github.io/arch/unitroot/generated/arch.unitroot.cointegration.phillips_ouliaris.html){:target="_blank"} (Phillips-Ouliaris Test)

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to test. Defaults to "Adj Close".
- <u>method (str, optional):</u> The test. Options are: "engle_granger" (Engle-Granger Test),
"phillips_ouliaris" (Phillips-Ouliaris Test), "gregory_hansen" (Gregory-Hansen Test,
with a structural break). Defaults to "engle_granger".
- <u>regression (str, optional):</u> The break model of "gregory_hansen"; not used by the other
methods. Options are: "c" (level shift), "ct" (level shift with trend), "cs" (regime
shift of the level and the hedge ratio). Defaults to "c".
- <u>max_lag (int, optional):</u> The maximum number of lagged differences to consider in the
underlying ADF test on the residuals ("engle_granger" and "gregory_hansen"). Defaults to
the Schwert (1989) rule of thumb, capped at (n - 5) // 3 for short samples.
- <u>lags (int, optional):</u> The truncation lag of the long-run variances of
"phillips_ouliaris" and of Zt* and Zα* of "gregory_hansen". Defaults to the Schwert
(1989) rule of thumb, capped at (n - 5) // 3 for short samples.
- <u>trim (float, optional):</u> The fraction of observations left out of the break date
search at each end, for "gregory_hansen" only. Defaults to 0.15.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
tickers paired up. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per ordered `(Dependent, Independent)` ticker pair, with the
Engle-Granger statistic, its p-value, 1%/5%/10% critical values, and whether
cointegration is found at the 5% level -- the test is not symmetric (normalizing on
the dependent ticker matters), so both orderings of every pair are included. A pair
with fewer than 10 common observations has NaN values. The Phillips-Ouliaris tests
give Ẑt in place of the Engle-Granger statistic and add Ẑα, P̂u and P̂z with their 5%
critical values; the Gregory-Hansen test gives ADF* with its break date and adds Zt*
and Zα* with their 5% critical values (no p-values, as only critical values are
published).

**Notes:**

- The ADF lag search on the residuals runs up to `max_lag`, by default the Schwert (1989) rule
capped at $$\left\lfloor \frac{n - 5}{3}\right\rfloor$$; `lags` sets the truncation lag of the Phillips-Ouliaris long-run
variances and of Zt* and Z alpha* of the Gregory-Hansen Test.
- The Gregory-Hansen Test fits the level shift by default; `regression` selects the level
shift with trend ("ct") or the regime shift ("cs"). Its break search leaves out the first and
last `trim` (0.15 by default) of the sample, chooses the ADF lags once on the residuals without
a break, and its rejection flag and break date follow ADF*.
- The Phillips-Ouliaris Ẑt, P̂u and P̂z equal arch's. arch scales $$\hat{\rho} - 1$$ in Ẑα by T
where Phillips and Ouliaris (1990) use n = T - 1, so arch's Ẑα differs from this one by
$$\hat{\rho} - 1$$.
- A pair with a constant series or two exactly collinear series has NaN values, with a
logged warning: the spread has no variance to test.
- Requires statsmodels (`pip install financetoolkit[econometrics]`).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

engle_granger = toolkit.econometrics.get_engle_granger_cointegration()

# The 1% and 10% critical values follow the same pattern as the 5% one.
engle_granger[["Engle-Granger Statistic", "P-Value", "Critical Value 5%", "Cointegrated (5%)"]]
```

Which returns:

|     |     |   Engle-Granger Statistic |   P-Value |   Critical Value 5% | Cointegrated (5%)   |
|:----|:----|--------------------------:|----------:|--------------------:|:--------------------|
| KO  | PEP |                   -1.0287 |    0.8973 |              -3.341 | False               |
| PEP | KO  |                   -2.0562 |    0.4993 |              -3.341 | False               |

---

## get_johansen_cointegration
Calculate the Johansen test across every ticker: how many long-run equilibrium relationships (cointegrating relations) hold the prices together.

The Johansen test finds how many long-run equilibrium relationships, cointegrating relations, hold a group of prices together. The Engle-Granger test only handles two assets and imposes an arbitrary normalization (which asset is "dependent"). Johansen's test generalizes this to $$N \geq 2$$ assets at once by testing the rank of the long-run coefficient matrix in a Vector Error Correction Model (VECM) fitted to all assets jointly. The null hypothesis of each step is that the rank is at most r, the alternative that it is larger.

The formula for the Johansen test is as follows:

$$
\Delta Y_{t} = \Pi \cdot Y_{t-1} + \sum_{i=1}^{k} \Gamma_{i} \cdot \Delta Y_{t-i} + \mu + \epsilon_{t}
$$

$$
\text{Trace}(r) = -T \cdot \sum_{i=r + 1}^{N} \ln\left(1 - \lambda_{i}\right)
$$

$$
\text{Max Eigenvalue}(r) = -T \cdot \ln\left(1 - \lambda_{r+1}\right)
$$

Where $$Y_{t}$$ is the vector of price levels of the N assets, Pi the long-run coefficient matrix, $$\Gamma_{i}$$ the short-run coefficients of k lags, T the number of observations and $$\mu$$ the deterministic term: none (Johansen's case 1), an unrestricted constant (the default, case 3) or a linear trend (the levels are linearly detrended before the test, evaluated against the case 5 critical values). $$\lambda_{1}$$ to $$\lambda_{N}$$, from the largest to the smallest, are the eigenvalues of the reduced-rank regression of $$\Delta Y_{t}$$ on $$Y_{t-1}$$, both corrected for the lagged differences and $$\mu$$.

Each statistic rejects "rank <= r" at the 5% level when it exceeds its 95% critical value. The estimated rank equals the number of independent cointegrating relationships among the assets: rank 0 means none of them are cointegrated, rank N means the whole system is already stationary in levels, and a rank in between means that many independent stationary combinations exist among the N individually non-stationary price series.

The trace and the maximum eigenvalue statistic test the same ranks against different alternatives. The trace test sets "rank <= r" against any larger rank, so it weighs all remaining eigenvalues together, and the maximum eigenvalue test against exactly one more relation, so it looks only at the next one. The rank is read from the first r that is not rejected, going up from 0. When the two disagree, the trace test is the more robust to non-normal errors (Cheung and Lai, 1993), and the disagreement itself says the evidence for the extra relation is weak. Both have low power in short samples and depend on the lag length and the deterministic terms, so a rank found in one window may not hold in the next.

**Also known as:** Johansen procedure, trace test, maximum eigenvalue test, cointegration rank test.

**References:**

- paper | Johansen, S. (1988). "Statistical Analysis of Cointegration Vectors." Journal of Economic Dynamics and Control, 12(2-3), 231-254.
- paper | Johansen, S. (1991). "Estimation and Hypothesis Testing of Cointegration Vectors in Gaussian Vector Autoregressive Models." Econometrica, 59(6), 1551-1580.
- paper | MacKinnon, J.G., Haug, A.A., & Michelis, L. (1999). "Numerical Distribution Functions of Likelihood Ratio Tests for Cointegration." Journal of Applied Econometrics, 14(5), 563-577.
- paper | Cheung, Y.-W. and Lai, K.S. (1993). "Finite-Sample Sizes of Johansen's Likelihood Ratio Tests for Cointegration." Oxford Bulletin of Economics and Statistics, 55(3), 313-328.

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to test. Defaults to "Adj Close".
- <u>det_order (int, optional):</u> Which deterministic term to include: -1 (none,
Johansen's case 1), 0 (an unrestricted constant, case 3) or 1 (a linear trend,
evaluated against the case 5 critical values). The critical values are those of
MacKinnon, Haug & Michelis (1999). Defaults to 0.
- <u>lags (int, optional):</u> The number of lagged first differences to include as
short-run dynamics. Defaults to 1.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
tickers tested jointly. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per candidate cointegration rank `r = 0, ..., N-1`, with the
corresponding eigenvalue, trace statistic, max-eigenvalue statistic, their 90%/95%/99%
critical values, and whether each is rejected at the 5% level. The estimated rank is the
first row (in rank order) that is NOT rejected. With fewer observations than the
VECM needs (the tickers times lags + 1, plus the tickers, plus 3) every row
is NaN.

**Notes:**

- Requires statsmodels (`pip install financetoolkit[econometrics]`).
- $$Y_{t}$$ holds the column levels (Adj Close by default), with $$k = 1$$ lag by default.
- The test runs statsmodels' `coint_johansen`.
- Related measures: `get_engle_granger_cointegration`, `get_johansen_restriction_test`, `get_vecm_forecast`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["V", "MA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

johansen = toolkit.econometrics.get_johansen_cointegration()

# The maximum eigenvalue statistic columns follow the same pattern as the trace ones.
johansen[["Eigenvalue", "Trace Statistic", "Trace Critical Value 5%", "Reject (Trace, 5%)"]]
```

Which returns:

|        |   Eigenvalue |   Trace Statistic |   Trace Critical Value 5% | Reject (Trace, 5%)   |
|:-------|-------------:|------------------:|--------------------------:|:---------------------|
| r <= 0 |       0.0107 |           13.8983 |                   15.4943 | False                |
| r <= 1 |       0.0003 |            0.3614 |                    3.8415 | False                |

---

## get_cointegrating_regression
Calculate the cointegrating regression for every ordered pair of tickers: the long-run hedge ratio of one price on another, estimated efficiently and with standard errors that are valid when the prices are cointegrated.

A cointegrating regression estimator gives the slope of one cointegrated price on another, the hedge ratio of a pairs trade, with a standard error that can be used to judge it. When two prices are cointegrated, the OLS slope of one on the other is consistent, it converges to the true long-run relation even faster than in an ordinary regression, but its standard errors and t-statistics are not valid: the regression errors are autocorrelated and correlated with the shocks of the regressor, which biases the slope in finite samples and makes its distribution non-standard. A cointegrating regression estimator corrects this. The estimators assume that the pair is cointegrated; a cointegration test, such as the Engle-Granger test, comes first.

The Dynamic OLS (DOLS) of Stock and Watson (1993) corrects the regression by adding leads and lags of the changes of the regressor. These soak up the correlation between the regression errors and the regressor's shocks, so that the remaining errors only need a correction for their autocorrelation. It is simple, as it is an ordinary regression with extra terms.

The formula for the Dynamic OLS regresses the dependent price on the independent one and p leads and p lags of its changes, fitted by OLS:

$$
A_{t} = \alpha + \beta \cdot B_{t} + \sum_{j=-p}^{p} \gamma_{j} \cdot \Delta B_{t-j} + e_{t}
$$

The covariance of the constant and the slope scales the OLS one by the long-run variance of the errors instead of their variance:

$$
\operatorname{cov}\left(\hat{\alpha}, \hat{\beta}\right) = \hat{\omega}^{2} \cdot (X' \cdot X)^{-1}
$$

Where $$A_{t}$$ and $$B_{t}$$ are the prices of the dependent and the independent ticker, $$\alpha$$ the constant, $$\beta$$ the long-run slope (the hedge ratio), $$\Delta B_{t}$$ the change of $$B_{t}$$, $$\gamma_{j}$$ the coefficients of the leads and lags, $$e_{t}$$ the error, X the matrix of all the regressors and $$\hat{\omega}^{2}$$ the Newey-West long-run variance of the residuals. The number of leads and lags p minimises the Bayesian information criterion (BIC) when it is not given. The slope's t-statistic is standard normal, with a two-sided p-value: a p-value below the significance level means the hedge ratio differs from 0, and the standard error gives its confidence interval. Too few leads and lags leave part of the bias, too many cost observations at both ends of the sample.

The Fully Modified OLS (FMOLS) of Phillips and Hansen (1990) corrects the OLS regression afterwards instead of adding terms to it: it removes the part of the dependent price that the regressor's shocks explain in the long run, and the bias that the correlation of those shocks with the errors leaves in the slope, with nonparametric estimates of the long-run covariances.

The formula for the Fully Modified OLS starts from the static OLS regression of the dependent on the independent price and pairs its residual $$\hat{u}_{t}$$ with the change of the regressor $$\Delta B_{t}$$ into $$w_{t}$$, for $$t = 2$$, ..., T:

$$
A_{t} = \alpha + \beta \cdot B_{t} + u_{t}
$$

It estimates the covariance $$\hat{\Sigma}$$ of $$w_{t}$$, the weighted sum $$\hat{\Lambda}$$ of its autocovariances up to the truncation lag l, and from them the long-run covariance $$\hat{\Omega}$$ and the one-sided long-run covariance $$\hat{\Delta}$$:

$$
\hat{\Sigma} = \frac{\sum_{t=2}^{T} w_{t} \cdot w'_{t}}{n}
$$

$$
\hat{\Lambda} = \sum_{s=1}^{l} \frac{\left(1 - \frac{s}{l + 1}\right) \cdot \sum_{t=s + 2}^{T} w_{t-s} \cdot w'_{t}}{n}
$$

$$
\hat{\Omega} = \hat{\Sigma} + \hat{\Lambda} + \hat{\Lambda}'
$$

$$
\hat{\Delta} = \hat{\Sigma} + \hat{\Lambda}
$$

The correction removes from the dependent price what the regressor's shocks explain in the long run, and the bias term $$\hat{\delta}^{+}$$ from the slope:

$$
A_{\text{plus},t} = A_{t} - \left(\frac{\hat{\omega}_{1,2}}{\hat{\omega}_{2,2}}\right) \cdot \Delta B_{t}
$$

$$
\hat{\delta}^{+} = \hat{\Delta}_{2,1} - \frac{\hat{\Delta}_{2,2} \cdot \hat{\omega}_{2,1}}{\hat{\omega}_{2,2}}
$$

$$
\hat{\theta} = (Z' \cdot Z)^{-1} \cdot (Z' \cdot A^{+} - n \cdot e_{2} \cdot \hat{\delta}^{+})
$$

The covariance of the estimates scales the OLS one by the long-run variance of the errors given the regressor's shocks:

$$
\omega_{c} = \hat{\omega}_{1,1} - \hat{\omega}_{1,2} \cdot \hat{\omega}_{2,2}^{-1} \cdot \hat{\omega}_{2,1}
$$

$$
\operatorname{cov}\left(\hat{\theta}\right) = \omega_{c} \cdot (Z' \cdot Z)^{-1}
$$

Where $$A_{t}$$ and $$B_{t}$$ are the prices of the dependent and the independent ticker, $$\alpha$$ the constant and $$\beta$$ the long-run slope (the hedge ratio), T the number of observations and $$n = T - 1$$, l the truncation lag, $$\hat{\omega}_{i,j}$$ and $$\hat{\Delta}_{i,j}$$ the elements of $$\hat{\Omega}$$ and $$\hat{\Delta}$$, $$\hat{\theta}$$ the estimates of the constant and the slope, $$Z_{t}$$ the regressors 1 and $$B_{t}$$ and $$e_{2}$$ the vector (0, 1)'. The slope's t-statistic is standard normal, with a two-sided p-value: a p-value below the significance level means the hedge ratio differs from 0. The estimate depends on the truncation lag l, and in small samples it can keep part of the bias that it corrects asymptotically.

The Canonical Cointegrating Regression (CCR) of Park (1992) transforms both series before the regression instead of correcting the estimates afterwards: the transformed series have errors that are no longer correlated with the regressor's shocks, so OLS on them is efficient and its t-statistics standard normal.

The formula for the Canonical Cointegrating Regression starts from the static OLS regression of the dependent on the independent price and pairs its residual $$\hat{u}_{t}$$ with the change of the regressor $$\Delta B_{t}$$ into $$w_{t}$$, for $$t = 2$$, ..., T:

$$
A_{t} = \alpha + \beta \cdot B_{t} + u_{t}
$$

It estimates the covariance $$\hat{\Sigma}$$ of $$w_{t}$$, the weighted sum $$\hat{\Lambda}$$ of its autocovariances up to the truncation lag l, and from them the long-run covariance $$\hat{\Omega}$$ and the one-sided long-run covariance $$\hat{\Delta}$$:

$$
\hat{\Sigma} = \frac{\sum_{t=2}^{T} w_{t} \cdot w'_{t}}{n}
$$

$$
\hat{\Lambda} = \sum_{s=1}^{l} \frac{\left(1 - \frac{s}{l + 1}\right) \cdot \sum_{t=s + 2}^{T} w_{t-s} \cdot w'_{t}}{n}
$$

$$
\hat{\Omega} = \hat{\Sigma} + \hat{\Lambda} + \hat{\Lambda}'
$$

$$
\hat{\Delta} = \hat{\Sigma} + \hat{\Lambda}
$$

Both series are transformed with these moments, the regressor with G and the dependent price with H:

$$
G = \hat{\Sigma}^{-1} \cdot \hat{\Gamma}_{2}
$$

$$
B_{\text{star},t} = B_{t} - G' \cdot w_{t}
$$

$$
H = G \cdot \hat{\beta}_{\text{OLS}} + \frac{e_{2} \cdot \hat{\omega}_{1,2}}{\hat{\omega}_{2,2}}
$$

$$
A_{\text{star},t} = A_{t} - H' \cdot w_{t}
$$

The OLS regression of the transformed dependent price on the transformed regressor gives the estimates and their covariance:

$$
\hat{\theta} = (Z'^{*} \cdot Z^{*})^{-1} \cdot Z'^{*} \cdot A^{*}
$$

$$
\omega_{c} = \hat{\omega}_{1,1} - \hat{\omega}_{1,2} \cdot \hat{\omega}_{2,2}^{-1} \cdot \hat{\omega}_{2,1}
$$

$$
\operatorname{cov}\left(\hat{\theta}\right) = \omega_{c} \cdot (Z'^{*} \cdot Z^{*})^{-1}
$$

Where $$A_{t}$$ and $$B_{t}$$ are the prices of the dependent and the independent ticker, $$\alpha$$ the constant and $$\beta$$ the long-run slope (the hedge ratio), $$\hat{\beta}_{\text{OLS}}$$ its static OLS estimate, T the number of observations and $$n = T - 1$$, l the truncation lag, $$\hat{\omega}_{i,j}$$ and $$\hat{\Delta}_{i,j}$$ the elements of $$\hat{\Omega}$$ and $$\hat{\Delta}$$, $$\hat{\Gamma}_{2}$$ the second column of $$\hat{\Delta}'$$, $$e_{2}$$ the vector (0, 1)', $$Z_{\text{star},t}$$ the regressors 1 and $$B_{\text{star},t}$$ and $$\hat{\theta}$$ the estimates of the constant and the slope. The slope's t-statistic is standard normal, with a two-sided p-value: a p-value below the significance level means the hedge ratio differs from 0. It shares the asymptotic properties of the Fully Modified OLS and, like it, depends on the truncation lag l.

**Also known as:**

- Dynamic OLS: DOLS, dynamic ordinary least squares, Stock-Watson estimator, long-run hedge ratio, cointegrating vector
- Fully Modified OLS: FMOLS, fully modified ordinary least squares, Phillips-Hansen estimator
- Canonical Cointegrating Regression: CCR, Park's canonical cointegrating regression

**References:**

- paper | Dynamic OLS: Stock, J.H. and Watson, M.W. (1993). "A Simple Estimator of Cointegrating Vectors in Higher Order Integrated Systems." Econometrica, 61(4), 783-820.
- paper | Fully Modified OLS: Phillips, P.C.B. and Hansen, B.E. (1990). "Statistical Inference in Instrumental Variables Regression with $$I(1)$$ Processes." Review of Economic Studies, 57(1), 99-125.
- paper | Canonical Cointegrating Regression: Park, J.Y. (1992). "Canonical Cointegrating Regressions." Econometrica, 60(1), 119-143.
- paper | Dynamic OLS: Schwert, G.W. (1989). "Tests for Unit Roots: A Monte Carlo Investigation." Journal of Business & Economic Statistics, 7(2), 147-159.
- library | Referenced against arch's [DynamicOLS](https://bashtage.github.io/arch/unitroot/generated/arch.unitroot.cointegration.DynamicOLS.html){:target="_blank"} (Dynamic OLS)
- library | Referenced against arch's [FullyModifiedOLS](https://bashtage.github.io/arch/unitroot/generated/arch.unitroot.cointegration.FullyModifiedOLS.html){:target="_blank"} (Fully Modified OLS)
- library | Referenced against arch's [CanonicalCointegratingReg](https://bashtage.github.io/arch/unitroot/generated/arch.unitroot.cointegration.CanonicalCointegratingReg.html){:target="_blank"} (Canonical Cointegrating Regression)

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Adj Close".
- <u>method (str, optional):</u> The estimator. Options are: "dynamic_ols" (Dynamic OLS),
"fully_modified_ols" (Fully Modified OLS), "canonical_cointegrating_regression"
(Canonical Cointegrating Regression). Defaults to "dynamic_ols".
- <u>leads_lags (int, optional):</u> The number of leads and of lags of the differenced
regressor in "dynamic_ols". Defaults to None, chosen by the BIC.
- <u>bandwidth (int, optional):</u> The truncation lag l of the long-run (co)variances.
Defaults to the Schwert (1989) rule of thumb, capped at (n - 5) // 3 for short samples.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
tickers paired up. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per ordered `(Dependent, Independent)` ticker pair, with the
intercept and slope, their standard errors, the slope's t-statistic and p-value, the
long-run variance and the bandwidth (and, for Dynamic OLS, the leads and lags).

**Notes:**

- `leads_lags` sets the leads and lags p of the Dynamic OLS; when it is not given, p is the
value from 0 to $$\left\lfloor T^{1/3}\right\rfloor$$ that minimises the BIC, every candidate fitted on the same
sample. `bandwidth` sets the truncation lag l of the long-run (co)variances, by default the
Schwert (1989) rule capped at $$\left\lfloor \frac{n - 5}{3}\right\rfloor$$.
- The slope's p-value is two-sided from the standard normal distribution.
- The estimators assume the pair is cointegrated; test that first with
`get_engle_granger_cointegration` or `get_johansen_cointegration`.
- The Dynamic OLS search uses as many leads as lags, where arch's DynamicOLS chooses
them separately; with the same leads, lags and bandwidth the results are equal.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

regression = toolkit.econometrics.get_cointegrating_regression(method="fully_modified_ols")

regression[["Intercept", "Slope", "Slope Standard Error", "Slope P-Value"]]
```

Which returns:

|     |     |   Intercept |   Slope |   Slope Standard Error |   Slope P-Value |
|:----|:----|------------:|--------:|-----------------------:|----------------:|
| KO  | PEP |      35.951 |  0.1389 |                 0.0687 |          0.0431 |
| PEP | KO  |     117.559 |  0.4902 |                 0.2451 |          0.0455 |

---

## get_ardl_bounds_test
Calculate the ARDL bounds test for every ordered pair of tickers: whether a long-run relation runs from the second ticker to the first, without first having to decide whether each series has a unit root.

The ARDL bounds test of Pesaran, Shin and Smith (2001) asks whether a long-run relation runs from one series to another: the null hypothesis is that there is no such level relationship, the alternative that there is. The Engle-Granger and Johansen tests need both series to be integrated of order one. The bounds test works whether the regressor is stationary, integrated or a mix, so the order of integration of each series does not have to be decided first. This helps where unit root tests are inconclusive.

The test fits an autoregressive distributed lag (ARDL) model in its error correction form, tests the lagged levels with an F-statistic and compares it with two bounds, one for a stationary and one for an integrated regressor.

The formula for the ARDL bounds test is as follows:

$$
\Delta y_{t} = c_{0} + c_{1} \cdot t + \pi_{y} \cdot y_{t-1} + \pi_{x} \cdot x_{t-1} + \sum_{i=1}^{p - 1} \phi_{i} \cdot \Delta y_{t-i} + \sum_{j=0}^{q - 1} \psi_{j} \cdot \Delta x_{t-j} + u_{t}
$$

$$
F = \frac{\frac{\text{SSR}_{\text{restricted}} - \text{SSR}}{2}}{\frac{\text{SSR}}{n - k}}
$$

$$
t = \frac{\hat{\pi}_{y}}{\text{SE}(\hat{\pi}_{y})}
$$

$$
\theta = -\frac{\hat{\pi}_{x}}{\hat{\pi}_{y}}
$$

Where y is the dependent and x the independent series. The first line is the conditional error correction form of an $$\text{ARDL}(p, q)$$, fitted by OLS, with the trend $$c_{1} \cdot t$$ only when one is included. F is the Wald F-statistic of $$\pi_{y} = 0$$ and $$\pi_{x} = 0$$ over n observations and k coefficients, and t guards against a degenerate relation with $$\pi_{y} = 0$$. $$\theta$$ is the long-run coefficient and $$\hat{\pi}_{y}$$ the speed of adjustment.

Above the upper bound a long-run relation exists either way, below the lower bound it does not, and in between the answer depends on the regressor's order of integration. The pair is cointegrated when F is above its upper bound and t below its upper bound, not cointegrated when F is below its lower bound or t above its lower bound, and inconclusive otherwise, at 5% with the asymptotic bounds of Pesaran, Shin and Smith (2001) for one regressor (case III with a constant, case V with a constant and trend).

**Also known as:** PSS bounds test, Pesaran-Shin-Smith bounds test.

**References:**

- paper | Pesaran, M.H., Shin, Y. and Smith, R.J. (2001). "Bounds Testing Approaches to the Analysis of Level Relationships." Journal of Applied Econometrics, 16(3), 289-326.
- paper | Pesaran, M.H. and Shin, Y. (1999). "An Autoregressive Distributed Lag Modelling Approach to Cointegration Analysis." In Strøm, S. (ed.), Econometrics and Economic Theory in the 20th Century, Cambridge University Press.
- library | Referenced against statsmodels' [UECMResults.bounds_test](https://www.statsmodels.org/stable/generated/statsmodels.tsa.ardl.UECMResults.bounds_test.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Adj Close".
- <u>regression (str, optional):</u> The deterministic terms. Options are: "c" (unrestricted
constant, case III), "ct" (unrestricted constant and trend, case V). Defaults to "c".
- <u>lags (int, optional):</u> The order p of the dependent series. Defaults to None, chosen by
the AIC.
- <u>exogenous_lags (int, optional):</u> The order q of the independent series. Defaults to
None, chosen by the AIC.
- <u>max_lag (int, optional):</u> The largest order the AIC search tries. Defaults to 4.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
tickers paired up. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per ordered `(Dependent, Independent)` ticker pair, with the
F-statistic and t-statistic with their 5% lower and upper bounds, the bounds decision
at 5% ("Cointegrated", "Not Cointegrated" or "Inconclusive"), the speed of
adjustment, the long-run coefficient and the orders p and q.

**Notes:**

- The bounds are asymptotic; statsmodels' `bounds_test` gives simulated finite-sample
p-values for the same F-statistic.
- The orders start at 1, so the regression always holds the current change of x
(statsmodels' order search also tries $$q = 0$$).
- y and x are the dependent and the independent ticker's column level (Adj Close by default). p and q are lags
and `exogenous_lags`, or by default the pair from 1 to `max_lag` (4 by default) that minimises the AIC on a
shared sample.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

ardl = toolkit.econometrics.get_ardl_bounds_test(period="weekly")

ardl[["F Statistic", "F Upper Bound 5%", "Bounds Decision (5%)", "Long-Run Coefficient"]]
```

Which returns:

|     |     |   F Statistic |   F Upper Bound 5% | Bounds Decision (5%)   |   Long-Run Coefficient |
|:----|:----|--------------:|-------------------:|:-----------------------|-----------------------:|
| KO  | PEP |        0.1158 |               5.73 | Not Cointegrated       |                 0.0174 |
| PEP | KO  |        1.5994 |               5.73 | Not Cointegrated       |                -0.5913 |

---

## get_johansen_restriction_test
Calculate the Johansen restriction tests per ticker: whether a ticker is part of the long-run relations of the group (exclusion) and whether it adjusts to them or leads (weak exogeneity).

The Johansen restriction tests ask what role each price plays in the long-run relations of a cointegrated group. Once the Johansen test finds r long-run relations among the prices, the VECM ΔYₜ = α·β'·Yₜ₋₁ + Σ(i=1..k) Γᵢ·ΔYₜ₋ᵢ + μ + εₜ splits them into β, the relations themselves, and α, the speed at which each price corrects a deviation. The exclusion test has as its null hypothesis that a ticker's row of β is zero, so it does not belong in any relation and can be dropped. The weak exogeneity test has as its null hypothesis that a ticker's row of α is zero, so it does not correct: the others move towards it, it leads price discovery and in a pairs trade it is the leg that does not revert.

The formula for the Johansen restriction tests is as follows:

$$
S_{i,j} = \frac{\sum_{t=1}^{T} R_{i,t} \cdot R'_{j,t}}{T}
$$

$$
\text{Det}\left(\lambda_{U} \cdot S_{1,1} - S_{1,0} \cdot S_{0,0}^{-1} \cdot S_{0,1}\right) = 0
$$

$$
\text{Det}\left(\lambda_{R} \cdot H' \cdot S_{1,1} \cdot H - H' \cdot S_{1,0} \cdot S_{0,0}^{-1} \cdot S_{0,1} \cdot H\right) = 0
$$

$$
\text{LR} = T \cdot \sum_{j=1}^{r} \ln\left(\frac{1 - \lambda_{R,j}}{1 - \lambda_{U,j}}\right)
$$

Where $$R_{0,t}$$ and $$R_{1,t}$$ are the residuals of $$\Delta Y_{t}$$ and $$Y_{t-1}$$ on $$\Delta Y_{t-1}$$, ..., $$\Delta Y_{t-k}$$ and the deterministic terms, Y the price levels, k the number of lags and Det the determinant. The unrestricted eigenvalues $$\lambda_{U,1}$$ to $$\lambda_{U,N}$$, from the largest to the smallest, solve the first problem; the restricted eigenvalues $$\lambda_{R}$$ of the exclusion of ticker i solve the second ($$\beta = H \cdot \phi$$, H the identity without column i). For the weak exogeneity of ticker i ($$\alpha = A \cdot \psi$$, A the identity without column i), the restricted eigenvalues $$\lambda_{R}$$ solve the same problem with $$S_{0,0}$$, $$S_{0,1}$$ and $$S_{1,1}$$ corrected for $$R_{0,t}$$ of ticker i, and $$S_{0,0}$$ and $$S_{0,1}$$ reduced to the other tickers.

LR is chi-squared with r degrees of freedom under the restriction, so a low p-value rejects it: the ticker belongs in the relations, or it does adjust to them.

**Also known as:** weak exogeneity test, long-run exclusion test.

**References:**

- paper | Johansen, S. and Juselius, K. (1990). "Maximum Likelihood Estimation and Inference on Cointegration - With Applications to the Demand for Money." Oxford Bulletin of Economics and Statistics, 52(2), 169-210.
- paper | Johansen, S. (1991). "Estimation and Hypothesis Testing of Cointegration Vectors in Gaussian Vector Autoregressive Models." Econometrica, 59(6), 1551-1580.

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Adj Close".
- <u>rank (int, optional):</u> The cointegration rank r, between 1 and the number of tickers
minus one. Defaults to None, the rank of the Johansen trace test at 5%.
- <u>det_order (int, optional):</u> Which deterministic term to include: -1 (none), 0 (an
unrestricted constant) or 1 (an unrestricted constant and trend). Defaults to 0.
- <u>lags (int, optional):</u> The number of lagged first differences k. Defaults to 1.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
tickers tested jointly. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per ticker, with the rank, the exclusion and weak exogeneity LR
statistics, their χ² p-values and whether each restriction is rejected at the 5%
level. When the trace test finds no cointegration (rank 0) the result is empty and the
reason is logged.

**Notes:**

- The statistics were checked against a direct numerical maximisation of the restricted
VECM likelihood. With `det_order` 1 the trend enters the short-run regression
(unrestricted), whereas `get_johansen_cointegration` detrends the levels first, so the
default rank can come from a slightly different model.
- Y holds the column levels (Adj Close by default), with $$k = 1$$ lag by default. r is the rank given, or by
default the rank of the Johansen trace test at 5%.
- Related measures: `get_johansen_cointegration`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["KO", "PEP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

restrictions = toolkit.econometrics.get_johansen_restriction_test(rank=1)

restrictions[["Exclusion Statistic", "Exclusion P-Value", "Weak Exogeneity Statistic", "Weak Exogeneity P-Value"]]
```

Which returns:

|     |   Exclusion Statistic |   Exclusion P-Value |   Weak Exogeneity Statistic |   Weak Exogeneity P-Value |
|:----|----------------------:|--------------------:|----------------------------:|--------------------------:|
| KO  |                1.0151 |              0.3137 |                      3.5952 |                    0.0579 |
| PEP |                3.8688 |              0.0492 |                      6.4527 |                    0.0111 |

---

## get_granger_causality
Calculate the Granger causality test for every ordered pair of tickers: whether the past returns of the second help predict the first beyond its own past.

Granger causality is a statement about predictive power, not true causation: one asset is said to Granger-cause another if past values of the first, combined with past values of the second itself, predict the second significantly better than past values of the second alone. The Granger causality test of Granger (1969) has as its null hypothesis that the past values of the first add nothing, the alternative that they help predict the second.

The formula for the Granger causality test is as follows:

$$
A_{t} = c + \sum_{i=1}^{p} a_{i} \cdot A_{t-i} + e_{t}
$$

$$
A_{t} = c + \sum_{i=1}^{p} a_{i} \cdot A_{t-i} + \sum_{i=1}^{p} b_{i} \cdot B_{t-i} + u_{t}
$$

$$
F = \frac{\frac{\text{RSS}_{r} - \text{RSS}_{u}}{p}}{\frac{\text{RSS}_{u}}{T - 2 \cdot p - 1}}
$$

Where the restricted regression comes first and the unrestricted second, A is the dependent and B the independent series, p the number of lags, $$\text{RSS}_{r}$$ and $$\text{RSS}_{u}$$ the residual sums of squares of the two regressions and T the number of observations after the lags. F is F-distributed with p and T - 2p - 1 degrees of freedom.

A low p-value means the past of B helps predict A. On daily data a significant result can reflect trading hours rather than information: of two markets that close at different times, the one that closes later already contains news the other only prices the next day, so it appears to predict it. The result also depends on the number of lags, so checking a few lag lengths shows how robust it is, and across many pairs some significant results arise by chance alone.

**Also known as:** Granger non-causality test.

**References:**

- paper | Granger, C.W.J. (1969). "Investigating Causal Relations by Econometric Models and Cross-Spectral Methods." Econometrica, 37(3), 424-438.
- library | Referenced against statsmodels' [grangercausalitytests](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.grangercausalitytests.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to test. Defaults to "Return", since
Granger causality assumes a stationary series (unlike the ADF/Engle-Granger tests, which
operate on price levels on purpose).
- <u>max_lag (int, optional):</u> The number of lags of both assets to include in the regressions.
Defaults to 5.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
tickers paired up. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per ordered `(Dependent, Independent)` ticker pair, with the
F-statistic, its p-value, and whether the independent ticker is found to
Granger-cause the dependent ticker at the 5% level -- Granger causality is inherently
directional, so both orderings of every pair are included.

**Notes:**

- A and B are the dependent and the independent ticker's column (Return by default), and p is `max_lag` (5 by
default).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CLUSD", "XLE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_granger_causality()
```

Which returns:

|       |       |   F-Statistic |   P-Value | Granger-Causes (5%)   |
|:------|:------|--------------:|----------:|:----------------------|
| CLUSD | XLE   |        4.2749 |    0.0007 | True                  |
| XLE   | CLUSD |        1.5533 |    0.1705 | False                 |

---

## get_fractional_difference
Calculate the fractional difference of the log prices per asset: a stationary series that keeps most of the memory of the prices, $$(1 - L)^{d}$$ with a d between 0 and 1.

The fractional difference of a series is a difference of a non-integer order d between 0 and 1: $$(1 - L)^{d}$$ with L the lag operator. A price series has a unit root, so models that need a stationary input usually take returns, the first difference ($$d = 1$$), which throws away the memory of the series: the return of today says nothing about where the price stands. López de Prado (2018) shows that a fractional d well below 1 already gives a stationary series that keeps most of that memory, with a correlation with the prices well above that of the returns.

The formula for the fractional difference is as follows:

$$
\omega_{k} = -\frac{\omega_{k-1} \cdot (d - k + 1)}{k}
$$

$$
\text{FFD}_{t} = \sum_{k=0}^{L} \omega_{k} \cdot X_{t-k}
$$

$$
\text{Expanding}_{t} = \sum_{k=0}^{t} \omega_{k} \cdot X_{t-k}
$$

$$
\text{Weight Loss}_{t} = \frac{\sum_{j=t + 1}^{n - 1} \left\lvert \omega_{j}\right\rvert}{\sum_{j=0}^{n - 1} \left\lvert \omega_{j}\right\rvert}
$$

Where $$X_{t}$$ is the log price and $$\omega_{k}$$ are the binomial weights of $$(1 - L)^{d}$$ (Hosking, 1981), starting at $$\omega_{0} = 1$$. The fixed-width window (FFD) sums up to L, the last lag whose weight is at least the threshold in absolute value, so every date has the same weights. The expanding window sums over the whole history up to t and is kept from the first date at which the Weight Loss, the share of the weight that falls before the start of the series over its n observations, is at most the threshold.

$$d = 0$$ returns the log prices and $$d = 1$$ the log returns; in between, the smaller d, the more memory the series keeps.

A fractional difference close to $$d = 0$$ stays close to the log prices and keeps most of their memory, while one close to $$d = 1$$ is the return: stationary, but no longer a sign of where the price stands. The threshold of the fixed-width window trades memory against length, as a lower threshold keeps more lags, so each value uses more of the history and the first values need a longer history. Check that the chosen $$d$$ gives a stationary series before modelling, as the memory it keeps is a choice, not a guarantee.

**Also known as:** fractional differentiation, FFD, fixed-width window fracdiff.

**References:**

- paper | López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, chapter 5 (Snippets 5.1 to 5.3).
- paper | Hosking, J.R.M. (1981). "Fractional Differencing." Biometrika, 68(1), 165-176.
- library | Referenced against RiskLabAI's [fractional_difference_std](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/data/differentiation/differentiation.py#L85){:target="_blank"}
- library | Referenced against RiskLabAI's [fractional_difference_fixed](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/data/differentiation/differentiation.py#L142){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to differentiate. Defaults to "Adj Close".
- <u>d (float, optional):</u> The order of differentiation, at least 0. Defaults to 0.4.
- <u>method (Literal["fixed_width", "expanding"], optional):</u> The window. Options are:
"fixed_width" (fixed-width window, FFD), "expanding" (expanding window). Defaults to
"fixed_width".
- <u>threshold (float &#124; None, optional):</u> The smallest absolute weight kept by the fixed-width
window, or the largest share of weight left out by the expanding window. Defaults to
None, which is 1e-5 for "fixed_width" and 0.01 for "expanding".
- <u>log_prices (bool, optional):</u> Whether to take the natural logarithm of the series first.
Pass False for a series that can be zero or negative, such as a rate. Defaults to True.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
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

pd.DataFrame: The fractionally differentiated series per asset and date, NaN for the
dates before the first full window.

**Notes:**

- Each asset is differentiated over the dates it has a value. With a threshold of 1e-5 the
fixed-width window spans about 3,400 observations for $$d = 0.2$$, 1,460 for $$d = 0.4$$ and 230
for $$d = 0.8$$, so a small d needs a long history: on a shorter one the result is NaN throughout. A
larger threshold shortens the window (1e-4: about 500, 280 and 64; 0.01: about 10).
- The weights, the skipped values and the series agree with RiskLabAI to 1e-14.
- Xₜ is the log of the column (Adj Close by default). The threshold is 1e-5 for the fixed-width window and
0.01 for the expanding window by default.
- Related measures: `get_minimum_fractional_difference`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_fractional_difference(d=0.4).tail(5)
```

Which returns:

| Date       |   AAPL |   MSFT |
|:-----------|-------:|-------:|
| 2025-12-24 | 0.237  | 0.2441 |
| 2025-12-26 | 0.2332 | 0.2418 |
| 2025-12-29 | 0.2345 | 0.2401 |
| 2025-12-30 | 0.2313 | 0.241  |
| 2025-12-31 | 0.2274 | 0.2327 |

---

## get_minimum_fractional_difference
Calculate the minimum order of fractional differentiation d that makes the log prices stationary, per asset: the smallest d at which the fixed-width fractional difference passes the Augmented Dickey-Fuller test, the stationary series that keeps the most memory of the prices (López de Prado, 2018, section 5.6).

The minimum order of fractional differentiation is the smallest d at which the fractionally differenced log prices are stationary. It gives the stationary series that keeps the most memory of the prices (López de Prado, 2018, section 5.6): every d is tried in steps from 0 to 1, the fixed-width fractional difference is tested with the Augmented Dickey-Fuller test, and the smallest d that passes is kept, together with the correlation of its series with the log prices, the memory kept.

The formula for the minimum fractional difference is as follows:

$$
X_{d} = \text{FFD}(X, d)
$$

$$
\text{Correlation} = \operatorname{corr}\left(X_{d}, X\right)
$$

Where X is the log price and FFD the fixed-width fractional difference of order d. The ADF test on $$X_{d}$$ uses a constant and lags chosen by the AIC, as in López de Prado's Snippet 5.4. The minimum d is the smallest d whose ADF p-value is below one minus the confidence level, refined in steps of a tenth of the step between the last d that fails and the first that passes. The Correlation is taken over the dates of $$X_{d}$$.

A small minimum d means the prices are close to stationary and keep most of their memory once differenced; a d close to 1 means little memory survives, as with returns.

**Also known as:** minimum FFD, optimal fractional differentiation.

**References:**

- paper | López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, section 5.6 (Snippet 5.4).
- paper | Dickey, D.A. and Fuller, W.A. (1979). "Distribution of the Estimators for Autoregressive Time Series with a Unit Root." Journal of the American Statistical Association, 74(366a), 427-431.
- library | Referenced against RiskLabAI's [find_optimal_ffd_simple](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/data/differentiation/differentiation.py#L273){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to test. Defaults to "Adj Close".
- <u>confidence (float, optional):</u> The confidence of the ADF test: the p-value has to be below
1 - confidence. Defaults to 0.95.
- <u>step (float, optional):</u> The step of the grid of d from 0 to 1. Defaults to 0.1.
- <u>threshold (float, optional):</u> The smallest absolute weight of the fixed-width window. At
1e-5 the window of d = 0.1 spans about 4,000 observations and at 1e-4 about 500, so
on a few years of data a small d leaves too few values to test. Defaults to 0.01.
- <u>max_lag (int &#124; None, optional):</u> The largest lag of the ADF lag search. Defaults to 1, as
López de Prado (2018) uses. None searches up to min(ceil(12·(n / 100)^(1/4)),
(n - 5) // 3) lags by AIC, which on daily data picks many lags, weakens the test and
pushes the minimum d towards 1.
- <u>log_prices (bool, optional):</u> Whether to take the natural logarithm of the series first.
Pass False for a series that can be zero or negative, such as a rate. Defaults to True.
- <u>grid (bool, optional):</u> Whether to return the ADF test, the correlation and the window
width for every d tried instead of the minimum d per asset. Defaults to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None, which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset, the Minimum d and, at that d, the ADF Statistic, P-Value, 5%
Critical Value, Correlation with the log prices, Window Width and Observations (NaN
when no d up to 1 passes); with grid=True the ADF Statistic, P-Value, Lags Used,
Observations, Critical Value 5%, Correlation, Window Width and Stationary per d.

**Notes:**

- Requires statsmodels (`pip install financetoolkit[econometrics]`) for the ADF test.
- RiskLabAI and López de Prado's Snippet 5.4 run the ADF test with a single lag and a weight
threshold of 0.01, the defaults here.
- A d whose window is longer than the history leaves fewer than 10 values to test and
shows NaN; pass a larger threshold or a longer history.
- X is the log of the column (Adj Close by default). d runs over 0, 0.1, ..., 1 by default (step), the
fixed-width window uses the weight threshold (0.01 by default) of `get_fractional_difference`, and the ADF
test of `get_unit_root_test` uses lags up to `max_lag` (1 by default) and a confidence level of 0.95 by default.
- Related measures: `get_fractional_difference`, `get_unit_root_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_minimum_fractional_difference()
```

Which returns:

|                   |      AAPL |      MSFT |
|:------------------|----------:|----------:|
| Minimum d         |    0.53   |    0.56   |
| ADF Statistic     |   -2.9108 |   -2.9734 |
| P-Value           |    0.0441 |    0.0375 |
| Critical Value 5% |   -2.8627 |   -2.8627 |
| Correlation       |    0.9917 |    0.9919 |
| Window Width      |   10      |    9      |
| Observations      | 2503      | 2504      |

---

## get_bubble_test
Calculate the GSADF test of Phillips, Shi and Yu (2015) or the SADF test of Phillips, Wu and Yu (2011) for explosive behaviour, a bubble, in the log prices, per asset.

A GSADF test asks whether a price grew explosively, faster than a random walk, at some point in the sample, as in a bubble, and the SADF test asks the same from a fixed starting point: the null hypothesis is a random walk, the alternative explosive behaviour somewhere in the sample. The ADF test looks for mean reversion (a left tail); these tests look at the right tail: a price that grows faster than a random walk, as in a bubble, gives a large positive ADF statistic over the window of the bubble.

The SADF test of Phillips, Wu and Yu (2011) runs the ADF regression on every window from the first observation that is at least the minimum window long and takes the largest statistic. The GSADF test of Phillips, Shi and Yu (2015) also moves the start of the window, so it finds a bubble that came after an earlier one collapsed.

The formula for the bubble test is as follows:

$$
\Delta y_{t} = \alpha + \beta \cdot y_{t-1} + \sum_{i=1}^{k} \gamma_{i} \cdot \Delta y_{t-i} + \epsilon_{t}
$$

$$
\text{ADF}(r_{1}, r_{2}) = \frac{\hat{\beta}}{\text{SE}(\hat{\beta})}
$$

$$
\text{SADF} = \max\left(\text{ADF}(0, r_{2})\right)
$$

$$
\text{GSADF} = \max\left(\text{BSADF}(r_{2})\right)
$$

$$
\text{BSADF}(r_{2}) = \max\left(\text{ADF}(r_{1}, r_{2})\right)
$$

Where $$y_{t}$$ is the log price over T observations, the regression runs on the observations $$r_{1}$$ to $$r_{2}$$ with k lagged differences, and $$w = \left\lfloor \left(0.01 + \frac{1.8}{\sqrt{T}}\right) \cdot T\right\rfloor$$ is the minimum window of PSY (2015). SADF takes the maximum over $$r_{2} \geq w - 1$$, GSADF over $$r_{2}$$ and BSADF over $$r_{1} \leq r_{2} - w + 1$$. The critical values and the p-value come from random walks $$y_{t} = y_{t-1} + \frac{1}{T} + \epsilon_{t}$$, with standard normal $$\epsilon_{t}$$ and the same T, w and k: the 90%, 95% and 99% quantiles of the simulated statistic and the share of simulated statistics at least as large.

A statistic above its critical value rejects the random walk in favour of explosive behaviour somewhere in the sample; which dates are explosive follows from the date-stamping of the bubble episodes.

**Also known as:** GSADF test, SADF test, PSY test, PWY test, right-tailed unit root test.

**References:**

- paper | Phillips, P.C.B., Shi, S. and Yu, J. (2015). "Testing for Multiple Bubbles: Historical Episodes of Exuberance and Collapse in the S&P 500." International Economic Review, 56(4), 1043-1078.
- paper | Phillips, P.C.B., Wu, Y. and Yu, J. (2011). "Explosive Behavior in the 1990s Nasdaq: When Did Exuberance Escalate Asset Values?" International Economic Review, 52(1), 201-226.
- paper | López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, section 17.4.2 (Snippets 17.1 to 17.4).
- library | Referenced against RiskLabAI's [get_gsadf_statistic](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/structural_breaks/structural_breaks.py#L486){:target="_blank"}
- library | Referenced against RiskLabAI's [simulate_psy_critical_values](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/structural_breaks/structural_breaks.py#L607){:target="_blank"}
- library | Referenced against statsmodels' [adfuller](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to test. Defaults to "Adj Close".
- <u>method (Literal["gsadf", "sadf"], optional):</u> The test. Options are: "gsadf" (generalized
sup ADF test, GSADF), "sadf" (forward sup ADF test, SADF). Defaults to "gsadf".
- <u>lag_order (int, optional):</u> The number of lagged differences k in every ADF regression.
Defaults to 0, as PSY (2015) use.
- <u>minimum_window (int &#124; None, optional):</u> The smallest window in observations. Defaults to
None, floor((0.01 + 1.8 / √T)·T).
- <u>simulations (int, optional):</u> The number of simulated random walks for the critical
values. Defaults to 2,000, as in - <u>PSY (2015):</u> the critical values serve every series of
the same length, so with 500 random walks the size of the test at 5% ranges from about
3.5% to 7% depending on the seed.
- <u>seed (int, optional):</u> The seed of the simulation. Defaults to 0.
- <u>log_prices (bool, optional):</u> Whether to take the natural logarithm of the series first.
Pass False for a series that can be zero or negative, such as a rate. Defaults to True.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None, which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The GSADF (or SADF) statistic, its simulated p-value, the 10%, 5% and 1%
critical values (the 90%, 95% and 99% quantiles), the observations, minimum window,
lag order and replications (the number of simulations), and whether the series is explosive at the 5% level, per
asset.

**Notes:**

- The test fits about (T - w)² / 2 regressions per series and as many per simulated path,
each from window sums of prefix sums: about 0.14 seconds per path for ten years of daily
data and 0.04 for five, so 2,000 simulations take about 5 minutes and 80 seconds, and
with two lagged differences about 60% longer. Ten years of weekly data take about 16 seconds;
monthly data, as in PSY (2015), a few. The critical values depend
only on T, w, the lag order, the simulations and the seed, so assets with the same
number of observations share one simulation, which is kept for the session.
- Each asset is tested over the dates it has a value.
- Every window statistic agrees with statsmodels' adfuller to 1e-10, and the simulated
critical values with those of PSY (2015, Table 1).
- yₜ is the log of the column (Adj Close by default), k is `lag_order` (0 by default) and the critical values
come from 2,000 simulated random walks by default.
- Related measures: `get_bubble_episodes`, `get_chow_dickey_fuller_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_bubble_test(period="weekly")
```

Which returns:

|                    |      NVDA |        KO |
|:-------------------|----------:|----------:|
| GSADF Statistic    |    1.5086 |    1.056  |
| P-Value            |    0.3165 |    0.6405 |
| Critical Value 10% |    1.9834 |    1.9834 |
| Critical Value 5%  |    2.2071 |    2.2071 |
| Critical Value 1%  |    2.8067 |    2.8067 |
| Observations       |  522      |  522      |
| Minimum Window     |   46      |   46      |
| Lags               |    0      |    0      |
| Replications       | 2000      | 2000      |
| Explosive (5%)     |    0      |    0      |

---

## get_bubble_episodes
Date-stamp the explosive episodes (bubbles) of the log prices, per asset, with the backward SADF (BSADF) sequence of Phillips, Shi and Yu (2015) or the forward ADF sequence of Phillips, Wu and Yu (2011).

Bubble episodes are the stretches of dates on which a price behaved explosively. The backward SADF (BSADF) sequence of Phillips, Shi and Yu (2015) date-stamps them: for every date, the BSADF statistic is the largest ADF statistic of the windows that end on that date, so it only uses data up to the date. It rises once the prices start to grow explosively and falls back when the bubble collapses. A bubble starts on the first date its statistic crosses above the critical value of that date and ends on the last date before it falls back. PSY (2015) show that the backward windows date-stamp a bubble that follows an earlier one, which the forward ADF sequence of Phillips, Wu and Yu (2011) misses.

The formula for the bubble episodes is as follows:

$$
\text{BSADF}(r_{2}) = \max\left(\text{ADF}(r_{1}, r_{2})\right)
$$

$$
\text{Bubble}(r_{2}) = 1 \quad \text{if } \text{BSADF}(r_{2}) > \text{CV}(r_{2})
$$

$$
\text{Minimum Duration} = \max\left(1, \text{Round}\left(\ln\left(T\right)\right)\right)
$$

Where $$y_{t}$$ is the log price over T observations, $$\text{ADF}(r_{1}, r_{2})$$ is the ADF statistic of the regression on the observations $$r_{1}$$ to $$r_{2}$$ and w the minimum window, as in the bubble test. The maximum runs over $$r_{1} \leq r_{2} - w + 1$$ (the backward sequence); the forward sequence takes $$\text{ADF}(0, r_{2})$$ instead. $$\text{CV}(r_{2})$$ is the quantile at the confidence level of the same statistic at $$r_{2}$$ over simulated random walks $$y_{t} = y_{t-1} + \frac{1}{T} + \epsilon_{t}$$.

An episode is a run of bubble dates of at least the minimum duration, by default the rounded $$\ln\left(T\right)$$ (delta * log(T) with $$\delta = 1$$ in PSY, 2015).

Read the episodes as dates, not as a single flag. An episode is only listed once its run of dates reaches the minimum duration, and its start is known in real time, as the statistic only uses data up to each date, while its end is only known once the statistic has fallen back. A bubble still running at the end of the sample ends on the last date, which says nothing about a collapse, and the critical values come from simulated random walks, so a different number of simulations or confidence level can move the episodes at the margin.

**Also known as:** BSADF, backward sup ADF, PSY date-stamping.

**References:**

- paper | Phillips, P.C.B., Shi, S. and Yu, J. (2015). "Testing for Multiple Bubbles: Historical Episodes of Exuberance and Collapse in the S&P 500." International Economic Review, 56(4), 1043-1078.
- paper | Phillips, P.C.B., Wu, Y. and Yu, J. (2011). "Explosive Behavior in the 1990s Nasdaq: When Did Exuberance Escalate Asset Values?" International Economic Review, 52(1), 201-226.
- library | Referenced against RiskLabAI's [get_bsadf_sequence](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/structural_breaks/structural_breaks.py#L434){:target="_blank"}
- library | Referenced against RiskLabAI's [get_bubble_episodes](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/structural_breaks/structural_breaks.py#L544){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to test. Defaults to "Adj Close".
- <u>method (Literal["gsadf", "sadf"], optional):</u> The sequence. Options are: "gsadf" (backward
sequence, BSADF of PSY), "sadf" (forward ADF sequence of PWY). Defaults to "gsadf".
- <u>lag_order (int, optional):</u> The number of lagged differences k in every ADF regression.
Defaults to 0.
- <u>minimum_window (int &#124; None, optional):</u> The smallest window in observations. Defaults to
None, floor((0.01 + 1.8 / √T)·T).
- <u>confidence (float, optional):</u> The confidence of the critical value per date. Defaults to
0.95.
- <u>minimum_duration (int &#124; None, optional):</u> The fewest observations an episode lasts.
Defaults to None, round(log(T)).
- <u>simulations (int, optional):</u> The number of simulated random walks for the critical
values. Defaults to 2,000, as in PSY (2015).
- <u>seed (int, optional):</u> The seed of the simulation. Defaults to 0.
- <u>log_prices (bool, optional):</u> Whether to take the natural logarithm of the series first.
Pass False for a series that can be zero or negative, such as a rate. Defaults to True.
- <u>time_series (bool, optional):</u> Whether to return the statistic, its critical value and
whether it is above it per date instead of the episodes. Defaults to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None, which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and episode, the Start and End date, the Duration in
observations, and the Peak Date and Peak Statistic (the largest statistic of the
episode); with time_series=True the BSADF (or ADF) statistic, Critical Value and Bubble
per date and asset.

**Notes:**

- The computation and its time are those of `get_bubble_test`, which shares the
simulation when called with the same settings.
- The critical value of a date is simulated for the observations up to it, so a date's
verdict only uses data up to that date.
- The critical value of a single date is lower than that of the GSADF test, which is the
largest statistic over all dates, so episodes can be dated while `get_bubble_test` does
not reject the random walk for the whole sample (as for NVDA below). PSY (2015) read
the dating as a monitoring device and the GSADF test as the verdict on the sample.
- An asset without an episode in the range, such as KO below, has no rows; a warning names
it, so the empty answer is not read as missing data.
- yₜ is the log of the column (Adj Close by default), the confidence level 95% and the simulations 2,000 by
default.
- Related measures: `get_bubble_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_bubble_episodes(period="weekly")
```

Which returns:

|      |   | Start                 | End                   |   Duration | Peak Date             |   Peak Statistic |
|:-----|:--|:----------------------|:----------------------|-----------:|:----------------------|-----------------:|
| NVDA | 1 | 2020-08-03/2020-08-09 | 2020-09-07/2020-09-13 |          6 | 2020-08-24/2020-08-30 |           1.0849 |
| NVDA | 2 | 2021-10-25/2021-10-31 | 2021-12-27/2022-01-02 |         10 | 2021-11-15/2021-11-21 |           1.409  |
| NVDA | 3 | 2023-05-22/2023-05-28 | 2023-07-31/2023-08-06 |         11 | 2023-06-12/2023-06-18 |           1.0915 |
| NVDA | 4 | 2024-01-29/2024-02-04 | 2025-01-20/2025-01-26 |         52 | 2024-06-10/2024-06-16 |           1.5086 |

---

## get_chow_dickey_fuller_test
Calculate the Chow-type Dickey-Fuller test for a switch from a random walk to explosive behaviour at an unknown date, per asset (López de Prado, 2018, section 17.3.3; Homm and Breitung, 2012).

The Chow-type Dickey-Fuller test asks whether a price switched from a random walk to explosive behaviour at a date that is not known in advance (Homm and Breitung, 2012; López de Prado, 2018, section 17.3.3): the null hypothesis is a random walk throughout, the alternative a bubble from some date on. Unlike the Chow test, which tests a known break in the coefficients of a regression, the break date is unknown and the alternative is a bubble.

The regression lets the log prices follow a random walk up to a break date and an explosive process after it, and the statistic is the t-statistic of the explosive coefficient. Every date in the middle of the sample is tried as the break.

The formula for the Chow-type Dickey-Fuller test is as follows:

$$
\Delta y_{t} = \delta \cdot y_{t-1} \cdot D_{t}(\tau) + \epsilon_{t}
$$

$$
D_{t}(\tau) = 1 \quad \text{if } t > \tau
$$

$$
D_{t}(\tau) = 0 \quad \text{if } t \leq \tau
$$

$$
\text{DFC}(\tau) = \frac{\hat{\delta}}{\text{SE}(\hat{\delta})}
$$

$$
\text{SDFC} = \max\left(\text{DFC}(\tau)\right)
$$

Where $$y_{t}$$ is the log price minus its first value, so the test does not depend on the level of the prices, $$\tau$$ is the break date and SE comes from the residuals of all $$T - 1$$ changes. SDFC is the supremum over the break dates (Andrews, 1993), over $$\tau$$ from $$\left\lfloor s \cdot T\right\rfloor$$ to $$T - 1 - \left\lfloor s \cdot T\right\rfloor$$, with s the share of the sample trimmed at each end.

A value of SDFC above its simulated critical value rejects a random walk throughout in favour of an explosive regime from the break date that maximizes the statistic. That date is the most likely start of the explosion, but the statistic is searched over many dates, so the critical values matter more than the raw number. The test assumes one switch that lasts to the end of the sample, so it describes a single break rather than a sequence of bubbles.

**Also known as:** DFC, SDFC, Chow-type Dickey-Fuller test, sup DFC, Homm-Breitung test.

**References:**

- paper | Homm, U. and Breitung, J. (2012). "Testing for Speculative Bubbles in Stock Markets: A Comparison of Alternative Methods." Journal of Financial Econometrics, 10(1), 198-231.
- paper | Andrews, D.W.K. (1993). "Tests for Parameter Instability and Structural Change With Unknown Change Point." Econometrica, 61(4), 821-856.
- paper | López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, section 17.4.1.

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to test. Defaults to "Adj Close".
- <u>trim (float, optional):</u> The share of observations at either end that is not tried as the
break date. Defaults to 0.15.
- <u>simulations (int, optional):</u> The number of simulated random walks for the critical
values. Defaults to 1000.
- <u>seed (int, optional):</u> The seed of the simulation. Defaults to 0.
- <u>log_prices (bool, optional):</u> Whether to take the natural logarithm of the series first.
Pass False for a series that can be zero or negative, such as a rate. Defaults to True.
- <u>time_series (bool, optional):</u> Whether to return DFC(τ) per break date instead of the test.
Defaults to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
assets. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None, which uses the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The SDFC statistic, the break date, the simulated p-value, the 10%, 5% and 1%
critical values (the 90%, 95% and 99% quantiles), the observations and replications (the number of simulations), and
whether the series turns explosive at the 5% level, per asset; with time_series=True
DFC(τ) per date and asset.

**Notes:**

- The test is right-tailed: a large positive statistic points to explosive behaviour after
the break date. A falling or mean-reverting series gives negative statistics.
- yₜ is the log of the column (Adj Close by default) minus its first value. The book writes the regression on
the log prices as they are; here their first value is subtracted, so the statistic does not change with the
price level.
- The critical values and the p-value come from Gaussian random walks of the same length started at zero,
1,000 by default, and s is trim (0.15 by default).
- Related measures: `get_chow_test`, `get_bubble_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA", "KO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_chow_dickey_fuller_test()
```

Which returns:

|                    | NVDA       | KO         |
|:-------------------|:-----------|:-----------|
| SDFC Statistic     | 2.7139     | 1.0338     |
| Break Date         | 2019-06-03 | 2023-10-05 |
| P-Value            | 0.004      | 0.21       |
| Critical Value 10% | 1.4845     | 1.4845     |
| Critical Value 5%  | 1.8067     | 1.8067     |
| Critical Value 1%  | 2.4087     | 2.4087     |
| Observations       | 2514       | 2514       |
| Replications       | 1000       | 1000       |
| Explosive (5%)     | True       | False      |

---

## get_long_memory_test
Test every series for long memory: whether its shocks fade so slowly that it is fractionally integrated, with a memory parameter d above 0 (persistent) or below 0 (anti-persistent), rather than having short memory as an ARMA process.

A long memory test asks whether a series has long memory: shocks that fade so slowly that its autocorrelations decay hyperbolically, like k^(2d - 1) at lag k, instead of exponentially as for an ARMA process. Such a series is fractionally integrated with a memory parameter d: differencing it d times, a fraction, leaves short memory. $$d = 0$$ is short memory, 0 < d < 0.5 long memory that is still stationary (persistent), -0.5 < d < 0 anti-persistence, d from 0.5 up to 1 a non-stationary but mean-reverting series and $$d = 1$$ a unit root. The test asks whether d differs from 0: the null hypothesis is short memory, the alternative long memory or anti-persistence. Lo (1991) finds little evidence of long memory in US stock returns, while Ding, Granger and Engle (1993) find it in the absolute returns of the S&P 500. The Hurst exponent of the series is $$d + 0.5$$, and the fractional difference removes the memory once d is known.

The Geweke-Porter-Hudak Estimator (GPH) of Geweke and Porter-Hudak (1983) estimates d from the periodogram near frequency zero. The spectral density of a fractionally integrated series rises like a power of the frequency towards zero, with d in the exponent, so the slope of the log periodogram on a function of the lowest frequencies estimates d. It needs no model for the short-run dynamics, as long as only frequencies close to zero are used.

The formula for the Geweke-Porter-Hudak Estimator starts from the periodogram I of the series at the m lowest Fourier frequencies $$\lambda_{j}$$, $$j = 1$$, ..., m:

$$
\lambda_{j} = \frac{2 \cdot \pi \cdot j}{n}
$$

$$
m = \left\lfloor n^{a}\right\rfloor
$$

$$
I(\lambda_{j}) = \frac{\left\lvert \sum_{t=1}^{n} (x_{t} - \bar{x}) \cdot \exp\left(-i \cdot \lambda_{j} \cdot t\right)\right\rvert^{2}}{2 \cdot \pi \cdot n}
$$

It estimates d as the least squares slope of the log periodogram on the log of the squared frequency term:

$$
\ln\left(I(\lambda_{j})\right) = c + d \cdot \left(-\ln\left(4 \cdot \sin\left(\frac{\lambda_{j}}{2}\right)^{2}\right)\right) + u_{j}
$$

The statistic divides d by its standard error, which depends only on the number of frequencies (Robinson, 1995a):

$$
\text{Standard Error} = \frac{\pi}{\sqrt{24 \cdot m}}
$$

$$
\text{Statistic} = \frac{d}{\text{Standard Error}}
$$

Where $$x_{t}$$ is the series, $$\bar{x}$$ its mean, n the number of observations, a the bandwidth power (0.5 by default), i the imaginary unit, c the constant and $$u_{j}$$ the error. Without long memory the Statistic is standard normal: the short memory null is rejected when the two-sided p-value is below the significance level, with d above 0 pointing to persistence and below 0 to anti-persistence. The bandwidth trades bias against variance: more frequencies lower the standard error, but let short-run autocorrelation bias d, so a strongly autocorrelated short-memory series can look like one with long memory.

The Local Whittle Estimator of Robinson (1995b), also called the Gaussian semiparametric estimator, estimates the memory parameter d, the fraction of differencing that leaves short memory (above 0 persistent, below 0 anti-persistent), from the periodogram at the lowest frequencies. Where the Geweke-Porter-Hudak (GPH) Estimator regresses the log periodogram on those frequencies, it maximises a local Whittle likelihood of the periodogram. It needs no assumption of normality and has a smaller variance than the log-periodogram regression for the same frequencies.

The formula for the Local Whittle Estimator starts from the periodogram I of the series at the m lowest Fourier frequencies $$\lambda_{j}$$, $$j = 1$$, ..., m:

$$
\lambda_{j} = \frac{2 \cdot \pi \cdot j}{n}
$$

$$
m = \left\lfloor n^{a}\right\rfloor
$$

$$
I(\lambda_{j}) = \frac{\left\lvert \sum_{t=1}^{n} (x_{t} - \bar{x}) \cdot \exp\left(-i \cdot \lambda_{j} \cdot t\right)\right\rvert^{2}}{2 \cdot \pi \cdot n}
$$

It estimates d as the value that minimises the concentrated local Whittle objective $$R(d)$$, searched between -0.5 and 1:

$$
R(d) = \ln\left(\frac{\sum_{j=1}^{m} \lambda_{j}^{2 \cdot d} \cdot I(\lambda_{j})}{m}\right) - \left(\frac{2 \cdot d}{m}\right) \cdot \sum_{j=1}^{m} \ln\left(\lambda_{j}\right)
$$

$$
\hat{d} = \operatorname*{arg\,min}\left(R(d)\right)
$$

The statistic divides that estimate by its standard error, which depends only on the number of frequencies:

$$
\text{Standard Error} = \frac{1}{2 \cdot \sqrt{m}}
$$

$$
\text{Statistic} = \frac{\hat{d}}{\text{Standard Error}}
$$

Where $$x_{t}$$ is the series, $$\bar{x}$$ its mean, n the number of observations, a the bandwidth power (0.5 by default) and i the imaginary unit. Without long memory the Statistic is standard normal: the short memory null is rejected when the two-sided p-value is below the significance level, with $$\hat{d}$$ above 0 pointing to persistence and below 0 to anti-persistence. As for the Geweke-Porter-Hudak Estimator, more frequencies lower the standard error but let short-run autocorrelation bias the estimate.

The Modified Rescaled Range Test of Lo (1991) is a test of long memory based on the rescaled range (R/S) of Hurst and Mandelbrot: the range of the cumulative deviations from the mean, divided by a standard deviation. The classical rescaled range also reacts to short-run autocorrelation, so it finds long memory where there is none. Lo replaced the standard deviation by a long-run standard deviation that absorbs the short-run autocorrelation, so that only long memory moves the statistic.

The formula for the Modified Rescaled Range Test starts from the partial sums $$S_{k}$$ of the deviations of the series from its mean and their range:

$$
S_{k} = \sum_{j=1}^{k} (x_{j} - \bar{x})
$$

It divides that range by the Newey-West long-run standard deviation $$\hat{\sigma}_{q}$$, with q lags and the autocovariances $$\hat{\gamma}_{j}$$:

$$
\hat{\sigma}_{q}^{2} = \hat{\gamma}_{0} + 2 \cdot \sum_{j=1}^{q} \left(1 - \frac{j}{q + 1}\right) \cdot \hat{\gamma}_{j}
$$

$$
V = \frac{\max\left(S_{k}\right) - \min\left(S_{k}\right)}{\hat{\sigma}_{q} \cdot \sqrt{n}}
$$

The number of lags q follows Andrews (1991) from the first autocorrelation $$\hat{\rho}$$ of the series:

$$
q = \left\lfloor \left(\frac{3 \cdot n}{2}\right)^{1/3} \cdot \left(\frac{2 \cdot \left\lvert \hat{\rho}\right\rvert}{1 - \hat{\rho}^{2}}\right)^{2/3}\right\rfloor
$$

Without long memory V follows the range of a Brownian bridge, with distribution function F, and the p-value is two-sided:

$$
F(v) = 1 + 2 \cdot \sum_{k=1}^{\infty} \left(1 - 4 \cdot k^{2} \cdot v^{2}\right) \cdot \exp\left(-2 \cdot k^{2} \cdot v^{2}\right)
$$

$$
\text{P Value} = 2 \cdot \min\left(F(V), 1 - F(V)\right)
$$

Where $$x_{j}$$ is the series, $$\bar{x}$$ its mean, n the number of observations, the maximum and minimum run over k, and $$\hat{\gamma}_{j}$$ are the autocovariances with n in the denominator. The short memory null is rejected when the p-value is below the significance level, which at 5% is when V lies below 0.809 or above 1.862 (Lo, 1991); a large V points to persistence, a small one to anti-persistence. The correction for short-run autocorrelation costs power: the more lags q, the harder it is to detect long memory.

**Also known as:**

- Geweke-Porter-Hudak Estimator: GPH, GPH test, log-periodogram regression
- Local Whittle Estimator: local Whittle, Gaussian semiparametric estimator, Robinson estimator
- Modified Rescaled Range Test: Lo's modified R/S, modified R/S test, Lo test

**References:**

- paper | Geweke-Porter-Hudak Estimator: Geweke, J. and Porter-Hudak, S. (1983). "The Estimation and Application of Long Memory Time Series Models." Journal of Time Series Analysis, 4(4), 221-238.
- paper | Geweke-Porter-Hudak Estimator: Robinson, P.M. (1995a). "Log-Periodogram Regression of Time Series with Long Range Dependence." The Annals of Statistics, 23(3), 1048-1072.
- paper | Local Whittle Estimator: Robinson, P.M. (1995b). "Gaussian Semiparametric Estimation of Long Range Dependence." The Annals of Statistics, 23(5), 1630-1661.
- paper | Modified Rescaled Range Test: Lo, A.W. (1991). "Long-Term Memory in Stock Market Prices." Econometrica, 59(5), 1279-1313.
- paper | Geweke-Porter-Hudak Estimator, Local Whittle Estimator, Modified Rescaled Range Test: Ding, Z., Granger, C.W.J. and Engle, R.F. (1993). "A Long Memory Property of Stock Market Returns and a New Model." Journal of Empirical Finance, 1(1), 83-106.
- paper | Modified Rescaled Range Test: Andrews, D.W.K. (1991). "Heteroskedasticity and Autocorrelation Consistent Covariance Matrix Estimation." Econometrica, 59(3), 817-858.

**Args:**

- <u>method (str, optional):</u> The test. Options are: "gph" (Geweke-Porter-Hudak Estimator, a log
periodogram regression), "local_whittle" (Local Whittle Estimator), "modified_rescaled_range"
(Modified Rescaled Range Test, Lo's modified R/S). Defaults to "gph".
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column. Defaults to "Return".
- <u>power (float, optional):</u> The bandwidth m = ⌊n^power⌋ of the GPH and local Whittle
tests, between 0 and 1: a larger power uses more frequencies, which lowers the
standard error but lets short memory bias d. Defaults to 0.5.
- <u>lags (int &#124; None, optional):</u> The lags q of the modified rescaled range. Defaults to
None, which takes Andrews' (1991) choice.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset, for the GPH and local Whittle tests the d, its Standard Error,
the Statistic, the P-Value, the Hurst Exponent (d + 0.5), the Frequencies m and the
Observations; for the modified rescaled range the Statistic V, the P-Value, the Lags
and the Observations.

**Notes:**

- The tests run on `column` (Return by default). `power` sets the bandwidth power a of the
Geweke-Porter-Hudak Estimator and the Local Whittle Estimator (m = floor(n^power)), and
`lags` the lags q of the Modified Rescaled Range Test instead of Andrews' (1991) choice.
- The Local Whittle Estimator searches d between -0.5 and 1.
- The test of volatility memory takes the absolute returns, for instance with
`Econometrics(data=returns.abs(), changes=None)`.
- A series needs 50 observations that are not all the same, and more than `lags`. An asset without them is
left out, with a warning.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_long_memory_test()
```

Which returns:

|                |      AAPL |      MSFT |
|:---------------|----------:|----------:|
| d              |   -0.0679 |   -0.0522 |
| Standard Error |    0.0907 |    0.0907 |
| Statistic      |   -0.7491 |   -0.5753 |
| P-Value        |    0.4538 |    0.5651 |
| Hurst Exponent |    0.4321 |    0.4478 |
| Frequencies    |   50      |   50      |
| Observations   | 2513      | 2513      |

---

## get_linear_regression
Calculate the rolling Linear Regression of a price series: the end point of the least-squares line over the window, its slope, intercept and angle, and the Time Series Forecast one period ahead.

A rolling linear regression fits a straight line through the prices of every window by ordinary least squares. Its end point is a moving average that lags less than a simple average, as it follows the trend of the window rather than its middle; Chande and Kroll call it the linear regression indicator. The slope of the line is the trend in price per period, and the Time Series Forecast extends the line by one period.

The formula for the Linear Regression is as follows:

$$
b_{1} = \frac{\sum \left(\left(x - \operatorname{mean}\left(x\right)\right) \cdot \left(\text{Close} - \operatorname{mean}\left(\text{Close}\right)\right)\right)}{\sum \left(x - \operatorname{mean}\left(x\right)\right)^{2}}
$$

$$
b_{0} = \operatorname{mean}\left(\text{Close}\right) - b_{1} \cdot \operatorname{mean}\left(x\right)
$$

$$
\text{Linear Regression} = b_{0} + b_{1} \cdot (\texttt{window} - 1)
$$

$$
\text{Time Series Forecast} = b_{0} + b_{1} \cdot \texttt{window}
$$

$$
\text{Angle} = \frac{\arctan\left(b_{1}\right) \cdot 180}{\pi}
$$

Where x is the time, 0, ..., $$n - 1$$ from the oldest price of a window of n prices to the latest, $$b_{1}$$ the Slope and $$b_{0}$$ the Intercept, the line at the oldest period of the window. The Linear Regression is the line at the latest period, the Time Series Forecast the line one period ahead and the Angle is in degrees.

A price above a rising regression line lies above the trend of the window, and a negative slope means the trend of the window points down.

**Also known as:** LINEARREG, linear regression indicator, end-point moving average, least squares moving average, LSMA, TSF, time series forecast.

**References:**

- paper | Chande, T.S. & Kroll, S. (1994). "The New Technical Trader." Wiley.
- library | Referenced against TA-Lib's [LINEARREG, LINEARREG_SLOPE, LINEARREG_INTERCEPT, LINEARREG_ANGLE, TSF](https://ta-lib.org/functions/linearreg.html){:target="_blank"}
- library | Referenced against Tulip Indicators' [linreg](https://tulipindicators.org/linreg){:target="_blank"}
- library | Referenced against pandas-ta-classic's [linreg](https://github.com/xgboosted/pandas-ta-classic/blob/0.9.0/pandas_ta_classic/overlap/linreg.py#L92){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str, optional):</u> The historical data column the statistic is calculated on: "Adj Close"
for the prices (the series as given with `Econometrics(data=...)`), "Close" for the
traded prices or "Return" for the returns (the changes of the series). Defaults to "Adj Close".
- <u>window (int, optional):</u> The number of periods the line is fitted over, at least 2.
Defaults to 14.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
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

pd.DataFrame:
Linear Regression, Slope, Intercept, Angle and Time Series Forecast.

**Notes:**

- The method takes the `column` series of the specified `period` and calculates the Linear Regression for each
asset, each over the dates it has a value. The first value needs a full window of data from the start date.
- The columns agree with TA-Lib's LINEARREG, `LINEARREG_SLOPE`, `LINEARREG_INTERCEPT`, `LINEARREG_ANGLE` and TSF.
- The slope is in price per period and the angle depends on the scale of the prices, so neither compares
across securities with different share prices; the Correlation Trend Indicator
(`toolkit.technicals.get_correlation_trend_indicator`) does.
- The window is 14 periods by default.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_linear_regression().xs("AAPL", level=1, axis="columns").tail(5)
```

Which returns:

| Date       |    Angle |   Intercept |   Linear Regression |   Slope |   Time Series Forecast |
|:-----------|---------:|------------:|--------------------:|--------:|-----------------------:|
| 2025-12-24 | -30.142  |     277.998 |             270.449 | -0.5807 |                269.868 |
| 2025-12-26 | -27.157  |     277.175 |             270.506 | -0.513  |                269.993 |
| 2025-12-29 | -23.7844 |     276.411 |             270.682 | -0.4407 |                270.241 |
| 2025-12-30 | -21.4583 |     275.809 |             270.7   | -0.3931 |                270.306 |
| 2025-12-31 | -17.2038 |     274.774 |             270.749 | -0.3096 |                270.44  |

---

## get_slope
Calculate the Slope of a price series: the average change in price per period over a window.

The slope of a price series is the rise over the run between the price a window ago and the latest price: the average change in price per period over the window. The slope over one period is the change from the previous close.

The formula for the Slope is as follows:

$$
\text{Slope} = \frac{\text{Close} - \text{Close}_{t-\text{window}}}{\texttt{window}}
$$

$$
\text{Angle} = \frac{\arctan\left(\text{Slope}\right) \cdot 180}{\pi}
$$

Where Close is the latest price, Close(t-window) the price a window ago and the Angle is in degrees.

Only the two ends of the window count, so a single unusual price at either end moves the slope; the least-squares slope of a linear regression uses every price of the window.

**Also known as:** rise over run, average change per period.

**References:**

- library | Referenced against pandas-ta-classic's [slope](https://github.com/xgboosted/pandas-ta-classic/blob/0.9.0/pandas_ta_classic/momentum/slope.py#L12){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str, optional):</u> The historical data column the statistic is calculated on: "Adj Close"
for the prices (the series as given with `Econometrics(data=...)`), "Close" for the
traded prices or "Return" for the returns (the changes of the series). Defaults to "Adj Close".
- <u>window (int, optional):</u> The number of periods between the two prices. Defaults to 1.
- <u>as_angle (bool, optional):</u> Whether to return the angle of the slope in degrees instead
of the slope. Defaults to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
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

pd.DataFrame:
Slope values, in price per period, or in degrees with `as_angle`.

**Notes:**

- The method takes the `column` series of the specified `period` and calculates the Slope for each asset, each
over the dates it has a value. The first value needs a full window of data from the start date.
- The slope agrees with pandas-ta-classic's slope, also as an angle in degrees (pandas-ta-classic
gives radians unless asked for degrees).
- The slope is in price per period, so it does not compare across securities with different share
prices.
- The window is 1 period by default.
- Related measures: `get_linear_regression`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_slope(window=5).tail(5)
```

Which returns:

| Date       |    AAPL |    MSFT |
|:-----------|--------:|--------:|
| 2025-12-24 |  0.3926 |  2.3604 |
| 2025-12-26 |  0.2412 |  0.7399 |
| 2025-12-29 |  0.0179 |  0.2341 |
| 2025-12-30 |  0.4205 |  0.5078 |
| 2025-12-31 | -0.0997 | -0.6407 |

---

## get_correlation
Calculate the Pearson Correlation of every series with another: how closely they move together, with the benchmark, another ticker of the Toolkit (or series of the data) or another price column of the same ticker, such as the high against the low.

The Pearson correlation measures how closely two series move together in a straight-line relation. It is +1 when the two series move up and down together, -1 when they move in opposite directions and around 0 when they are unrelated. A series can be correlated with the benchmark, another ticker or another price column of the same ticker, such as the high against the low.

The formula for the correlation is as follows:

$$
\text{Correlation} = \frac{\text{Covariance}(X, Y)}{\text{StdDev}(X) \cdot \text{StdDev}(Y)}
$$

Where X is the series of each asset and Y the series it is compared with, over the whole sample or over every rolling window.

The cross-correlation is the correlation with the other series shifted forward or back, which shows which of the two leads:

$$
\rho(k) = \operatorname{Corr}(X_{t},\; Y_{t+k}) \;\text{for}\; k = - \text{lags} \;\ldots \;\text{lags},\;\; \text{over the dates where both exist};\;\; \text{a large } \rho (k) \text{ at a positive } k \text{ means the asset moves first and the other series follows } k \text{ periods later}
$$

By default the correlation is that of the returns, so it shows whether the moves of two assets go together. On price levels (the adjusted close), two series that both trend have a high correlation even when their daily moves are unrelated, so it then shows whether two prices follow the same course rather than whether their returns are related.

**Also known as:** CORREL, Pearson correlation coefficient, cross-correlation, CCF.

**References:**

- paper | Pearson, K. (1895). "Notes on Regression and Inheritance in the Case of Two Parents." Proceedings of the Royal Society of London, 58, 240-242.
- paper | Box, G.E.P. and Jenkins, G.M. (1970). "Time Series Analysis: Forecasting and Control." Holden-Day, chapter 11.
- library | Referenced against TA-Lib's [CORREL](https://ta-lib.org/functions/correl.html){:target="_blank"}
- library | Referenced against pandas-ta-classic's [correl](https://github.com/xgboosted/pandas-ta-classic/blob/0.9.0/pandas_ta_classic/statistics/correl.py#L11){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str, optional):</u> The historical data column that is correlated: "Return" for the
returns (the changes of the series), "Adj Close" for the prices (the series as given
with `Econometrics(data=...)`) or another price column such as "High". Defaults to
"Return".
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window, at least 2.
Defaults to None, which calculates one value over the full history of every asset.
- <u>against (str &#124; None, optional):</u> What to correlate with: a ticker of the Toolkit (or a
series of the data), such as "Benchmark" or "MSFT", or another column of the same
ticker, such as "Low" with column="High". Defaults to None, which uses the
Benchmark or, without one, the second series.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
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
- <u>lags (int &#124; None, optional):</u> The largest lag of the cross-correlation, in both
directions. Defaults to None, which correlates the series on the same dates.

**Returns:**

pd.Series &#124; pd.DataFrame:
The correlation between -1 and 1 per asset, with `rolling` per date (a column per
asset) or with `lags` per lag (a column per asset). The series it is correlated with is left out, as its correlation with itself
is 1.

**Notes:**

- The method takes the `column` series of the specified `period` and correlates each asset with
`against` over the dates both have a value, so a cryptocurrency's weekends do not count against
a stock. The returns of two series are those between the dates both traded: the returns of the
dates only one of them traded are compounded into the next date both traded, so a coin's move
over the weekend is paired with the stock's move from Friday to Monday. With `rolling`, the first
value needs a full window of data from the start date.
- The rolling correlation agrees with TA-Lib's CORREL and pandas-ta-classic's correl, which take the
series as given; TA-Lib's default compares the high with the low.
- A window in which either series is flat has no correlation and is missing, where TA-Lib and pandas-ta-
classic give 0.
- X is the column series (Return by default) of each asset and Y that of against; the cross-correlation
applies with lags.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_correlation(rolling=30).tail(5)
```

Which returns:

| Date       |   AAPL |   MSFT |
|:-----------|-------:|-------:|
| 2025-12-24 | 0.4834 | 0.3484 |
| 2025-12-26 | 0.4882 | 0.3495 |
| 2025-12-29 | 0.5123 | 0.2947 |
| 2025-12-30 | 0.5132 | 0.3062 |
| 2025-12-31 | 0.4705 | 0.315  |

---

## get_percentile
Calculate the Percentile of a series: the value below which a given share of the observations lies, by default the median (0.5), such as the upper quartile (0.75).

A percentile of a series is the value below which a given share of its observations lies: the 0.5 quantile (the 50th percentile) is the median and the 0.75 quantile (the 75th percentile) the upper quartile. The rolling median is a moving average that a single outlier, such as one day with a spike, does not pull along, as it depends only on the order of the prices.

The formula for the Percentile is as follows:

$$
\text{Position} = \texttt{percentile} \cdot (n - 1)
$$

$$
\text{Linear} = y_{j} + (\text{Position} - j) \cdot (y_{j+1} - y_{j})
$$

$$
j = \left\lfloor \text{Position}\right\rfloor
$$

$$
\text{Nearest Rank} = y_{k-1}
$$

$$
k = \left\lceil \texttt{percentile} \cdot n\right\rceil
$$

Where n is the number of observations of the whole sample or of the rolling window and $$y_{0}$$ to $$y_{n-1}$$ are the values sorted from small to large, positions counted from 0. Linear interpolates between the two values around the position (Hyndman and Fan's definition 7); the 0.5 quantile is then the median, the middle value or the mean of the two middle values. Nearest Rank is the k-th smallest value (Hyndman and Fan's definition 1).

A percentile is a value on the scale of the series: the 0.05 percentile of returns is the return that only 5% of the observations fell below. The method matters for short series, as Linear interpolates between values while Nearest Rank jumps from one to the next, so the two differ most when n is small. A rolling percentile moves with its window, so compare it over the same window.

**Also known as:** PERCENTILE, MEDIAN, quantile, rolling quantile, moving percentile, moving median, simple moving median, SMM.

**References:**

- paper | Hyndman, R.J. & Fan, Y. (1996). "Sample Quantiles in Statistical Packages." The American Statistician, 50(4), 361-365.
- paper | Tukey, J.W. (1977). "Exploratory Data Analysis." Addison-Wesley, for running medians.
- library | Referenced against TA-Lib's [PERCENTILE](https://ta-lib.org/functions/percentile.html){:target="_blank"}
- library | Referenced against TA-Lib's [MEDIAN](https://ta-lib.org/functions/median.html){:target="_blank"}
- library | Referenced against pandas-ta-classic's [quantile](https://github.com/xgboosted/pandas-ta-classic/blob/0.9.0/pandas_ta_classic/statistics/quantile.py#L12){:target="_blank"}
- library | Referenced against pandas-ta-classic's [median](https://github.com/xgboosted/pandas-ta-classic/blob/0.9.0/pandas_ta_classic/statistics/median.py#L12){:target="_blank"}
- library | Referenced against finta's [SMM](https://github.com/peerchemist/finta/blob/v0.25/finta/finta.py#L13){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str, optional):</u> The historical data column the statistic is calculated on: "Adj Close"
for the prices (the series as given with `Econometrics(data=...)`), "Close" for the
traded prices or "Return" for the returns (the changes of the series). Defaults to "Adj Close".
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window, at least 1.
Defaults to None, which calculates one value over the full history of every asset.
- <u>percentile (float, optional):</u> The percentile as a decimal between 0 and 1. Defaults
to 0.5, the median.
- <u>method (str, optional):</u> The percentile definition. Options are: "linear" (Hyndman and
Fan's definition 7), "nearest_rank" (Hyndman and Fan's definition 1). Defaults to
"linear".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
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

pd.Series &#124; pd.DataFrame:
The percentile per asset, or with `rolling` per date (a column per asset).

**Notes:**

- The method takes the `column` series of the specified `period` and calculates the Percentile for each asset,
each over the dates it has a value. With `rolling`, the first value needs a full window of data from the
start date.
- The nearest rank agrees with TA-Lib's PERCENTILE, and the linear interpolation with pandas-ta-classic's
quantile. The linear 0.5 quantile, the median, agrees with TA-Lib's MEDIAN, pandas-ta-classic's median
and finta's SMM (whose default window is 9).
- The percentile is a decimal (0.5 is the median) where TA-Lib takes a percentage.
- The percentile is 0.5 and the method the linear interpolation by default.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_percentile(rolling=30).tail(5)
```

Which returns:

| Date       |    AAPL |    MSFT |
|:-----------|--------:|--------:|
| 2025-12-24 | 273.408 | 481.221 |
| 2025-12-26 | 273.408 | 481.221 |
| 2025-12-29 | 273.408 | 481.221 |
| 2025-12-30 | 273.408 | 481.221 |
| 2025-12-31 | 273.408 | 480.468 |

---

## get_percent_rank
Calculate the Percent Rank of a price series: the share of the earlier prices that are lower than the latest price, over the full history or a rolling window.

The Percent Rank of a price is the share of the earlier prices that are lower than it, which ranks the price within its history. A Percent Rank of 1 means the price is above every earlier price, a new high for the window, and 0 that it is at or below all of them. Connors uses it in ConnorsRSI to rank the latest return.

The formula for the Percent Rank is as follows:

$$
\text{Percent Rank} = \frac{\sum_{i=1}^{\texttt{window}} I_{i}}{\texttt{window}}
$$

$$
I_{i} = 1 \quad \text{if } \text{Close}_{t-i} < \text{Close}_{t}
$$

$$
I_{i} = 0 \quad \text{if } \text{Close}_{t-i} \geq \text{Close}_{t}
$$

Where $$\text{Close}_{t}$$ is the latest price and the window holds the earlier prices it is compared with: every earlier observation ($$n - 1$$ of them) over the full history, or the prices of the rolling window.

A Percent Rank near 1 marks a price close to the top of its range and near 0 one close to the bottom, without any assumption about the distribution of the prices, so an outlier moves it no more than any other price. Over a rolling window it works as a bounded oscillator: a value above 0.9 says the price is higher than 90% of the window, a stretched level for a mean-reversion strategy and a confirmation of strength for a trend follower. It only counts the order of the prices, not how far apart they are, so two very different rallies can share the same Percent Rank.

**Also known as:** PERCENTRANK, percentile rank, percent rank.

**References:**

- paper | Connors, L., Alvarez, C. & Radtke, M. (2012). "An Introduction to ConnorsRSI." Connors Research Trading Strategy Series.
- library | Referenced against TA-Lib's [PERCENTRANK](https://ta-lib.org/functions/percentrank.html){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str, optional):</u> The historical data column the statistic is calculated on: "Adj Close"
for the prices (the series as given with `Econometrics(data=...)`), "Close" for the
traded prices or "Return" for the returns (the changes of the series). Defaults to "Adj Close".
- <u>rolling (int &#124; None, optional):</u> The number of previous periods of a rolling window, at least 1.
Defaults to None, which ranks the latest value among every earlier one of every
asset.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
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

pd.Series &#124; pd.DataFrame:
The Percent Rank of the latest value as a decimal per asset, or with `rolling` per date
(a column per asset).

**Notes:**

- The method takes the `column` series of the specified `period` and calculates the Percent Rank for each asset,
each over the dates it has a value.
- The Percent Rank agrees with TA-Lib's PERCENTRANK divided by 100: a decimal between 0 and 1 where TA-Lib
gives a percentage.
- With `rolling`, the latest price is compared with the `rolling` prices before it, so the first value needs
`rolling` + 1 prices from the start date.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_percent_rank(rolling=100).tail(5)
```

Which returns:

| Date       |   AAPL |   MSFT |
|:-----------|-------:|-------:|
| 2025-12-24 |   0.83 |   0.2  |
| 2025-12-26 |   0.8  |   0.2  |
| 2025-12-29 |   0.82 |   0.2  |
| 2025-12-30 |   0.78 |   0.21 |
| 2025-12-31 |   0.73 |   0.13 |

---

## get_z_score
Calculate the Z-Score of a price series: the number of standard deviations the latest price lies above or below its average, over the full history or a rolling window.

The Z-Score of a price is the number of standard deviations it lies above or below its average. A rolling Z-Score of 2 puts the price two standard deviations above its average of the window, on the upper Bollinger Band of the same window measured with the sample standard deviation.

The formula for the Z-Score is as follows:

$$
\text{Z-Score} = \frac{\text{Close} - \text{Mean}(\text{Close})}{\text{StdDev}(\text{Close})}
$$

Where Mean(Close) and StdDev(Close) are the mean and the sample standard deviation (with $$n - 1$$ in the denominator) of the full history or of every rolling window.

A large absolute value marks a price far from its average: for normally distributed prices about 95% of the values lie within 2 of it, so a Z-Score beyond 2 or -2 is unusual and one beyond 3 rare. Prices are rarely normal and trend over time, so over the full history the Z-Score mostly reflects the trend; a rolling window compares the price with its recent range instead, which is how mean-reversion strategies use it, buying below -2 and selling above 2 for a price that returns to its average. It is in units of the dispersion of the window, so the same move gives a smaller Z-Score after a volatile stretch than after a calm one.

**Also known as:** standard score, ZSCORE.

**References:**

- library | Referenced against pandas-ta-classic's [zscore](https://github.com/xgboosted/pandas-ta-classic/blob/0.9.0/pandas_ta_classic/statistics/zscore.py#L12){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str, optional):</u> The historical data column the statistic is calculated on: "Adj Close"
for the prices (the series as given with `Econometrics(data=...)`), "Close" for the
traded prices or "Return" for the returns (the changes of the series). Defaults to "Adj Close".
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window, at least 2.
Defaults to None, which scores the latest value against the mean and standard deviation of the
full history of every asset.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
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

pd.Series &#124; pd.DataFrame:
The Z-Score of the latest value per asset, or with `rolling` per date (a column per
asset).

**Notes:**

- The method takes the `column` series of the specified `period` and calculates the Z-Score for each asset, each
over the dates it has a value. With `rolling`, the first value needs a full window of data from the start
date.
- The rolling Z-Score agrees with pandas-ta-classic's zscore; its `cdl_z` applies the same score to the open,
high, low and close.
- A window of flat prices has no standard deviation and is missing, where pandas-ta-classic gives 0.
- The `standardize` parameter instead standardizes every value of the result over the whole date range shown.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_z_score(rolling=30).tail(5)
```

Which returns:

| Date       |    AAPL |   MSFT |
|:-----------|--------:|-------:|
| 2025-12-24 | -0.2834 | 0.1807 |
| 2025-12-26 | -0.3665 | 0.2499 |
| 2025-12-29 | -0.2992 | 0.2546 |
| 2025-12-30 | -0.4439 | 0.4538 |
| 2025-12-31 | -0.7516 | 0.0311 |

---

## get_mean_absolute_deviation
Calculate the Mean Absolute Deviation of a price series: the average distance of the prices from their mean, over the full history or a rolling window.

The Mean Absolute Deviation of a price series is the average distance of the prices from their mean. It measures the dispersion of the prices like the standard deviation, but without squaring the deviations, so a single large deviation weighs less. Lambert's Commodity Channel Index divides by it.

The formula for the Mean Absolute Deviation is as follows:

$$
\text{Mean Absolute Deviation} = \frac{\sum_{i=0}^{n - 1} \left\lvert \text{Close}_{t-i} - \operatorname{mean}\left(\text{Close}\right)\right\rvert}{n}
$$

Where n is the number of observations of the full history or of the rolling window, and $$\operatorname{mean}\left(\text{Close}\right)$$ the average of those same observations.

The Mean Absolute Deviation is in the units of the price, so it compares only between series of a similar price level; dividing it by the mean gives a relative figure. For normally distributed prices it is about 0.8 times the standard deviation, and a ratio well below that points to a few large deviations, fat tails, that the standard deviation weighs more heavily. A rising rolling Mean Absolute Deviation shows the prices spreading out, as in a breakout or a sell-off, and a falling one a market that is settling into a range.

**Also known as:** AVGDEV, average deviation, mean deviation, MAD, MD.

**References:**

- paper | Lambert, D.R. (1980). "Commodity Channel Index: Tool for Trading Cyclic Trends." Commodities, October 1980.
- library | Referenced against TA-Lib's [AVGDEV](https://ta-lib.org/functions/avgdev.html){:target="_blank"}
- library | Referenced against pandas-ta-classic's [mad](https://github.com/xgboosted/pandas-ta-classic/blob/0.9.0/pandas_ta_classic/statistics/mad.py#L12){:target="_blank"}
- library | Referenced against pandas-ta-classic's [md](https://github.com/xgboosted/pandas-ta-classic/blob/0.9.0/pandas_ta_classic/statistics/md.py#L12){:target="_blank"}
- library | Referenced against Tulip Indicators' [md](https://tulipindicators.org/md){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str, optional):</u> The historical data column the statistic is calculated on: "Adj Close"
for the prices (the series as given with `Econometrics(data=...)`), "Close" for the
traded prices or "Return" for the returns (the changes of the series). Defaults to "Adj Close".
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window, at least 1.
Defaults to None, which calculates one value over the full history of every asset.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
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

pd.Series &#124; pd.DataFrame:
The Mean Absolute Deviation in price units per asset, or with `rolling` per date (a
column per asset).

**Notes:**

- The method takes the `column` series of the specified `period` and calculates the Mean Absolute Deviation for
each asset, each over the dates it has a value. With `rolling`, the first value needs a full window of data
from the start date.
- The rolling deviation agrees with TA-Lib's AVGDEV, pandas-ta-classic's mad and md (whose default window is
30) and Tulip Indicators' md.
- `toolkit.risk.get_mean_absolute_deviation` measures the daily returns within each period instead of
the prices of the full history or a rolling window.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_mean_absolute_deviation(rolling=14).tail(5)
```

Which returns:

| Date       |   AAPL |   MSFT |
|:-----------|-------:|-------:|
| 2025-12-24 | 2.5438 | 4.4227 |
| 2025-12-26 | 2.3046 | 4.653  |
| 2025-12-29 | 2.0477 | 4.4546 |
| 2025-12-30 | 1.8328 | 4.2249 |
| 2025-12-31 | 1.4702 | 3.8222 |

---

## get_standard_error
Calculate the Standard Error of the mean of a price series: how uncertain the average price is as an estimate of the mean, over the full history or a rolling window.

The standard error of the mean measures how uncertain the average of a series is as an estimate of its true mean. It is the standard deviation divided by the square root of the number of observations, so it shrinks as more observations are averaged.

The formula for the Standard Error is as follows:

$$
\text{Standard Error} = \frac{\text{StdDev}(\text{Close})}{\sqrt{n}}
$$

Where StdDev(Close) is the sample standard deviation (with $$n - 1$$ in the denominator) and n the number of observations of the full history or of the rolling window.

For a rolling window it is the uncertainty of the moving average as an estimate of the mean price of the window: the moving average plus and minus two standard errors spans roughly where that mean lies.

**Also known as:** STDERR, standard error of the mean, SEM.

**References:**

- library | Referenced against pandas-ta-classic's [stderr](https://github.com/xgboosted/pandas-ta-classic/blob/0.9.0/pandas_ta_classic/statistics/stderr.py#L12){:target="_blank"}
- library | Shares similar logic as Tulip Indicators' [stderr](https://tulipindicators.org/stderr){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str, optional):</u> The historical data column the statistic is calculated on: "Adj Close"
for the prices (the series as given with `Econometrics(data=...)`), "Close" for the
traded prices or "Return" for the returns (the changes of the series). Defaults to "Adj Close".
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window, at least 2.
Defaults to None, which calculates one value over the full history of every asset.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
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

pd.Series &#124; pd.DataFrame:
The Standard Error in price units per asset, or with `rolling` per date (a column per
asset).

**Notes:**

- The method takes the `column` series of the specified `period` and calculates the Standard Error for each
asset, each over the dates it has a value. With `rolling`, the first value needs a full window of data from
the start date.
- The rolling standard error agrees with pandas-ta-classic's stderr. Unlike this, Tulip Indicators' stderr uses
the population standard deviation (with n in the denominator), which is $$\sqrt{\frac{n - 1}{n}}$$ times this value.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_standard_error(rolling=14).tail(5)
```

Which returns:

| Date       |   AAPL |   MSFT |
|:-----------|-------:|-------:|
| 2025-12-24 | 0.7619 | 1.4639 |
| 2025-12-26 | 0.7182 | 1.4995 |
| 2025-12-29 | 0.6802 | 1.416  |
| 2025-12-30 | 0.6541 | 1.2939 |
| 2025-12-31 | 0.5702 | 1.2523 |

---

## get_entropy
Calculate the Entropy of a series, by default the returns: how irregular and unpredictable it is, from the sample entropy of Richman and Moorman to the entropies of encoded returns of López de Prado, over the full history or a rolling window.

An entropy measures how irregular and unpredictable a series is. It is low for a series that repeats itself, trends or is driven by a few cycles, and high for a series that looks like noise. The entropies come from information theory (Shannon, 1948) and from the study of physiological signals such as heart rate and EEG, where they tell regular rhythms from irregular ones; López de Prado (2018) applies them to financial series as features of how much structure the returns hold. They differ in what they count: matching stretches of values, the order of values, the spread of the power spectrum, or the symbols of encoded returns. On returns that are close to noise, the entropies sit near their maximum, so they are of most use to compare assets or periods with each other, such as a rolling value over time, rather than as an absolute level.

The Sample Entropy (SampEn) of Richman and Moorman (2000) is the negative logarithm of the conditional probability that two stretches of m values that are alike stay alike at the next value. It improves on the Approximate Entropy, which counts every stretch as a match of itself: leaving out these self-matches removes the bias towards regularity in short series and makes the value depend less on the length of the series.

The formula for the Sample Entropy first sets the tolerance r, a multiple c of the sample standard deviation of the series x (c is 0.2 by default):

$$
r = c \cdot \operatorname{std}\left(x\right)
$$

Two templates, the stretches of m values (2 by default) from positions i and j, are alike when their largest distance over the positions $$k = 0$$ to $$m - 1$$ is at most r:

$$
D_{m}(i, j) = \max\left(\left\lvert x(i + k) - x(j + k)\right\rvert\right)
$$

B counts the pairs of different templates of m values that are alike and A the same for $$m + 1$$ values, both over the same $$N - m$$ templates of the N values; the entropy is the negative logarithm of their ratio:

$$
\text{SampEn} = -\ln\left(\frac{A}{B}\right)
$$

A low Sample Entropy means stretches that are alike tend to stay alike, a regular series; a high value an irregular one. It has no unit and depends on m and r, so values are only comparable at the same settings. When no two templates match, as in a very short series, it is undefined.

The Approximate Entropy (ApEn) of Pincus (1991) is the average logarithmic likelihood that stretches of m values that are alike stay alike at the next value. It was built for the short and noisy series of clinical data, where the entropies of dynamical systems theory need far more observations.

The formula for the Approximate Entropy first sets the tolerance r, a multiple c of the sample standard deviation of the series x (c is 0.2 by default):

$$
r = c \cdot \operatorname{std}\left(x\right)
$$

Two templates, the stretches of m values (2 by default) from positions i and j, are alike when their largest distance over the positions $$k = 0$$ to $$m - 1$$ is at most r:

$$
D_{m}(i, j) = \max\left(\left\lvert x(i + k) - x(j + k)\right\rvert\right)
$$

$$C_{i}(m)$$ is the share of the templates of m values within r of template i, itself included, and $$\Phi(m)$$ the average of their logarithms:

$$
\Phi(m) = \operatorname{mean}\left(\ln\left(C_{i}(m)\right)\right)
$$

The entropy is the drop in $$\Phi$$ from templates of m values to templates of $$m + 1$$ values:

$$
\text{ApEn} = \Phi(m) - \Phi(m + 1)
$$

A low Approximate Entropy means a regular series, a high value an irregular one. Counting every template as a match of itself keeps the logarithms finite but biases the value towards regularity in short series and makes it depend on the length of the series; the Sample Entropy removes that bias.

The Permutation Entropy of Bandt and Pompe (2002) is the Shannon entropy of the ordinal patterns of a series: the order in which n values $$\tau$$ periods apart rank. It only looks at the order of the values, so it is robust to outliers and to any monotonic transformation of the series, and it is fast to calculate.

The formula for the Permutation Entropy takes the share $$p(\pi)$$ of the stretches of n values $$\tau$$ periods apart (3 values and 1 period by default) that have the ordinal pattern pi, and sums the Shannon entropy over the patterns:

$$
H = -\sum \left(p(\pi) \cdot \log_{2}\left(p(\pi)\right)\right)
$$

Divided by its maximum, the logarithm of the number of possible patterns n!, it lies between 0 and 1:

$$
\text{Normalized H} = \frac{H}{\log_{2}\left(\prod_{j=1}^{n} j\right)}
$$

A trending or repeating series has few patterns and a low entropy; white noise has every pattern equally often and the maximum, 1 when normalized. It ignores the size of the moves, so a series with the same order of values but larger swings has the same entropy.

The Spectral Entropy of Inouye et al. (1991) is the Shannon entropy of the power spectrum of a series, taken as a probability distribution over the frequencies. It measures how spread out the variance is over cycles of different lengths.

The formula for the Spectral Entropy turns the one-sided power spectral density $$P(f)$$ of the demeaned series, the periodogram or Welch's average of periodograms, into shares $$p(f)$$ of the total power:

$$
p(f) = \frac{P(f)}{\sum P}
$$

It then sums the Shannon entropy over the frequencies, and divides it by its maximum, the logarithm of the number of frequencies K:

$$
H = -\sum \left(p(f) \cdot \log_{2}\left(p(f)\right)\right)
$$

$$
\text{Normalized H} = \frac{H}{\log_{2}\left(K\right)}
$$

A series whose variance sits in a few cycles has a low Spectral Entropy; white noise, with the same power at every frequency, has the maximum, 1 when normalized. The periodogram is noisy, which raises the entropy of a short series; Welch's estimate smooths it at the cost of frequency resolution.

The Singular Value Decomposition Entropy (SVD Entropy) of Roberts, Penny and Rezek (1999) is the Shannon entropy of the singular values of the delay embedding of a series. It counts how many independent directions the stretches of n values need: a series driven by one smooth component needs few.

The formula for the Singular Value Decomposition Entropy takes the singular values $$\sigma_{k}$$, $$k = 1$$ to n, of the delay embedding, the matrix whose rows are the stretches of n values $$\tau$$ periods apart (3 values and 1 period by default), as shares $$s_{k}$$ of their sum:

$$
s_{k} = \frac{\sigma_{k}}{\sum_{k=1}^{n} \sigma_{k}}
$$

It then sums the Shannon entropy over the shares, and divides it by its maximum, the logarithm of n:

$$
H = -\sum_{k=1}^{n} s_{k} \cdot \log_{2}\left(s_{k}\right)
$$

$$
\text{Normalized H} = \frac{H}{\log_{2}\left(n\right)}
$$

A series with one dominant singular value, such as a smooth trend, has a low entropy; white noise spreads the singular values evenly and has the maximum, 1 when normalized.

The Shannon Entropy is the plug-in (maximum likelihood) estimate of the entropy rate of Shannon (1948) of the returns encoded into symbols, as López de Prado (2018) estimates it: the entropy of the words of L symbols, per symbol. The returns become symbols first: binary (1 for a rise and 0 for a fall, returns of 0 left out), by quantile (the decile of the return with 10 bins) or by standard deviation (the bucket of one standard deviation the return falls in).

The formula for the Shannon Entropy takes the share $$p(w)$$ of the overlapping words of L symbols (1 by default) that equal the word w, and divides their Shannon entropy by L:

$$
H = -\frac{\sum \left(p(w) \cdot \log_{2}\left(p(w)\right)\right)}{L}
$$

It is in bits per symbol: with the binary encoding the maximum is 1 bit, when rises and falls are equally likely and independent. A word length of 1 gives the entropy of the symbols themselves; longer words also capture the dependence between consecutive symbols but need a long series, as the estimate is biased downwards when the words are not each seen many times.

The Lempel-Ziv Entropy is the number of distinct phrases of the Lempel-Ziv (1978) parsing of the returns encoded into symbols, divided by the number of symbols, as López de Prado (2018) defines it: a measure of how compressible the series of symbols is. The returns become symbols first: binary (1 for a rise and 0 for a fall, returns of 0 left out), by quantile (the decile of the return with 10 bins) or by standard deviation (the bucket of one standard deviation the return falls in).

The formula for the Lempel-Ziv Entropy cuts the N symbols, from the start, into the shortest phrases not seen before, and counts them as $$N_{\text{phrases}}$$:

$$
H = \frac{N_{\text{phrases}}}{N}
$$

A redundant series of symbols is built from few, long phrases and has a low value; a random one needs many short phrases. The value has no unit and depends on the length of the series, so compare series of the same length.

The Kontoyiannis Entropy of Kontoyiannis, Algoet, Suhov and Wyner (1998) estimates the entropy rate of the returns encoded into symbols from the lengths of the longest matches with the past. It converges to the entropy rate for long series without a model of the dependence between symbols. The returns become symbols first: binary (1 for a rise and 0 for a fall, returns of 0 left out), by quantile (the decile of the return with 10 bins) or by standard deviation (the bucket of one standard deviation the return falls in).

The formula for the Kontoyiannis Entropy takes, at every position i of the first half of the N symbols, $$L_{i}$$: one more than the length of the longest stretch from position i that also starts in the i symbols before it. The entropy is the average of $$\frac{\log_{2}\left(i + 1\right)}{L_{i}}$$:

$$
H = \operatorname{mean}\left(\frac{\log_{2}\left(i + 1\right)}{L_{i}}\right)
$$

It is in bits per symbol. In a redundant series the matches are long and the entropy low, in a random series short. It runs over the first half of the series only, so it needs a long series.

The Share Entropy is the Shannon (1948) entropy of the values of a series, by default the prices, taken as shares of their sum: a measure of how evenly the series is spread over the window rather than of the order of its values.

The formula for the Share Entropy turns the n values $$x_{i}$$ into shares $$P_{i}$$ of their sum:

$$
P_{i} = \frac{x_{i}}{\sum_{j=1}^{n} x_{j}}
$$

It then sums the Shannon entropy over the shares, with the logarithm to the base b (2 by default, in bits), or divides the entropy in natural logarithms by its maximum, $$\ln\left(n\right)$$, when normalized:

$$
\text{Share Entropy} = -\sum_{i=1}^{n} P_{i} \cdot \log_{b}\left(P_{i}\right)
$$

$$
\text{Normalized Share Entropy} = -\frac{\sum_{i=1}^{n} P_{i} \cdot \ln\left(P_{i}\right)}{\ln\left(n\right)}
$$

It is at its maximum, the logarithm of n, when all values are equal and falls as they spread out, so for prices a lower entropy points to a larger move within the window. The shares are only probabilities for positive values, such as prices.

**Also known as:**

- Sample Entropy: SampEn
- Approximate Entropy: ApEn
- Permutation Entropy: ordinal pattern entropy
- Spectral Entropy: power spectral entropy
- Singular Value Decomposition Entropy: SVD entropy
- Shannon Entropy: plug-in entropy
- Lempel-Ziv Entropy: LZ entropy
- Kontoyiannis Entropy: match-length entropy estimator
- Share Entropy: ENTP, entropy of prices

**References:**

- paper | Sample Entropy: Richman, J.S. & Moorman, J.R. (2000). "Physiological time-series analysis using approximate entropy and sample entropy." American Journal of Physiology - Heart and Circulatory Physiology, 278(6), H2039-H2049.
- paper | Approximate Entropy: Pincus, S.M. (1991). "Approximate entropy as a measure of system complexity." Proceedings of the National Academy of Sciences, 88(6), 2297-2301.
- paper | Permutation Entropy: Bandt, C. & Pompe, B. (2002). "Permutation entropy: a natural complexity measure for time series." Physical Review Letters, 88(17), 174102.
- paper | Spectral Entropy: Inouye, T. et al. (1991). "Quantification of EEG irregularity by use of the entropy of the power spectrum." Electroencephalography and Clinical Neurophysiology, 79(3), 204-210.
- paper | Singular Value Decomposition Entropy: Roberts, S.J., Penny, W. & Rezek, I. (1999). "Temporal and spatial complexity measures for electroencephalogram based brain-computer interfacing." Medical & Biological Engineering & Computing, 37(1), 93-98.
- paper | Shannon Entropy, Share Entropy: Shannon, C.E. (1948). "A Mathematical Theory of Communication." Bell System Technical Journal, 27(3), 379-423.
- paper | Lempel-Ziv Entropy: Ziv, J. & Lempel, A. (1978). "Compression of individual sequences via variable-rate coding." IEEE Transactions on Information Theory, 24(5), 530-536.
- paper | Kontoyiannis Entropy: Kontoyiannis, I., Algoet, P.H., Suhov, Y.M. & Wyner, A.J. (1998). "Nonparametric entropy estimation for stationary processes and random fields, with applications to English text." IEEE Transactions on Information Theory, 44(3), 1319-1327.
- paper | Shannon Entropy, Lempel-Ziv Entropy, Kontoyiannis Entropy: López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, chapter 18.
- library | Referenced against nolds' [sampen](https://github.com/CSchoel/nolds/blob/0.6.3/nolds/measures.py#L699){:target="_blank"} (Sample Entropy)
- library | Referenced against antropy's [sample_entropy](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/entropy.py#L740){:target="_blank"} (Sample Entropy)
- library | Referenced against antropy's [app_entropy](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/entropy.py#L638){:target="_blank"} (Approximate Entropy)
- library | Referenced against antropy's [perm_entropy](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/entropy.py#L143){:target="_blank"} (Permutation Entropy)
- library | Referenced against antropy's [spectral_entropy](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/entropy.py#L315){:target="_blank"} (Spectral Entropy)
- library | Referenced against antropy's [svd_entropy](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/entropy.py#L437){:target="_blank"} (Singular Value Decomposition Entropy)
- library | Referenced against pandas-ta-classic's [entropy](https://github.com/xgboosted/pandas-ta-classic/blob/0.9.0/pandas_ta_classic/statistics/entropy.py#L13){:target="_blank"} (Share Entropy)
- library | Shares similar logic as RiskLabAI's [plug_in_entropy_estimator](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/entropy_features/plug_in.py#L10){:target="_blank"} (Shannon Entropy)
- library | Shares similar logic as RiskLabAI's [lempel_ziv_entropy](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/entropy_features/lempel_ziv.py#L6){:target="_blank"} (Lempel-Ziv Entropy)
- library | Shares similar logic as RiskLabAI's [kontoyiannis_entropy](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/features/entropy_features/kontoyiannis.py#L57){:target="_blank"} (Kontoyiannis Entropy)

**Args:**

- <u>method (str, optional):</u> The entropy. Options are: "sample" (Sample Entropy),
"approximate" (Approximate Entropy), "permutation" (Permutation Entropy),
"spectral" (Spectral Entropy), "svd" (Singular Value Decomposition Entropy, SVD),
"shannon" (Shannon Entropy, the entropy rate of the encoded returns), "lempel_ziv"
(Lempel-Ziv Entropy), "kontoyiannis" (Kontoyiannis Entropy), "share" (Share Entropy,
the values as shares of their sum). Defaults to "sample".
- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str &#124; None, optional):</u> The historical data column the entropy is calculated on.
Options are: "Return" (the returns, the changes of the series), "Adj Close" (the
prices, the series as given with `Econometrics(data=...)`), "Close" (the traded
prices). Defaults to None, which uses "Adj Close" for the share entropy, whose
values must be positive, and "Return" for the others.
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window, at least the
shortest window with a value: order + 2 for the sample and approximate entropy (4 by
default), (order - 1) * delay + 1 for the permutation and SVD entropy (3 by default),
word_length for the Shannon entropy and 2 otherwise. Defaults to None, which
calculates one value over the full history of every asset.
- <u>order (int &#124; None, optional):</u> The template length m of the sample and approximate
entropy or the number of values n of the permutation and SVD entropy. Defaults to
None, which uses 2 for the sample and approximate and 3 for the permutation and
SVD entropy.
- <u>delay (int, optional):</u> The number of periods between the values of a pattern of the
permutation and SVD entropy. Defaults to 1.
- <u>tolerance (float, optional):</u> The tolerance r of the sample and approximate entropy
as a multiple of the standard deviation (ddof=1). Defaults to 0.2.
- <u>normalize (bool, optional):</u> Whether to divide the permutation, spectral, SVD and share
entropy by their maximum, so they lie between 0 and 1. Defaults to True.
- <u>base (float, optional):</u> The base of the logarithm of the share entropy when it is not
normalized. Defaults to 2.0, in bits.
- <u>estimator (str, optional):</u> The power spectrum of the spectral entropy. Options are:
"periodogram" (the periodogram), "welch" (segments of 256 periods with a Hann
window). Defaults to "periodogram".
- <u>encoding (str, optional):</u> The encoding of the Shannon, Lempel-Ziv and Kontoyiannis
entropy. Options are: "binary" (the direction), "quantile" (the quantile of the
return), "sigma" (the standard deviation bucket of the return). Defaults to
"binary".
- <u>bins (int, optional):</u> The number of quantiles of the quantile encoding. Defaults to 10.
- <u>word_length (int, optional):</u> The number of symbols per word of the Shannon entropy.
Defaults to 1.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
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

pd.Series &#124; pd.DataFrame:
The entropy per asset, or with `rolling` per date (a column per asset). The sample,
approximate and Lempel-Ziv entropies have no unit; the others are in bits (per symbol),
the share entropy in units of its base, or between 0 and 1 when normalized.

**Notes:**

- Each asset is measured over the dates it has a value. With `rolling`, the first value
needs a full window of data from the start date.
- The sample and approximate entropy compare every template with every other one, so
their time grows with the square of the number of observations: about 0.1 seconds for
ten years of daily returns, and about 2 seconds for a rolling window of a year over ten
years (6 seconds for a window of two years).
- The sample entropy is NaN when no two templates match (a very short series), where
nolds and antropy give infinity. Unlike antropy, the tolerance uses the sample standard deviation
(with $$n - 1$$ in the denominator) and includes a distance of exactly r, as in Richman and Moorman.
- The Shannon entropy counts every overlapping word, the last one included.
- In the formulas c is `tolerance`, m and n are `order`, $$\tau$$ is `delay`, L is `word_length` and b
is `base`; the normalized forms apply with `normalize`. The power spectrum of the Spectral Entropy
is `estimator`: the periodogram, or Welch's estimate with segments of 256 periods and a Hann
window. The returns are encoded by `encoding`, with `bins` quantiles for the quantile encoding;
the standard deviation encoding counts the buckets from the lowest return.
- The rolling share entropy, not normalized, agrees with pandas-ta-classic's entropy (window 10, base 2). A
window with a negative value or a sum of 0 has no share entropy.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT", "NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_entropy(method="permutation", rolling=252).tail(5)
```

Which returns:

| Date       |   AAPL |   MSFT |   NVDA |
|:-----------|-------:|-------:|-------:|
| 2025-12-24 | 0.9984 | 0.9911 | 0.9997 |
| 2025-12-26 | 0.998  | 0.9919 | 0.9995 |
| 2025-12-29 | 0.9982 | 0.9919 | 0.9993 |
| 2025-12-30 | 0.998  | 0.9921 | 0.9992 |
| 2025-12-31 | 0.9981 | 0.9919 | 0.9992 |

---

## get_lempel_ziv_complexity
Calculate the Lempel-Ziv Complexity of a series, by default of the direction of the returns: the number of new patterns needed to write the series down, over the full history or a rolling window.

The Lempel-Ziv Complexity of a series counts the number of new patterns needed to write it down. The series, by default the direction of the returns, is encoded into symbols (1 for a rise and 0 for a fall) and parsed from the start into phrases, each the longest stretch that can be copied from earlier in the series plus one new symbol. A series that repeats itself needs few phrases, a random one many.

The formula for the normalized Lempel-Ziv Complexity is as follows:

$$
\text{Normalized c}(N) = \frac{c(N) \cdot \log_{k}\left(N\right)}{N}
$$

Where $$c(N)$$ is the number of phrases of the Lempel-Ziv (1976) parsing of the N symbols and k the number of possible symbols: 2 for the binary encoding, the number of bins for the quantile encoding and the number of distinct symbols for the $$\sigma$$ encoding.

Normalized, the complexity approaches 1 for independent, equally likely symbols and falls towards 0 for a regular series, so on returns that are close to noise it is close to 1 and of use to compare assets or periods with each other.

**Also known as:** LZ complexity, LZ76, LZC.

**References:**

- paper | Lempel, A. & Ziv, J. (1976). "On the complexity of finite sequences." IEEE Transactions on Information Theory, 22(1), 75-81.
- paper | Kaspar, F. & Schuster, H.G. (1987). "Easily calculable measure for the complexity of spatiotemporal patterns." Physical Review A, 36(2), 842-848.
- paper | López de Prado, M. (2018). "Advances in Financial Machine Learning." Wiley, chapter 18.
- library | Referenced against antropy's [lziv_complexity](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/entropy.py#L915){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str, optional):</u> The historical data column that is encoded: "Return" for the
returns (the changes of the series), "Adj Close" for the prices (the series as given
with `Econometrics(data=...)`) or "Close" for the traded prices. Defaults to "Return".
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window, at least 2.
Defaults to None, which calculates one value over the full history of every asset.
- <u>encoding (str, optional):</u> The encoding. Options are: "binary" (1 for a positive and 0 for
a negative value, values of 0 left out), "quantile" (the quantile of the value),
"sigma" (the bucket of one standard deviation the value falls in). Defaults to
"binary".
- <u>bins (int, optional):</u> The number of quantiles of the quantile encoding. Defaults to 10.
- <u>normalize (bool, optional):</u> Whether to normalize the number of phrases by N / log_k(N).
Defaults to True.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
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

pd.Series &#124; pd.DataFrame:
The (normalized) complexity per asset, or with `rolling` per date (a column per asset).

**Notes:**

- Each asset is measured over the dates it has a value. With `rolling`, the first value
needs a full window of data from the start date.
- It equals antropy's `lziv_complexity` of the same symbols; antropy leaves the encoding to
the user (such as above or below the median, which for returns is close to the sign).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT", "NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_lempel_ziv_complexity(rolling=252).tail(5)
```

Which returns:

| Date       |   AAPL |   MSFT |   NVDA |
|:-----------|-------:|-------:|-------:|
| 2025-12-24 | 1.0763 | 1.1396 | 1.1396 |
| 2025-12-26 | 1.0763 | 1.108  | 1.1396 |
| 2025-12-29 | 1.0763 | 1.108  | 1.1396 |
| 2025-12-30 | 1.0763 | 1.108  | 1.1396 |
| 2025-12-31 | 1.0763 | 1.108  | 1.1396 |

---

## get_hjorth_parameters
Calculate the Hjorth parameters of a series, by default the returns: its Activity, Mobility and Complexity, and the number of times it crosses zero, over the full history or a rolling window.

The Hjorth parameters describe a series, by default the returns, with three numbers that Hjorth (1970) introduced for EEG signals: its Activity, Mobility and Complexity. The Activity is the variance. The Mobility, the standard deviation of the changes relative to that of the series, is a mean frequency. The Complexity compares the Mobility of the changes with that of the series and grows as the series looks less like a single smooth wave. The Zero Crossings count how often the series changes sign.

The formula for the Hjorth parameters is as follows:

$$
\text{Activity} = \operatorname{var}\left(x\right)
$$

$$
\text{Mobility} = \sqrt{\frac{\operatorname{var}\left(D_{1}\right)}{\operatorname{var}\left(x\right)}}
$$

$$
\text{Complexity} = \frac{\sqrt{\frac{\operatorname{var}\left(D_{2}\right)}{\operatorname{var}\left(D_{1}\right)}}}{\text{Mobility}}
$$

Where x is the series, $$D_{1}$$ its first and $$D_{2}$$ its second differences and var the sample variance (with $$n - 1$$ in the denominator). The Zero Crossings are the number of sign changes of x, values of exactly 0 skipped.

The Mobility is about Sqrt(2) = 1.41 for independent returns, lower when returns persist and higher when they alternate.

**Also known as:** Hjorth activity, Hjorth mobility, Hjorth complexity.

**References:**

- paper | Hjorth, B. (1970). "EEG analysis based on time domain properties." Electroencephalography and Clinical Neurophysiology, 29(3), 306-310.
- library | Referenced against antropy's [hjorth_params](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/entropy.py#L1126){:target="_blank"}
- library | Referenced against antropy's [num_zerocross](https://github.com/raphaelvallat/antropy/blob/v0.2.3/src/antropy/entropy.py#L1033){:target="_blank"}

**Args:**

- <u>period (str &#124; None, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or
yearly). Defaults to None, which uses "daily".
- <u>column (str, optional):</u> The historical data column the parameters are calculated on:
"Return" for the returns (the changes of the series), "Adj Close" for the prices
(the series as given with `Econometrics(data=...)`) or "Close" for the traded
prices. Defaults to "Return".
- <u>rolling (int &#124; None, optional):</u> The number of periods of a rolling window, at least 4.
Defaults to None, which calculates the parameters over the full history of every asset.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which uses
the rounding of the Toolkit (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame:
The Activity, Mobility, Complexity and Zero Crossings per asset (a row per asset), or
with `rolling` per date ((parameter, asset) columns).

**Notes:**

- Each asset is measured over the dates it has a value. With `rolling`, the first value
needs a full window of data from the start date.
- Unlike this, antropy uses the population variance (with n in the denominator), which changes the Mobility and
Complexity by less than 0.1% for 1,000 observations, and counts a value of 0 as
positive in its zero crossings.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["AAPL", "MSFT", "NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_hjorth_parameters()
```

Which returns:

|      |   Activity |   Mobility |   Complexity |   Zero Crossings |
|:-----|-----------:|-----------:|-------------:|-----------------:|
| AAPL |     0.0003 |     1.4058 |       1.228  |              611 |
| MSFT |     0.0003 |     1.4267 |       1.2057 |              625 |
| NVDA |     0.0011 |     1.4484 |       1.2098 |              619 |

---

## get_spectral_density
Calculate the spectral density of every series: how much of its variance comes from cycles of each length, so a peak marks a cycle in the series.

The spectral density splits the variance of a series over frequencies, from slow cycles (a frequency near 0) to the fastest one that can be seen, a cycle of two periods (0.5). A frequency f is a cycle of $$\frac{1}{f}$$ periods: 0.25 on quarterly data is a yearly season, and 0.03 to 0.17 on quarterly data the business cycle of 1.5 to 8 years (6 to 32 quarters, Baxter and King, 1999). Returns without memory have a flat density, as white noise has the same power at every frequency; a peak at a frequency shows a cycle, and a density that rises towards 0 shows persistence. Where the autocorrelation function shows the dependence of a series lag by lag, the spectral density shows it cycle by cycle.

The Periodogram of Schuster (1898), introduced to search for hidden periodicities in meteorological data, is the squared size of the discrete Fourier transform of the series at each frequency: how strongly the series correlates with a sine and cosine wave of that frequency.

The formula for the Periodogram starts from the discrete Fourier transform $$X_{k}$$ of the demeaned series $$x_{t}$$, $$t = 0$$ to $$n - 1$$, at the frequency $$f_{k}$$, with i the imaginary unit and pi the circle constant:

$$
X_{k} = \sum_{t=0}^{n - 1} (x_{t} - \bar{x}) \cdot \exp\left(-\frac{2 \cdot \pi \cdot i \cdot k \cdot t}{n}\right)
$$

$$
f_{k} = \frac{k}{n}
$$

The density at each frequency, for $$k = 0$$ to $$\left\lfloor \frac{n}{2}\right\rfloor$$, is the squared size of the transform, doubled to fold the negative frequencies onto the positive ones:

$$
P(f_{k}) = \frac{2 \cdot \left\lvert X_{k}\right\rvert^{2}}{n}
$$

The frequency 0 and, for an even n, 0.5 are not doubled, so the density summed over the frequencies and divided by n equals the variance (with n in the denominator). The Periodogram is unbiased in large samples but noisy: its variance at every frequency does not shrink however long the sample, so a single peak can be chance.

A peak in the Periodogram is read as a candidate cycle of 1 / f periods, not as a confirmed one, since a single ordinate is very noisy. Compare it with the Welch Method, where a cycle that is real tends to stay visible after averaging.

The Welch Method of Welch (1967) averages the periodograms of overlapping segments of the series, each tapered by a window. It trades frequency resolution for a much lower variance, and the fast Fourier transform of short segments made it quick to calculate.

The formula for the Welch Method first tapers each segment of L values (256 by default) with the Hann window $$w_{t}$$, which falls to zero at both ends of the segment, with pi the circle constant:

$$
w_{t} = 0.5 - 0.5 \cdot \cos\left(\frac{2 \cdot \pi \cdot t}{L}\right)
$$

It then averages the periodograms of the S segments, which overlap by half, each with its own mean $$\bar{x}_{s}$$ removed and with i the imaginary unit, scaled by the power of the window:

$$
P(f_{k}) = \frac{2}{S \cdot \sum_{t=0}^{L - 1} w_{t}^{2}} \cdot \sum_{s=1}^{S} \left\lvert \sum_{t=0}^{L - 1} w_{t} \cdot (x_{t} - \bar{x}_{s}) \cdot \exp\left(-\frac{2 \cdot \pi \cdot i \cdot k \cdot t}{L}\right)\right\rvert^{2}
$$

$$
f_{k} = \frac{k}{L}
$$

A peak in the spectral density means that much of the variance sits in cycles of that length, a frequency $$f$$ being a cycle of $$\frac{1}{f}$$ periods. Averaging S segments divides the variance of the estimate by about S, so a peak that stands out is less likely to be chance, but the resolution falls to $$\frac{1}{L}$$, so cycles longer than a segment cannot be seen and close frequencies merge.

**Also known as:**

- Periodogram: power spectrum, sample spectrum
- Welch Method: Welch's method, averaged periodogram

**References:**

- paper | Periodogram, Welch Method: Priestley, M.B. (1981). "Spectral Analysis and Time Series." Academic Press.
- paper | Periodogram: Schuster, A. (1898). "On the investigation of hidden periodicities with application to a supposed 26 day period of meteorological phenomena." Terrestrial Magnetism, 3(1), 13-41.
- paper | Periodogram, Welch Method: Baxter, M. and King, R.G. (1999). "Measuring Business Cycles: Approximate Band-Pass Filters for Economic Time Series." The Review of Economics and Statistics, 81(4), 575-593.
- paper | Welch Method: Welch, P.D. (1967). "The use of fast Fourier transform for the estimation of power spectra: A method based on time averaging over short, modified periodograms." IEEE Transactions on Audio and Electroacoustics, 15(2), 70-73.
- library | Referenced against scipy's [signal.periodogram](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.periodogram.html){:target="_blank"} (Periodogram)
- library | Referenced against scipy's [signal.welch](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.welch.html){:target="_blank"} (Welch Method)

**Args:**

- <u>method (str, optional):</u> The estimator. Options are: "periodogram" (Periodogram, the raw
estimate), "welch" (Welch Method, the averaged periodogram). Defaults to "periodogram".
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column. Defaults to "Return".
- <u>segment_length (int &#124; None, optional):</u> The values per segment of Welch's estimate.
Defaults to None, which takes 256 (or every value of a shorter series).
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The density per frequency (cycles per period, from 0 to 0.5), a column
per asset.

**Notes:**

- Each series uses its own dates, so series of different lengths have periodograms at
different frequencies (missing for the others); Welch's estimate with the same segment
length shares them.
- The series $$x_{t}$$ is `column` (Return by default) and L is `segment_length`.
- `get_long_memory_test` tests the persistence a density rising towards 0 shows.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_spectral_density(method="welch", period="weekly").head(5)
```

Which returns:

|   Frequency |   AAPL |   MSFT |
|------------:|-------:|-------:|
|  0          | 0.0005 | 0      |
|  0.00390625 | 0.0024 | 0.0011 |
|  0.0078125  | 0.0012 | 0.0018 |
|  0.0117188  | 0.0017 | 0.0009 |
|  0.015625   | 0.0035 | 0.0012 |

---

## get_coherence
Calculate the coherence and phase of every series with another: how strongly the two move together at each cycle length, a correlation per frequency, and which one leads.

The coherence of two series is a correlation per frequency: how strongly they move together at each cycle length. Two series can be unrelated from day to day and still share their slow cycles, or the other way around; the coherence separates the two. The phase is the shift of the shared cycle, which shows which of the two leads.

The formula for the Coherence is as follows:

$$
S_{\text{xy}}(f_{k}) = \frac{2}{S \cdot \sum w_{t}^{2}} \cdot \sum_{s=1}^{S} \text{Conj}(X_{s}(f_{k})) \cdot Y_{s}(f_{k})
$$

$$
\text{Coherence}(f) = \frac{\left\lvert S_{\text{xy}}(f)\right\rvert^{2}}{S_{\text{xx}}(f) \cdot S_{\text{yy}}(f)}
$$

$$
\text{Phase}(f) = \text{Arg}(S_{\text{xy}}(f))
$$

Where $$S_{\text{xx}}$$, $$S_{\text{yy}}$$ and $$S_{\text{xy}}$$ are Welch's (1967) estimates of the spectral densities of x (the series) and y (the series it is compared with) and of their cross-spectrum, over the S segments of L values that overlap by half, each with its mean removed and tapered by a Hann window $$w_{t}$$. $$X_{s}$$ and $$Y_{s}$$ are the Fourier transforms of segment s and Conj is the complex conjugate.

The coherence lies between 0 and 1: near 1 at the frequencies where one series is a linear filter of the other (the same cycle, possibly shifted) and near 0 where they are unrelated. The phase, the angle Arg of the cross-spectrum, is in radians between -pi and pi, and a negative phase at frequency f means the other series lags by -Phase / (2πf) periods.

**Also known as:** spectral coherence, magnitude-squared coherence, coherency.

**References:**

- paper | Granger, C.W.J. and Hatanaka, M. (1964). "Spectral Analysis of Economic Time Series." Princeton University Press.
- paper | Priestley, M.B. (1981). "Spectral Analysis and Time Series." Academic Press.
- paper | Welch, P.D. (1967). "The use of fast Fourier transform for the estimation of power spectra: A method based on time averaging over short, modified periodograms." IEEE Transactions on Audio and Electroacoustics, 15(2), 70-73.
- library | Referenced against scipy's [signal.coherence](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.coherence.html){:target="_blank"}
- library | Referenced against scipy's [signal.csd](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.csd.html){:target="_blank"} (phase)

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column. Defaults to "Return".
- <u>against (str &#124; None, optional):</u> The series to compare every other series with, a
ticker of the Toolkit or a series of the data. Defaults to None, which takes the
Benchmark, or the second series when there is no Benchmark.
- <u>segment_length (int &#124; None, optional):</u> The values per segment of the Welch estimates.
Defaults to None, which takes 256 (or half of a shorter sample).
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the assets
compared. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset the Coherence and Phase with the series it is compared with,
per frequency (cycles per period, from 0 to 0.5), over the dates both have.

**Notes:**

- x is the column series (Return by default) and L is `segment_length`. A single segment always gives a
coherence of 1, so the default segment is 256 values or, for a shorter sample, half of it (three segments).
- Related measures: `get_spectral_density`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

coherence = toolkit.econometrics.get_coherence(period="weekly", segment_length=52)

coherence["AAPL"].head(5)
```

Which returns:

|   Frequency |   Coherence |   Phase |
|------------:|------------:|--------:|
|   0         |      0.5547 |  0      |
|   0.0192308 |      0.5225 |  0.2078 |
|   0.0384615 |      0.4737 |  0.2658 |
|   0.0576923 |      0.6197 |  0.0298 |
|   0.0769231 |      0.5831 | -0.0916 |

---

## get_two_sample_t_test
Calculate a two-sample t-test for every pair of tickers: whether their means (of the returns by default) differ by more than chance explains, or a nonparametric test of their distributions or a test of equal variances.

A two-sample t-test asks whether two samples, such as the daily returns of two assets, have the same mean, or whether their means differ by more than chance explains. The other two-sample tests compare the whole distribution, the differences paired by date or the variances; the tests also differ in what they assume about the shape of the returns, where fat tails break the normality that the classical tests rest on.

The Two-Sample t-Test compares the means of two samples. Student (1908) derived the t-distribution for a mean estimated from a small sample; its two-sample form tests the null hypothesis that two samples come from distributions with the same mean, against the two-sided alternative that the means differ. Applied to returns it answers whether one asset has had a genuinely different average return than another. Welch (1947) dropped the assumption that the two samples share the same variance, and Welch's t-test is the version used by default; Student's pooled t-test assumes equal variances.

The formula for the Two-Sample t-Test in Welch's version divides the difference of the means by its standard error from each sample's own variance, with the Welch-Satterthwaite degrees of freedom:

$$
t = \frac{\bar{x}_{a} - \bar{x}_{b}}{\sqrt{\frac{s_{a}^{2}}{n_{a}} + \frac{s_{b}^{2}}{n_{b}}}}
$$

$$
\text{DF} = \frac{\left(\frac{s_{a}^{2}}{n_{a}} + \frac{s_{b}^{2}}{n_{b}}\right)^{2}}{\frac{\left(\frac{s_{a}^{2}}{n_{a}}\right)^{2}}{n_{a} - 1} + \frac{\left(\frac{s_{b}^{2}}{n_{b}}\right)^{2}}{n_{b} - 1}}
$$

Student's version pools the two variances into one:

$$
s_{p}^{2} = \frac{(n_{a} - 1) \cdot s_{a}^{2} + (n_{b} - 1) \cdot s_{b}^{2}}{n_{a} + n_{b} - 2}
$$

$$
t = \frac{\bar{x}_{a} - \bar{x}_{b}}{s_{p} \cdot \sqrt{\frac{1}{n_{a}} + \frac{1}{n_{b}}}}
$$

$$
\text{DF} = n_{a} + n_{b} - 2
$$

Where $$\bar{x}_{a}$$ and $$\bar{x}_{b}$$ are the means, $$s_{a}^{2}$$ and $$s_{b}^{2}$$ the sample variances (with $$n - 1$$ in the denominator) and $$n_{a}$$ and $$n_{b}$$ the sizes of the two samples. $$t$$ follows the t-distribution with DF degrees of freedom under the null.

A positive t means the first sample has the higher mean, and the equal means null is rejected when the two-sided p-value is below the significance level. When returns are volatile compared with their mean, even large differences in average return need many observations to be significant, and returns that are correlated over time or with each other make the p-value too small. Student's version is slightly more powerful but only valid when the variances are truly equal, so Welch's version is the safer default.

The Mann-Whitney U Test of Mann and Whitney (1947), equivalent to the Wilcoxon rank-sum test, compares the two samples through their ranks instead of their values. It tests the null hypothesis that the two samples come from the same distribution against the alternative that one tends to give larger values than the other. Using ranks makes it robust to outliers and fat tails, where the t-test loses power.

The formula for the Mann-Whitney U Test ranks the two samples together, ties at their average rank, and counts how often a value of the first sample exceeds one of the second through the sum of its ranks $$R_{a}$$:

$$
U = R_{a} - \frac{n_{a} \cdot (n_{a} + 1)}{2}
$$

The statistic is standardised with its mean and a variance corrected for ties, with a continuity correction of 0.5 towards the mean:

$$
\sigma_{U}^{2} = \frac{n_{a} \cdot n_{b}}{12} \cdot \left((n + 1) - \frac{\sum \left(t^{3} - t\right)}{n \cdot (n - 1)}\right)
$$

$$
z_{U} = \frac{U - \frac{n_{a} \cdot n_{b}}{2} - 0.5 \cdot \operatorname{sign}\left(U - \frac{n_{a} \cdot n_{b}}{2}\right)}{\sigma_{U}}
$$

Where $$n_{a}$$ and $$n_{b}$$ are the sizes of the two samples, $$n = n_{a} + n_{b}$$ and t the size of every group of tied values. $$z_{U}$$ is standard normal under the null.

A $$z_{U}$$ above zero means the first sample tends to the larger values, and the equal distributions null is rejected when the two-sided p-value is below the significance level. The test detects a shift in location, not a difference in spread, so two samples with the same median but different volatility can pass it. Read it next to the t-test: a difference in means that this test misses may be one driven by a few extreme values, which ranks cannot see.

The Wilcoxon Signed-Rank Test of Wilcoxon (1945) compares two samples paired by date, through the ranks of their differences. It tests the null hypothesis that the differences are distributed symmetrically around zero against the alternative that one sample tends to be larger on the same dates. Pairing removes what both samples share, such as a common market move, which makes it more powerful than an unpaired test for two correlated assets.

The formula for the Wilcoxon Signed-Rank Test takes the differences $$d_{t}$$ on the dates both samples have, drops the zeros, ranks their absolute values and sums the ranks of the positive differences into $$W_{\text{pos}}$$:

$$
d_{t} = a_{t} - b_{t}
$$

$$
W_{\text{pos}} = \sum \left(\text{Rank}\left(\left\lvert d_{t}\right\rvert\right) \cdot \max\left(\operatorname{sign}\left(d_{t}\right), 0\right)\right)
$$

The statistic is standardised with its mean and a variance corrected for ties:

$$
\sigma_{W}^{2} = \frac{m \cdot (m + 1) \cdot (2 \cdot m + 1)}{24} - \frac{\sum \left(t^{3} - t\right)}{48}
$$

$$
z_{W} = \frac{W_{\text{pos}} - \frac{m \cdot (m + 1)}{4}}{\sigma_{W}}
$$

Where $$a_{t}$$ and $$b_{t}$$ are the two samples on date t, m the number of non-zero differences and t the size of every group of tied absolute differences. $$\text{Rank}\left(\left\lvert d_{t}\right\rvert\right)$$ is the rank of $$\left\lvert d_{t}\right\rvert$$ among the non-zero differences, with ties at their average rank, and the sum runs over those differences. $$z_{W}$$ is standard normal under the null.

A $$z_{W}$$ above zero means the first sample tends to be the larger on the paired dates, and the null that the paired differences are centred on zero is rejected when the two-sided p-value is below the significance level. The signed ranks of the paired differences limit the influence of a few large gaps to their rank. Many zero or tied differences leave fewer informative dates and lower the power of the test, so check how many dates were dropped.

The Kolmogorov-Smirnov Test, in its two-sample form of Smirnov (1948), compares the whole distributions of two samples. It tests the null hypothesis that the two samples come from the same continuous distribution against the alternative that the distributions differ anywhere, in location, spread or shape.

The formula for the Kolmogorov-Smirnov Test takes the largest gap between the empirical distribution functions of the two samples:

$$
D = \max\left(\left\lvert F_{a}(x) - F_{b}(x)\right\rvert\right)
$$

Where $$F_{a}(x)$$ and $$F_{b}(x)$$ are the shares of each sample at or below x. D lies between 0 and 1: the larger the gap, the stronger the evidence that the distributions differ. Its p-value comes from the Kolmogorov distribution for $$\frac{n_{a} \cdot n_{b}}{n_{a} + n_{b}}$$ observations, with $$n_{a}$$ and $$n_{b}$$ the sizes of the samples, and the null is rejected when it is below the significance level. The test is most sensitive near the middle of the distributions and has little power against differences in the tails.

The Levene Test of Levene (1960) asks whether two samples are equally dispersed: the null hypothesis is equal variances, the alternative that one sample is more volatile than the other. It runs an analysis of variance on the absolute deviations from each sample's mean, which makes it less sensitive to non-normal data than the Bartlett Test.

The formula for the Levene Test takes the absolute deviations $$z_{i,j}$$ of every value from the mean of its sample:

$$
z_{i,j} = \left\lvert x_{i,j} - \bar{x}_{i}\right\rvert
$$

It then compares the means of these deviations between the samples with their spread within them:

$$
W = \frac{(n - 2) \cdot \sum_{i=1}^{2} n_{i} \cdot (\bar{z}_{i} - \bar{z})^{2}}{\sum (z_{i,j} - \bar{z}_{i})^{2}}
$$

Where $$x_{i,j}$$ is value j of sample i, $$\bar{x}_{i}$$ the mean of sample i, $$n_{i}$$ its size, $$n = n_{1} + n_{2}$$, $$\bar{z}_{i}$$ the mean of the deviations in sample i and $$\bar{z}$$ their overall mean. W is $$F(1, n - 2)$$ distributed under the null: equal variances are rejected when the p-value is below the significance level. With fat tails the mean is a poor centre, and the test then rejects equal variances too often; the Brown-Forsythe Test corrects this.

The Brown-Forsythe Test of Brown and Forsythe (1974) is the Levene Test centred on the median instead of the mean. The median is a robust centre for skewed and fat-tailed data, which keeps the test close to its nominal size for returns.

The formula for the Brown-Forsythe Test takes the absolute deviations $$z_{i,j}$$ of every value from the median of its sample:

$$
z_{i,j} = \left\lvert x_{i,j} - \text{Median}_{i}\right\rvert
$$

It then compares the means of these deviations between the samples with their spread within them:

$$
W = \frac{(n - 2) \cdot \sum_{i=1}^{2} n_{i} \cdot (\bar{z}_{i} - \bar{z})^{2}}{\sum (z_{i,j} - \bar{z}_{i})^{2}}
$$

Where $$x_{i,j}$$ is value j of sample i, $$\text{Median}_{i}$$ the median of sample i, $$n_{i}$$ its size, $$n = n_{1} + n_{2}$$, $$\bar{z}_{i}$$ the mean of the deviations in sample i and $$\bar{z}$$ their overall mean. W is $$F(1, n - 2)$$ distributed under the null: equal variances are rejected when the p-value is below the significance level, with the larger standard deviation pointing to the more volatile sample.

The Bartlett Test of Bartlett (1937) asks whether two samples have equal variances by comparing the log of the pooled variance with the logs of the separate ones, the likelihood ratio test of equal variances for normal data. It is the most powerful of the tests of equal variances when the data are normal.

The formula for the Bartlett Test compares the pooled variance $$s_{p}^{2}$$ with the sample variances $$s_{i}^{2}$$, corrected by C for small samples:

$$
C = 1 + \frac{\sum_{i=1}^{2} \frac{1}{n_{i} - 1} - \frac{1}{n - 2}}{3}
$$

$$
T = \frac{(n - 2) \cdot \ln\left(s_{p}^{2}\right) - \sum_{i=1}^{2} (n_{i} - 1) \cdot \ln\left(s_{i}^{2}\right)}{C}
$$

Where $$n_{i}$$ is the size of sample i and $$n = n_{1} + n_{2}$$. T is chi-squared distributed with 1 degree of freedom under the null: equal variances are rejected when the p-value is below the significance level. It assumes normal data and rejects far too often for fat-tailed returns, where the Levene Test or the Brown-Forsythe Test is the safer choice.

**Also known as:**

- Two-Sample t-Test: independent samples t-test, Welch's t-test, Student's t-test, unequal variances t-test
- Mann-Whitney U Test: Mann-Whitney test, Wilcoxon rank-sum test, U test
- Wilcoxon Signed-Rank Test: signed-rank test, paired Wilcoxon test
- Kolmogorov-Smirnov Test: KS test, two-sample Kolmogorov-Smirnov test, Smirnov test
- Levene Test: Levene's test
- Brown-Forsythe Test: median Levene test, Brown-Forsythe test of equal variances
- Bartlett Test: Bartlett's test

**References:**

- paper | Two-Sample t-Test: Student (1908). "The Probable Error of a Mean." Biometrika, 6(1), 1-25.
- paper | Two-Sample t-Test: Welch, B.L. (1947). "The Generalization of 'Student's' Problem when Several Different Population Variances are Involved." Biometrika, 34(1/2), 28-35.
- paper | Mann-Whitney U Test: Mann, H.B. and Whitney, D.R. (1947). "On a Test of Whether One of Two Random Variables is Stochastically Larger than the Other." Annals of Mathematical Statistics, 18(1), 50-60.
- paper | Wilcoxon Signed-Rank Test: Wilcoxon, F. (1945). "Individual Comparisons by Ranking Methods." Biometrics Bulletin, 1(6), 80-83.
- paper | Kolmogorov-Smirnov Test: Smirnov, N. (1948). "Table for Estimating the Goodness of Fit of Empirical Distributions." Annals of Mathematical Statistics, 19(2), 279-281.
- paper | Levene Test: Levene, H. (1960). "Robust Tests for Equality of Variances." In Contributions to Probability and Statistics, Stanford University Press, 278-292.
- paper | Brown-Forsythe Test: Brown, M.B. and Forsythe, A.B. (1974). "Robust Tests for the Equality of Variances." Journal of the American Statistical Association, 69(346), 364-367.
- paper | Bartlett Test: Bartlett, M.S. (1937). "Properties of Sufficiency and Statistical Tests." Proceedings of the Royal Society A, 160(901), 268-282.
- library | Referenced against statsmodels' [ttest_ind](https://www.statsmodels.org/stable/generated/statsmodels.stats.weightstats.ttest_ind.html){:target="_blank"} (Two-Sample t-Test)
- library | Referenced against scipy's [ttest_ind](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html){:target="_blank"} (Two-Sample t-Test)
- library | Referenced against scipy's [mannwhitneyu](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html){:target="_blank"} (Mann-Whitney U Test)
- library | Referenced against scipy's [wilcoxon](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html){:target="_blank"} (Wilcoxon Signed-Rank Test)
- library | Referenced against scipy's [ks_2samp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ks_2samp.html){:target="_blank"} (Kolmogorov-Smirnov Test)
- library | Referenced against scipy's [levene](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.levene.html){:target="_blank"} (Levene Test, Brown-Forsythe Test)
- library | Referenced against scipy's [bartlett](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bartlett.html){:target="_blank"} (Bartlett Test)

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to compare. Defaults to "Return".
- <u>equal_variance (bool, optional):</u> Whether to assume the two samples share a common
variance (Student's pooled t-test) instead of Welch's (unequal-variance) t-test.
Defaults to False.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
tickers paired up. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>method (str, optional):</u> The test. Options are: "t_test" (Two-Sample t-Test, Welch's or
Student's), "mann_whitney" (Mann-Whitney U Test), "wilcoxon_signed_rank" (Wilcoxon
Signed-Rank Test, paired by date), "kolmogorov_smirnov" (Kolmogorov-Smirnov Test),
"levene" (Levene Test), "brown_forsythe" (Brown-Forsythe Test), "bartlett" (Bartlett
Test). Defaults to "t_test".

**Returns:**

pd.DataFrame: One row per unordered `(Ticker A, Ticker B)` pair, with the t-statistic,
degrees of freedom, its p-value, and the two sample means; for the nonparametric
tests the statistic, its p-value and the two medians; for the tests of equal
variances the statistic, its p-value and the two standard deviations.

**Notes:**

- The tests compare `column` (Return by default) of every pair of tickers. The Two-Sample
t-Test is Welch's version by default and Student's pooled version with `equal_variance`.
- The two return series are compared as independent samples (not paired by date) -- if a date-by-date, paired
comparison is needed instead, take the difference of the two return series and run a one-sample test on it. The
Wilcoxon Signed-Rank Test is the exception: it pairs the two series on the dates both have.
- The Mann-Whitney U Test and the Wilcoxon Signed-Rank Test take their two-sided p-values from
the normal approximation, and the Kolmogorov-Smirnov Test from the Kolmogorov distribution
for $$\frac{n_{a} \cdot n_{b}}{n_{a} + n_{b}}$$ observations, rounded to a whole number.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["MSFT", "ORCL", "SAP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_two_sample_t_test()
```

Which returns:

|      |      |   t-Statistic |   Degrees of Freedom |   P-Value |   Mean A |   Mean B |
|:-----|:-----|--------------:|---------------------:|----------:|---------:|---------:|
| MSFT | ORCL |       -0.5252 |              2176.18 |    0.5995 |   0.0008 |   0.0012 |
| MSFT | SAP  |        0.141  |              2504.08 |    0.8879 |   0.0008 |   0.0007 |
| ORCL | SAP  |        0.6315 |              2210.58 |    0.5278 |   0.0012 |   0.0007 |

---

## get_f_test
Calculate a nested-model F-test: whether extra tickers jointly improve the fit of a regression of the dependent ticker on a smaller set of tickers.

The nested-model F-test asks whether extra regressors jointly improve the fit of a regression: the null hypothesis is that the coefficients of the q extra regressors are all zero, so adding them does not explain the dependent variable any better, the alternative that at least one is not. It compares two regressions, a restricted one on a smaller set of regressors and an unrestricted one that adds the extra regressors, by how much the Residual Sum of Squares (RSS) drops when they are added.

The formula for the F-test is as follows:

$$
F = \frac{\frac{\text{RSS}_{\text{restricted}} - \text{RSS}_{\text{unrestricted}}}{q}}{\frac{\text{RSS}_{\text{unrestricted}}}{n - k_{\text{unrestricted}}}}
$$

$$
q = k_{\text{unrestricted}} - k_{\text{restricted}}
$$

Where q is the number of added regressors, n the number of observations and $$k_{\text{unrestricted}}$$ and $$k_{\text{restricted}}$$ the numbers of parameters of the two models. Under the null, F follows an $$F(q, n - k_{\text{unrestricted}})$$ distribution.

A low p-value means the extra regressors meaningfully improve the fit as a group, even when none of them is significant individually.

**Also known as:** nested F-test, partial F-test.

**References:**

- library | Referenced against statsmodels' [RegressionResults.compare_f_test](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.RegressionResults.compare_f_test.html){:target="_blank"}

**Args:**

- <u>dependent_ticker (str):</u> The dependent (predicted) asset.
- <u>restricted_independent_tickers (str &#124; list[str]):</u> The independent asset(s) in the
restricted (smaller) model.
- <u>unrestricted_independent_tickers (str &#124; list[str]):</u> The independent asset(s) in the
unrestricted (larger) model -- must be a superset of `restricted_independent_tickers`.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept in both models. Defaults
to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The F-statistic, its numerator/denominator degrees of freedom, its p-value,
and whether the added regressors are jointly significant at the 5% level.

**Notes:**

- Both models are OLS regressions of the dependent ticker's column (Return by default), with a constant when
one is added; the restricted model uses `restricted_independent_tickers`.
- Related measures: `get_likelihood_ratio_test`, `get_wald_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_f_test(
    "AAPL", "MSFT", ["MSFT", "Benchmark"], period="weekly"
)
```

Which returns:

|                          |       0 |
|:-------------------------|--------:|
| F-Statistic              | 104.748 |
| Df Numerator             |   1     |
| Df Denominator           | 257     |
| P-Value                  |   0     |
| Reject Restrictions (5%) |   1     |

---

## get_likelihood_ratio_test
Calculate a nested-model Likelihood Ratio (LR) test: whether extra tickers jointly raise the likelihood of a regression of the dependent ticker on a smaller set of tickers.

The nested-model Likelihood Ratio (LR) test asks whether extra regressors jointly raise the likelihood of a regression: the null hypothesis is that the coefficients of the q extra regressors are all zero, the alternative that at least one is not. It is the Maximum Likelihood analogue of the nested F-test. Instead of an F-statistic, a restricted and an unrestricted model are compared through the ratio of their likelihoods, which for linear models with normal errors reduces to a function of the two Residual Sums of Squares (RSS).

The formula for the Likelihood Ratio test is as follows:

$$
\text{LR} = -2 \cdot \left(\ln\left(L_{\text{restricted}}\right) - \ln\left(L_{\text{unrestricted}}\right)\right)
$$

$$
\text{LR} = n \cdot \ln\left(\frac{\text{RSS}_{\text{restricted}}}{\text{RSS}_{\text{unrestricted}}}\right)
$$

Where L is the likelihood of each model and n the number of observations. Both models are OLS regressions, so the two lines are equal. Under the null the statistic is asymptotically chi-squared distributed with q degrees of freedom (Wilks, 1938).

A low p-value means the extra regressors meaningfully improve the model. Where the F-test is exact in small samples under the classical assumptions, the LR test relies on a large-sample approximation: both agree for long return histories and can differ somewhat for short ones.

**Also known as:** LR test, Wilks' likelihood ratio test.

**References:**

- paper | Wilks, S.S. (1938). "The Large-Sample Distribution of the Likelihood Ratio for Testing Composite Hypotheses." Annals of Mathematical Statistics, 9(1), 60-62.
- library | Referenced against statsmodels' [RegressionResults.compare_lr_test](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.RegressionResults.compare_lr_test.html){:target="_blank"}

**Args:**

- <u>dependent_ticker (str):</u> The dependent (predicted) asset.
- <u>restricted_independent_tickers (str &#124; list[str]):</u> The independent asset(s) in the
restricted (smaller) model.
- <u>unrestricted_independent_tickers (str &#124; list[str]):</u> The independent asset(s) in the
unrestricted (larger) model -- must be a superset of `restricted_independent_tickers`.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept in both models. Defaults
to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The LR statistic, its degrees of freedom, its p-value, and whether the added
regressors are jointly significant at the 5% level.

**Notes:**

- Both models are OLS regressions of the dependent ticker's column (Return by default), with a constant when
one is added.
- Related measures: `get_f_test`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_likelihood_ratio_test(
    "AAPL", "MSFT", ["MSFT", "Benchmark"], period="weekly"
)
```

Which returns:

|                          |       0 |
|:-------------------------|--------:|
| LR Statistic             | 88.8863 |
| Degrees of Freedom       |  1      |
| P-Value                  |  0      |
| Reject Restrictions (5%) |  1      |

---

## get_wald_test
Calculate a Wald test: whether the coefficients of a regression of the dependent ticker on the independent tickers satisfy a set of linear restrictions, such as a beta of 1.

The Wald test asks whether the coefficients of a regression satisfy a set of linear restrictions: the null hypothesis is $$R \cdot \beta = r$$, where R encodes q linear restrictions on the coefficients and r holds their hypothesised values (zero by default), the alternative that at least one restriction fails. This generalises the t-test reported for each coefficient to combinations of coefficients, for example that two coefficients are jointly zero, that a coefficient equals a specific value (such as a beta of exactly 1), or that two tickers have the same coefficient. It needs only the one unrestricted regression.

The formula for the Wald test is as follows:

$$
W = D' \cdot \left(R \cdot \operatorname{cov}\left(\hat{\beta}\right) \cdot R'\right)^{-1} \cdot D
$$

$$
D = R \cdot \hat{\beta} - r
$$

$$
F = \frac{W}{q}
$$

$$
\operatorname{cov}\left(\hat{\beta}\right) = \hat{\sigma}^{2} \cdot (X' \cdot X)^{-1}
$$

Where $$\hat{\beta}$$ are the OLS coefficients, X the regressors, $$\hat{\sigma}^{2}$$ the residual variance and $$\operatorname{cov}\left(\hat{\beta}\right)$$ the classical covariance. W is asymptotically chi-squared distributed with q degrees of freedom, and $$F = \frac{W}{q}$$ is reported alongside it for small samples, F-distributed with q and $$n - k$$ degrees of freedom over n observations and k coefficients. For a single restriction F equals the squared t-statistic of that coefficient.

A low p-value means the data reject the restrictions.

**Also known as:** Wald chi-squared test.

**References:**

- paper | Wald, A. (1943). "Tests of Statistical Hypotheses Concerning Several Parameters When the Number of Observations is Large." Transactions of the American Mathematical Society, 54(3), 426-482.
- library | Referenced against statsmodels' [RegressionResults.wald_test](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.RegressionResults.wald_test.html){:target="_blank"}

**Args:**

- <u>restriction_matrix (pd.DataFrame &#124; np.ndarray &#124; list[list[float]]):</u> The `(q, k)`
restriction matrix `R`, one row per restriction, one column per coefficient in the
same order as `add_constant` (if True, "Intercept" first) followed by the
independent ticker(s), e.g. [[0, 1, 0], [0, 0, 1]].
- <u>dependent_ticker (str &#124; None, optional):</u> The dependent (predicted) asset.
Defaults to None, meaning the Toolkit instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The independent
(predictor) asset(s), in the order the restriction matrix's columns
(after "Intercept", if `add_constant`) refer to them. Defaults to None,
meaning every other ticker in the Toolkit instance besides
`dependent_ticker`.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default independent ticker(s) (has no effect when independent_tickers is given
explicitly). Defaults to False.
- <u>restriction_values (pd.Series &#124; np.ndarray &#124; list[float] &#124; None, optional):</u> The
length-`q` vector of hypothesized values. Defaults to None, i.e. all restrictions
equal zero.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The Wald (chi-squared) statistic and its p-value, the small-sample F-statistic
and its p-value, the number of restrictions, and whether they are rejected at the 5% level.

**Notes:**

- The regression is the OLS regression of the dependent ticker's column (Return by default), with a constant
when one is added. R is `restriction_matrix` and r `restriction_values`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# H0: the coefficients on both MSFT and Benchmark are jointly zero.
toolkit.econometrics.get_wald_test(
    restriction_matrix=[[0, 1, 0], [0, 0, 1]],
    independent_tickers=["MSFT", "Benchmark"],
    period="weekly",
)
```

Which returns:

|                          |       0 |
|:-------------------------|--------:|
| Wald Statistic (Chi2)    | 269.191 |
| Chi2 P-Value             |   0     |
| F-Statistic              | 134.595 |
| F P-Value                |   0     |
| Restrictions (q)         |   2     |
| Reject Restrictions (5%) |   1     |

---

## get_hausman_wu_test
Calculate a regression-based Hausman-Wu test: whether a ticker is endogenous in a regression of the dependent ticker, correlated with its error term, so that OLS is biased and an instrumental-variables fit is needed.

The regression-based Hausman-Wu test asks whether a regressor is endogenous: the null hypothesis is that it is uncorrelated with the error term (exogenous), the alternative that it is correlated with it. OLS requires every regressor to be uncorrelated with the error term. When that fails, for example because of an omitted common driver, reverse causality or measurement error, OLS is biased and an instrumental-variables approach such as Two-Stage Least Squares is needed. This test checks whether that is the case before committing to a full instrumental-variables fit.

The test uses two auxiliary OLS regressions. The first regresses the suspect regressor on the instruments (and the other regressors, if given) and keeps the residuals: the part of the suspect regressor that the instruments do not explain. The second regresses the dependent variable on the suspect regressor, those residuals and the other regressors, and tests whether the coefficient on the residuals is zero. If the suspect regressor is exogenous the residuals add no information, so their coefficient should be statistically zero.

The formula for the Hausman-Wu test is as follows:

$$
X_{t} = \pi_{0} + \pi' \cdot Z_{t} + \delta' \cdot W_{t} + v_{t}
$$

$$
y_{t} = \beta_{0} + \beta_{1} \cdot X_{t} + \rho \cdot \hat{v}_{t} + \gamma' \cdot W_{t} + \epsilon_{t}
$$

$$
t = \frac{\hat{\rho}}{\text{SE}(\hat{\rho})}
$$

Where X is the suspect regressor, Z the instruments, W the other regressors, $$\hat{v}_{t}$$ the residuals of the first stage and y the dependent variable. t uses the classical OLS standard error and a Student-t distribution with $$n - k$$ degrees of freedom over n observations and k coefficients.

Endogeneity is flagged when the p-value is below 0.05: the OLS estimate is then unreliable. The test is only as good as the instruments: they must be correlated with the suspect regressor but not with the error term.

Durbin (1954) first compared an instrumental-variables slope with the OLS slope, Wu (1973) turned the comparison into tests of independence between regressor and error, and Hausman (1978) showed the same comparison can be run as this added-residual regression. The t-statistic on $$\hat{v}_{t}$$ is the whole test: under exogeneity the OLS and Two-Stage Least Squares slopes estimate the same thing and the residuals carry nothing, while a significant rho says the two slopes differ and Two-Stage Least Squares is the one to trust. The sign of rho shows the direction of the problem: a positive rho means the part of the suspect ticker that the instruments miss moves with the dependent ticker beyond the slope, so OLS overstates $$\beta_{1}$$.

A non-rejection is not proof of exogeneity. With weak instruments, ones that explain little of the suspect ticker, $$\hat{v}_{t}$$ is almost the suspect ticker itself, the test has little power and Two-Stage Least Squares itself is unreliable (Staiger and Stock, 1997), so it pays to check that the instruments clearly explain the suspect ticker in the first stage. A rejection, in turn, can come from invalid instruments rather than an endogenous regressor, as the test takes the instruments' exogeneity for granted: a peer that reacts to the same news as the dependent ticker fails that requirement. With several instruments the test does not check whether they agree with each other.

**Also known as:** Durbin-Wu-Hausman test, DWH test, regression test for endogeneity.

**References:**

- paper | Durbin, J. (1954). "Errors in Variables." Review of the International Statistical Institute, 22(1/3), 23-32.
- paper | Staiger, D. and Stock, J.H. (1997). "Instrumental Variables Regression with Weak Instruments." Econometrica, 65(3), 557-586.
- paper | Wu, D-M. (1973). "Alternative Tests of Independence Between Stochastic Regressors and Disturbances." Econometrica, 41(4), 733-750.
- paper | Hausman, J.A. (1978). "Specification Tests in Econometrics." Econometrica, 46(6), 1251-1271.
- library | Shares similar logic as linearmodels' [IVResults.wu_hausman](https://bashtage.github.io/linearmodels/iv/iv/linearmodels.iv.results.IVResults.wu_hausman.html){:target="_blank"}

**Args:**

- <u>dependent_ticker (str):</u> The dependent (predicted) asset.
- <u>suspect_ticker (str):</u> The (possibly endogenous) asset being tested.
- <u>instrument_tickers (str &#124; list[str]):</u> One or more instrument asset(s) for
`suspect_ticker` -- assets correlated with `suspect_ticker` but assumed uncorrelated
with `dependent_ticker`'s error term.
- <u>other_independent_tickers (str &#124; list[str] &#124; None, optional):</u> Any other (assumed
exogenous) independent asset(s) to include. Defaults to None.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The coefficient on the first-stage residuals, its t-statistic and p-value, and
whether `suspect_ticker` is flagged as endogenous at the 5% level.

**Notes:**

- X is `suspect_ticker`, Z the instrument tickers, W `other_independent_tickers` and y `dependent_ticker`, all the
tickers' column (Return by default); the first stage has a constant.
- Related measures: `get_iv_2sls`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SMCI", "NVDA", "TSM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_hausman_wu_test(
    dependent_ticker="SMCI", suspect_ticker="NVDA", instrument_tickers="TSM"
)
```

Which returns:

|                    |    Value |
|:-------------------|---------:|
| V-Hat Coefficient  |  -0.4013 |
| Degrees of Freedom | 246      |
| P-Value            |   0.0204 |
| Endogenous (5%)    |   1      |

---

## get_heteroskedasticity_test
Calculate a test for heteroskedasticity: whether the residual variance of a regression of the dependent ticker on the independent tickers moves with them or changes over time, with the Breusch-Pagan test, White's test or the Goldfeld-Quandt test.

The Breusch-Pagan test, White's test and the Goldfeld-Quandt test are tests for heteroskedasticity: they ask whether the residual variance of a regression is constant (homoskedasticity), the null hypothesis, or moves with the regressors or over time, the alternative. OLS standard errors assume that the residual variance is constant. When it is not, the coefficients stay unbiased, but the standard errors, t-statistics and p-values of the regression are unreliable. In returns it can move: errors grow when the market moves more, and volatility clusters in turbulent periods. A rejection calls for a robust (heteroskedasticity-consistent) covariance or weighted least squares.

The Breusch-Pagan Test of Breusch and Pagan (1979) regresses the squared residuals on the regressors and asks whether they explain any of the residual variance. Koenker (1981) studentized the statistic, so that it no longer assumes normally distributed errors, which matters for fat-tailed returns; that form is the one used here.

The formula for the Breusch-Pagan Test regresses the squared OLS residuals $$e_{t}^{2}$$ on the regressors $$x_{t}$$ by OLS:

$$
e_{t}^{2} = a_{0} + a' \cdot x_{t} + v_{t}
$$

The statistic is the number of observations times the R-squared of that auxiliary regression:

$$
\text{LM} = n \cdot R_{\text{aux}}^{2}
$$

Where $$e_{t}$$ are the residuals of the regression, $$x_{t}$$ the regressors, $$a_{0}$$ and a the coefficients and $$v_{t}$$ the error of the auxiliary regression, n the number of observations and $$R_{\text{aux}}^{2}$$ its R-squared. LM is asymptotically chi-squared with $$k - 1$$ degrees of freedom under the null, with k the number of parameters of the auxiliary regression: homoskedasticity is rejected when the p-value is below the significance level, the larger LM the more of the residual variance the regressors explain. It only detects a variance that moves linearly with the regressors.

The White Test of White (1980) generalises the Breusch-Pagan Test: its auxiliary regression adds the squares and cross-products of the regressors, so it also detects a residual variance that moves non-linearly with them, without specifying the form of the heteroskedasticity. White introduced it together with the heteroskedasticity-consistent covariance that corrects for it.

The formula for the White Test regresses the squared OLS residuals on the regressors, their squares and their cross-products by OLS:

$$
e_{t}^{2} = a_{0} + \sum \left(a_{i} \cdot x_{i,t}\right) + \sum \left(b_{i} \cdot x_{i,t}^{2}\right) + \sum \left(c_{i,j} \cdot x_{i,t} \cdot x_{j,t}\right) + v_{t}
$$

The statistic is the number of observations times the R-squared of that auxiliary regression:

$$
\text{LM} = n \cdot R_{\text{aux}}^{2}
$$

Where $$e_{t}$$ are the residuals of the regression, $$x_{i,t}$$ regressor i, $$a_{i}$$, $$b_{i}$$ and $$c_{i,j}$$ the coefficients (the cross-products over $$i < j$$), $$v_{t}$$ the error of the auxiliary regression, n the number of observations and $$R_{\text{aux}}^{2}$$ its R-squared. LM is chi-squared with as many degrees of freedom as the auxiliary regression has terms besides $$a_{0}$$: homoskedasticity is rejected when the p-value is below the significance level. It makes fewer assumptions than the Breusch-Pagan Test, at the cost of power with many regressors, as the number of auxiliary terms grows quadratically; a rejection can also come from a misspecified mean instead of heteroskedasticity.

The Goldfeld-Quandt Test of Goldfeld and Quandt (1965) splits the sample in time: it fits the regression separately on the first and on the second half and compares their residual variances, so it detects a variance that rose or fell over the sample, a calmer or a more turbulent period.

The formula for the Goldfeld-Quandt Test splits the n observations into a first part of $$n_{1}$$ and a second part of $$n_{2}$$:

$$
n_{1} = \left\lfloor \frac{n}{2}\right\rfloor
$$

$$
n_{2} = n - n_{1}
$$

It fits the regression on each part by OLS and takes the ratio of their residual variances:

$$
F = \frac{\frac{\text{SSR}_{2}}{n_{2} - k}}{\frac{\text{SSR}_{1}}{n_{1} - k}}
$$

Where $$\text{SSR}_{1}$$ and $$\text{SSR}_{2}$$ are the residual sums of squares of the two fits and k the number of parameters. F is F-distributed with $$n_{2} - k$$ and $$n_{1} - k$$ degrees of freedom under the null: homoskedasticity is rejected when the two-sided p-value, twice the smaller tail probability, is below the significance level. F above 1 means the second half was more volatile, below 1 the first. It only detects a variance that differs between the two halves, and a change in the coefficients between them also moves it.

**Also known as:**

- Breusch-Pagan Test: BP test, Breusch-Pagan-Godfrey test, Koenker test, studentized Breusch-Pagan test
- White Test: White's test, White's general test
- Goldfeld-Quandt Test: GQ test, split-sample variance test

**References:**

- paper | Breusch-Pagan Test: Breusch, T.S., & Pagan, A.R. (1979). "A Simple Test for Heteroscedasticity and Random Coefficient Variation." Econometrica, 47(5), 1287-1294.
- paper | Breusch-Pagan Test: Koenker, R. (1981). "A Note on Studentizing a Test for Heteroscedasticity." Journal of Econometrics, 17(1), 107-112.
- paper | White Test: White, H. (1980). "A Heteroskedasticity-Consistent Covariance Matrix Estimator and a Direct Test for Heteroskedasticity." Econometrica, 48(4), 817-838.
- paper | Goldfeld-Quandt Test: Goldfeld, S.M. and Quandt, R.E. (1965). "Some Tests for Homoscedasticity." Journal of the American Statistical Association, 60(310), 539-547.
- library | Referenced against statsmodels' [het_breuschpagan](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.het_breuschpagan.html){:target="_blank"} (Breusch-Pagan Test)
- library | Referenced against statsmodels' [het_white](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.het_white.html){:target="_blank"} (White Test)
- library | Referenced against statsmodels' [het_goldfeldquandt](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.het_goldfeldquandt.html){:target="_blank"} (Goldfeld-Quandt Test)

**Args:**

- <u>dependent_ticker (str &#124; None, optional):</u> The dependent (predicted) asset.
Defaults to None, meaning the Toolkit instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The independent
(predictor) asset(s). Defaults to None, meaning every other ticker in
the Toolkit instance besides `dependent_ticker`.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default independent ticker(s) (has no effect when independent_tickers is given
explicitly). Defaults to False.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept in the underlying
regression. Defaults to True.
- <u>method (str, optional):</u> The test. Options are: "breusch_pagan" (Breusch-Pagan Test, in
Koenker's studentized form), "white" (White Test), "goldfeld_quandt" (Goldfeld-Quandt
Test). Defaults to "breusch_pagan".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The statistic ("Breusch-Pagan Statistic", "White Statistic" or
"Goldfeld-Quandt F-Statistic"), its p-value, and whether homoskedasticity is rejected at
the 5% level.

**Notes:**

- The regression is that of the dependent ticker's `column` (Return by default) on the
independent tickers' `column`, with a constant unless `add_constant` is False. The auxiliary
regressions always include a constant.
- The Goldfeld-Quandt Test splits the sample into two halves without dropping central
observations, and its p-value is two-sided.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["CAT", "DE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

# CAT (the first ticker) is dependent; DE is independent
toolkit.econometrics.get_heteroskedasticity_test()
```

Which returns:

|                              |   Value |
|:-----------------------------|--------:|
| Breusch-Pagan Statistic      |  0.0129 |
| P-Value                      |  0.9096 |
| Reject Homoskedasticity (5%) |  0      |

---

## get_durbin_watson_test
Calculate the Durbin-Watson statistic: whether consecutive residuals of a regression of the dependent ticker on the independent tickers are correlated (first-order autocorrelation), or the Breusch-Godfrey test of autocorrelation up to a number of lags.

Durbin-Watson's statistic measures whether each residual of a regression is correlated with the one before it, the null hypothesis being that it is not. The Breusch-Godfrey test asks the same of several lags at once. OLS standard errors assume that the residuals of consecutive periods are uncorrelated. When they are autocorrelated, the coefficients stay unbiased but the standard errors are unreliable, and positive autocorrelation in the residuals can signal an omitted trend or lagged effect. A rejection calls for a HAC (heteroskedasticity and autocorrelation consistent) covariance or generalised least squares with autocorrelated errors.

The Durbin-Watson Test of Durbin and Watson (1950, 1951) is the classical test of first-order autocorrelation in the residuals of a regression: it compares each residual with the one before it.

The formula for the Durbin-Watson Test divides the sum of the squared changes of the residuals by the sum of the squared residuals:

$$
\text{DW} = \frac{\sum_{t=2}^{n} (e_{t} - e_{t-1})^{2}}{\sum_{t=1}^{n} e_{t}^{2}}
$$

Where $$e_{t}$$ are the OLS residuals and n the number of observations. DW lies between 0 and 4 and is close to $$2 \cdot (1 - r)$$, with r the first-order autocorrelation of the residuals: a value near 2 means no first-order autocorrelation, values below 2 point to positive autocorrelation (consecutive residuals tend to share the same sign) and values above 2 to negative autocorrelation (residuals tend to alternate in sign). Its exact distribution depends on the regressors, so Durbin and Watson (1951) tabulated a lower and an upper bound of its critical values: below the lower bound positive autocorrelation is significant, above the upper bound it is not, and in between the test is inconclusive. It only looks at the first lag, has no exact p-value and is biased towards 2, and therefore invalid, when the regressors include lagged values of the dependent series.

The Breusch-Godfrey Test of Breusch (1978) and Godfrey (1978) is a Lagrange multiplier test of autocorrelation up to any number of lags p, which stays valid when the regressors include lagged values of the dependent series. It regresses the residuals on the original regressors and their own lags and asks whether the lags explain them.

The formula for the Breusch-Godfrey Test regresses the OLS residuals on the regressors and p lagged residuals, with the residuals before the sample set to 0:

$$
e_{t} = x'_{t} \cdot a + \sum_{j=1}^{p} \rho_{j} \cdot e_{t-j} + v_{t}
$$

The LM statistic is the number of observations times the R-squared of this auxiliary regression:

$$
R^{2} = 1 - \frac{\text{SSR}}{\sum (e_{t} - \bar{e})^{2}}
$$

$$
\text{LM} = n \cdot R^{2}
$$

Its F form compares the fit with and without the lagged residuals:

$$
F = \frac{\frac{\text{SSR}_{0} - \text{SSR}}{p}}{\frac{\text{SSR}}{n - k - p}}
$$

Where $$e_{t}$$ are the residuals of the regression, $$x_{t}$$ the regressors, a and $$\rho_{j}$$ the coefficients and $$v_{t}$$ the error of the auxiliary regression, SSR its residual sum of squares, $$\text{SSR}_{0}$$ that of the fit without the lags (the sum of $$e_{t}^{2}$$ when the regression has a constant), n the number of observations and k the number of regressors. LM is chi-squared with p degrees of freedom and F is $$F(p, n - k - p)$$ distributed under the null: no autocorrelation is rejected when the p-value is below the significance level. The test says that the residuals are autocorrelated, not at which lag; with too few lags it misses autocorrelation at longer lags, and too many lags cost power.

**Also known as:**

- Durbin-Watson Test: DW statistic, Durbin-Watson statistic, d statistic
- Breusch-Godfrey Test: BG test, serial correlation LM test, Godfrey test

**References:**

- paper | Durbin-Watson Test: Durbin, J., & Watson, G.S. (1950). "Testing for Serial Correlation in Least Squares Regression I." Biometrika, 37(3/4), 409-428.
- paper | Durbin-Watson Test: Durbin, J. and Watson, G.S. (1951). "Testing for Serial Correlation in Least Squares Regression II." Biometrika, 38(1/2), 159-177.
- paper | Breusch-Godfrey Test: Breusch, T.S. (1978). "Testing for Autocorrelation in Dynamic Linear Models." Australian Economic Papers, 17(31), 334-355.
- paper | Breusch-Godfrey Test: Godfrey, L.G. (1978). "Testing Against General Autoregressive and Moving Average Error Models when the Regressors Include Lagged Dependent Variables." Econometrica, 46(6), 1293-1301.
- library | Referenced against statsmodels' [durbin_watson](https://www.statsmodels.org/stable/generated/statsmodels.stats.stattools.durbin_watson.html){:target="_blank"} (Durbin-Watson Test)
- library | Referenced against statsmodels' [acorr_breusch_godfrey](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.acorr_breusch_godfrey.html){:target="_blank"} (Breusch-Godfrey Test)

**Args:**

- <u>dependent_ticker (str &#124; None, optional):</u> The dependent (predicted) asset.
Defaults to None, meaning the Toolkit instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The independent
(predictor) asset(s). Defaults to None, meaning every other ticker in
the Toolkit instance besides `dependent_ticker`.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default independent ticker(s) (has no effect when independent_tickers is given
explicitly). Defaults to False.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept in the underlying
regression. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>method (str, optional):</u> The test. Options are: "durbin_watson" (Durbin-Watson
Test), "breusch_godfrey" (Breusch-Godfrey Test). Defaults to "durbin_watson".
- <u>lags (int, optional):</u> The number of lagged residuals p of the Breusch-Godfrey test.
Defaults to 1.

**Returns:**

pd.Series: The Durbin-Watson statistic and an approximate interpretation flag, or
the Breusch-Godfrey LM statistic and its p-value, the F-statistic and its p-value
and whether no serial correlation is rejected at the 5% level (by the LM test).

**Notes:**

- The regression is that of the dependent ticker's `column` (Return by default) on the
independent tickers' `column`, with a constant unless `add_constant` is False. `lags` sets the
lagged residuals p of the Breusch-Godfrey Test (1 by default), whose rejection flag follows
the LM test.
- Unlike the other tests in this module, the Durbin-Watson statistic does not carry a formal p-value/reject flag at a
stated significance level -- see `specification_tests_model.get_durbin_watson_test` for why.
Its interpretation flag reads below 1.5 as likely positive and above 2.5 as likely
negative autocorrelation.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["HD", "LOW"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

# HD (the first ticker) is dependent; LOW is independent
toolkit.econometrics.get_durbin_watson_test()
```

Which returns:

|                         | Value              |
|:------------------------|:-------------------|
| Durbin-Watson Statistic | 1.8584             |
| Interpretation          | No Strong Evidence |

---

## get_non_nested_test
Calculate a test between two non-nested regressions of the dependent ticker: whether the regression on the independent tickers (model A) or the one on the alternative tickers (model B) explains it, when neither is a special case of the other.

A non-nested test compares two explanations of the same returns, such as a sector ETF against the market, or one factor set against another, when neither model is a special case of the other: the models are non-nested, so they cannot be compared with an F-test. The test takes one model as the null hypothesis and asks whether the other model explains something it misses, the alternative. Each test is run both ways, model A against model B and model B against model A. Rejecting one and not the other favours the one not rejected; rejecting both says each misses something the other has, and rejecting neither says the data cannot tell them apart. Unlike an information criterion, the tests can reject both models.

The J Test of Davidson and MacKinnon (1981) adds the fitted values of the rival model to the tested model as one extra regressor: if the tested model is right, the rival's predictions should add nothing to it. It turns the comparison into a single t-test.

The formula for the J Test regresses the dependent series on the regressors of model A and the fitted values of model B by OLS:

$$
y = X_{A} \cdot a + \delta \cdot \hat{y}_{B} + u
$$

The statistic is the t-statistic of the weight on model B's fitted values:

$$
t = \frac{\hat{\delta}}{\text{SE}(\hat{\delta})}
$$

Where y is the dependent series, $$X_{A}$$ the regressors of model A with a constant, a their coefficients, $$\hat{y}_{B}$$ the fitted values of model B, u the error and SE the standard error. Under the null that model A is right, t is asymptotically standard normal and here taken as Student-t with the regression's degrees of freedom: model A is rejected when the two-sided p-value is below the significance level, as model B's fit adds to it. In small samples the test rejects a correct model too often, most of all when the rival has many regressors or the models fit poorly.

The Encompassing Test, following the encompassing principle of Mizon and Richard (1986), asks whether the tested model encompasses the rival: whether it explains everything the rival does. It adds the rival's own regressors that the tested model lacks and tests them jointly with an F-test, against an artificial model that nests both.

The formula for the Encompassing Test regresses the dependent series on the regressors of model A and those of model B that model A does not have, by OLS:

$$
y = X_{A} \cdot a + Z_{B} \cdot b + u
$$

The statistic is the F-statistic of the added regressors, comparing the residual sum of squares of model A alone with that of the combined model:

$$
F = \frac{\frac{\text{SSR}_{A} - \text{SSR}}{q}}{\frac{\text{SSR}}{n - k}}
$$

Where y is the dependent series, $$X_{A}$$ the regressors of model A with a constant, $$Z_{B}$$ the regressors of model B that model A does not have, a and b their coefficients, u the error, $$\text{SSR}_{A}$$ and SSR the residual sums of squares of model A and of the combined model, q the number of columns of $$Z_{B}$$, n the number of observations and k the number of parameters of the combined model. F is $$F(q, n - k)$$ distributed under the null that model A encompasses model B: model A is rejected when the p-value is below the significance level. With many added regressors it spends more degrees of freedom than the J Test, which adds only one.

The Cox Test of Cox (1961, 1962), in the form of Pesaran (1974) for linear regressions, compares the log-likelihoods of the two models with the difference expected if the tested model were right. It is the original non-nested test, built on the likelihood ratio.

The formula for the Cox Test starts from the residual variances of the two models fitted by OLS and the projection $$M_{B}$$ on the residual space of model B:

$$
\hat{\sigma}_{A}^{2} = \frac{\text{SSR}_{A}}{n}
$$

$$
\hat{\sigma}_{B}^{2} = \frac{\text{SSR}_{B}}{n}
$$

$$
M_{B} = I - X_{B} \cdot (X'_{B} \cdot X_{B})^{-1} \cdot X'_{B}
$$

It then estimates the residual variance that model B would have if model A were right, and compares it with model B's actual residual variance:

$$
\hat{\sigma}_{\text{BA}}^{2} = \hat{\sigma}_{A}^{2} + \frac{\hat{\beta}_{A}' \cdot X'_{A} \cdot M_{B} \cdot X_{A} \cdot \hat{\beta}_{A}}{n}
$$

$$
c = \left(\frac{n}{2}\right) \cdot \ln\left(\frac{\hat{\sigma}_{B}^{2}}{\hat{\sigma}_{\text{BA}}^{2}}\right)
$$

The statistic standardises that difference by its variance:

$$
v = \left(\frac{\hat{\sigma}_{A}^{2}}{\hat{\sigma}_{\text{BA}}^{4}}\right) \cdot \hat{\beta}_{A}' \cdot X'_{A} \cdot M_{B} \cdot M_{A} \cdot M_{B} \cdot X_{A} \cdot \hat{\beta}_{A}
$$

$$
q = \frac{c}{\sqrt{v}}
$$

Where $$\text{SSR}_{A}$$ and $$\text{SSR}_{B}$$ are the residual sums of squares of the two models, n the number of observations, $$X_{A}$$ and $$X_{B}$$ their regressors with a constant, $$\hat{\beta}_{A}$$ the coefficients of model A, $$M_{A}$$ the projection on the residual space of model A and I the identity matrix. q is asymptotically standard normal under the null that model A is right: model A is rejected when the two-sided p-value is below the significance level. Like the J Test it rejects a correct model too often in small samples.

**Also known as:**

- J Test: Davidson-MacKinnon J test
- Encompassing Test: encompassing F-test, artificial nesting test
- Cox Test: Cox-Pesaran test, Cox likelihood ratio test

**References:**

- paper | J Test: Davidson, R. and MacKinnon, J.G. (1981). "Several Tests for Model Specification in the Presence of Alternative Hypotheses." Econometrica, 49(3), 781-793.
- paper | Encompassing Test: Mizon, G.E. and Richard, J.-F. (1986). "The Encompassing Principle and its Application to Testing Non-Nested Hypotheses." Econometrica, 54(3), 657-678.
- paper | Cox Test: Cox, D.R. (1961). "Tests of Separate Families of Hypotheses." Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability, 1, 105-123.
- paper | Cox Test: Cox, D.R. (1962). "Further Results on Tests of Separate Families of Hypotheses." Journal of the Royal Statistical Society, Series B, 24(2), 406-424.
- paper | Cox Test: Pesaran, M.H. (1974). "On the General Problem of Model Selection." Review of Economic Studies, 41(2), 153-171.
- paper | J Test, Cox Test: Godfrey, L.G. and Pesaran, M.H. (1983). "Tests of Non-Nested Regression Models: Small Sample Adjustments and Monte Carlo Evidence." Journal of Econometrics, 21(1), 133-154.
- library | Referenced against statsmodels' [compare_j](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.compare_j.html){:target="_blank"} (J Test)
- library | Referenced against statsmodels' [compare_encompassing](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.compare_encompassing.html){:target="_blank"} (Encompassing Test)
- library | Referenced against statsmodels' [compare_cox](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.compare_cox.html){:target="_blank"} (Cox Test)

**Args:**

- <u>dependent_ticker (str &#124; None, optional):</u> The dependent (predicted) asset.
Defaults to None, meaning the Toolkit instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The regressors of model A.
Defaults to None, meaning every other ticker in the Toolkit instance besides
`dependent_ticker` and the other independent tickers.
- <u>other_independent_tickers (str &#124; list[str] &#124; None, optional):</u> The regressors of model B.
Defaults to None, meaning "Benchmark".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the default
independent ticker(s) of model A. Defaults to False.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>method (str, optional):</u> The test. Options are: "j_test" (J Test), "encompassing"
(Encompassing Test), "cox" (Cox Test). Defaults to "j_test".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Two rows, model A against model B and model B against model A, with the
statistic, its p-value and whether the tested model is rejected at the 5% level.

**Notes:**

- Model A regresses the dependent ticker's `column` (Return by default) on
`independent_tickers`, model B on `other_independent_tickers` (the benchmark by default);
every model has a constant.
- The J Test takes its p-value from the Student-t distribution with the degrees of freedom of
the augmented regression, the Cox Test from the standard normal distribution.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "XLE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

# XOM explained by XLE (model A) or by the benchmark SPY (model B)
toolkit.econometrics.get_non_nested_test()
```

Which returns:

|                         |   J t-Statistic |   P-Value | Reject Tested Model (5%)   |
|:------------------------|----------------:|----------:|:---------------------------|
| Model A against Model B |         -7.3058 |         0 | True                       |
| Model B against Model A |         33.215  |         0 | True                       |

---

## get_vif
Calculate the Variance Inflation Factor (VIF) of every ticker: how much its correlation with the other tickers (multicollinearity) inflates the variance of its coefficient when they are regressors together.

The Variance Inflation Factor (VIF) measures multicollinearity: how much the correlation of a regressor with the other regressors inflates the variance of its coefficient. Multicollinearity, where one regressor can (nearly) be predicted from the others, does not bias regression coefficients but inflates their standard errors. Individual coefficients can then look insignificant, and swing wildly between samples, even when the regressors jointly explain the dependent variable well. The VIF measures this for each regressor by regressing it on all the others.

The formula for the Variance Inflation Factor is as follows:

$$
\text{VIF}_{i} = \frac{1}{1 - R_{i}^{2}}
$$

Where $$R_{i}^{2}$$ is the R-squared of the OLS regression of regressor i on a constant and every other regressor.

A VIF of 1 means the regressor is uncorrelated with the others; a VIF of V means the variance of its coefficient is V times larger than it would be without multicollinearity. Marquardt (1970) treats a VIF above 10 as a sign of harmful multicollinearity. Assets that move closely together, such as several stocks from the same sector, have high VIFs, which is worth checking before using them together as independent tickers in a regression.

**Also known as:** VIF.

**References:**

- paper | Marquardt, D.W. (1970). "Generalized Inverses, Ridge Regression, Biased Linear Estimation, and Nonlinear Estimation." Technometrics, 12(3), 591-612.
- library | Referenced against statsmodels' [variance_inflation_factor](https://www.statsmodels.org/stable/generated/statsmodels.stats.outliers_influence.variance_inflation_factor.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to use. Defaults to "Return".
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" among the
regressors tested. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The VIF of each asset, indexed by ticker.

**Notes:**

- Unlike the other methods in this module, `get_vif` has no `dependent_ticker` -- VIF is a
property of the regressors alone, independent of any particular dependent variable.
- `VIF > 10` is the threshold of Marquardt (1970) for harmful multicollinearity.
- Every regressor is a ticker's column (Return by default).
- Related measures: `get_ols`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GOOGL", "META", "AMZN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.econometrics.get_vif()
```

Which returns:

|       |    VIF |
|:------|-------:|
| GOOGL | 1.4431 |
| META  | 1.8234 |
| AMZN  | 2.0804 |

---

## get_ramsey_reset_test
Calculate a test of the functional form: whether a linear regression of the dependent ticker on the independent tickers misses a non-linear term, with Ramsey's RESET test, the Rainbow test or the Harvey-Collier test.

Ramsey's RESET test, the Rainbow test and the Harvey-Collier test are tests of the functional form: they ask whether a linear regression describes the relation correctly, the null hypothesis, or misses a non-linear term, a transformation or a relevant variable, the alternative. A misspecified form biases the coefficients and leaves structure in the residuals. The tests say that something is missing, not what: a rejection is a signal to reconsider the specification, for example with a squared or interaction term or a log transformation, not a prescription.

The Ramsey RESET Test (regression equation specification error test) of Ramsey (1969) uses the fact that the fitted values of a misspecified linear regression still carry information about the missing piece. It adds powers of the fitted values to the regression and checks whether they are jointly significant, comparing the original (restricted) with the augmented (unrestricted) model.

The formula for the Ramsey RESET Test fits the augmented regression by OLS, with the powers of the fitted values of the original regression from 2 up to P:

$$
y_{t} = x'_{t} \cdot \beta + \sum_{j=2}^{P} \gamma_{j} \cdot \hat{y}_{t}^{j} + u_{t}
$$

The statistic is the F-statistic of the added powers, comparing the residual sums of squares of both models:

$$
F = \frac{\frac{\text{RSS}_{r} - \text{RSS}_{u}}{q}}{\frac{\text{RSS}_{u}}{n - k_{u}}}
$$

Where $$y_{t}$$ is the dependent series, $$x_{t}$$ the regressors and $$\beta$$ their coefficients, $$\hat{y}_{t}$$ the fitted values of the original regression, $$\gamma_{j}$$ the coefficients of their powers, P the highest power (3 by default), $$u_{t}$$ the error, $$\text{RSS}_{r}$$ and $$\text{RSS}_{u}$$ the residual sums of squares of the original and the augmented model, $$q = P - 1$$ the number of added terms, n the number of observations and $$k_{u}$$ the number of parameters of the augmented model. F follows an $$F(q, n - k_{u})$$ distribution under the null: the linear form is rejected when the p-value is below the significance level. The powers of the fitted values are strongly correlated with each other, so higher powers add little, and heteroskedasticity can also lead the test to reject.

The Rainbow Test of Utts (1982) fits the regression on the central half of the sample and asks whether that fit describes the outer observations as well. A non-linear relation, or one that changes, is approximated better by a straight line over a narrow range than over the whole sample, so the outer observations fit worse.

The formula for the Rainbow Test takes the central $$n_{c}$$ observations, from Start on:

$$
\text{Start} = \left\lceil \frac{n}{4}\right\rceil
$$

$$
n_{c} = \left\lfloor \frac{n}{2}\right\rfloor
$$

It compares the residual sum of squares of the full sample with that of the central fit:

$$
F = \frac{\frac{\text{SSR} - \text{SSR}_{c}}{n - n_{c}}}{\frac{\text{SSR}_{c}}{n_{c} - k}}
$$

Where n is the number of observations, SSR and $$\text{SSR}_{c}$$ the residual sums of squares of the regression fitted on the full sample and on the central part, and k the number of parameters. F follows an $$F(n - n_{c}, n_{c} - k)$$ distribution under the null: the linear form is rejected when the p-value is below the significance level. Here the centre is a span of time, so the test also rejects when the relation changed over the sample, and a variance that is higher at the ends moves it too.

The Harvey-Collier Test of Harvey and Collier (1977) uses the recursive residuals, the one-step-ahead forecast errors of the regression fitted on everything before each date. When the linear form is right these are independent with mean zero; a missing non-linear term makes them drift to one side, so their mean moves away from zero.

The formula for the Harvey-Collier Test computes the recursive residual $$w_{t}$$ of every date from the regression fitted on the observations before it, scaled to the same variance:

$$
w_{t} = \frac{y_{t} - x'_{t} \cdot \hat{b}_{t-1}}{\sqrt{1 + x'_{t} \cdot (X'_{t-1} \cdot X_{t-1})^{-1} \cdot x_{t}}}
$$

The statistic is the t-statistic of the mean of these residuals:

$$
m = n - k
$$

$$
t = \frac{\sqrt{m} \cdot \bar{w}}{s_{w}}
$$

Where $$y_{t}$$ is the dependent series, $$x_{t}$$ the regressors on date t, $$\hat{b}_{t-1}$$ the OLS fit on the first $$t - 1$$ observations $$X_{t-1}$$, n the number of observations, k the number of parameters, m the number of recursive residuals (for $$t = k + 1$$, ..., n), $$\bar{w}$$ their mean and $$s_{w}$$ their standard deviation. t is Student-t with $$m - 1$$ degrees of freedom under the null: the linear form is rejected when the two-sided p-value is below the significance level. The order of the observations matters: it detects a misspecification that shows up along the time order of the sample, such as a curve in a trending regressor or a drifting relation.

**Also known as:**

- Ramsey RESET Test: RESET test, Ramsey RESET, regression specification error test
- Rainbow Test: Utts test, Utts rainbow test
- Harvey-Collier Test: recursive residuals test, Harvey-Collier t-test

**References:**

- paper | Ramsey RESET Test: Ramsey, J.B. (1969). "Tests for Specification Errors in Classical Linear Least-Squares Regression Analysis." Journal of the Royal Statistical Society, Series B, 31(2), 350-371.
- paper | Rainbow Test: Utts, J.M. (1982). "The Rainbow Test for Lack of Fit in Regression." Communications in Statistics - Theory and Methods, 11(24), 2801-2815.
- paper | Harvey-Collier Test: Harvey, A.C. and Collier, P. (1977). "Testing for Functional Misspecification in Regression Analysis." Journal of Econometrics, 6(1), 103-119.
- library | Referenced against statsmodels' [linear_reset](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.linear_reset.html){:target="_blank"} (Ramsey RESET Test)
- library | Referenced against statsmodels' [linear_rainbow](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.linear_rainbow.html){:target="_blank"} (Rainbow Test)
- library | Referenced against statsmodels' [linear_harvey_collier](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.linear_harvey_collier.html){:target="_blank"} (Harvey-Collier Test)

**Args:**

- <u>dependent_ticker (str &#124; None, optional):</u> The dependent (predicted) asset.
Defaults to None, meaning the Toolkit instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The independent
(predictor) asset(s). Defaults to None, meaning every other ticker in
the Toolkit instance besides `dependent_ticker`.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default independent ticker(s) (has no effect when independent_tickers is given
explicitly). Defaults to False.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly).
Defaults to "daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept in the underlying
regression. Defaults to True.
- <u>method (str, optional):</u> The test. Options are: "reset" (Ramsey RESET Test), "rainbow"
(Rainbow Test), "harvey_collier" (Harvey-Collier Test). Defaults to "reset".
- <u>power (int, optional):</u> The highest power of the fitted values to add, for "reset" only.
Defaults to 3.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The statistic ("RESET F-Statistic", "Rainbow F-Statistic" or "Harvey-Collier
t-Statistic"), its p-value, and whether correct specification is rejected at the 5%
level.

**Notes:**

- The regression is that of the dependent ticker's `column` (Return by default) on the
independent tickers' `column`, with a constant unless `add_constant` is False.
- `power` sets the highest power P of the fitted values of the Ramsey RESET Test (3 by
default); its F-statistic uses the classical covariance.
- The Rainbow Test takes the central half of the sample in time order, as statsmodels'
`linear_rainbow` does by default.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NKE", "ADS.DE"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

# NKE (the first ticker) is dependent; ADS.DE is independent
toolkit.econometrics.get_ramsey_reset_test()
```

Which returns:

|                                   |   Value |
|:----------------------------------|--------:|
| RESET F-Statistic                 |  1.4847 |
| P-Value                           |  0.2285 |
| Reject Correct Specification (5%) |  0      |

---

## get_chow_test
Calculate the Chow test: whether the coefficients of a regression of the dependent ticker on the independent tickers changed at a given break date (a structural break), or the Quandt-Andrews test when the date is unknown.

The Chow test and the Quandt-Andrews test are tests for a structural break: they ask whether the coefficients of a regression stayed the same throughout the sample, the null hypothesis, or changed at some date, the alternative: an asset's beta shifting after a merger, a regulatory change or a market regime change. A single regression over a sample with a break is misspecified, as its coefficients average two different relations.

The Chow Test of Chow (1960) checks for a break at a date chosen in advance. It splits the sample at that date into a period before and a period after, fits the regression on each part and on the full sample, and asks with an F-test whether letting the coefficients differ between the two periods reduces the residual sum of squares by more than chance explains.

The formula for the Chow Test compares the residual sum of squares of the full-sample regression with the sum of those of the two sub-periods:

$$
F = \frac{\frac{\text{RSS}_{\text{pooled}} - (\text{RSS}_{1} + \text{RSS}_{2})}{k}}{\frac{\text{RSS}_{1} + \text{RSS}_{2}}{n - 2 \cdot k}}
$$

Where $$\text{RSS}_{\text{pooled}}$$ is the residual sum of squares of the full-sample regression, $$\text{RSS}_{1}$$ and $$\text{RSS}_{2}$$ those of the regressions before and after the break date, k the number of parameters (including the constant) and n the total number of observations. F follows an $$F(k, n - 2 \cdot k)$$ distribution under the null of no break: a break at the date is found when the p-value is below the significance level. The date must be chosen before looking at the data; testing many candidate dates and keeping the most significant overstates the evidence, which is what the Quandt-Andrews Test corrects. The test also assumes the same residual variance in both periods, and a change in variance alone can lead it to reject.

The Quandt-Andrews Test is the Chow Test for a break at an unknown date. Quandt (1960) proposed taking the largest Chow statistic over all candidate dates; Andrews (1993) derived the distribution of that maximum, which lies well above the F-distribution, because the date was searched for.

The formula for the Quandt-Andrews Test computes the Chow F-statistic for a break at every candidate date $$\tau$$ and takes the largest, whose date estimates the break:

$$
\text{Sup F} = \max\left(F(\tau)\right)
$$

The p-value approximates the tail of the supremum of a squared Bessel process of order k (Andrews, 1993), from the sup-Wald statistic c and the trimming fraction $$\pi_{0}$$:

$$
c = k \cdot \text{Sup F}
$$

$$
\lambda = \frac{(1 - \pi_{0})^{2}}{\pi_{0}^{2}}
$$

$$
\text{P Value} = \min\left(1, \frac{c^{k/2} \cdot \exp\left(-\frac{c}{2}\right)}{2^{k/2} \cdot \Gamma\left(\frac{k}{2}\right)} \cdot \left(\left(1 - \frac{k}{c}\right) \cdot \ln\left(\lambda\right) + \frac{2}{c}\right)\right)
$$

Where $$F(\tau)$$ is the Chow F-statistic with the break at date $$\tau$$, searched over every date outside the first and last $$\pi_{0}$$ of the sample (0.15 by default), k the number of parameters and $$\Gamma$$ the gamma function. No break is rejected when the p-value is below the significance level, or Sup F above the critical values of Andrews (1993), which depend on k and $$\pi_{0}$$. The test cannot find a break close to the ends of the sample, and with several breaks it points to one of them only.

**Also known as:**

- Chow Test: Chow breakpoint test
- Quandt-Andrews Test: sup-F test, Quandt likelihood ratio test, QLR test, Andrews test

**References:**

- paper | Chow Test: Chow, G.C. (1960). "Tests of Equality Between Sets of Coefficients in Two Linear Regressions." Econometrica, 28(3), 591-605.
- paper | Quandt-Andrews Test: Quandt, R.E. (1960). "Tests of the Hypothesis that a Linear Regression System Obeys Two Separate Regimes." Journal of the American Statistical Association, 55(290), 324-330.
- paper | Quandt-Andrews Test: Andrews, D.W.K. (1993). "Tests for Parameter Instability and Structural Change with Unknown Change Point." Econometrica, 61(4), 821-856.

**Args:**

- <u>break_date (str &#124; None, optional):</u> The date (e.g. "2021-06-30") at which to split the
sample for "chow" -- all periods ending on or after this date, the period that contains
it included, form the "after" sub-sample, everything before it forms the "before"
sub-sample. Required for "chow", not used by "quandt_andrews". Defaults to None.
- <u>dependent_ticker (str &#124; None, optional):</u> The dependent (predicted) asset.
Defaults to None, meaning the Toolkit instance's first ticker.
- <u>independent_tickers (str &#124; list[str] &#124; None, optional):</u> The independent
(predictor) asset(s). Defaults to None, meaning every other ticker in
the Toolkit instance besides `dependent_ticker`.
- <u>include_benchmark (bool, optional):</u> Whether to include "Benchmark" in the
default independent ticker(s) (has no effect when independent_tickers is given
explicitly). Defaults to False.
- <u>period (str, optional):</u> The data frequency (daily, weekly, monthly, quarterly, or yearly). Defaults to
"daily".
- <u>column (str, optional):</u> The historical data column to regress on. Defaults to "Return".
- <u>add_constant (bool, optional):</u> Whether to include an intercept in the underlying
regression(s). Defaults to True.
- <u>method (str, optional):</u> The test. Options are: "chow" (Chow Test, at `break_date`),
"quandt_andrews" (Quandt-Andrews Test, for an unknown break date). Defaults to "chow".
- <u>trim (float, optional):</u> The share of the sample left out of the break search at each
end, for "quandt_andrews" only. Defaults to 0.15.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to
None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The Chow F-statistic (or the Sup-F statistic with its "Break Date"), its
p-value, and whether no structural break is rejected at the 5% level.

**Raises:**

ValueError: If `break_date` does not leave enough observations on either side of the
split to estimate the regression's parameters.

**Notes:**

- The regression is that of the dependent ticker's `column` (Return by default) on the
independent tickers' `column`, with a constant unless `add_constant` is False. The Chow Test
splits the sample at `break_date`: the second sub-period starts at the first period that ends
on or after it (the date itself with daily data, the month that contains it with monthly
data). The Quandt-Andrews Test leaves out the first and last `trim` (0.15 by default) of the
sample.
- The Quandt-Andrews p-value is the asymptotic tail approximation, accurate for the small
p-values that decide the test (5.1% at Andrews' 5% critical value of 8.68 for one
coefficient) and too large for large p-values.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# NVDA is dependent and the Benchmark independent, with a break at the launch of ChatGPT
toolkit.econometrics.get_chow_test(break_date="2022-11-30", include_benchmark=True)
```

Which returns:

|                                 |   Value |
|:--------------------------------|--------:|
| Chow F-Statistic                |  0.8161 |
| P-Value                         |  0.4424 |
| Reject No Structural Break (5%) |  0      |

---

