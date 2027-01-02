---
title: Portfolio Optimization
seo_title: "Portfolio Optimization in Python | Finance Toolkit"
seo_title_suffix: false
excerpt: The Portfolio Optimization module builds portfolios from the tickers of a Toolkit, from minimum variance, maximum Sharpe ratio and risk parity weights to the efficient frontier, risk contributions, stress tests and attribution.
description: "Build minimum variance, maximum Sharpe and risk parity portfolios, plot the efficient frontier and run stress tests and attribution in Python."
author_profile: false
permalink: /projects/financetoolkit/docs/portfolio-optimization
classes: wide-sidebar
layout: single
sidebar:
    nav: "financetoolkit-docs-portfolio-optimization"
---

The Portfolio Optimization module turns a list of tickers into portfolio weights, such as the [minimum variance](/projects/financetoolkit/docs/portfolio-optimization/minimum-variance), [maximum Sharpe ratio](/projects/financetoolkit/docs/portfolio-optimization/maximum-sharpe-ratio) and [Hierarchical Risk Parity](/projects/financetoolkit/docs/portfolio-optimization/hierarchical-risk-parity) portfolios. It also draws the [efficient frontier](/projects/financetoolkit/docs/portfolio-optimization/efficient-frontier), applies Black-Litterman views and shows where the risk and return of a portfolio come from.

{% include ft-docs-start.html %}

{% include financetoolkit-getting-started/portfolio-optimization.md %}

## get_risk_contributions
Calculate how much each asset contributes to the risk of a portfolio.

The risk contribution of an asset is its weight times its marginal contribution, the change in the risk of the portfolio from a small increase in that weight. Litterman (1997) used this decomposition to find the hot spots of a portfolio, the positions that add most to its risk, and the hedges that reduce it. For a risk measure that doubles when every weight doubles, Euler's theorem makes the contributions add up to the risk of the portfolio (Tasche, 2000), so they split that risk among the assets: the Euler allocation. A large position in a calm asset can contribute less risk than a small one in a volatile asset, and an asset that tends to gain when the portfolio loses contributes a negative amount, as it hedges the rest. The percentage contribution, the risk contribution over the risk of the portfolio, compares directly with the weight: an asset whose share of the risk lies far above its share of the capital is a hot spot.

The Volatility Contribution splits the volatility of the portfolio, the standard deviation of its returns from the covariance estimate, among the assets. Menchero and Davis (2011) showed that the marginal contribution equals the volatility of the asset times its correlation with the portfolio, so every contribution reads as exposure times volatility times correlation.

The formula for the Volatility Contribution starts from the annualized volatility $$\sigma_{p}$$ of the portfolio, with $$w_{i}$$ the weight of asset i of the N assets and $$\Sigma$$ the annualized covariance matrix:

$$
\sigma_{p} = \sqrt{\sum_{i=1}^{N} \sum_{j=1}^{N} w_{i} \cdot w_{j} \cdot \Sigma_{i,j}}
$$

The marginal contribution $$\text{MC}_{i}$$ is the derivative of $$\sigma_{p}$$ by the weight of asset i, which equals the volatility $$\sigma_{i}$$ of the asset times its correlation $$\rho_{i,p}$$ with the portfolio:

$$
\text{MC}_{i} = \frac{\sum_{j=1}^{N} \Sigma_{i,j} \cdot w_{j}}{\sigma_{p}}
$$

$$
\text{MC}_{i} = \sigma_{i} \cdot \rho_{i,p}
$$

The risk contribution $$\text{RC}_{i}$$ is the weight times the marginal contribution, and the contributions add up to $$\sigma_{p}$$:

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

A percentage contribution above the weight means the asset adds more than its size to the volatility, through its own volatility, its correlation with the rest or both, and a negative correlation with the portfolio gives a negative contribution. The covariance matrix describes co-movement on average, so these contributions say little about how the assets behave in a crash, which the tail and drawdown contributions address.

The Conditional Value at Risk Contribution splits the expected shortfall (CVaR) of the portfolio, the average loss in its worst periods, among the assets. The expected shortfall doubles when the weights double, and its derivative by the weight of an asset is the average loss of that asset in the worst periods of the portfolio (Tasche, 2000; Scaillet, 2004), so the contributions show which assets lose when the portfolio does.

The formula for the Conditional Value at Risk Contribution starts from the returns $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

It weighs the periods by the tail probabilities $$p_{t}$$ of Rockafellar and Uryasev (2002): $$\frac{1}{\alpha \cdot T}$$ for each of the $$\left\lfloor \alpha \cdot T\right\rfloor$$ lowest returns of the portfolio, what is left of a total of 1 for the next one and zero for the others, with $$\alpha$$ the tail probability:

$$
\text{CVaR} = -\sum_{t=1}^{T} p_{t} \cdot X_{t}
$$

The marginal contribution $$\text{MC}_{i}$$ is the same average of the returns of asset i, and the risk contribution $$\text{RC}_{i}$$ the weight times it:

$$
\text{MC}_{i} = -\sum_{t=1}^{T} p_{t} \cdot r_{i,t}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the expected shortfall per period (e.g. daily), not annualized. An asset can have a modest volatility contribution and a large one here when it falls together with the rest in the worst periods. Only the tail share of the periods enters, so the contributions move more from one sample to the next than those of the volatility.

The Semideviation Contribution splits the downside deviation of the portfolio below a return of zero (Sortino and Price, 1994) among the assets. Only the periods in which the portfolio loses count, and an asset contributes by losing in those periods.

The formula for the Semideviation Contribution starts from the returns $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and their semideviation SD:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{SD} = \sqrt{\frac{\sum_{t=1}^{T} \min\left(X_{t}, 0\right)^{2}}{T}}
$$

The marginal contribution $$\text{MC}_{i}$$ is the derivative of SD by the weight of asset i, and the risk contribution $$\text{RC}_{i}$$ the weight times it:

$$
\text{MC}_{i} = \frac{\sum_{t=1}^{T} \min\left(X_{t}, 0\right) \cdot r_{i,t}}{T \cdot \text{SD}}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the semideviation per period. Gains of the portfolio, however large, do not enter, so an asset that only adds upside swings contributes little.

The Mean Absolute Deviation Contribution splits the mean absolute deviation of the portfolio returns from their average (Konno and Yamazaki, 1991) among the assets. An asset contributes by moving with the deviations of the portfolio from its mean.

The formula for the Mean Absolute Deviation Contribution starts from the returns $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and their mean absolute deviation MAD around their average $$\mu_{p}$$:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{MAD} = \frac{\sum_{t=1}^{T} \left\lvert X_{t} - \mu_{p}\right\rvert}{T}
$$

The marginal contribution $$\text{MC}_{i}$$ weighs the deviations of asset i from its average $$\mu_{i}$$ by the sign of the deviation of the portfolio, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\sum_{t=1}^{T} \operatorname{sign}\left(X_{t} - \mu_{p}\right) \cdot (r_{i,t} - \mu_{i})}{T}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the mean absolute deviation per period. Each deviation counts in proportion to its size rather than its square, so a single extreme period weighs less than in the volatility contribution.

The Conditional Drawdown at Risk Contribution splits the Conditional Drawdown at Risk (CDaR) of the portfolio, the average of its deepest drawdowns (Chekhlov, Uryasev and Zabarankin, 2005), among the assets. Every drawdown of the portfolio is the sum of the falls of the assets since the peak of the portfolio, so the marginal contribution of an asset is its average fall over the worst drawdown periods of the portfolio (Goldberg and Mahmoud, 2017).

The formula for the Conditional Drawdown at Risk Contribution starts from the uncompounded cumulative returns $$C_{i,t}$$ of every asset and $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, both zero before the first period:

$$
C_{i,t} = \sum_{s=1}^{t} r_{i,s}
$$

$$
Y_{t} = \sum_{i=1}^{N} w_{i} \cdot C_{i,t}
$$

The drawdown $$D_{t}$$ of the portfolio is its distance below its peak, with k the latest period up to t in which the portfolio stood at its highest, and $$d_{i,t}$$ is the part of asset i, its own fall since that peak:

$$
D_{t} = Y_{k} - Y_{t}
$$

$$
d_{i,t} = C_{i,k} - C_{i,t}
$$

With the tail probabilities $$p_{t}$$ of Rockafellar and Uryasev (2002), $$\frac{1}{\alpha \cdot T}$$ for each of the $$\left\lfloor \alpha \cdot T\right\rfloor$$ deepest of the T drawdowns, what is left of a total of 1 for the next one and zero for the others, with $$\alpha$$ the tail probability, the CDaR, the marginal contribution $$\text{MC}_{i}$$ and the risk contribution $$\text{RC}_{i}$$ are:

$$
\text{CDaR} = \sum_{t=1}^{T} p_{t} \cdot D_{t}
$$

$$
\text{MC}_{i} = \sum_{t=1}^{T} p_{t} \cdot d_{i,t}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the CDaR of the uncompounded cumulative return, per period. They show which assets drove the deepest falls of the portfolio, which matters to an investor who judges a strategy by its drawdowns; the deepest drawdowns often belong to a single episode, so they rest on few independent observations.

The Value at Risk Contribution splits the historical Value at Risk of the portfolio, the loss that only the worst $$\alpha$$ share of the periods exceed, among the assets.

The formula for the Value at Risk Contribution starts from the returns $$X_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and their alpha quantile $$Q(X, \alpha)$$ with the sign turned, with $$\alpha$$ the tail probability:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{VaR} = -Q(X, \alpha)
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{VaR}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{VaR}(w + h \cdot e_{i}) - \text{VaR}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the Value at Risk per period. The quantile rests on the returns of the one or two periods at it, so the marginal contribution of an asset is close to its loss in those periods and jumps when another period takes their place.

The Entropic Value at Risk Contribution splits the Entropic Value at Risk (EVaR) of the portfolio among the assets. Ahmadi-Javid (2012) defined the EVaR as the tightest upper bound on the Value at Risk that the Chernoff inequality gives from the moment generating function of the losses; it lies between the Conditional Value at Risk and the largest loss.

The formula for the Entropic Value at Risk Contribution starts from the returns $$X_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and their EVaR, with E the average over the periods, $$\alpha$$ the tail probability and $$z_{0}$$ the value of $$z > 0$$ at which the bound is lowest:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{EVaR} = z_{0} \cdot \ln\left(\frac{\mathbb{E}\left[\exp\left(-\frac{X_{t}}{z_{0}}\right)\right]}{\alpha}\right)
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{EVaR}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{EVaR}(w + h \cdot e_{i}) - \text{EVaR}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the EVaR per period. Every loss enters with an exponential weight, so the largest losses dominate and the contributions lean towards the assets that fell most in the worst periods.

The Worst Realization Contribution splits the largest loss of the portfolio over the sample, its lowest return with the sign turned (Young, 1998), among the assets.

The formula for the Worst Realization Contribution starts from the returns $$X_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and the lowest of them over the periods:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{WR} = -\min\left(X_{t}\right)
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{WR}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{WR}(w + h \cdot e_{i}) - \text{WR}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the worst realization, and as it is a single period, the marginal contribution of every asset is its loss in that period: the decomposition describes one day (or month) and changes completely when another period becomes the worst.

The Gini Mean Difference Contribution splits the Gini mean difference of the portfolio, the average absolute difference between its returns in two periods (Yitzhaki, 1982), among the assets. It measures the dispersion of the returns like the volatility, with absolute rather than squared differences.

The formula for the Gini Mean Difference Contribution starts from the returns $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and their Gini mean difference GMD:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{GMD} = \frac{\sum_{s=1}^{T} \sum_{t=1}^{T} \left\lvert X_{s} - X_{t}\right\rvert}{T \cdot (T - 1)}
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{GMD}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{GMD}(w + h \cdot e_{i}) - \text{GMD}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the Gini mean difference per period. Gains and losses count alike, so it splits the dispersion of the portfolio rather than its losses.

The Tail Gini Contribution splits the Tail Gini of the portfolio among the assets. The Tail Gini of Furman, Wang and Zitikis (2017) measures the losses in the worst $$\alpha$$ share of the returns and, unlike the Conditional Value at Risk, also how far those losses spread out; it is a weighted sum of the Conditional Value at Risk at tail probabilities up to alpha (Cajas, 2021).

The formula for the Tail Gini Contribution starts from the Conditional Value at Risk $$\text{CVaR}(\alpha_{j})$$ of the portfolio returns $$X_{t}$$, the sum of the weights $$w_{i}$$ times the returns $$r_{i,t}$$ of the N assets, at $$m = 100$$ tail probabilities $$\alpha_{1}$$ to $$\alpha_{m} = \alpha$$ spaced evenly from 0.0001, weighed with the coefficients $$c_{j}$$, the middle one for every j from 2 to $$m - 1$$:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{TG} = \sum_{j=1}^{m} c_{j} \cdot \text{CVaR}(\alpha_{j})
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

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{TG}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{TG}(w + h \cdot e_{i}) - \text{TG}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the Tail Gini per period. The worst returns within the tail weigh more than in the Conditional Value at Risk, so the assets that fell most in the very worst periods take a larger share.

The Lower Partial Moment Contribution splits the first lower partial moment of the portfolio below a return of zero, the average shortfall below zero (Bawa, 1975), among the assets.

The formula for the Lower Partial Moment Contribution starts from the returns $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and their first lower partial moment LPM:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{LPM} = \frac{\sum_{t=1}^{T} \max\left(-X_{t}, 0\right)}{T}
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{LPM}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{LPM}(w + h \cdot e_{i}) - \text{LPM}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the lower partial moment per period. Unlike in the semideviation, a shortfall counts in proportion to its size rather than its square.

The Kurtosis Contribution splits the kurtosis measure of the portfolio, the square root of the fourth central moment of its returns, among the assets. The fourth power weighs the largest deviations from the mean far more than the variance does, so the measure reacts to fat tails.

The formula for the Kurtosis Contribution starts from the returns $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, their average $$\mu_{p}$$ and the kurtosis measure K:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
K = \sqrt{\frac{\sum_{t=1}^{T} (X_{t} - \mu_{p})^{4}}{T}}
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$K(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step. Doubling every weight multiplies K by four, so half of the weight times the marginal contribution gives the risk contribution $$\text{RC}_{i}$$:

$$
\text{MC}_{i} = \frac{K(w + h \cdot e_{i}) - K(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = \frac{w_{i} \cdot \text{MC}_{i}}{2}
$$

The contributions add up to the kurtosis measure per period. An asset with rare, large moves contributes more here than to the volatility.

The Maximum Drawdown Contribution splits the maximum drawdown of the uncompounded cumulative return of the portfolio, its largest fall from a peak, among the assets.

The formula for the Maximum Drawdown Contribution starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$ (the highest Y up to t, and at least zero) and the largest of them:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

$$
\text{MDD} = \max\left(D_{t}\right)
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{MDD}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{MDD}(w + h \cdot e_{i}) - \text{MDD}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the maximum drawdown and describe a single episode: the assets that drove the worst fall of the sample.

The Average Drawdown Contribution splits the average drawdown of the uncompounded cumulative return of the portfolio over all periods among the assets.

The formula for the Average Drawdown Contribution starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$ (the highest Y up to t, and at least zero) and their average over the T periods:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

$$
\text{ADD} = \frac{\sum_{t=1}^{T} D_{t}}{T}
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{ADD}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{ADD}(w + h \cdot e_{i}) - \text{ADD}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the average drawdown per period. Every drawdown period counts, so long and shallow drawdowns weigh as much as short and deep ones of the same area.

The Drawdown at Risk Contribution splits the Drawdown at Risk (DaR) of the portfolio, the drawdown of the uncompounded cumulative return that only the deepest $$\alpha$$ share of the drawdowns exceed (Chekhlov, Uryasev and Zabarankin, 2005), among the assets.

The formula for the Drawdown at Risk Contribution starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$ (the highest Y up to t, and at least zero) and their $$1 - \alpha$$ quantile $$Q(D, 1 - \alpha)$$, with $$\alpha$$ the tail probability:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

$$
\text{DaR} = Q(D, 1 - \alpha)
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{DaR}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{DaR}(w + h \cdot e_{i}) - \text{DaR}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the Drawdown at Risk. Like the Value at Risk, it rests on the one or two periods at the quantile, so the contributions jump when another period takes their place.

The Entropic Drawdown at Risk Contribution splits the Entropic Drawdown at Risk (EDaR) of the portfolio, the Entropic Value at Risk of Ahmadi-Javid (2012) applied to the drawdowns of the uncompounded cumulative return, among the assets. It lies between the Conditional Drawdown at Risk and the maximum drawdown.

The formula for the Entropic Drawdown at Risk Contribution starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$ (the highest Y up to t, and at least zero) and their entropic bound, with E the average over the periods, $$\alpha$$ the tail probability and $$z_{0}$$ the value of $$z > 0$$ at which the bound is lowest:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

$$
\text{EDaR} = z_{0} \cdot \ln\left(\frac{\mathbb{E}\left[\exp\left(\frac{D_{t}}{z_{0}}\right)\right]}{\alpha}\right)
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{EDaR}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{EDaR}(w + h \cdot e_{i}) - \text{EDaR}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the EDaR. The deepest drawdowns weigh exponentially more than the others, so the assets behind the worst falls take most of it.

The Ulcer Index Contribution splits the Ulcer Index of the portfolio, the root mean square of the drawdowns of its uncompounded cumulative return (Martin and McCann, 1989), among the assets. Squaring the drawdowns penalizes deep and long drawdowns most.

The formula for the Ulcer Index Contribution starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$ (the highest Y up to t, and at least zero) and their root mean square over the T periods:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

$$
\text{UI} = \sqrt{\frac{\sum_{t=1}^{T} D_{t}^{2}}{T}}
$$

The marginal contribution $$\text{MC}_{i}$$ follows from central differences of $$\text{UI}(w)$$ at the weights w, with $$e_{i}$$ the vector with 1 for asset i and 0 elsewhere and h a small step, and the risk contribution $$\text{RC}_{i}$$ is the weight times it:

$$
\text{MC}_{i} = \frac{\text{UI}(w + h \cdot e_{i}) - \text{UI}(w - h \cdot e_{i})}{2 \cdot h}
$$

$$
\text{RC}_{i} = w_{i} \cdot \text{MC}_{i}
$$

The contributions add up to the Ulcer Index per period, and the assets that fall when the portfolio stays under water longest contribute most.

**Also known as:**

- Volatility Contribution: component risk, percentage contribution to risk
- Conditional Value at Risk Contribution: component CVaR, component expected shortfall, CVaR contribution
- Semideviation Contribution: downside risk contribution, downside deviation contribution
- Mean Absolute Deviation Contribution: MAD contribution
- Conditional Drawdown at Risk Contribution: CDaR contribution, drawdown contribution
- Value at Risk Contribution: component VaR
- Entropic Value at Risk Contribution: EVaR contribution
- Worst Realization Contribution: worst loss contribution, minimax contribution
- Gini Mean Difference Contribution: GMD contribution
- Tail Gini Contribution: Gini shortfall contribution
- Lower Partial Moment Contribution: LPM contribution, shortfall contribution
- Kurtosis Contribution: fourth moment contribution
- Maximum Drawdown Contribution: MDD contribution
- Average Drawdown Contribution: ADD contribution
- Drawdown at Risk Contribution: DaR contribution
- Entropic Drawdown at Risk Contribution: EDaR contribution
- Ulcer Index Contribution: UI contribution, ulcer contribution

**References:**

- paper | Volatility Contribution: Litterman, R. (1997). "Hot Spots and Hedges." The Journal of Portfolio Management, 23(5), 52-75.
- paper | Volatility Contribution: Menchero, J. and Davis, B. (2011). "Risk Contribution Is Exposure Times Volatility Times Correlation." The Journal of Portfolio Management, 37(2), 97-106.
- paper | Conditional Value at Risk Contribution: Tasche, D. (2000). "Conditional Expectations as Quantile Derivatives." Working paper, arXiv math/0104190.
- paper | Conditional Value at Risk Contribution: Scaillet, O. (2004). "Nonparametric Estimation and Sensitivity Analysis of Expected Shortfall." Mathematical Finance, 14(1), 115-129.
- paper | Conditional Value at Risk Contribution, Conditional Drawdown at Risk Contribution: Rockafellar, R. T. and Uryasev, S. (2002). "Conditional Value-at-Risk for General Loss Distributions." Journal of Banking & Finance, 26(7), 1443-1471.
- paper | Semideviation Contribution: Sortino, F. A. and Price, L. N. (1994). "Performance Measurement in a Downside Risk Framework." The Journal of Investing, 3(3), 59-64.
- paper | Mean Absolute Deviation Contribution: Konno, H. and Yamazaki, H. (1991). "Mean-Absolute Deviation Portfolio Optimization Model and Its Applications to Tokyo Stock Market." Management Science, 37(5), 519-531.
- paper | Conditional Drawdown at Risk Contribution, Drawdown at Risk Contribution, Maximum Drawdown Contribution, Average Drawdown Contribution: Chekhlov, A., Uryasev, S. and Zabarankin, M. (2005). "Drawdown Measure in Portfolio Optimization." International Journal of Theoretical and Applied Finance, 8(1), 13-58.
- paper | Conditional Drawdown at Risk Contribution: Goldberg, L. R. and Mahmoud, O. (2017). "Drawdown: From Practice to Theory and Back Again." Mathematics and Financial Economics, 11(3), 275-297.
- paper | Entropic Value at Risk Contribution, Entropic Drawdown at Risk Contribution: Ahmadi-Javid, A. (2012). "Entropic Value-at-Risk: A New Coherent Risk Measure." Journal of Optimization Theory and Applications, 155(3), 1105-1123.
- paper | Worst Realization Contribution: Young, M. R. (1998). "A Minimax Portfolio Selection Rule with Linear Programming Solution." Management Science, 44(5), 673-683.
- paper | Gini Mean Difference Contribution: Yitzhaki, S. (1982). "Stochastic Dominance, Mean Variance, and Gini's Mean Difference." The American Economic Review, 72(1), 178-185.
- paper | Tail Gini Contribution: Furman, E., Wang, R. and Zitikis, R. (2017). "Gini-Type Measures of Risk and Variability: Gini Shortfall, Capital Allocations, and Heavy-Tailed Risks." Journal of Banking & Finance, 83, 70-84.
- paper | Tail Gini Contribution: Cajas, D. (2021). "OWA Portfolio Optimization: A Disciplined Convex Programming Framework." SSRN Working Paper 3988927.
- paper | Lower Partial Moment Contribution: Bawa, V. S. (1975). "Optimal Rules for Ordering Uncertain Prospects." Journal of Financial Economics, 2(1), 95-121.
- paper | Ulcer Index Contribution: Martin, P. G. and McCann, B. B. (1989). "The Investor's Guide to Fidelity Funds." John Wiley & Sons, New York.
- library | Referenced against Riskfolio-Lib's [Risk_Contribution](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.Risk_Contribution){:target="_blank"} (Conditional Value at Risk Contribution)
- library | Referenced against Riskfolio-Lib's [Risk_Contribution](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.Risk_Contribution){:target="_blank"} (other risk measures)
- library | Shares similar logic as Riskfolio-Lib's [Risk_Contribution](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.Risk_Contribution){:target="_blank"} (Volatility Contribution)

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset; weights that sum to less than one hold the rest, 1 - Σw, as cash at the risk
free rate, and weights above one borrow the difference at it
(cash has no risk and contributes nothing). Defaults to None, which uses the
latest weights of the Portfolio the Toolkit came from, or equal weights.
- <u>risk_measure (str, optional):</u> The risk measure. Options are: "volatility" (Volatility Contribution, of
the covariance estimate), "cvar" (Conditional Value at Risk Contribution, the expected shortfall),
"semideviation" (Semideviation Contribution, below a return of zero), "mad" (Mean Absolute Deviation
Contribution), "cdar" (Conditional Drawdown at Risk Contribution), "var" (Value at Risk Contribution,
historical), "evar" (Entropic Value at Risk Contribution), "worst_realization" (Worst Realization
Contribution, the largest loss), "gini_mean_difference" (Gini Mean Difference Contribution),
"tail_gini" (Tail Gini Contribution), "lower_partial_moment" (Lower Partial Moment Contribution, first
order below zero), "kurtosis" (Kurtosis Contribution, the square root of the fourth central moment),
"maximum_drawdown" (Maximum Drawdown Contribution), "average_drawdown" (Average Drawdown
Contribution), "drawdown_at_risk" (Drawdown at Risk Contribution), "entropic_drawdown_at_risk"
(Entropic Drawdown at Risk Contribution), "ulcer_index" (Ulcer Index Contribution). Defaults to
"volatility".
- <u>alpha (float, optional):</u> The tail probability of the tail measures (the
expected shortfall, CDaR, VaR, EVaR, Tail Gini, Drawdown at Risk and EDaR),
e.g. 0.05 for the worst 5% of periods or drawdowns. Defaults to 0.05.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rolling (int &#124; None, optional):</u> The number of periods in a trailing window that moves
through time, e.g. 252 for a year of daily returns: the volatility contributions
on the sample covariance of each window, one row per period, with the weights held
fixed. Only for the volatility with the sample covariance. Defaults to None, which
uses every period at once.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: With rolling, per date the Volatility, Correlation with Portfolio,
Marginal Contribution, Risk Contribution and Percentage Contribution of each asset
and the Total, the fields as the first column level. Otherwise per asset and in
total, the Weight, Marginal Contribution, Risk
Contribution and Percentage Contribution: annualized volatility terms, or per period
terms of the other measures, with losses and drawdowns positive. The volatility also
has the Volatility of each asset and its Correlation with Portfolio (the portfolio's
volatility and 1 in the total). For the kurtosis
measure the marginal contribution is the derivative of the measure and the risk
contribution half the weight times it. The assets held (a weight other than zero)
are listed, over the periods in which each of them has a return; a loaded asset
without weight does not shorten the sample.

**Notes:**

- The volatility contributions are annualized; the other measures are per period of the chosen frequency
(e.g. daily), taken of the historical returns, with losses and drawdowns positive.
- The contributions of the Value at Risk, Entropic Value at Risk, worst realization, Gini mean difference,
Tail Gini, lower partial moment, kurtosis, maximum and average drawdown, Drawdown at Risk, Entropic
Drawdown at Risk and Ulcer Index come from central finite differences with a step of 1e-7 (1e-4 for the
entropic measures, which are found by a numerical minimization of their own). The drawdown measures are
those of the uncompounded cumulative return (the absolute drawdowns of Riskfolio-Lib), which scale with
the weights.
- The semideviation and the lower partial moment stay below a return of zero: another threshold would not
scale with the weights, and the contributions would not add up.
- The Value at Risk and Drawdown at Risk are the Risk module's quantiles, interpolated
between two periods, where Riskfolio-Lib takes a single period (the ⌈αT⌉-th worst), so
their contributions mix two periods and differ from Riskfolio-Lib's; the other
measures match Riskfolio-Lib's to 1e-8.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_risk_contributions(
    weights={"AAPL": 0.4, "MSFT": 0.3, "JNJ": 0.2, "XOM": 0.1},
    risk_measure="cvar",
)
```

Which returns:

| Asset   |   Weight |   Marginal Contribution |   Risk Contribution |   Percentage Contribution |
|:--------|---------:|------------------------:|--------------------:|--------------------------:|
| AAPL    |      0.4 |                  0.0352 |              0.0141 |                    0.5365 |
| MSFT    |      0.3 |                  0.0306 |              0.0092 |                    0.3492 |
| JNJ     |      0.2 |                  0.0082 |              0.0016 |                    0.0625 |
| XOM     |      0.1 |                  0.0136 |              0.0014 |                    0.0518 |
| Total   |      1   |                         |              0.0263 |                    1      |

---

## get_diversification_metrics
Calculate how diversified a portfolio is, by the concentration of its weights and by how its risk spreads over independent sources.

Diversification spreads a portfolio over holdings that do not all fall at the same time. It can be measured in two ways: by how concentrated the weights are, which counts the holdings, and by how the risk spreads over independent sources, which also counts how much the holdings move together. A portfolio of many stocks that all follow the market is spread by the first measure and concentrated by the second.

The four measures are the following:

- Herfindahl-Hirschman Index: $$\sum_{i=1}^{N} w_{i}^{2}$$, from $$\frac{1}{N}$$ for equal weights to 1 for a single asset.
- Effective Number of Assets: $$\frac{1}{\sum_{i=1}^{N} w_{i}^{2}}$$, the number of equally weighted assets that would be as concentrated.
- Diversification Ratio: the weighted average volatility of the assets over the portfolio's volatility, $$\frac{w' \cdot \sigma}{\sqrt{w' \cdot \Sigma \cdot w}}$$; one for a single asset, higher as the assets move less together (Choueifaty and Coignard, 2008).
- Effective Number of Bets: the covariance matrix is split into uncorrelated principal components, $$p_{k}$$ is the share of the portfolio's variance from component k, and the number of bets is $$\exp\left(-\sum_{k=1}^{N} p_{k} \cdot \ln\left(p_{k}\right)\right)$$: 1 when all risk comes from one source and N when it spreads evenly over all of them (Meucci, 2009). Equal weights in assets that all follow the market are many assets but close to one bet.

The Herfindahl-Hirschman Index and the Effective Number of Assets carry the same information inverted, so the two should never disagree, and the Diversification Ratio and the Effective Number of Bets are the measures to read beside them. A Diversification Ratio near one means the portfolio's risk is almost the weighted average of its assets' volatilities, so holding them together gained little, whatever the number of holdings.

**Also known as:** concentration, HHI, effective N, ENB, diversification ratio.

**References:**

- paper | Choueifaty, Y. and Coignard, Y. (2008). "Toward Maximum Diversification." The Journal of Portfolio Management, 35(1), 40-51.
- paper | Meucci, A. (2009). "Managing Diversification." Risk, 22(5), 74-79.
- library | Referenced against skfolio's [Portfolio](https://skfolio.org/generated/skfolio.portfolio.Portfolio.html){:target="_blank"} (diversification and effective_number_assets)

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset, scaled to sum
to one, as the concentration describes the invested part of the portfolio.
Defaults to None, which uses the latest weights of the Portfolio the Toolkit
came from, or equal weights.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The Herfindahl-Hirschman Index, Effective Number of Assets,
Diversification Ratio and Effective Number of Bets of the portfolio, from
the covariance of the assets held (a weight other than zero) over the periods
in which each of them has a return.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_diversification_metrics(
    weights={"AAPL": 0.4, "MSFT": 0.3, "JNJ": 0.2, "XOM": 0.1}
)
```

Which returns:

|                            |   Portfolio |
|:---------------------------|------------:|
| Herfindahl-Hirschman Index |      0.3    |
| Effective Number of Assets |      3.3333 |
| Diversification Ratio      |      1.343  |
| Effective Number of Bets   |      1.1298 |

---

## get_portfolio_risk_metrics
Calculate the return and risk of a portfolio with given weights over the Toolkit's date range, next to the benchmark.

The portfolio risk metrics are the annualized return, the volatility, the risk-adjusted Sharpe and Sortino ratios, the deepest fall and the losses in the worst periods of a set of weights, next to the benchmark: they summarise what holding those weights would have meant over the date range. They are the quick check of a portfolio from an optimizer or of a set of weights chosen by hand. The portfolio's return in each period is the weighted return of its assets, $$r_{p,t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}$$, which holds the weights constant by rebalancing to them every period, and the measures use the formulas of the Performance and Risk modules.

The formula for the return and risk metrics is as follows:

$$
\text{Annualized Return} = \prod_{t=1}^{T} (1 + r_{t})^{P/T} - 1
$$

$$
\text{Annualized Volatility} = \operatorname{std}\left(r_{t}\right) \cdot \sqrt{P}
$$

$$
\text{Sharpe Ratio} = \frac{\operatorname{mean}\left(\text{Excess}_{t}\right)}{\operatorname{std}\left(\text{Excess}_{t}\right)} \cdot \sqrt{P}
$$

$$
\text{Sortino Ratio} = \frac{\operatorname{mean}\left(\text{Excess}_{t}\right)}{\sqrt{\frac{\sum_{t=1}^{T} \min\left(\text{Excess}_{t}, 0\right)^{2}}{T}}} \cdot \sqrt{P}
$$

$$
\text{Maximum Drawdown} = \min\left(\frac{\text{Wealth}_{t}}{\text{Peak}_{t}} - 1\right)
$$

$$
\text{Conditional Value at Risk} = \frac{\sum_{t=1}^{T} I_{t} \cdot r_{t}}{\sum_{t=1}^{T} I_{t}}
$$

Where $$r_{t}$$ is the portfolio return of each of the T periods, P the periods per year, $$\text{Excess}_{t} = r_{t} - \frac{\text{Risk Free Rate}}{P}$$, $$\text{Wealth}_{t}$$ the compounded value of 1 invested at the start and $$\text{Peak}_{t}$$ its running high, from $$\text{Peak}_{0} = 1$$. The Maximum Drawdown is the largest fall of the compounded value from its peak, the minimum over every period. The Value at Risk is the historical $$\alpha$$ quantile of the returns per period and $$I_{t}$$ is 1 when $$r_{t} \leq \text{Value at Risk}$$ and 0 otherwise.

Losses, drawdowns, the Value at Risk and the Conditional Value at Risk are negative returns, as in the Risk module.

Read the annualized return and volatility together, since a higher return bought with a higher volatility is not better on its own; the Sharpe and Sortino ratios combine the two against the risk free rate, and the benchmark column shows what the same date range would have given without the weights. The Sortino ratio counts only the shortfalls below the risk free rate, so it does not penalize large gains the way the Sharpe ratio does, and the drawdown and the tail loss come from the periods in this date range, so a range without a crash shows little of the worst case.

**Also known as:** portfolio risk report, portfolio VaR.

**References:**

- paper | Sharpe, W. F. (1966). "Mutual Fund Performance." The Journal of Business, 39(1), 119-138.
- paper | Sortino, F. A. and Price, L. N. (1994). "Performance Measurement in a Downside Risk Framework." The Journal of Investing, 3(3), 59-64.
- paper | Rockafellar, R. T. and Uryasev, S. (2002). "Conditional Value-at-Risk for General Loss Distributions." Journal of Banking & Finance, 26(7), 1443-1471.

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset; weights that sum to less than one hold the rest, 1 - Σw, as cash at the risk
free rate, and weights above one borrow the difference at it.
Defaults to None, which uses the latest weights of the Portfolio the Toolkit
came from, or equal weights.
- <u>alpha (float, optional):</u> The tail probability of the Value at Risk and the
Conditional Value at Risk, e.g. 0.05 for the worst 5% of periods.
Defaults to 0.05.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Annualized Return, Annualized Volatility, Sharpe Ratio,
Sortino Ratio, Maximum Drawdown, Value at Risk and Conditional Value at Risk of
the Portfolio and, when there is one, the Benchmark over the same periods:
those in which every asset held (a weight other than zero) has a return, so a
loaded asset without weight does not shorten the sample. A return of an asset or
of the benchmark in a period that is left out is carried into the next period
that is kept, compounded, so no return is lost.

**Notes:**

- The standard deviations divide by $$n - 1$$ (Sharpe, 1966; Sortino and Price, 1994) and the Sortino ratio's
downside deviation is that below zero. $$Q_{\alpha}$$ uses linear interpolation.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_portfolio_risk_metrics(
    weights={"AAPL": 0.4, "MSFT": 0.3, "JNJ": 0.2, "XOM": 0.1}
)
```

Which returns:

|                           |   Portfolio |   Benchmark |
|:--------------------------|------------:|------------:|
| Annualized Return         |      0.1847 |      0.1472 |
| Annualized Volatility     |      0.1855 |      0.1711 |
| Sharpe Ratio              |      0.8247 |      0.6912 |
| Sortino Ratio             |      1.211  |      0.996  |
| Maximum Drawdown          |     -0.1977 |     -0.245  |
| Value at Risk             |     -0.0185 |     -0.0166 |
| Conditional Value at Risk |     -0.0263 |     -0.0248 |

---

## get_discrete_allocation
Calculate how many whole shares to buy of each asset to hold weights with a portfolio value, at the latest traded (split-adjusted) closing price.

Discrete allocation turns target weights into the number of whole shares to buy. Weights rarely come out in whole shares, so some cash is left over and the weights held differ a little from the targets; the smaller the portfolio value compared to the share prices, the larger the difference. With $$t_{i} = w_{i} \cdot V$$ the target amount of asset i and $$p_{i}$$ its price, there are two ways to choose the shares:

- The integer programme: the number of shares $$n_{i}$$ that minimizes the absolute deviation from the target amounts with the leftover cash c counted as a holding with a target of zero, which minimizes $$\sum_{i=1}^{N} \left\lvert t_{i} - n_{i} \cdot p_{i}\right\rvert + c$$ subject to $$\sum_{i=1}^{N} n_{i} \cdot p_{i} + c = V$$ and $$c \geq 0$$, solved as an integer programme (Cornuejols, Peña and Tütüncü, 2018).
- The greedy allocation: every position is first rounded down to whole shares and the leftover cash then buys one more share at a time of the asset furthest below its target amount, while its price fits the cash. It is quick and its result is close to that of the integer programme, which can do better by leaving out a share of one asset to buy more of another.

A short weight becomes a negative number of shares, with the proceeds funding the long positions: weights that sum to one keep a net investment of the portfolio value. Short positions are rounded to a larger short, so the leftover cash is never negative. The integer programme holds a long position at no more than the whole shares that reach its target, but leaves the size of a short position open: one more share short raises the cash for a long share that is further below its own target, which can lower the total deviation.

**Also known as:** share allocation, lot sizing.

**References:**

- paper | Cornuejols, G., Peña, J. and Tütüncü, R. (2018). "Optimization Methods in Finance." 2nd edition, Cambridge University Press.
- library | Shares similar logic as PyPortfolioOpt's [DiscreteAllocation.lp_portfolio](https://pyportfolioopt.readthedocs.io/en/latest/Postprocessing.html#pypfopt.discrete_allocation.DiscreteAllocation.lp_portfolio){:target="_blank"} (integer programme)
- library | Shares similar logic as PyPortfolioOpt's [DiscreteAllocation.greedy_portfolio](https://pyportfolioopt.readthedocs.io/en/latest/Postprocessing.html#pypfopt.discrete_allocation.DiscreteAllocation.greedy_portfolio){:target="_blank"} (greedy allocation)

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset, e.g. those
of one of the optimizers; weights that sum to less than one hold the rest, 1 - Σw, as cash at the risk
free rate, and weights above one borrow the difference at it
(a negative Leftover Cash). Defaults to None, which uses the latest weights
of the Portfolio the Toolkit came from, or equal weights.
- <u>portfolio_value (float, optional):</u> The amount to invest, in the currency of
the prices, which all assets must share. Defaults to 10000.
- <u>method (str, optional):</u> Options are: "integer" (the integer programme), "greedy" (the greedy
allocation). Defaults to "integer".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset the Price, Shares, Amount (shares times price),
Target Weight and Weight held (the amount over the portfolio value), a
Leftover Cash row (with the cash the weights leave, negative when they borrow)
and a Total row that sums to the portfolio value.

**Raises:**

InvalidArgumentError: When the assets are listed in different currencies
(pence and pounds count as different ones), as their amounts cannot be added
up to one portfolio value. A Toolkit with a currency has all prices in it.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

weights = toolkit.portfolio.get_maximum_sharpe_weights()["Weight"]

toolkit.portfolio.get_discrete_allocation(
    weights=weights.drop("Portfolio").to_dict(), portfolio_value=25000
)
```

Which returns:

| Asset         |   Price |   Shares |   Amount |   Target Weight |   Weight |
|:--------------|--------:|---------:|---------:|----------------:|---------:|
| AAPL          |  271.86 |        1 |   271.86 |          0.014  |   0.0109 |
| MSFT          |  483.62 |       16 |  7737.92 |          0.3121 |   0.3095 |
| JNJ           |  206.95 |       24 |  4966.8  |          0.1998 |   0.1987 |
| XOM           |  120.34 |       99 | 11913.7  |          0.4741 |   0.4765 |
| Leftover Cash |         |          |   109.76 |          0      |   0.0044 |
| Total         |         |          | 25000    |          1      |   1      |

---

## get_optimization_backtest
Backtest the portfolio optimizers out of sample against equal weights (1/N) and the benchmark.

An out-of-sample backtest shows how the weights of a portfolio optimizer would have done when they were set with only the data known at the time. On every rebalancing date (the last trading day of each month, quarter or year) each optimizer sets its weights from the daily returns of a lookback window up to and including that date, and the portfolio holds them from the next day on, so no weight is estimated with a return it is then measured on (walk-forward). Between rebalancing dates the weights drift with the prices, as those of a portfolio that does not trade. The 1/N portfolio is rebalanced to equal weights on the same dates and the benchmark is bought and held.

Each rebalancing trades from the drifted weights to the new ones. Its turnover is $$\sum_{i=1}^{N} \left\lvert w_{i,\text{new}} - w_{i,\text{drifted}}\right\rvert$$ and its cost the transaction cost times the turnover, taken from the portfolio's value, so the returns shown are after costs (DeMiguel, Garlappi and Uppal, 2009). With a maximum turnover, a portfolio trades towards its new weights only as far as the limit allows. DeMiguel et al. found that none of fourteen optimizers consistently beat 1/N out of sample, because the estimation error in the expected returns outweighs the gain from optimizing; a backtest shows whether that holds for these assets.

Compare the optimizer's line with the equal-weight and benchmark lines after costs: a gap over these dates says the optimizer did better here, but one history cannot separate skill from luck, so a small gap is not evidence in either direction. Set the turnover beside the costs it generated, since a strategy whose gross gain is consumed by trading costs does not beat the 1/N portfolio in practice, whatever its gross line shows.

**Also known as:** walk-forward backtest, rolling optimization backtest.

**References:**

- paper | DeMiguel, V., Garlappi, L. and Uppal, R. (2009). "Optimal Versus Naive Diversification: How Inefficient Is the 1/N Portfolio Strategy?" The Review of Financial Studies, 22(5), 1915-1953.
- paper | Konno, H. and Yamazaki, H. (1991). "Mean-Absolute Deviation Portfolio Optimization Model and Its Applications to Tokyo Stock Market." Management Science, 37(5), 519-531.
- paper | Estrada, J. (2008). "Mean-Semivariance Optimization: A Heuristic Approach." Journal of Applied Finance, 18(1), 57-72.
- paper | Rubin, D. B. (1981). "The Bayesian Bootstrap." The Annals of Statistics, 9(1), 130-134.

**Args:**

- <u>methods (list[str] &#124; str &#124; None, optional):</u> The optimizers to backtest, as a list or comma separated.
Options are: "minimum_variance" (Minimum Variance), "maximum_sharpe" (Maximum Sharpe),
"mean_variance" (a risk aversion of 2.5), "risk_parity" (Risk Parity), "hierarchical_risk_parity"
(Hierarchical Risk Parity), "inverse_volatility" (Inverse Volatility), "maximum_diversification"
(Maximum Diversification), "hierarchical_equal_risk_contribution" (Hierarchical Equal Risk
Contribution), "nested_clustered_optimization" (minimum variance within and across the clusters),
"minimum_cvar" (95%), "minimum_drawdown" (the 95% CDaR), "maximum_omega" (a minimum acceptable
return of 0), "maximum_cvar_ratio" (95%), "minimum_mad" (the lowest mean absolute deviation, Konno
and Yamazaki, 1991), "minimum_semideviation" (the lowest semideviation below a return of 0, Estrada,
2008), "random" (weights drawn uniformly from all long-only portfolios, a flat Dirichlet, with a
generator seeded at 0 so the backtest is reproducible), "equal_weight" (Equal Weight). Equal weights
and the benchmark are always included. Defaults to None, which backtests minimum variance, maximum
Sharpe, risk parity, Hierarchical Risk Parity, maximum diversification and inverse volatility.
- <u>rebalancing (str, optional):</u> How often the weights are set anew. Options are: "monthly" (every month),
"quarterly" (every quarter), "yearly" (every year). Defaults to "monthly".
- <u>lookback (int, optional):</u> The number of daily returns each estimation uses.
The backtest starts on the first rebalancing date with that many returns
up to and including it. Defaults to 252, a year of trading days.
- <u>transaction_cost (float, optional):</u> The cost per unit of weight traded, e.g.
0.001 for 10 basis points. The first investment is free, so every
portfolio starts from the same value. Defaults to 0.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover of a
rebalancing, e.g. 0.2. Defaults to None, no limit.
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns. Options are: "mean" (the
historical average), "geometric" (the compounded average), "exponential" (the exponentially weighted
average, recent periods weigh most), "exponential_geometric" (that average compounded over a year),
"capm" (the returns the Capital Asset Pricing Model implies from each asset's beta to the benchmark,
Sharpe, 1964), "bayes_stein" (the averages shrunk towards that of the minimum variance portfolio,
Jorion, 1986), "james_stein" (the averages shrunk towards their grand mean, James and Stein, 1961),
"bodnar_okhrin_parolya" (the averages and their grand mean combined with optimal weights, Bodnar,
Okhrin and Parolya, 2019). Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, for the optimizers that take weight bounds (all
but inverse volatility, nested clustered optimization and random).
Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, for the optimizers that take weight bounds.
Defaults to 1.
- <u>output (str, optional):</u> Options are: "summary" (the performance of each portfolio), "returns" (the daily
returns after costs), "weights" (the weights set on each rebalancing date). Defaults to "summary".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: For the summary, per portfolio the Annualized Return
(geometric), Annualized Volatility, Sharpe Ratio (the annualized average return
above the risk free rate over the volatility), Maximum Drawdown, Average
Turnover per rebalancing, Annualized Costs, and the In-Sample Return and
In-Sample Sharpe Ratio: what the weights expected when they were set (see the
Notes). For the returns, the
daily returns after costs of every portfolio and the benchmark. For
the weights, the weights each optimizer set on each rebalancing date.

**Notes:**

- The returns are daily total returns (from adjusted closing prices). The
estimates use the returns between the days on which every asset has a return
(a closed market's day carried into the next); the portfolios earn
the returns of every day, so a day on which one market is closed (its assets
return 0%, the next day covers both) still counts for the others, up to the
last day of the data. An asset whose returns end earlier (delisted or
acquired) ends the estimates and rebalancing on its last return; the portfolios
then hold it at 0% up to the end, and a warning says so. Each portfolio and the
benchmark are measured over the days they have a return; the benchmark's return
on a day none of the assets traded is carried into the next day of the
portfolios, compounded, so none of its returns is lost.
- Returns on every calendar day (such as those of cryptocurrencies, with returns
on Saturdays and Sundays) are annualized with 365 days a year, returns on
trading days with 252, for the estimates and for each portfolio and the
benchmark on its own.
- When an optimizer finds no weights on a rebalancing date (e.g. the maximum Sharpe
ratio when no asset beat the risk free rate over the lookback), the portfolio
keeps its drifted weights until the next date, and a warning says how often.
Before its first weights it holds nothing and has no returns, so it starts
later than the others, and with weight bounds no portfolio meets it has no
returns at all.
- The In-Sample Return is the average over the rebalancing dates of w · mu, the
annualized return the weights set on a date expected from the estimates of
their own window (with the chosen expected return and covariance estimators),
and the In-Sample Sharpe Ratio the average of $$\frac{w' \cdot \mu - r_{f}}{\sqrt{w' \cdot \Sigma \cdot w}}$$.
This is the promise an optimizer makes, on the same dates as the realised
return next to it, so the gap between the two is the estimation error that
DeMiguel et al. describe. The in-sample return is arithmetic, the realised
Annualized Return geometric, which is lower by about half the variance.
- The lookback window is the lookback trading days up to and including the rebalancing date.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_optimization_backtest(transaction_cost=0.001)
```

Which returns:

| Portfolio                |   Annualized Return |   Annualized Volatility |   Sharpe Ratio |   Maximum Drawdown |   Average Turnover |   Annualized Costs |   In-Sample Return |   In-Sample Sharpe Ratio |
|:-------------------------|--------------------:|------------------------:|---------------:|-------------------:|-------------------:|-------------------:|-------------------:|-------------------------:|
| Minimum Variance         |              0.0891 |                  0.1375 |         0.4061 |            -0.1268 |             0.0667 |             0.0008 |             0.1163 |                   0.6525 |
| Maximum Sharpe           |              0.0828 |                  0.2124 |         0.2971 |            -0.2776 |             0.4378 |             0.0052 |             0.3317 |                   1.4328 |
| Risk Parity              |              0.1242 |                  0.1469 |         0.6056 |            -0.1439 |             0.0428 |             0.0005 |             0.1429 |                   0.7982 |
| Hierarchical Risk Parity |              0.1003 |                  0.1382 |         0.4784 |            -0.135  |             0.0474 |             0.0006 |             0.1176 |                   0.6484 |
| Maximum Diversification  |              0.1225 |                  0.1426 |         0.6085 |            -0.1357 |             0.0617 |             0.0007 |             0.1468 |                   0.8404 |
| Inverse Volatility       |              0.122  |                  0.151  |         0.5798 |            -0.1484 |             0.0415 |             0.0005 |             0.1408 |                   0.7745 |
| Equal Weight             |              0.1407 |                  0.1624 |         0.6519 |            -0.1594 |             0.0388 |             0.0005 |             0.1582 |                   0.8381 |
| Benchmark                |              0.1285 |                  0.1799 |         0.545  |            -0.221  |                    |                    |                    |                          |

---

## get_expected_returns_estimate
Estimate the annualized expected return of every asset with every estimator the optimizers take, side by side.

The expected return of an asset is the input that mean-variance weights are most sensitive to (Chopra and Ziemba, 1993), and it can only be estimated from a short and noisy history: the precision of an average return grows with the length of the history in years, not with the number of periods within them (Merton, 1980), so even decades of data leave it imprecise. An optimizer that takes such estimates at face value bets most on the assets whose averages happen to be highest in the sample. The estimators differ in how they deal with this: by weighting recent periods, by deriving the returns from a model of risk, by shrinking the averages towards a common value or by using only an ordering of the assets. Setting them side by side shows how much the choice moves the weights' most sensitive input.

Read each asset across the columns: a large move from the Historical Mean to a shrunk, CAPM or centroid figure shows how much of that asset's estimate came from its own average. Where the estimators disagree on which assets lead, mean-variance weights built on them will disagree too.

The Historical Mean is the arithmetic average return per period, scaled to a year. It is the sample estimate of the expected return in the mean-variance analysis of Markowitz (1952), unbiased but noisy.

The formula for the Historical Mean is as follows:

$$
\mu_{i} = \frac{P \cdot \sum_{t=1}^{T} r_{i,t}}{T}
$$

Where $$r_{i,t}$$ is the return of asset i in period t of the T periods and P the number of periods in a year (252 for daily returns). It is the expected return for a single period scaled to a year, without compounding, which is the input mean-variance analysis assumes; a few extreme periods move it as much as many ordinary ones.

A higher Historical Mean means the asset's returns averaged more per period over these dates, which is an estimate of the expected return and not a forecast of what the asset will earn. Set it against the Geometric Mean of the same history: a large gap between the two comes from volatility, and the Historical Mean is the one that flatters volatile assets. Figures are comparable across assets only over identical dates, since a shorter or later history of the same asset gives a different average.

The Geometric Mean is the compounded average return over the history: the constant yearly return that turns the first value into the last, also called the compound annual growth rate (CAGR).

The formula for the Geometric Mean is as follows:

$$
\mu_{i} = \prod_{t=1}^{T} (1 + r_{i,t})^{P/T} - 1
$$

Where $$r_{i,t}$$ is the return of asset i in period t of the T periods and P the number of periods in a year. It lies below the arithmetic average by about half the variance of the returns, so volatile assets look less attractive than with the Historical Mean; it describes the growth of wealth that was achieved rather than the expected return of a single period.

A higher Geometric Mean means the asset compounded faster over the same dates, which is the growth an investor holding it actually received, and a volatile asset with a high Historical Mean can show a lower figure here than a calm one. Do not set it beside a forward-looking figure such as the CAPM Expected Return as if both estimated the same quantity, because this one is a realized growth rate over a history. For the same average return, more dispersion between the periods gives a lower value.

The Exponentially Weighted Mean is the average return with weights that fall geometrically with the age of a period, so recent periods count most and the estimate follows changes in the trend.

The formula for the Exponentially Weighted Mean starts from the smoothing factor $$\alpha$$ of the span n, the number of periods over which the weights spread:

$$
\alpha = \frac{2}{n + 1}
$$

It averages the returns $$r_{i,t}$$ of asset i over the T periods with weights $$(1 - \alpha)^{T - t}$$ and scales the average $$m_{i}$$ to a year with P, the number of periods in a year:

$$
m_{i} = \frac{\sum_{t=1}^{T} (1 - \alpha)^{T - t} \cdot r_{i,t}}{\sum_{t=1}^{T} (1 - \alpha)^{T - t}}
$$

$$
\mu_{i} = P \cdot m_{i}
$$

A short span reacts quickly to recent returns and is noisier still than the Historical Mean; recent winners get the highest expected returns, a bet on momentum rather than an estimate that is more precise.

The Exponentially Weighted Geometric Mean compounds the Exponentially Weighted Mean over a year, the yearly growth that the recent average return per period implies.

The formula for the Exponentially Weighted Geometric Mean starts from the smoothing factor $$\alpha$$ of the span n, the number of periods over which the weights spread:

$$
\alpha = \frac{2}{n + 1}
$$

It averages the returns $$r_{i,t}$$ of asset i over the T periods with weights $$(1 - \alpha)^{T - t}$$ and compounds the average $$m_{i}$$ over P, the number of periods in a year:

$$
m_{i} = \frac{\sum_{t=1}^{T} (1 - \alpha)^{T - t} \cdot r_{i,t}}{\sum_{t=1}^{T} (1 - \alpha)^{T - t}}
$$

$$
\mu_{i} = (1 + m_{i})^{P} - 1
$$

It reads as a compounded annual return weighted towards the recent past, and lies above the Exponentially Weighted Mean for a positive average, as compounding adds the returns on returns.

The CAPM Expected Return is the return the Capital Asset Pricing Model of Sharpe (1964) requires of an asset for its market risk: the risk free rate plus the asset's beta times the market risk premium, with the benchmark as the market. It replaces the noisy average of each asset by one average, that of the market, and a beta, which is estimated far more precisely.

The formula for the CAPM Expected Return starts from the beta of asset i, the covariance of its returns $$r_{i}$$ with the benchmark returns $$r_{m}$$ over the variance of the benchmark returns:

$$
\beta_{i} = \frac{\operatorname{cov}\left(r_{i}, r_{m}\right)}{\operatorname{var}\left(r_{m}\right)}
$$

It adds $$\beta_{i}$$ times the annualized excess return of the benchmark to the annualized risk free rate $$r_{f}$$, with P the number of periods in a year:

$$
\mu_{i} = r_{f} + \beta_{i} \cdot \left(P \cdot \operatorname{mean}\left(r_{m}\right) - r_{f}\right)
$$

Assets with the same beta get the same expected return, whatever their own history, so the estimate is as good as the model: assets with a low beta have earned more, and those with a high beta less, than it predicts (Frazzini and Pedersen, 2014).

The Bayes-Stein Shrinkage pulls the average returns towards the average return of the minimum variance portfolio, by an intensity that grows as the averages differ less compared to their estimation error. Jorion (1986) derived it as a Bayesian estimator with a prior centred on that common return, which removes much of the estimation error of the averages.

The formula for the Bayes-Stein Shrinkage starts from the sample covariance S (with $$n - 1$$ in the denominator) of the T periods of the N assets, rescaled as Jorion proposed, and the average return $$\mu_{0}$$ of the minimum variance portfolio of the averages m, with u a vector of ones:

$$
\Sigma = \frac{S \cdot (T - 1)}{T - N - 2}
$$

$$
\mu_{0} = \frac{u' \cdot \Sigma^{-1} \cdot m}{u' \cdot \Sigma^{-1} \cdot u}
$$

The shrinkage intensity $$\phi$$ follows from the distance d between the averages and the common return, measured in the units of the covariance:

$$
d = m - \mu_{0} \cdot u
$$

$$
\phi = \frac{N + 2}{(N + 2) + T \cdot d' \cdot \Sigma^{-1} \cdot d}
$$

The estimate moves every average that share of the way towards $$\mu_{0}$$, scaled to a year with P, the number of periods in a year:

$$
\mu = P \cdot ((1 - \phi) \cdot m + \phi \cdot \mu_{0} \cdot u)
$$

A $$\phi$$ close to 1 means the history cannot tell the assets apart, and the estimate gives them almost the same expected return; the minimum variance portfolio then becomes the natural choice.

The James-Stein Shrinkage pulls every average return towards their grand mean, the average of the average returns. James and Stein (1961) showed that for three or more means, this shrinkage lowers the total squared error of the estimates compared to the averages themselves, whatever the true means are.

The formula for the James-Stein Shrinkage starts from the averages $$m_{i}$$ of the N assets over the T periods and their grand mean g:

$$
g = \frac{\sum_{i=1}^{N} m_{i}}{N}
$$

The intensity beta compares the noise in the averages, from the eigenvalues $$\lambda_{k}$$ of the sample covariance (with $$n - 1$$ in the denominator), with their spread around the grand mean, and is kept between 0 and 1 (the positive-part estimator in the form of Meucci, 2005, for an unknown covariance):

$$
\beta = \frac{\sum_{k=1}^{N} \lambda_{k} - 2 \cdot \max\left(\lambda_{k}\right)}{T \cdot \sum_{i=1}^{N} (m_{i} - g)^{2}}
$$

The estimate moves every average that share of the way to the grand mean, scaled to a year with P, the number of periods in a year:

$$
\mu_{i} = P \cdot ((1 - \beta) \cdot m_{i} + \beta \cdot g)
$$

The larger the estimation noise compared to the spread of the averages, the closer the estimates lie together; the ranking of the assets stays that of their averages.

The Bodnar-Okhrin-Parolya Shrinkage combines the average returns and a target, their grand mean, with weights that are optimal for the quadratic loss when the number of assets grows with the number of periods (Bodnar, Okhrin and Parolya, 2019). Unlike the James-Stein Shrinkage, the two weights need not add up to one.

The formula for the Bodnar-Okhrin-Parolya Shrinkage starts from the averages m of the N assets over the T periods, the target b, a vector that holds their grand mean, and three quadratic forms with the inverse of the sample covariance S (with $$n - 1$$ in the denominator):

$$
Q_{1} = m' \cdot S^{-1} \cdot m
$$

$$
Q_{2} = m' \cdot S^{-1} \cdot b
$$

$$
Q_{3} = b' \cdot S^{-1} \cdot b
$$

The weight a of the averages and c of the target follow from them:

$$
a = \frac{\left(Q_{1} - \frac{N}{T - N}\right) \cdot Q_{3} - Q_{2}^{2}}{Q_{1} \cdot Q_{3} - Q_{2}^{2}}
$$

$$
c = \frac{(1 - a) \cdot Q_{2}}{Q_{3}}
$$

The estimate combines the two and is scaled to a year with P, the number of periods in a year:

$$
\mu = P \cdot (a \cdot m + c \cdot b)
$$

A weight a well below 1 means the averages carry little information beyond their grand mean; the estimate can then lie further from the averages than either of them.

The Centroid Expected Return derives the expected returns from an ordering of the assets alone, from the highest expected return to the lowest (Almgren and Chriss, 2006). The centroid is the centre of the set of all return vectors that respect the ordering, the best estimate given only that ordering, so a view, an analyst ranking or the scores of any metric of the Toolkit can drive the weights without a figure for every return.

The formula for the Centroid Expected Return starts from the expected value $$c_{j}$$ of the j-th largest of N standard normal draws, with InverseNormal the inverse of the standard normal distribution function and a a constant of the approximation:

$$
a = 0.4424 - 0.1185 \cdot N^{-0.21}
$$

$$
c_{j} = \text{InverseNormal}\left(\frac{N + 1 - j - a}{N - 2 \cdot a + 1}\right)
$$

The expected return of asset i, ranked j-th, scales $$c_{j}$$ by its annualized volatility $$\sigma_{i}$$ (with $$n - 1$$ in the denominator):

$$
\mu_{i} = c_{j} \cdot \sigma_{i}
$$

Assets ranked together share the average $$c_{j}$$ of the positions they occupy. Every asset's expected return over its volatility is its centroid value, so the ordering sets the Sharpe ratios and the size of the past returns plays no part, which removes their estimation error from the weights.

Read the Centroid Expected Return as a rank score: the top asset gets the highest value, and the values are fixed by the ordering and the number of assets, so the spacing between them says nothing about how much better one asset is expected to do than another. Each value is scaled by the asset's volatility, so two assets at the same rank but with different risks get different expected returns, and the riskier one looks more attractive, which is the trap to check when the ordering comes from a score rather than from a view.

**Also known as:**

- Historical Mean: mean historical return, arithmetic mean return, sample mean
- Geometric Mean: geometric mean return
- Exponentially Weighted Mean: EWMA return, exponential mean return
- Exponentially Weighted Geometric Mean: compounded EWMA return
- CAPM Expected Return: CAPM return, equilibrium return, beta-implied return
- Bayes-Stein Shrinkage: Bayes-Stein mean, Jorion estimator, shrunk mu
- James-Stein Shrinkage: James-Stein mean, shrunk $$\mu$$, shrinkage expected returns
- Bodnar-Okhrin-Parolya Shrinkage: BOP estimator, optimal shrinkage mean
- Centroid Expected Return: centroid returns, ranking returns, returns from an ordering

**References:**

- paper | Historical Mean: Markowitz, H. (1952). "Portfolio Selection." The Journal of Finance, 7(1), 77-91.
- paper | Historical Mean: Merton, R. C. (1980). "On Estimating the Expected Return on the Market: An Exploratory Investigation." Journal of Financial Economics, 8(4), 323-361.
- paper | Historical Mean: Chopra, V. K. and Ziemba, W. T. (1993). "The Effect of Errors in Means, Variances, and Covariances on Optimal Portfolio Choice." The Journal of Portfolio Management, 19(2), 6-11.
- paper | CAPM Expected Return: Sharpe, W. F. (1964). "Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk." The Journal of Finance, 19(3), 425-442.
- paper | CAPM Expected Return: Frazzini, A. and Pedersen, L. H. (2014). "Betting Against Beta." Journal of Financial Economics, 111(1), 1-25.
- paper | James-Stein Shrinkage: James, W. and Stein, C. (1961). "Estimation with Quadratic Loss." Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability, 1, 361-379.
- paper | James-Stein Shrinkage: Meucci, A. (2005). "Risk and Asset Allocation." Springer.
- paper | Bayes-Stein Shrinkage: Jorion, P. (1986). "Bayes-Stein Estimation for Portfolio Analysis." Journal of Financial and Quantitative Analysis, 21(3), 279-292.
- paper | Bodnar-Okhrin-Parolya Shrinkage: Bodnar, T., Okhrin, O. and Parolya, N. (2019). "Optimal Shrinkage Estimator for High-Dimensional Mean Vector." Journal of Multivariate Analysis, 170, 63-79.
- paper | Centroid Expected Return: Almgren, R. and Chriss, N. (2006). "Optimal Portfolios from Ordering Information." Journal of Risk, 9(1), 1-47.
- library | Referenced against PyPortfolioOpt's [mean_historical_return](https://pyportfolioopt.readthedocs.io/en/latest/ExpectedReturns.html#pypfopt.expected_returns.mean_historical_return){:target="_blank"} (Geometric Mean)
- library | Referenced against PyPortfolioOpt's [ema_historical_return](https://pyportfolioopt.readthedocs.io/en/latest/ExpectedReturns.html#pypfopt.expected_returns.ema_historical_return){:target="_blank"} (Exponentially Weighted Mean, Exponentially Weighted Geometric Mean)
- library | Referenced against PyPortfolioOpt's [capm_return](https://pyportfolioopt.readthedocs.io/en/latest/ExpectedReturns.html#pypfopt.expected_returns.capm_return){:target="_blank"} (CAPM Expected Return)
- library | Referenced against Riskfolio-Lib's [mean_vector](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.mean_vector){:target="_blank"} (Exponentially Weighted Mean, the recursion)
- library | Referenced against skfolio's [ShrunkMu](https://skfolio.org/generated/skfolio.moments.ShrunkMu.html){:target="_blank"} (James-Stein Shrinkage)
- library | Referenced against skfolio's [ShrunkMu](https://skfolio.org/generated/skfolio.moments.ShrunkMu.html){:target="_blank"} (Bodnar-Okhrin-Parolya Shrinkage)
- library | Shares similar logic as skfolio's [ShrunkMu](https://skfolio.org/generated/skfolio.moments.ShrunkMu.html){:target="_blank"} (Bayes-Stein Shrinkage)
- library | Shares similar logic as Riskfolio-Lib's [mean_vector](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.mean_vector){:target="_blank"} (James-Stein Shrinkage)
- library | Shares similar logic as Riskfolio-Lib's [mean_vector](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.mean_vector){:target="_blank"} (Bodnar-Okhrin-Parolya Shrinkage)
- library | Shares similar logic as PortfolioAnalytics (R)'s [ac.ranking](https://github.com/cran/PortfolioAnalytics/blob/2.1.2/R/ac_ranking.R#L31){:target="_blank"} (Centroid Expected Return)
- library | Shares similar logic as PortfolioAnalytics (R)'s [centroid.complete.mc](https://github.com/cran/PortfolioAnalytics/blob/2.1.2/R/ac_ranking.R#L97){:target="_blank"} (Centroid Expected Return)

**Args:**

- <u>method (str &#124; list[str] &#124; None, optional):</u> The estimators. Options are: "mean" (Historical Mean, the
arithmetic average), "geometric" (Geometric Mean, the compounded average), "exponential"
(Exponentially Weighted Mean, recent periods weigh most), "exponential_geometric" (Exponentially
Weighted Geometric Mean, that average compounded over a year), "capm" (CAPM Expected Return, from each
asset's beta to the benchmark, Sharpe, 1964), "bayes_stein" (Bayes-Stein Shrinkage, towards the
average of the minimum variance portfolio, Jorion, 1986), "james_stein" (James-Stein Shrinkage,
towards the grand mean, James and Stein, 1961), "bodnar_okhrin_parolya" (Bodnar-Okhrin-Parolya
Shrinkage, the averages and their grand mean combined with optimal weights, Bodnar, Okhrin and
Parolya, 2019), "centroid" (Centroid Expected Return, from an ordering of the assets, Almgren and
Chriss, 2006). Defaults to None, all of them (CAPM only when there is a benchmark, Centroid only
with a ranking).
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>span (int, optional):</u> The span in periods of the exponential averages.
Defaults to 180.
- <u>adjust (bool, optional):</u> Whether the exponential averages normalize the weights over the whole history
rather than follow the recursion m_t = α r_t + (1 - α) m_(t-1). Defaults to True.
- <u>ranking (list &#124; dict &#124; pd.Series &#124; None, optional):</u> The ordering of the centroid estimator, from the
highest expected return to the lowest: a list of every asset (["MSFT", "AAPL", ...]), whose entries
can be lists of assets ranked together (["MSFT", ["AAPL", "JNJ"], "XOM"]), or a score per asset
({"AAPL": 2.1, ...} or a pd.Series, higher is better, equal scores ranked together). Defaults to
None.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The annualized expected return per asset (rows) and estimator
(columns), from the periods in which every asset has a return.

**Notes:**

- The geometric and exponential geometric averages are compounded annual returns; the
others are arithmetic returns per period times P, without compounding.
- The CAPM Expected Return takes the benchmark's arithmetic average return times P.
PyPortfolioOpt's `capm_return` compounds the benchmark's return by default
(`compounding=True`); the values here match its `compounding=False`.
- James-Stein needs at least three assets to shrink (with two, its β is negative
and clipped to 0); skfolio and Riskfolio-Lib leave β unclipped. Bayes-Stein
uses Jorion's Σ, where skfolio's and Riskfolio-Lib's Bayes-Stein estimators use S.
- The centroid values follow, within 0.01, the mean of sorted normal draws that
PortfolioAnalytics' centroid.complete.mc simulates. PortfolioAnalytics takes the order
from the lowest return up and rescales the centroid to lie between -0.05 and 0.05,
where here it is scaled by each asset's volatility, so every asset's return over its
volatility is its centroid value.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_expected_returns_estimate(
    show_columns=["Mean", "Geometric", "Bayes-Stein", "James-Stein", "Bodnar-Okhrin-Parolya"]
)
```

Which returns:

|      |   Mean |   Geometric |   Bayes-Stein |   James-Stein |   Bodnar-Okhrin-Parolya |
|:-----|-------:|------------:|--------------:|--------------:|------------------------:|
| AAPL | 0.1932 |      0.1672 |        0.1673 |        0.1932 |                  0.1291 |
| MSFT | 0.2017 |      0.1838 |        0.1695 |        0.2017 |                  0.1222 |
| JNJ  | 0.0987 |      0.0884 |        0.1418 |        0.0987 |                  0.2051 |
| XOM  | 0.2911 |      0.2898 |        0.1937 |        0.2911 |                  0.0503 |

---

## get_covariance_estimate
Estimate the annualized covariance matrix of the assets, with one of the estimators the optimizers take.

The covariance matrix holds the variance of every asset and the covariance of every pair, the risk input of the mean-variance analysis of Markowitz (1952). With N assets it holds N (N + 1) / 2 numbers to estimate, and when N is not small compared to the number of periods T, the sample estimate is noisy and ill-conditioned: its smallest eigenvalues come out too small, and an optimizer that inverts it puts large weights on the combinations of assets that only look safe in the sample. The estimators differ in how they deal with this: by shrinking towards a structured target, by cleaning the eigenvalues, by weighting recent periods, by counting only large moves or by resisting outliers. Every estimate is annualized with the number of periods in a year.

The Sample Covariance is the textbook estimate: the average product of the deviations of two assets' returns from their means.

The formula for the Sample Covariance is as follows:

$$
S_{i,j} = \frac{\sum_{t=1}^{T} (r_{i,t} - m_{i}) \cdot (r_{j,t} - m_{j})}{T - 1}
$$

Where $$r_{i,t}$$ is the return of asset i in period t of the T periods and $$m_{i}$$ its average. It is unbiased and suits a history with many more periods than assets; with few periods per asset it understates the risk of the portfolios an optimizer picks, and with fewer periods than assets it cannot be inverted at all.

The Ledoit-Wolf Shrinkage pulls the sample covariance towards the identity matrix scaled by the average variance, with the shrinkage intensity that minimizes the expected squared (Frobenius) distance to the true covariance matrix (Ledoit and Wolf, 2004). The target has no estimation error and the sample covariance no bias, and the mix keeps the matrix well-conditioned.

The formula for the Ledoit-Wolf Shrinkage starts from the sample covariance S of the demeaned returns $$y_{i,t}$$ of the N assets over the T periods, divided by T, and the target F, the identity matrix I times the average variance $$\nu$$:

$$
S_{i,j} = \frac{\sum_{t=1}^{T} y_{i,t} \cdot y_{j,t}}{T}
$$

$$
\nu = \frac{\sum_{i=1}^{N} S_{i,i}}{N}
$$

$$
F = \nu \cdot I
$$

The intensity delta compares the variance of the entries of S, $$b^{2}$$, with their squared distance from the target, $$d^{2}$$:

$$
b^{2} = \frac{\sum_{t=1}^{T} \sum_{i=1}^{N} \sum_{j=1}^{N} (y_{i,t} \cdot y_{j,t} - S_{i,j})^{2}}{N \cdot T^{2}}
$$

$$
d^{2} = \frac{\sum_{i=1}^{N} \sum_{j=1}^{N} (S_{i,j} - F_{i,j})^{2}}{N}
$$

$$
\delta = \frac{\min\left(b^{2}, d^{2}\right)}{d^{2}}
$$

The estimate moves S that share of the way to the target:

$$
\Sigma = (1 - \delta) \cdot S + \delta \cdot F
$$

A delta close to 0 means the sample covariance is precise enough on its own, one close to 1 that the history cannot tell the assets apart. The target treats every asset as equally volatile and unrelated, so it also pulls the correlations towards zero.

The Ledoit-Wolf Constant Correlation Shrinkage pulls the sample covariance towards the matrix that keeps every sample variance and sets every correlation to the average sample correlation (Ledoit and Wolf, 2004, "Honey, I Shrunk the Sample Covariance Matrix"). The target keeps each asset's own variance and the general level of co-movement, so only the differences between the correlations, which are mostly noise, are shrunk.

The formula for the Ledoit-Wolf Constant Correlation Shrinkage starts from the sample covariance S of the demeaned returns $$y_{i,t}$$ of the N assets over the T periods, divided by T, its correlations $$R_{i,j}$$ and their average $$r_{\text{avg}}$$ off the diagonal:

$$
S_{i,j} = \frac{\sum_{t=1}^{T} y_{i,t} \cdot y_{j,t}}{T}
$$

$$
r_{\text{avg}} = \frac{\sum_{i=1}^{N} \sum_{j=1}^{N} R_{i,j} - N}{N \cdot (N - 1)}
$$

The target F keeps the variances and gives every pair the average correlation:

$$
F_{i,i} = S_{i,i}
$$

$$
F_{i,j} = r_{\text{avg}} \cdot \sqrt{S_{i,i} \cdot S_{j,j}} \quad \text{if } i \neq j
$$

The intensity follows from the variances $$\pi_{i,j}$$ of the entries of S, their covariances $$\theta_{i,j}$$ with the sample variances, the covariance rho of the target with S, and the squared distance $$\gamma$$ between the target and S:

$$
\pi_{i,j} = \frac{\sum_{t=1}^{T} (y_{i,t} \cdot y_{j,t} - S_{i,j})^{2}}{T}
$$

$$
\theta_{i,j} = \frac{\sum_{t=1}^{T} \left(y_{i,t}^{2} - S_{i,i}\right) \cdot (y_{i,t} \cdot y_{j,t} - S_{i,j})}{T} \quad \text{if } i \neq j
$$

$$
\theta_{i,i} = 0
$$

$$
\rho = \sum_{i=1}^{N} \pi_{i,i} + r_{\text{avg}} \cdot \sum_{i=1}^{N} \sum_{j=1}^{N} \sqrt{\frac{S_{j,j}}{S_{i,i}}} \cdot \theta_{i,j}
$$

$$
\gamma = \sum_{i=1}^{N} \sum_{j=1}^{N} (F_{i,j} - S_{i,j})^{2}
$$

$$
\delta = \max\left(0, \min\left(\frac{\sum_{i=1}^{N} \sum_{j=1}^{N} \pi_{i,j} - \rho}{\gamma \cdot T}, 1\right)\right)
$$

The estimate moves S that share of the way to the target:

$$
\Sigma = (1 - \delta) \cdot S + \delta \cdot F
$$

It suits stocks, whose correlations share a common level that the identity target of the Ledoit-Wolf Shrinkage ignores; it keeps the variances of the sample covariance.

The Ledoit-Wolf Single Factor Shrinkage pulls the sample covariance towards the covariance matrix that the market model implies, with the benchmark as the market (Ledoit and Wolf, 2003). Each return is a beta times the market return plus a residual unrelated to the other assets, a target with only 2N + 1 parameters that is estimated precisely, while the sample covariance adds what the factor leaves out.

The formula for the Ledoit-Wolf Single Factor Shrinkage starts from the sample covariance S of the demeaned returns $$y_{i,t}$$ of the N assets over the T periods, divided by T, the covariances $$S_{i,m}$$ of the assets with the benchmark and the variance $$S_{m,m}$$ of the benchmark:

$$
S_{i,j} = \frac{\sum_{t=1}^{T} y_{i,t} \cdot y_{j,t}}{T}
$$

The target F keeps the variances and takes the covariances the market model implies, $$\beta_{i} \cdot \beta_{j}$$ times the variance of the market:

$$
F_{i,i} = S_{i,i}
$$

$$
F_{i,j} = \frac{S_{i,m} \cdot S_{j,m}}{S_{m,m}} \quad \text{if } i \neq j
$$

The intensity follows from the variances $$\pi_{i,j}$$ of the entries of S, the covariance rho of the target with S (the sum of the estimated covariances between the entries of F and those of S, as derived by Ledoit and Wolf, 2003), and the squared distance $$\gamma$$ between the target and S:

$$
\pi_{i,j} = \frac{\sum_{t=1}^{T} (y_{i,t} \cdot y_{j,t} - S_{i,j})^{2}}{T}
$$

$$
\gamma = \sum_{i=1}^{N} \sum_{j=1}^{N} (F_{i,j} - S_{i,j})^{2}
$$

$$
\delta = \max\left(0, \min\left(\frac{\sum_{i=1}^{N} \sum_{j=1}^{N} \pi_{i,j} - \rho}{\gamma \cdot T}, 1\right)\right)
$$

The estimate moves S that share of the way to the target:

$$
\Sigma = (1 - \delta) \cdot S + \delta \cdot F
$$

It suits assets that share one dominant factor; the benchmark should be the market the assets belong to, as a target from an unrelated benchmark explains little of their co-movement.

The Oracle Approximating Shrinkage (OAS) pulls the sample covariance towards the identity matrix scaled by the average variance, like the Ledoit-Wolf Shrinkage, with an intensity that Chen, Wiesel, Eldar and Hero (2010) derived for normally distributed returns by iterating towards the oracle intensity. It converges faster and shrinks more when there are few periods.

The formula for the Oracle Approximating Shrinkage starts from the sample covariance S of the demeaned returns $$y_{i,t}$$ of the N assets over the T periods, divided by T, the average variance $$\nu$$ and the average squared entry A:

$$
S_{i,j} = \frac{\sum_{t=1}^{T} y_{i,t} \cdot y_{j,t}}{T}
$$

$$
\nu = \frac{\sum_{i=1}^{N} S_{i,i}}{N}
$$

$$
A = \frac{\sum_{i=1}^{N} \sum_{j=1}^{N} S_{i,j}^{2}}{N^{2}}
$$

The intensity delta and the estimate, with I the identity matrix, are:

$$
\delta = \min\left(\frac{A + \nu^{2}}{(T + 1) \cdot \left(A - \frac{\nu^{2}}{N}\right)}, 1\right)
$$

$$
\Sigma = (1 - \delta) \cdot S + \delta \cdot \nu \cdot I
$$

It suits short histories of returns that are close to normal; with fat tails, the assumption behind the intensity no longer holds.

The Fixed Shrinkage pulls the sample covariance towards the identity matrix scaled by the average variance, the target of Ledoit and Wolf (2004), by an intensity that is chosen rather than estimated.

The formula for the Fixed Shrinkage is as follows:

$$
\Sigma = (1 - \delta) \cdot S + \delta \cdot \nu \cdot I
$$

Where S is the sample covariance (with $$n - 1$$ in the denominator), $$\nu$$ the average of its diagonal, the average variance, I the identity matrix and $$\delta$$ the intensity between 0 (the sample covariance) and 1 (the scaled identity). It gives a predictable amount of shrinkage for every sample, where the estimated intensities change with it.

The diagonal moves towards the average variance: an asset more volatile than average gets a smaller variance here than in the sample, and a calmer one a larger variance. Every off-diagonal covariance is cut by the same share, so the pairwise co-movement keeps its ordering and the estimate is the sample matrix with its extremes pulled in, not a new view on the assets. Because the share is chosen rather than fitted, a result that holds for two different shares says little about which one is right.

The Semicovariance measures how the assets move together below a return of zero, each return above it counting as zero, for an investor who minds only losses (Estrada, 2008). Markowitz (1959) proposed the semivariance as the measure of downside risk; Estrada made it usable in mean-variance optimizers as a symmetric matrix.

The formula for the Semicovariance is as follows:

$$
\Sigma_{i,j} = \frac{\sum_{t=1}^{T} \min\left(r_{i,t}, 0\right) \cdot \min\left(r_{j,t}, 0\right)}{T}
$$

Where $$r_{i,t}$$ is the return of asset i in period t of the T periods. Assets that gain when others lose have small semicovariances with them. The semivariance of a portfolio depends on which periods it loses in, which change with the weights, so the matrix is the heuristic approximation of Estrada (2008) rather than the exact downside risk of every portfolio.

The Exponentially Weighted Covariance weighs the products of the deviations from the mean return by weights that fall geometrically with the age of a period, so recent periods count most and the matrix follows changes in volatility and correlation, the weighting of RiskMetrics (J.P. Morgan/Reuters, 1996).

The formula for the Exponentially Weighted Covariance starts from the smoothing factor $$\alpha$$ of the span n, the number of periods over which the weights spread, and the weights $$w_{t}$$ of the T periods:

$$
\alpha = \frac{2}{n + 1}
$$

$$
w_{t} = \frac{(1 - \alpha)^{T - t}}{\sum_{s=1}^{T} (1 - \alpha)^{T - s}}
$$

It weighs the products of the deviations of the returns $$r_{i,t}$$ of every pair of assets from their averages $$m_{i}$$:

$$
\Sigma_{i,j} = \sum_{t=1}^{T} w_{t} \cdot (r_{i,t} - m_{i}) \cdot (r_{j,t} - m_{j})
$$

A short span reacts quickly to a change in market conditions and is noisier; RiskMetrics uses a decay factor $$1 - \alpha$$ of 0.94 for daily returns, a span of about 32 periods.

The Denoised Covariance replaces the eigenvalues of the correlation matrix that random returns alone could produce by their average (Laloux, Cizeau, Potters and Bouchaud, 2000; López de Prado, 2020). Random matrix theory gives the range in which the eigenvalues of the correlation matrix of T periods of N unrelated returns fall; the eigenvalues within it carry noise, and those above it the structure of the market.

The formula for the Denoised Covariance starts from the eigenvalues $$\lambda_{k}$$ and eigenvectors $$v_{k}$$ of the sample correlation matrix (with $$n - 1$$ in the denominator) and the upper edge $$\lambda^{+}$$ of the Marcenko-Pastur distribution, with $$\sigma^{2}$$ the variance of the noise, fitted so that the Marcenko-Pastur density matches the eigenvalues:

$$
\lambda^{+} = \sigma^{2} \cdot \left(1 + \sqrt{\frac{N}{T}}\right)^{2}
$$

The eigenvalues below the edge are replaced by their average $$l_{\text{avg}}$$, which keeps the trace, the total variance:

$$
l_{k} = l_{\text{avg}} \quad \text{if } \lambda_{k} < \lambda^{+}
$$

$$
l_{k} = \lambda_{k} \quad \text{if } \lambda_{k} \geq \lambda^{+}
$$

The correlation matrix G is rebuilt from them and rescaled to a unit diagonal with the sample standard deviations $$s_{i}$$:

$$
G = \sum_{k=1}^{N} l_{k} \cdot v_{k} \cdot v'_{k}
$$

$$
\Sigma_{i,j} = \frac{G_{i,j} \cdot s_{i} \cdot s_{j}}{\sqrt{G_{i,i} \cdot G_{j,j}}}
$$

The signal eigenvectors and the total variance stay; what goes are the smallest eigenvalues, which make the inverse of the matrix, and with it optimized weights, chase estimation error.

The Denoised Covariance keeps the sample variances on the diagonal, so what changes is how the assets co-move: a correlation that falls after denoising was carried by eigenvalues that random returns alone could produce. The denoising acts on the spectrum as a whole, so a single pair can move either way, and the difference matrix against the sample is what to read rather than any one entry. If most eigenvalues lie above the upper edge, few are replaced and the estimate stays close to the sample; if most lie below it, the denoised matrix is mostly their average.

The Spectral Denoised Covariance sets the eigenvalues of the correlation matrix that random returns alone could produce to zero, so only the signal remains (López de Prado, 2020).

The formula for the Spectral Denoised Covariance starts from the eigenvalues $$\lambda_{k}$$ and eigenvectors $$v_{k}$$ of the sample correlation matrix (with $$n - 1$$ in the denominator) and the upper edge $$\lambda^{+}$$ of the Marcenko-Pastur distribution, with $$\sigma^{2}$$ the variance of the noise, fitted so that the Marcenko-Pastur density matches the eigenvalues:

$$
\lambda^{+} = \sigma^{2} \cdot \left(1 + \sqrt{\frac{N}{T}}\right)^{2}
$$

The eigenvalues below the edge are set to zero:

$$
l_{k} = 0 \quad \text{if } \lambda_{k} < \lambda^{+}
$$

$$
l_{k} = \lambda_{k} \quad \text{if } \lambda_{k} \geq \lambda^{+}
$$

The correlation matrix G is rebuilt from them and rescaled to a unit diagonal with the sample standard deviations $$s_{i}$$:

$$
G = \sum_{k=1}^{N} l_{k} \cdot v_{k} \cdot v'_{k}
$$

$$
\Sigma_{i,j} = \frac{G_{i,j} \cdot s_{i} \cdot s_{j}}{\sqrt{G_{i,i} \cdot G_{j,j}}}
$$

It keeps only the common factors, so the correlations of the assets come from their exposure to them; it needs at least one eigenvalue above the edge.

The correlations of this matrix come only from the eigenvalues above the upper edge, so a pair's value is what the few common factors say about it and nothing from the noise part. The number of those eigenvalues, which the Random Matrix Statistics output reports as the signal count, is also the rank of the matrix: with fewer of them than assets, a calculation that needs the inverse of the matrix has none.

The Targeted Shrinkage Covariance shrinks the part of the correlation matrix that random returns alone could produce towards its own diagonal, and leaves the signal part as it is (López de Prado, 2020).

The formula for the Targeted Shrinkage Covariance starts from the eigenvalues $$\lambda_{k}$$ and eigenvectors $$v_{k}$$ of the sample correlation matrix (with $$n - 1$$ in the denominator) and the upper edge $$\lambda^{+}$$ of the Marcenko-Pastur distribution, with $$\sigma^{2}$$ the variance of the noise, fitted so that the Marcenko-Pastur density matches the eigenvalues:

$$
\lambda^{+} = \sigma^{2} \cdot \left(1 + \sqrt{\frac{N}{T}}\right)^{2}
$$

It splits the correlation matrix into the signal part $$C_{s}$$ of the K eigenvalues above the edge and the noise part $$C_{n}$$ of the rest:

$$
C_{s} = \sum_{k=1}^{K} \lambda_{k} \cdot v_{k} \cdot v'_{k}
$$

$$
C_{n} = \sum_{k=K + 1}^{N} \lambda_{k} \cdot v_{k} \cdot v'_{k}
$$

It keeps a share a of the noise part and replaces the rest by its diagonal, $$\text{Diag}(C_{n})$$, then rescales to a unit diagonal with the sample standard deviations $$s_{i}$$:

$$
G = C_{s} + a \cdot C_{n} + (1 - a) \cdot \text{Diag}(C_{n})
$$

$$
\Sigma_{i,j} = \frac{G_{i,j} \cdot s_{i} \cdot s_{j}}{\sqrt{G_{i,i} \cdot G_{j,j}}}
$$

With $$a = 0$$ the noise keeps only its contribution to the variances, with $$a = 1$$ the estimate is the sample covariance itself.

The Gerber Covariance replaces the correlation by the Gerber statistic, which counts only the periods in which returns move beyond a threshold (Gerber, Markowitz, Ernst, Miao, Javid and Sargen, 2022). Small moves, which are mostly noise, do not count, and neither does the size of large ones, so a few extreme returns do not dominate it.

The formula for the Gerber Covariance starts from the indicators $$U_{t,i}$$ of an up move, a return $$r_{t,i}$$ of at least c times the standard deviation $$s_{i}$$ (with $$n - 1$$ in the denominator), and $$D_{t,i}$$ of a down move, at most -c times it, with c the threshold, and counts per pair of assets the periods of concordant moves $$n_{c}$$, of discordant moves $$n_{d}$$ and of neither moving $$n_{n}$$:

$$
n_{c} = \sum_{t=1}^{T} (U_{t,i} \cdot U_{t,j} + D_{t,i} \cdot D_{t,j})
$$

$$
n_{d} = \sum_{t=1}^{T} (U_{t,i} \cdot D_{t,j} + D_{t,i} \cdot U_{t,j})
$$

$$
n_{n} = \sum_{t=1}^{T} (1 - U_{t,i} - D_{t,i}) \cdot (1 - U_{t,j} - D_{t,j})
$$

The Gerber statistic $$g_{i,j}$$ takes the concordant minus the discordant moves over the periods in which at least one of the two moved (the default statistic), over those in which both moved (the original statistic), or, with $$H_{i,j} = n_{c} - n_{d}$$, over the square root of its diagonal (the matrix form):

$$
g_{i,j} = \frac{n_{c} - n_{d}}{T - n_{n}}
$$

$$
g_{i,j} = \frac{n_{c} - n_{d}}{n_{c} + n_{d}}
$$

$$
g_{i,j} = \frac{H_{i,j}}{\sqrt{H_{i,i} \cdot H_{j,j}}}
$$

The covariance scales it by the standard deviations:

$$
\Sigma_{i,j} = g_{i,j} \cdot s_{i} \cdot s_{j}
$$

Gerber et al. found that it leads to portfolios that did better out of sample than those of the sample covariance, as it is less affected by noise and outliers; the original statistic need not give a positive semidefinite matrix, which is then repaired by eigenvalue clipping.

The Detoned Covariance removes the first principal components of the correlation matrix, the market, and rescales the rest to a unit diagonal (López de Prado, 2020). The market component makes all assets look alike; without it, the groups of assets that move together for other reasons stand out.

The formula for the Detoned Covariance starts from the eigenvalues $$\lambda_{k}$$ and eigenvectors $$v_{k}$$ of the sample correlation matrix C (with $$n - 1$$ in the denominator), largest first, and removes the first m of them:

$$
G = C - \sum_{k=1}^{m} \lambda_{k} \cdot v_{k} \cdot v'_{k}
$$

It rescales the result to a unit diagonal with the sample standard deviations $$s_{i}$$:

$$
\Sigma_{i,j} = \frac{G_{i,j} \cdot s_{i} \cdot s_{j}}{\sqrt{G_{i,i} \cdot G_{j,j}}}
$$

The matrix has rank $$N - m$$, so it is singular: it suits clustering, as the detoned codependence, but an optimizer cannot invert it.

The Factor Model Covariance is the covariance that a time series factor model implies: every return is a combination of a few factor returns plus a residual that is unrelated to the other assets (Fama and French, 1993; Connor, 1995). A model with K factors needs far fewer numbers than the N (N + 1) / 2 of the sample covariance, so it is estimated more precisely when there are many assets.

The formula for the Factor Model Covariance starts from the regression of the return $$r_{i,t}$$ of every asset on the factor returns $$f_{k,t}$$, with intercept $$a_{i}$$, loadings $$B_{i,k}$$ and residual $$e_{i,t}$$:

$$
r_{i,t} = a_{i} + \sum_{k=1}^{K} B_{i,k} \cdot f_{k,t} + e_{i,t}
$$

The covariance combines the loadings B with the covariance matrix $$\Sigma_{f}$$ of the factors and the diagonal matrix D of the residual variances, all with $$n - 1$$ in the denominator:

$$
\Sigma = B \cdot \Sigma_{f} \cdot B' + D
$$

Two assets co-move only through their shared factor exposures, so the estimate is as good as the factors: a co-movement the factors miss, such as that of an industry, is left out.

The Minimum Covariance Determinant (MCD) is the covariance of the half of the periods whose covariance matrix has the smallest determinant, the most tightly packed periods, reweighted for efficiency (Rousseeuw and Van Driessen, 1999). Crashes and data errors barely move it, as up to almost half the periods can be outliers.

The formula for the Minimum Covariance Determinant starts from the number of periods h it keeps of the T periods of the N assets:

$$
h = \left\lceil \frac{T + N + 1}{2}\right\rceil
$$

The raw estimate, the average $$m_{0}$$ and the covariance $$\Sigma_{0}$$ of the h periods with the smallest covariance determinant, made consistent at the normal distribution, gives every period its squared Mahalanobis distance, with $$y_{t} = r_{t} - m_{0}$$ the deviation of its returns:

$$
d_{t}^{2} = y'_{t} \cdot \Sigma_{0}^{-1} \cdot y_{t}
$$

The periods with $$d_{t}^{2}$$ at most $$Q_{N}(0.975)$$, the 0.975 quantile of the chi-squared distribution with N degrees of freedom, are kept, and their covariance $$S_{1}$$ (divided by their number) is scaled by the consistency factor c of Croux and Haesbroeck (1999), with $$F_{N+2}$$ the chi-squared distribution function with $$N + 2$$ degrees of freedom:

$$
c = \frac{0.975}{F_{N+2}(Q_{N}(0.975))}
$$

$$
\Sigma = c \cdot S_{1}
$$

It shows the co-movement of ordinary periods; the periods it leaves out are those a stress test would look at.

The j-LoGo Covariance is the inverse of a sparse precision matrix built on the Triangulated Maximally Filtered Graph (TMFG) of the correlations, a planar graph of 3 ($$N - 2$$) links that keeps the strongest co-movements (Massara, Di Matteo and Aste, 2017; Barfuss, Massara, Di Matteo and Aste, 2016). Every asset is linked only to its closest neighbours, so the matrix holds far fewer parameters than the sample covariance.

The formula for the j-LoGo Covariance starts from the K four-asset cliques and the M three-asset separators of the TMFG built on the similarities $$\frac{1 + \rho_{i,j}}{2}$$ of the correlations $$\rho_{i,j}$$, and adds the inverses of the sample covariances of the cliques and subtracts those of the separators, with $$\text{Inv}(S_{c})$$ the inverse of the sample covariance of the assets of c placed at their rows and columns and zero elsewhere:

$$
J = \sum_{c=1}^{K} \text{Inv}(S_{c}) - \sum_{c=1}^{M} \text{Inv}(S_{c})
$$

The covariance is its inverse:

$$
\Sigma = J^{-1}
$$

With four or fewer assets every pair is linked and it is the sample covariance. The precision matrix is zero for pairs that are not linked, so they co-move only through the assets between them.

The precision matrix is what the estimate is built on: a zero in it, which this method forces for pairs without a link, means the two assets are unrelated once the rest are held fixed, while the covariance itself is generally dense and does not show those zeros. Because the links follow the strongest correlations, a small change in the sample can rewire the graph and move the pattern of zeros, so two estimates should be compared only when their graphs match.

The Geodesic Shrinkage moves the sample covariance towards the identity matrix scaled by the average variance along the geodesic of the positive definite matrices, the shortest path between the two in their natural geometry, rather than along a straight line (Bhatia, 2007; Musolas, Smith and Marzouk, 2021).

The formula for the Geodesic Shrinkage starts from the sample covariance S (with $$n - 1$$ in the denominator) of the N assets and the target F, the identity matrix I times the average variance $$\nu$$:

$$
\nu = \frac{\sum_{i=1}^{N} S_{i,i}}{N}
$$

$$
F = \nu \cdot I
$$

It takes the point at the share delta of the way along the geodesic, which keeps the eigenvectors $$v_{k}$$ of S and interpolates its eigenvalues $$\lambda_{k}$$ geometrically:

$$
\Sigma = S^{1/2} \cdot \left(S^{-1/2} \cdot F \cdot S^{-1/2}\right)^{\delta} \cdot S^{1/2}
$$

$$
\Sigma = \sum_{k=1}^{N} \lambda_{k}^{1 - \delta} \cdot \nu^{\delta} \cdot v_{k} \cdot v'_{k}
$$

The smallest eigenvalues rise and the largest fall in proportion, so the matrix stays positive definite and better conditioned for every delta, where a straight-line shrinkage moves the eigenvalues by the same amount.

The matrix keeps the eigenvectors of the sample covariance, so the directions of risk the history found stay in place and only their sizes move towards the average variance. Read a difference from the sample matrix as a change in those sizes rather than in the directions, and expect the variances and correlations to change as a consequence. The order of the directions by size is kept, so a direction that dominated the sample still dominates after the estimate, only less strongly.

The Regime Adjusted Exponentially Weighted Covariance rescales an exponentially weighted covariance by a short-term volatility update: a multiplier that compares the risk the covariance predicted with the risk that followed, so the estimate catches up when volatility changes faster than the exponential average can follow (Paleologo, 2025).

The formula for the Regime Adjusted Exponentially Weighted Covariance starts from the exponentially weighted covariance $$S_{t}$$ after t periods, with $$\lambda$$ the decay of the half-life H in periods, the returns $$r_{t}$$ taken around zero and the recursion started at zero, corrected for that start in $$P_{t}$$:

$$
\lambda = 2^{-1/H}
$$

$$
S_{t} = \lambda \cdot S_{t-1} + (1 - \lambda) \cdot r_{t} \cdot r'_{t}
$$

$$
P_{t} = \frac{S_{t}}{1 - \lambda^{t}}
$$

Every period compares the absolute return of the inverse volatility portfolio $$w_{t}$$ with its predicted volatility, scaled so that it averages 1 when the risk is predicted well, with pi the circle constant:

$$
z_{t} = \frac{\frac{\left\lvert w'_{t} \cdot r_{t}\right\rvert}{\sqrt{w'_{t} \cdot P_{t-1} \cdot w_{t}}}}{\sqrt{\frac{2}{\pi}}}
$$

The multiplier $$\phi$$, the exponential average of $$z_{t}$$ with half-life $$\frac{H}{2}$$, kept between 0.7 and 1.6, scales the covariance after the last period T:

$$
\Sigma = \phi^{2} \cdot P_{T}
$$

A $$\phi$$ above 1 means recent returns were larger than predicted, and the estimate raises every variance and covariance by the same factor.

The Denoised and Detoned Covariance first denoises the correlation matrix, replacing the eigenvalues that random returns alone could produce by their average, and then removes its first principal components, the market, in the order of López de Prado (2020, section 2.6).

The formula for the Denoised and Detoned Covariance starts from the denoised correlation matrix $$C_{d}$$, the sample correlation matrix (with $$n - 1$$ in the denominator) with its eigenvalues below the Marcenko-Pastur upper edge averaged and rescaled to a unit diagonal, and its eigenvalues $$\mu_{k}$$ and eigenvectors $$u_{k}$$, largest first, and removes the first m of them:

$$
G = C_{d} - \sum_{k=1}^{m} \mu_{k} \cdot u_{k} \cdot u'_{k}
$$

It rescales the result to a unit diagonal with the sample standard deviations $$s_{i}$$:

$$
\Sigma_{i,j} = \frac{G_{i,j} \cdot s_{i} \cdot s_{j}}{\sqrt{G_{i,i} \cdot G_{j,j}}}
$$

It shows the structure beyond the market with the noise removed; like the Detoned Covariance, it is singular and suits clustering rather than optimization.

The Nonparametric Eigenvalue-Regularized Covariance Matrix Estimator (NERCOME) takes the eigenvectors from one part of the periods and the variances along them from the other, so the eigenvalues are not fitted to the same noise as the eigenvectors (Abadir, Distaso and Žikeš, 2014; Lam, 2016). The sample covariance overstates its largest eigenvalues and understates its smallest because both come from the same periods.

The formula for the Nonparametric Eigenvalue-Regularized Covariance Matrix Estimator splits the periods, in a random order, into a first part of m periods with sample covariance $$S_{1}$$ and eigenvectors $$P_{1}$$ and the rest with sample covariance $$S_{2}$$ (both with $$n - 1$$ in the denominator), and keeps the eigenvectors of the first part with the variances the second shows along them, with Diag the diagonal of a matrix:

$$
\Sigma_{s} = P_{1} \cdot \text{Diag}(P'_{1} \cdot S_{2} \cdot P_{1}) \cdot P'_{1}
$$

It averages that estimate over $$M = 50$$ random splits:

$$
\Sigma = \frac{\sum_{s=1}^{M} \Sigma_{s}}{M}
$$

The split m is the one of a few candidates whose estimates lie closest to the second parts' sample covariances (Lam, 2016). The estimate shrinks the extreme eigenvalues without a model or a target.

A high variance along a direction means the second part of the periods moved that way, since the sizes come from periods that did not choose the directions, so the estimate is not inflated by the same noise that picked them. Compared with the sample covariance, its largest directions tend to come out smaller and its smallest larger, which is the correction the method is for. The output averages over many random splits of the history, so it reflects the whole history rather than one choice of split.

The Constant Conditional Correlation GARCH Covariance forecasts the covariance of the next period from a GARCH(1, 1) volatility per asset and a constant correlation between their standardized returns (Bollerslev, 1990). It follows the current level of volatility rather than its average over the history.

The formula for the Constant Conditional Correlation GARCH Covariance starts from the GARCH(1, 1) forecast of the variance of every asset for the next period $$T + 1$$, with $$e_{i,T}$$ the last deviation of its return from its average and $$\omega_{i}$$, $$\alpha_{i}$$ and $$\beta_{i}$$ its fitted parameters:

$$
\sigma_{i,T+1}^{2} = \omega_{i} + \alpha_{i} \cdot e_{i,T}^{2} + \beta_{i} \cdot \sigma_{i,T}^{2}
$$

The correlations $$R_{i,j}$$ are those of the standardized residuals $$z_{i,t}$$ over the history:

$$
z_{i,t} = \frac{e_{i,t}}{\sigma_{i,t}}
$$

$$
R_{i,j} = \operatorname{corr}\left(z_{i}, z_{j}\right)
$$

The covariance combines the forecast volatilities with the constant correlations:

$$
\Sigma_{i,j} = \sigma_{i,T+1} \cdot \sigma_{j,T+1} \cdot R_{i,j}
$$

After a calm spell it is lower and after a turbulent one higher than the sample covariance; the correlations are held constant, so a change in correlation is not followed.

The MM-Estimator is a robust covariance that stays reliable when almost half the periods are outliers while losing little efficiency for normal returns: an S-estimator of high breakdown followed by an M-step that raises its efficiency to 95% in its shape, the correlations and the ratios of the variances (Tatsuoka and Tyler, 2000; Salibián-Barrera, Van Aelst and Willems, 2006; Maronna, Martin, Yohai and Salibián-Barrera, 2019).

The formula for the MM-Estimator starts from Tukey's bisquare function rho of the Mahalanobis distance d with constant c, and the squared distance of every period for a location m and scatter V, with $$y_{t} = r_{t} - m$$:

$$
\rho(d) = 1 - \left(1 - \left(\frac{d}{c}\right)^{2}\right)^{3} \quad \text{if } d \leq c
$$

$$
\rho(d) = 1 \quad \text{if } d > c
$$

$$
d_{t}^{2} = y'_{t} \cdot V^{-1} \cdot y_{t}
$$

The S-step takes the scatter V with the smallest scale s that solves the equation below for the N assets and T periods, and the M-step then reweights the periods with the same function with a larger c at that scale:

$$
\operatorname{mean}\left(\rho\left(\frac{d_{t}}{\sqrt{s}}\right)\right) = \frac{1 - \frac{N}{T}}{2}
$$

Both steps are iteratively reweighted means and covariances, with weights that fall to zero for periods far from the bulk; the estimate describes the ordinary co-movement of the assets and ignores the periods that do not fit it.

The Rocke S-Estimator is a robust covariance that keeps its robustness when there are many assets, where an S-estimator with the bisquare function of the MM-Estimator grows ever more efficient and ever less robust (Rocke, 1996): the translated biweight of Rocke (1996) only counts squared distances near their typical value (Maronna, Martin, Yohai and Salibián-Barrera, 2019).

The formula for the Rocke S-Estimator starts from the width gamma of the translated biweight, with $$Q_{N}(0.995)$$ the 0.995 quantile of the chi-squared distribution with N degrees of freedom:

$$
\gamma = \min\left(\frac{Q_{N}(0.995)}{N} - 1, 1\right)
$$

The function rho weighs the squared distance x of a period, scaled so that its median matches that of the normal distribution, by how far it lies from 1, and is 0 below $$1 - \gamma$$ and 1 above $$1 + \gamma$$:

$$
\rho(x) = \left(\frac{x - 1}{4 \cdot \gamma}\right) \cdot \left(3 - \left(\frac{x - 1}{\gamma}\right)^{2}\right) + \frac{1}{2} \quad \text{if } \left\lvert x - 1\right\rvert \leq \gamma
$$

The scatter with the smallest scale for that function is the estimate. It suits ten or more assets; with fewer, $$\gamma$$ is 1 and many ordinary periods get low weights, so the MM-Estimator is the more efficient there.

**Also known as:**

- Sample Covariance: covariance matrix, empirical covariance, historical covariance
- Ledoit-Wolf Shrinkage: Ledoit-Wolf covariance, shrinkage towards the identity
- Ledoit-Wolf Constant Correlation Shrinkage: constant correlation model, Honey I Shrunk the Sample Covariance Matrix
- Ledoit-Wolf Single Factor Shrinkage: single index shrinkage, market model shrinkage
- Oracle Approximating Shrinkage: OAS, OAS covariance
- Fixed Shrinkage: shrunk covariance, constant shrinkage
- Semicovariance: downside covariance, semivariance matrix
- Exponentially Weighted Covariance: EWMA covariance, RiskMetrics covariance, exponential covariance
- Denoised Covariance: constant residual eigenvalue method, random matrix theory cleaning, RMT covariance
- Spectral Denoised Covariance: eigenvalue clipping, spectral denoising
- Targeted Shrinkage Covariance: targeted shrinkage denoising
- Gerber Covariance: Gerber statistic, Gerber matrix
- Detoned Covariance: detoned covariance matrix
- Factor Model Covariance: factor covariance, factor risk model, Fama-French covariance
- Minimum Covariance Determinant: MCD, FastMCD, robust covariance
- j-LoGo Covariance: LoGo, TMFG covariance, sparse inverse covariance
- Geodesic Shrinkage: geodesic covariance, Riemannian shrinkage
- Regime Adjusted Exponentially Weighted Covariance: regime adjusted EWMA covariance, short-term volatility update, STVU
- Denoised and Detoned Covariance: denoised detoned correlation
- Nonparametric Eigenvalue-Regularized Covariance Matrix Estimator: NERCOME, split-sample covariance
- Constant Conditional Correlation GARCH Covariance: CCC-GARCH, constant conditional correlation
- MM-Estimator: MM covariance, robust MM-estimator
- Rocke S-Estimator: Rocke estimator, translated biweight, S-estimator

**References:**

- paper | Sample Covariance: Markowitz, H. (1952). "Portfolio Selection." The Journal of Finance, 7(1), 77-91.
- paper | Ledoit-Wolf Shrinkage, Fixed Shrinkage: Ledoit, O. and Wolf, M. (2004). "A Well-Conditioned Estimator for Large-Dimensional Covariance Matrices." Journal of Multivariate Analysis, 88(2), 365-411.
- paper | Ledoit-Wolf Constant Correlation Shrinkage: Ledoit, O. and Wolf, M. (2004). "Honey, I Shrunk the Sample Covariance Matrix." The Journal of Portfolio Management, 30(4), 110-119.
- paper | Ledoit-Wolf Single Factor Shrinkage: Ledoit, O. and Wolf, M. (2003). "Improved Estimation of the Covariance Matrix of Stock Returns with an Application to Portfolio Selection." Journal of Empirical Finance, 10(5), 603-621.
- paper | Oracle Approximating Shrinkage: Chen, Y., Wiesel, A., Eldar, Y. C. and Hero, A. O. (2010). "Shrinkage Algorithms for MMSE Covariance Estimation." IEEE Transactions on Signal Processing, 58(10), 5016-5029.
- paper | Semicovariance: Estrada, J. (2008). "Mean-Semivariance Optimization: A Heuristic Approach." Journal of Applied Finance, 18(1), 57-72.
- paper | Semicovariance: Markowitz, H. (1959). "Portfolio Selection: Efficient Diversification of Investments." John Wiley & Sons, New York.
- paper | Exponentially Weighted Covariance: J.P. Morgan/Reuters (1996). "RiskMetrics Technical Document." 4th edition, New York.
- paper | Denoised Covariance: Laloux, L., Cizeau, P., Potters, M. and Bouchaud, J.-P. (2000). "Random Matrix Theory and Financial Correlations." International Journal of Theoretical and Applied Finance, 3(3), 391-397.
- paper | Denoised Covariance, Spectral Denoised Covariance, Targeted Shrinkage Covariance, Detoned Covariance, Denoised and Detoned Covariance: López de Prado, M. (2020). "Machine Learning for Asset Managers." Cambridge University Press, chapter 2.
- paper | Gerber Covariance: Gerber, S., Markowitz, H. M., Ernst, P. A., Miao, Y., Javid, B. and Sargen, P. (2022). "The Gerber Statistic: A Robust Co-Movement Measure for Portfolio Optimization." The Journal of Portfolio Management, 48(3), 87-102.
- paper | Factor Model Covariance: Fama, E. F. and French, K. R. (1993). "Common Risk Factors in the Returns on Stocks and Bonds." Journal of Financial Economics, 33(1), 3-56.
- paper | Factor Model Covariance: Connor, G. (1995). "The Three Types of Factor Models: A Comparison of Their Explanatory Power." Financial Analysts Journal, 51(3), 42-46.
- paper | Minimum Covariance Determinant: Rousseeuw, P. J. and Van Driessen, K. (1999). "A Fast Algorithm for the Minimum Covariance Determinant Estimator." Technometrics, 41(3), 212-223.
- paper | Minimum Covariance Determinant: Croux, C. and Haesbroeck, G. (1999). "Influence Function and Efficiency of the Minimum Covariance Determinant Scatter Matrix Estimator." Journal of Multivariate Analysis, 71(2), 161-190.
- paper | j-LoGo Covariance: Massara, G. P., Di Matteo, T. and Aste, T. (2017). "Network Filtering for Big Data: Triangulated Maximally Filtered Graph." Journal of Complex Networks, 5(2), 161-178.
- paper | j-LoGo Covariance: Barfuss, W., Massara, G. P., Di Matteo, T. and Aste, T. (2016). "Parsimonious Modeling with Information Filtering Networks." Physical Review E, 94(6), 062306.
- paper | Geodesic Shrinkage: Bhatia, R. (2007). "Positive Definite Matrices." Princeton University Press.
- paper | Geodesic Shrinkage: Musolas, A., Smith, S. T. and Marzouk, Y. (2021). "Geodesically Parameterized Covariance Estimation." SIAM Journal on Matrix Analysis and Applications, 42(2), 528-556.
- paper | Regime Adjusted Exponentially Weighted Covariance: Paleologo, G. A. (2025). "The Elements of Quantitative Investing." Wiley Finance.
- paper | Nonparametric Eigenvalue-Regularized Covariance Matrix Estimator: Abadir, K. M., Distaso, W. and Žikeš, F. (2014). "Design-Free Estimation of Variance Matrices." Journal of Econometrics, 181(2), 165-180.
- paper | Nonparametric Eigenvalue-Regularized Covariance Matrix Estimator: Lam, C. (2016). "Nonparametric Eigenvalue-Regularized Precision or Covariance Matrix Estimator." The Annals of Statistics, 44(3), 928-953.
- paper | Constant Conditional Correlation GARCH Covariance: Bollerslev, T. (1990). "Modelling the Coherence in Short-Run Nominal Exchange Rates: A Multivariate Generalized ARCH Model." The Review of Economics and Statistics, 72(3), 498-505.
- paper | Rocke S-Estimator: Rocke, D. M. (1996). "Robustness Properties of S-Estimators of Multivariate Location and Shape in High Dimension." The Annals of Statistics, 24(3), 1327-1345.
- paper | MM-Estimator: Tatsuoka, K. S. and Tyler, D. E. (2000). "On the Uniqueness of S-Functionals and M-Functionals under Nonelliptical Distributions." The Annals of Statistics, 28(4), 1219-1243.
- paper | MM-Estimator: Salibián-Barrera, M., Van Aelst, S. and Willems, G. (2006). "Principal Components Analysis Based on Multivariate MM Estimators with Fast and Robust Bootstrap." Journal of the American Statistical Association, 101(475), 1198-1211.
- paper | MM-Estimator, Rocke S-Estimator: Maronna, R. A., Martin, R. D., Yohai, V. J. and Salibián-Barrera, M. (2019). "Robust Statistics: Theory and Methods (with R)." 2nd edition, Wiley.
- paper | MM-Estimator, Rocke S-Estimator: Peña, D. and Prieto, F. J. (2007). "Combining Random and Specific Directions for Outlier Detection and Robust Estimation in High-Dimensional Multivariate Data." Journal of Computational and Graphical Statistics, 16(1), 228-254.
- library | Referenced against scikit-learn's [LedoitWolf](https://scikit-learn.org/stable/modules/generated/sklearn.covariance.LedoitWolf.html){:target="_blank"} (Ledoit-Wolf Shrinkage)
- library | Referenced against scikit-learn's [OAS](https://scikit-learn.org/stable/modules/generated/sklearn.covariance.OAS.html){:target="_blank"} (Oracle Approximating Shrinkage)
- library | Referenced against PyPortfolioOpt's [CovarianceShrinkage.shrunk_covariance](https://pyportfolioopt.readthedocs.io/en/latest/RiskModels.html#pypfopt.risk_models.CovarianceShrinkage.shrunk_covariance){:target="_blank"} (Fixed Shrinkage)
- library | Referenced against PyPortfolioOpt's [semicovariance](https://pyportfolioopt.readthedocs.io/en/latest/RiskModels.html#pypfopt.risk_models.semicovariance){:target="_blank"} (Semicovariance)
- library | Referenced against PyPortfolioOpt's [exp_cov](https://pyportfolioopt.readthedocs.io/en/latest/RiskModels.html#pypfopt.risk_models.exp_cov){:target="_blank"} (Exponentially Weighted Covariance)
- library | Referenced against skfolio's [DenoiseCovariance](https://skfolio.org/generated/skfolio.moments.DenoiseCovariance.html){:target="_blank"} (Denoised Covariance)
- library | Referenced against Riskfolio-Lib's [denoiseCov](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#AuxFunctions.denoiseCov){:target="_blank"} (Spectral Denoised Covariance, Targeted Shrinkage Covariance)
- library | Referenced against skfolio's [GerberCovariance](https://skfolio.org/generated/skfolio.moments.GerberCovariance.html){:target="_blank"} (Gerber Covariance, statistics 1 and 2)
- library | Referenced against Riskfolio-Lib's [gerber_cov_stat0](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#GerberStatistic.gerber_cov_stat0){:target="_blank"} (Gerber Covariance, statistic 0)
- library | Referenced against skfolio's [DetoneCovariance](https://skfolio.org/generated/skfolio.moments.DetoneCovariance.html){:target="_blank"} (Detoned Covariance)
- library | Referenced against Riskfolio-Lib's [risk_factors](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.risk_factors){:target="_blank"} (Factor Model Covariance)
- library | Referenced against Riskfolio-Lib's [loadings_matrix](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.loadings_matrix){:target="_blank"} (Factor Model Covariance, backward selection, every factor kept)
- library | Referenced against scikit-learn's [MinCovDet](https://scikit-learn.org/stable/modules/generated/sklearn.covariance.MinCovDet.html){:target="_blank"} (Minimum Covariance Determinant)
- library | Referenced against Riskfolio-Lib's [covar_matrix](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.covar_matrix){:target="_blank"} (j-LoGo Covariance)
- library | Referenced against skfolio's [GeodesicShrinkageCovariance](https://skfolio.org/generated/skfolio.moments.GeodesicShrinkageCovariance.html){:target="_blank"} (Geodesic Shrinkage)
- library | Referenced against skfolio's [RegimeAdjustedEWCovariance](https://skfolio.org/generated/skfolio.moments.RegimeAdjustedEWCovariance.html){:target="_blank"} (Regime Adjusted Exponentially Weighted Covariance, its defaults)
- library | Shares similar logic as PyPortfolioOpt's [CovarianceShrinkage.ledoit_wolf](https://pyportfolioopt.readthedocs.io/en/latest/RiskModels.html#pypfopt.risk_models.CovarianceShrinkage.ledoit_wolf){:target="_blank"} (Ledoit-Wolf Shrinkage, Ledoit-Wolf Constant Correlation Shrinkage, Ledoit-Wolf Single Factor Shrinkage)
- library | Shares similar logic as PyPortfolioOpt's [CovarianceShrinkage.oracle_approximating](https://pyportfolioopt.readthedocs.io/en/latest/RiskModels.html#pypfopt.risk_models.CovarianceShrinkage.oracle_approximating){:target="_blank"} (Oracle Approximating Shrinkage)
- library | Shares similar logic as scikit-learn's [ShrunkCovariance](https://scikit-learn.org/stable/modules/generated/sklearn.covariance.ShrunkCovariance.html){:target="_blank"} (Fixed Shrinkage)
- library | Shares similar logic as skfolio's [ShrunkCovariance](https://skfolio.org/generated/skfolio.moments.ShrunkCovariance.html){:target="_blank"} (Fixed Shrinkage)
- library | Shares similar logic as Riskfolio-Lib's [covar_matrix](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.covar_matrix){:target="_blank"} (Fixed Shrinkage)
- library | Shares similar logic as RiskLabAI's [denoise_cov](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/data/denoise/denoising.py#L376){:target="_blank"} (Denoised Covariance)
- library | Shares similar logic as Riskfolio-Lib's [gerber_cov_stat1](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#GerberStatistic.gerber_cov_stat1){:target="_blank"} (Gerber Covariance, statistic 1)
- library | Shares similar logic as Riskfolio-Lib's [gerber_cov_stat2](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#GerberStatistic.gerber_cov_stat2){:target="_blank"} (Gerber Covariance, statistic 2)
- library | Shares similar logic as skfolio's [FactorModel](https://skfolio.org/generated/skfolio.prior.FactorModel.html){:target="_blank"} (Factor Model Covariance)
- library | Shares similar logic as RiskLabAI's [nercome_denoised_covariance](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/data/denoise/nercome.py#L54){:target="_blank"} (Nonparametric Eigenvalue-Regularized Covariance Matrix Estimator)
- library | Shares similar logic as PortfolioAnalytics (R)'s [CCCgarch.MM](https://github.com/cran/PortfolioAnalytics/blob/2.1.2/R/moment.functions.R#L22){:target="_blank"} (Constant Conditional Correlation GARCH Covariance)
- library | Shares similar logic as PortfolioAnalytics (R)'s [custom.covRob.MM](https://github.com/cran/PortfolioAnalytics/blob/2.1.2/R/custom.covRob.R#L29){:target="_blank"} (MM-Estimator)
- library | Shares similar logic as PortfolioAnalytics (R)'s [custom.covRob.Rocke](https://github.com/cran/PortfolioAnalytics/blob/2.1.2/R/custom.covRob.R#L57){:target="_blank"} (Rocke S-Estimator)

**Args:**

- <u>method (str, optional):</u> The estimator. Options are: "sample" (Sample Covariance, ddof=1), "ledoit_wolf"
(Ledoit-Wolf Shrinkage, towards the scaled identity, Ledoit and Wolf, 2004),
"ledoit_wolf_constant_correlation" (Ledoit-Wolf Constant Correlation Shrinkage, towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (Ledoit-Wolf Single Factor
Shrinkage, towards the covariance that the benchmark as a single factor implies, Ledoit and Wolf,
2003), "oas" (Oracle Approximating Shrinkage, Chen et al., 2010), "shrunk" (Fixed Shrinkage, 10%
towards the scaled identity by default), "semicovariance" (Semicovariance, the co-movement below a
zero return, Estrada, 2008), "exponential" (Exponentially Weighted Covariance, recent periods weigh
most, RiskMetrics), "denoised" (Denoised Covariance, the eigenvalues of the correlation matrix that
random returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (Spectral Denoised
Covariance, those eigenvalues set to zero), "denoised_shrink" (Targeted Shrinkage Covariance, the
noise correlations shrunk towards their diagonal, López de Prado, 2020), "gerber" (Gerber Covariance,
co-movements beyond half a standard deviation, Gerber et al., 2022), "detoned" (Detoned Covariance,
the correlation without its first principal components, López de Prado, 2020), "factor" (Factor
Model Covariance, the covariance a time series factor model implies, Connor, 1995),
"minimum_covariance_determinant" (Minimum Covariance Determinant, the reweighted covariance of the
half of the periods with the smallest covariance determinant, robust to outliers, Rousseeuw and Van
Driessen, 1999), "jlogo" (j-LoGo Covariance, the sparse inverse covariance on the TMFG planar graph
of the correlations, Barfuss et al., 2016), "geodesic" (Geodesic Shrinkage, 10% towards the scaled
identity along the geodesic of the positive definite matrices by default, Bhatia, 2007),
"regime_adjusted_ew" (Regime Adjusted Exponentially Weighted Covariance, a half-life of 40 periods
by default, rescaled by the recent realized against predicted risk, Paleologo, 2025),
"denoised_detoned" (Denoised and Detoned Covariance, the denoised correlation with its first
principal components removed, López de Prado, 2020), "nercome" (Nonparametric Eigenvalue-Regularized
Covariance Matrix Estimator, eigenvectors from one part of the periods and the variances along them
from the other, Lam, 2016), "ccc_garch" (Constant Conditional Correlation GARCH Covariance, the
next-period covariance of GARCH volatilities with constant correlations, Bollerslev, 1990), "mm"
(MM-Estimator, robust, Maronna et al., 2019), "rocke" (Rocke S-Estimator, robust, Maronna et al.,
2019). Defaults to "sample".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>span (int, optional):</u> The span in periods of the exponentially weighted estimate. Defaults to 180.
- <u>shrinkage (float, optional):</u> The fixed intensity δ of the fixed and geodesic shrinkage, between 0 and 1.
Defaults to 0.1 (PyPortfolioOpt defaults to 0.2 for the fixed shrinkage).
- <u>gerber_threshold (float, optional):</u> The threshold of the Gerber estimate in standard deviations, between
0 and 1. Defaults to 0.5.
- <u>gerber_statistic (int, optional):</u> The Gerber statistic. Options are: 0 (the original statistic), 1 (the
positive semidefinite variant), 2 (the matrix form). Defaults to 1.
- <u>denoise_alpha (float, optional):</u> The share α of the noise correlations the targeted shrinkage keeps,
between 0 and 1. Defaults to 0.
- <u>components (int, optional):</u> The number of principal components the detoned estimates remove. Defaults to
1.
- <u>factor_selection (str, optional):</u> How the factor estimate takes the loadings. Options are: "ols" (every
factor), "forward" (stepwise by the p-values, 0.05), "backward" (stepwise by the p-values, 0.05),
"pcr" (principal components regression keeping 95% of the variance). Defaults to "ols".
- <u>factors (pd.DataFrame &#124; None, optional):</u> The factor returns of the factor estimate, one column per
factor, at the frequency of the period. Defaults to None, the Fama and French five factors of the
region.
- <u>region (str, optional):</u> The region of the Fama and French factors. Options are: "United States",
"Developed", "Developed ex US", "Europe", "Japan", "Asia Pacific ex Japan", "North America".
Defaults to "United States".
- <u>half_life (float, optional):</u> The half-life in periods of the exponential weights of the regime adjusted
estimate. Defaults to 40, skfolio's default as well.
- <u>seed (int &#124; None, optional):</u> The seed of the random subsets of the Minimum Covariance Determinant, which
also starts the MM and Rocke estimators, and of the random splits of NERCOME (numpy's default
generator), so the same returns give the same estimate. Defaults to 0.
- <u>correlation (bool, optional):</u> Whether to return the correlation matrix of
the estimate instead. Defaults to False.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The annualized covariance matrix (the covariance per period
times the number of periods in a year), or the correlation matrix, from the
periods in which every asset has a return.

**Notes:**

- The three Ledoit-Wolf estimators and the Oracle Approximating Shrinkage shrink the sample covariance divided by
T, as in their papers; the fixed and geodesic shrinkage start from the one with $$n - 1$$ in the denominator.
- The variance of the noise of the denoised estimates is the one whose Marčenko-Pastur density is closest to
a Gaussian kernel density of the eigenvalues (bandwidth 0.01) at 1,000 points between the edges, found
for a variance between 0.00001 and 0.99999 from 0.5 (López de Prado, 2020, section 2.4).
- The factor estimate takes its loadings from OLS on every factor, a stepwise selection or a principal
components regression (see `get_factor_loadings`), on the periods both the assets and the factors have.
- The Minimum Covariance Determinant finds its periods with the C-steps of FAST-MCD from random subsets
drawn with the seed.
- NERCOME chooses the size of the first part from 2√T, 0.2T, 0.4T, 0.6T, 0.8T, T - 2.5√T and T - 1.5√T
by the smallest squared Frobenius distance between the average estimate and the second parts' sample
covariances (Lam, 2016, section 4), and draws its splits with the seed.
- The Gerber thresholds and D use standard deviations with $$n - 1$$ in the denominator, where skfolio
and Riskfolio-Lib divide by n; their result equals this one with the threshold
multiplied by √(T / (T - 1)) and the covariance by T / (T - 1).
- The fixed shrinkage shrinks the sample covariance with $$n - 1$$ in the denominator (as PyPortfolioOpt);
skfolio, scikit-learn and Riskfolio-Lib shrink the one divided by T.
- The Minimum Covariance Determinant divides by the number of periods kept (with n in the denominator),
as in scikit-learn, since the consistency factors assume it. Its random subsets
differ from scikit-learn's, so the two can end in different local minima of the
determinant, a few percent apart on small samples. PyPortfolioOpt's
`min_cov_determinant` returns the raw estimate (scikit-learn's `fast_mcd`), without
the consistency factor and the reweighting.
- The regime adjusted estimate takes the returns around zero, as skfolio does by
default, and uses the whole history, where the exponential estimate takes a span of
180 periods.
- NERCOME estimates the covariance itself, as Lam (2016) does; RiskLabAI's
`nercome_denoised_covariance` splits at 2T / 3 and estimates the correlation of the
standardized returns, so its variances are the sample ones.
- CCC-GARCH fits every GARCH(1, 1) by Gaussian likelihood from the arch package's
backcast (see `get_garch`); PortfolioAnalytics' CCCgarch.MM uses fGarch and a
constant volatility for an asset whose α is below 0.01. A GARCH fit takes a few
seconds per asset on daily returns.
- The MM and Rocke estimators start from the minimum covariance determinant (with the
seed) and from the sample covariance and keep the smaller S scale; RobStatTM's
covRobMM and covRobRocke, which PortfolioAnalytics calls, start from the
kurtosis-based estimate of Peña and Prieto (2007), so on small samples the two can end
in different local minima. Rocke's estimator suits ten or more assets; with fewer, γ =
1 and its weights are low for many ordinary periods, so the MM-estimator is the more
efficient there (Maronna et al., 2019).
- The parameters of every estimator can be set, and the estimate can be shown as a correlation matrix.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_covariance_estimate(method="gerber")
```

Which returns:

|      |   AAPL |   MSFT |    JNJ |    XOM |
|:-----|-------:|-------:|-------:|-------:|
| AAPL | 0.0776 | 0.0288 | 0.0044 | 0.0054 |
| MSFT | 0.0288 | 0.0661 | 0.0021 | 0.0015 |
| JNJ  | 0.0044 | 0.0021 | 0.028  | 0.0041 |
| XOM  | 0.0054 | 0.0015 | 0.0041 | 0.073  |

---

## get_random_matrix_statistics
Fit the Marčenko-Pastur distribution to the eigenvalues of the correlation matrix of the assets, to see how much of it random returns alone could produce.

Random matrix theory tells how much structure a correlation matrix would show if the returns were unrelated. The eigenvalues of the correlation matrix of T periods of N unrelated returns fall between the lower and the upper edge of the Marčenko-Pastur distribution. An eigenvalue above the upper edge is signal (the market, sectors, styles), the ones below it are indistinguishable from noise and are what the denoised covariance estimators average, remove or shrink (López de Prado, 2020, chapter 2).

The formula for the Marčenko-Pastur fit is as follows:

$$
f(\lambda) = \frac{q}{2 \cdot \pi \cdot \sigma^{2} \cdot \lambda} \cdot \sqrt{(\lambda^{+} - \lambda) \cdot (\lambda - \lambda^{-})}
$$

$$
\lambda^{+} = \sigma^{2} \cdot \left(1 + \sqrt{\frac{1}{q}}\right)^{2}
$$

$$
\lambda^{-} = \sigma^{2} \cdot \left(1 - \sqrt{\frac{1}{q}}\right)^{2}
$$

$$
\text{Fit Error} = \sum_{j=1}^{1000} (f(x_{j}) - k(x_{j}))^{2}
$$

Where $$q = \frac{T}{N}$$, $$x_{j}$$ are the 1,000 points between $$\lambda^{-}$$ and $$\lambda^{+}$$ and k is a Gaussian kernel density of the eigenvalues. The density holds between the edges $$\lambda^{-}$$ and $$\lambda^{+}$$. The noise variance $$\sigma^{2}$$ minimizes the Fit Error (López de Prado, 2020, section 2.4), and the signal eigenvalues are those above $$\lambda^{+}$$.

Read the Upper Edge as the largest eigenvalue that unrelated returns would reach for this number of periods and assets, and count the Signal Eigenvalues as the factors that stand clearly above it. The Signal Share is the part of the total variance those factors carry, so a high share with few signal eigenvalues means a handful of common factors drives the correlation. The fit is a rough guide with a handful of assets, where too few eigenvalues pin the density down, so the count only means much for a larger universe.

**Also known as:** Marchenko-Pastur fit, Marcenko-Pastur fit.

**References:**

- paper | Marčenko, V. A. and Pastur, L. A. (1967). "Distribution of Eigenvalues for Some Sets of Random Matrices." Mathematics of the USSR-Sbornik, 1(4), 457-483.
- paper | Laloux, L., Cizeau, P., Potters, M. and Bouchaud, J.-P. (2000). "Random Matrix Theory and Financial Correlations." International Journal of Theoretical and Applied Finance, 3(3), 391-397.
- paper | López de Prado, M. (2020). "Machine Learning for Asset Managers." Cambridge University Press, chapter 2.
- library | Shares similar logic as RiskLabAI's [find_max_eval](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/data/denoise/denoising.py#L138){:target="_blank"}
- library | Shares similar logic as RiskLabAI's [marcenko_pastur_pdf](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/data/denoise/denoising.py#L26){:target="_blank"}

**Args:**

- <u>output (str, optional):</u> Options are: "summary" (one row: the Periods, Assets, Noise Variance σ², Lower
Edge λ-, Upper Edge λ+, Largest Eigenvalue, the number of Signal Eigenvalues and their Signal Share
of the trace N), "eigenvalues" (every eigenvalue from the largest, its Explained Variance λ / N and
whether it is Signal). Defaults to "summary".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The summary of the fit or the table of eigenvalues, from the
periods in which every asset has a return.

**Notes:**

- The fit is the one the denoised covariance estimators use. RiskLabAI's `find_max_eval`
fits the same density with scikit-learn's KernelDensity at as many points as there are
eigenvalues rather than the book's 1,000, which moves σ² by a few percent for 30
assets. With few assets the eigenvalues are too few to pin the density down, so σ² is
a rough guide there; the distribution describes many assets.
- The kernel density uses a bandwidth of 0.01, and the noise variance is searched from 0.5 between 0.00001
and 0.99999.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM", "JPM", "PG", "KO", "NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_random_matrix_statistics(output="eigenvalues")
```

Which returns:

|              |   Eigenvalue |   Explained Variance | Signal   |
|:-------------|-------------:|---------------------:|:---------|
| Eigenvalue 1 |       2.8514 |               0.3564 | True     |
| Eigenvalue 2 |       1.7917 |               0.224  | True     |
| Eigenvalue 3 |       1.0929 |               0.1366 | False    |
| Eigenvalue 4 |       0.6159 |               0.077  | False    |
| Eigenvalue 5 |       0.5604 |               0.0701 | False    |
| Eigenvalue 6 |       0.4081 |               0.051  | False    |
| Eigenvalue 7 |       0.3617 |               0.0452 | False    |
| Eigenvalue 8 |       0.3178 |               0.0397 | False    |

---

## get_codependence_matrix
Calculate how much every pair of assets moves together.

Codependence measures how much two assets move together. Hierarchical portfolio construction (HRP, HERC, NCO) groups the assets by their codependence and spreads the capital across the groups, so the codependence decides which assets end up together. The Pearson correlation captures only linear co-movement on average; the other codependences capture co-movement in ranks, in large moves only, in any form of dependence or in crashes. Each comes with a distance, zero for assets that move as one, that the clustering works on (Mantegna, 1999).

The Pearson Correlation is the linear correlation of two assets from the covariance estimate, so a shrinkage or denoised covariance estimator also shapes the clusters.

The formula for the Pearson Correlation and its distance $$d_{i,j}$$ (Mantegna, 1999) is as follows:

$$
\rho_{i,j} = \frac{\Sigma_{i,j}}{\sqrt{\Sigma_{i,i} \cdot \Sigma_{j,j}}}
$$

$$
d_{i,j} = \sqrt{\frac{1 - \rho_{i,j}}{2}}
$$

Where Sigma is the covariance estimate. The distance runs from 0 for perfectly correlated assets to 1 for perfectly opposite ones and is a metric, so it suits hierarchical clustering. A few extreme periods can drive it, and it misses co-movement that is not linear.

The Spearman Rank Correlation is the Pearson correlation of the ranks of the returns (Spearman, 1904): it captures any co-movement in which one asset rises when the other does, linear or not, and the size of an extreme return does not matter beyond its rank.

The formula for the Spearman Rank Correlation is the correlation of the ranks $$R_{i,t}$$ of the returns of the two assets over the T periods, which without ties equals the form with the differences of the ranks; the distance $$d_{i,j}$$ is the correlation distance:

$$
\rho_{i,j} = \operatorname{corr}\left(R_{i}, R_{j}\right)
$$

$$
\rho_{i,j} = 1 - \frac{6 \cdot \sum_{t=1}^{T} (R_{i,t} - R_{j,t})^{2}}{T \cdot \left(T^{2} - 1\right)}
$$

$$
d_{i,j} = \sqrt{\frac{1 - \rho_{i,j}}{2}}
$$

It lies between -1 and 1 like the Pearson Correlation, and the two differ most when a few large returns dominate the latter.

The Kendall Rank Correlation counts the pairs of periods in which two assets move in the same order (concordant) against those in which they move in opposite orders (discordant), the tau-b of Kendall (1938), corrected for ties.

The formula for the Kendall Rank Correlation starts from the number $$n_{0}$$ of pairs of the T periods, with $$n_{c}$$ the concordant and $$n_{d}$$ the discordant pairs and $$n_{1}$$ and $$n_{2}$$ the pairs tied in the first and second asset; the distance $$d_{i,j}$$ is the correlation distance:

$$
n_{0} = \frac{T \cdot (T - 1)}{2}
$$

$$
\tau_{i,j} = \frac{n_{c} - n_{d}}{\sqrt{(n_{0} - n_{1}) \cdot (n_{0} - n_{2})}}
$$

$$
d_{i,j} = \sqrt{\frac{1 - \tau_{i,j}}{2}}
$$

It reads as the probability of concordance minus that of discordance, so it tends to lie closer to zero than the Spearman Rank Correlation for the same returns, and an outlier changes it less than it changes the Pearson Correlation.

The Gerber Statistic counts only the periods in which returns move beyond a threshold, as concordant when both move in the same direction and discordant when they move in opposite ones (Gerber, Markowitz, Ernst, Miao, Javid and Sargen, 2022). Small moves, which are mostly noise, do not count, and neither does the size of large ones.

The formula for the Gerber Statistic starts from the indicators $$U_{t,i}$$ of an up move, a return of at least c times the standard deviation $$s_{i}$$ of asset i (with $$n - 1$$ in the denominator), and $$D_{t,i}$$ of a down move, at most -c times it, with c the threshold, and counts per pair the concordant moves $$n_{c}$$, the discordant moves $$n_{d}$$ and the periods $$n_{n}$$ in which neither moved:

$$
n_{c} = \sum_{t=1}^{T} (U_{t,i} \cdot U_{t,j} + D_{t,i} \cdot D_{t,j})
$$

$$
n_{d} = \sum_{t=1}^{T} (U_{t,i} \cdot D_{t,j} + D_{t,i} \cdot U_{t,j})
$$

$$
n_{n} = \sum_{t=1}^{T} (1 - U_{t,i} - D_{t,i}) \cdot (1 - U_{t,j} - D_{t,j})
$$

The statistic $$g_{i,j}$$ takes the concordant minus the discordant moves over the periods in which at least one of the two moved (the default statistic), over those in which both moved (the original statistic), or, with $$H_{i,j} = n_{c} - n_{d}$$, over the square root of its diagonal (the matrix form); the distance $$d_{i,j}$$ is the correlation distance:

$$
g_{i,j} = \frac{n_{c} - n_{d}}{T - n_{n}}
$$

$$
g_{i,j} = \frac{n_{c} - n_{d}}{n_{c} + n_{d}}
$$

$$
g_{i,j} = \frac{H_{i,j}}{\sqrt{H_{i,i} \cdot H_{j,j}}}
$$

$$
d_{i,j} = \sqrt{\frac{1 - g_{i,j}}{2}}
$$

A high statistic means the assets make their large moves together; it is robust to outliers and ignores the noise of quiet periods.

The Detoned Correlation is the correlation matrix without its first principal components, the market, rescaled to a unit diagonal (López de Prado, 2020). The market component makes all assets look alike; without it, the clusters of assets that move together for other reasons stand out.

The formula for the Detoned Correlation starts from the eigenvalues $$\lambda_{k}$$ and eigenvectors $$v_{k}$$ of the sample correlation matrix C (with $$n - 1$$ in the denominator), largest first, removes the first m of them and rescales the result G to a unit diagonal; the distance $$d_{i,j}$$ is the correlation distance:

$$
G = C - \sum_{k=1}^{m} \lambda_{k} \cdot v_{k} \cdot v'_{k}
$$

$$
\rho_{i,j} = \frac{G_{i,j}}{\sqrt{G_{i,i} \cdot G_{j,j}}}
$$

$$
d_{i,j} = \sqrt{\frac{1 - \rho_{i,j}}{2}}
$$

Assets with a high detoned correlation share something beyond the market, such as an industry or a style; many detoned correlations are negative, as the market no longer lifts them all.

The Distance Correlation measures how much two assets depend on each other, linearly or not: it is zero only when their returns are independent (Székely, Rizzo and Bakirov, 2007), so it also captures the co-movement the Pearson Correlation misses.

The formula for the Distance Correlation starts from the doubly centred distances $$A_{s,t}$$ between the returns of one asset in the periods s and t, the distances $$a_{s,t} = \left\lvert x_{s} - x_{t}\right\rvert$$ minus their row and column averages plus their overall average, and $$B_{s,t}$$ for the other asset:

$$
V_{x,y} = \frac{\sum_{s=1}^{T} \sum_{t=1}^{T} A_{s,t} \cdot B_{s,t}}{T^{2}}
$$

The distance correlation $$R_{x,y}$$ scales the squared distance covariance $$V_{x,y}$$ by those of each asset with itself, and the distance $$d_{x,y}$$ follows from it:

$$
R_{x,y} = \sqrt{\frac{V_{x,y}}{\sqrt{V_{x,x} \cdot V_{y,y}}}}
$$

$$
d_{x,y} = \sqrt{1 - R_{x,y}}
$$

It lies between 0 and 1 and does not show the direction of the dependence: assets that move against each other also count as dependent.

The Mutual Information measures how much knowing the return of one asset tells about the return of the other, from histograms of their returns, linear or not; its distance is the variation of information, the information the two do not share (Meilă, 2007; López de Prado, 2020).

The formula for the Mutual Information starts from the entropy H of each asset and the mutual information I of a pair, with $$p_{a,b}$$ the share of the periods in bin a of X and bin b of Y of the joint histogram of A by B bins and $$p_{a}$$, $$p_{b}$$ its margins:

$$
H(X) = -\sum_{a=1}^{A} p_{a} \cdot \ln\left(p_{a}\right)
$$

$$
I(X, Y) = \sum_{a=1}^{A} \sum_{b=1}^{B} p_{a,b} \cdot \ln\left(\frac{p_{a,b}}{p_{a} \cdot p_{b}}\right)
$$

The codependence normalizes the mutual information by the smaller entropy, and the distance d is the variation of information over the joint entropy $$H(X, Y)$$:

$$
\text{Normalized I}(X, Y) = \frac{I(X, Y)}{\min\left(H(X), H(Y)\right)}
$$

$$
H(X, Y) = H(X) + H(Y) - I(X, Y)
$$

$$
d = \frac{H(X) + H(Y) - 2 \cdot I(X, Y)}{H(X, Y)}
$$

The normalized mutual information lies between 0 (independent) and 1, and the distance between 0 (identical) and 1 (independent). It depends on the number of bins, and with few periods per bin it overstates the dependence.

The Lower Tail Dependence measures how often two assets fall into their lowest returns together: the share of the periods in which one asset fell into its lowest $$\alpha$$ share of returns in which the other did too (Embrechts, McNeil and Straumann, 2002). It shows whether assets crash together, which the correlation, an average over all periods, does not.

The formula for the Lower Tail Dependence starts from the indicators $$L_{i,t}$$ of a return of asset i at or below its alpha quantile in period t, with $$\alpha$$ the tail probability, and takes the share of the tail periods of asset i in which asset j is in its tail too, with the distance $$d_{i,j}$$ its negative logarithm:

$$
\lambda_{i,j} = \frac{\sum_{t=1}^{T} L_{i,t} \cdot L_{j,t}}{\sum_{t=1}^{T} L_{i,t}}
$$

$$
d_{i,j} = -\ln\left(\lambda_{i,j}\right)
$$

A value of 1 means the two always crash together, 0 that they never share a tail period; with a tail of a few periods the estimate moves in large steps.

The Absolute Angular Codependence treats a negative correlation as just as close as a positive one of the same size: the absolute value of the Pearson correlation of the covariance estimate (López de Prado, 2020, chapter 3).

The formula for the Absolute Angular Codependence and its distance $$d_{i,j}$$ is as follows:

$$
c_{i,j} = \left\lvert \rho_{i,j}\right\rvert
$$

$$
d_{i,j} = \sqrt{1 - \left\lvert \rho_{i,j}\right\rvert}
$$

Where $$\rho_{i,j}$$ is the Pearson correlation of the covariance estimate. Assets that move strongly against each other end up close together, as hedges of one another, so a cluster can hold both sides of a hedge.

A pair that is close in this distance but far apart in the Pearson Correlation is a pair that moves against each other, since the distance ignores the sign. The distance is zero only where the absolute correlation is one, so it measures how strongly two assets are linked regardless of direction and does not say which way they move.

The Squared Angular Codependence is the squared Pearson correlation of the covariance estimate, the share of the variance of one asset that the other explains, the same construction as the Absolute Angular Codependence on the squared correlation (López de Prado, 2020, chapter 3).

The formula for the Squared Angular Codependence and its distance $$d_{i,j}$$ is as follows:

$$
c_{i,j} = \rho_{i,j}^{2}
$$

$$
d_{i,j} = \sqrt{1 - \rho_{i,j}^{2}}
$$

Where $$\rho_{i,j}$$ is the Pearson correlation of the covariance estimate. Like the Absolute Angular Codependence it puts strongly negatively correlated assets close together, and it pushes weakly correlated assets further apart.

A higher Squared Angular Codependence means one asset explains more of the other's variance, so the pair sits closer together. The sign is lost, so a hedge and a near copy look alike; compare with the Pearson Correlation to tell which it is.

The Generic Non-Parametric Representation Codependence (GNPR) combines how two assets move together, from the ranks of their returns, with how much their return distributions differ (Marti, Andler, Nielsen and Donnat, 2016). Two assets are close when they move together and their returns are distributed alike.

The formula for the Generic Non-Parametric Representation Codependence starts from the rank distance $$d_{1}^{2}$$ of the ranks $$R_{i,t}$$ of the returns over the T periods, equal to $$\frac{1 - \rho_{S}}{2}$$ with $$\rho_{S}$$ the Spearman correlation when there are no ties, and the squared Hellinger distance $$d_{0}^{2}$$ between the histograms $$g_{i,b}$$ of the returns of the two assets over their bins b:

$$
d_{1}^{2} = \frac{3 \cdot \sum_{t=1}^{T} (R_{i,t} - R_{j,t})^{2}}{T \cdot \left(T^{2} - 1\right)}
$$

$$
d_{0}^{2} = \frac{\sum_{b=1}^{B} \left(\sqrt{g_{i,b}} - \sqrt{g_{j,b}}\right)^{2}}{2}
$$

The squared distance $$d^{2}$$ weighs the two with $$\theta$$, and the codependence $$c_{i,j}$$ is one minus it:

$$
d^{2} = \theta \cdot d_{1}^{2} + (1 - \theta) \cdot d_{0}^{2}
$$

$$
c_{i,j} = 1 - d^{2}
$$

A theta of 1 compares only how the assets move together, 0 only how their returns are distributed. Two assets with the same ranks but a different volatility are close at $$\theta = 1$$ and apart at $$\theta = 0$$.

A pair with a moderate correlation gets a smaller codependence here than under the absolute version, because squaring a number between zero and one makes it smaller, so this matrix keeps only the strong relations close. Read the distance together with the Pearson Correlation to see the sign this measure drops: a close pair here with a strongly negative Pearson Correlation is a hedge.

**Also known as:**

- Pearson Correlation: Pearson's r, linear correlation
- Spearman Rank Correlation: Spearman's rho, rank correlation
- Kendall Rank Correlation: Kendall's tau, tau-b
- Gerber Statistic: Gerber correlation, Gerber co-movement
- Detoned Correlation: market-removed correlation
- Distance Correlation: dCor, Brownian correlation
- Mutual Information: normalized mutual information
- Lower Tail Dependence: tail dependence matrix, lower tail dependence coefficient
- Absolute Angular Codependence: absolute angular distance
- Squared Angular Codependence: squared angular distance
- Generic Non-Parametric Representation Codependence: GNPR, copula distance

**References:**

- paper | Pearson Correlation: Mantegna, R. N. (1999). "Hierarchical Structure in Financial Markets." The European Physical Journal B, 11(1), 193-197.
- paper | Spearman Rank Correlation: Spearman, C. (1904). "The Proof and Measurement of Association between Two Things." The American Journal of Psychology, 15(1), 72-101.
- paper | Kendall Rank Correlation: Kendall, M. G. (1938). "A New Measure of Rank Correlation." Biometrika, 30(1-2), 81-93.
- paper | Gerber Statistic: Gerber, S., Markowitz, H. M., Ernst, P. A., Miao, Y., Javid, B. and Sargen, P. (2022). "The Gerber Statistic: A Robust Co-Movement Measure for Portfolio Optimization." The Journal of Portfolio Management, 48(3), 87-102.
- paper | Distance Correlation: Székely, G. J., Rizzo, M. L. and Bakirov, N. K. (2007). "Measuring and Testing Dependence by Correlation of Distances." The Annals of Statistics, 35(6), 2769-2794.
- paper | Mutual Information: Meilă, M. (2007). "Comparing Clusterings - An Information Based Distance." Journal of Multivariate Analysis, 98(5), 873-895.
- paper | Mutual Information: Hacine-Gharbi, A. and Ravier, P. (2018). "A Binning Formula of Bi-histogram for Joint Entropy Estimation Using Mean Square Error Minimization." Pattern Recognition Letters, 101, 21-28.
- paper | Lower Tail Dependence: Embrechts, P., McNeil, A. and Straumann, D. (2002). "Correlation and Dependence in Risk Management: Properties and Pitfalls." In Risk Management: Value at Risk and Beyond, Cambridge University Press, 176-223.
- paper | Generic Non-Parametric Representation Codependence: Marti, G., Andler, S., Nielsen, F. and Donnat, P. (2016). "Clustering Financial Time Series: How Long Is Enough?" Proceedings of the Twenty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-16), 2583-2589.
- paper | Detoned Correlation, Mutual Information, Absolute Angular Codependence, Squared Angular Codependence: López de Prado, M. (2020). "Machine Learning for Asset Managers." Cambridge University Press, chapters 2 and 3.
- library | Referenced against skfolio's [DistanceCorrelation](https://skfolio.org/generated/skfolio.distance.DistanceCorrelation.html){:target="_blank"} (Distance Correlation)
- library | Referenced against skfolio's [MutualInformation](https://skfolio.org/generated/skfolio.distance.MutualInformation.html){:target="_blank"} (Mutual Information)
- library | Referenced against Riskfolio-Lib's [mutual_info_matrix](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#AuxFunctions.mutual_info_matrix){:target="_blank"} (Mutual Information, Hacine-Gharbi bins)
- library | Referenced against Riskfolio-Lib's [ltdi_matrix](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#AuxFunctions.ltdi_matrix){:target="_blank"} (Lower Tail Dependence)
- library | Shares similar logic as Riskfolio-Lib's [codep_dist](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#AuxFunctions.codep_dist){:target="_blank"}
- library | Shares similar logic as skfolio's [CovarianceDistance](https://skfolio.org/generated/skfolio.distance.CovarianceDistance.html){:target="_blank"} (Pearson Correlation)
- library | Shares similar logic as skfolio's [DistanceCorrelation](https://skfolio.org/generated/skfolio.distance.DistanceCorrelation.html){:target="_blank"} (Distance Correlation)
- library | Shares similar logic as skfolio's [MutualInformation](https://skfolio.org/generated/skfolio.distance.MutualInformation.html){:target="_blank"} (Mutual Information)
- library | Shares similar logic as Riskfolio-Lib's [dcorr_matrix](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#AuxFunctions.dcorr_matrix){:target="_blank"} (Distance Correlation)
- library | Shares similar logic as Riskfolio-Lib's [var_info_matrix](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/auxiliary.html#AuxFunctions.var_info_matrix){:target="_blank"} (Mutual Information)

**Args:**

- <u>method (str, optional):</u> The codependence. Options are: "pearson" (Pearson Correlation), "spearman"
(Spearman Rank Correlation), "kendall" (Kendall Rank Correlation), "gerber" (Gerber Statistic),
"detoned" (Detoned Correlation), "distance" (Distance Correlation), "mutual_information" (Mutual
Information), "lower_tail" (Lower Tail Dependence), "absolute_angular" (Absolute Angular
Codependence), "squared_angular" (Squared Angular Codependence), "gnpr" (Generic Non-Parametric
Representation Codependence). Defaults to "pearson".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The covariance estimator whose correlation the Pearson codependence is (see
get_covariance_estimate). Options are: "sample" (sample covariance), "ledoit_wolf" (Ledoit-Wolf),
"ledoit_wolf_constant_correlation" (Ledoit-Wolf constant correlation), "ledoit_wolf_single_factor"
(Ledoit-Wolf single factor), "oas" (Oracle Approximating Shrinkage), "shrunk" (fixed shrinkage),
"semicovariance" (semicovariance), "exponential" (exponentially weighted), "denoised" (denoised,
constant residual eigenvalue), "denoised_spectral" (denoised, spectral), "denoised_shrink"
(denoised, targeted shrinkage), "gerber" (Gerber), "factor" (factor model),
"minimum_covariance_determinant" (Minimum Covariance Determinant), "jlogo" (j-LoGo), "geodesic"
(geodesic shrinkage), "regime_adjusted_ew" (regime adjusted exponentially weighted), "nercome"
(NERCOME), "ccc_garch" (CCC-GARCH), "mm" (MM-estimator), "rocke" (Rocke's S-estimator). Defaults to
"sample".
- <u>distance (bool, optional):</u> Whether to return the distance matrix the
clustering works on instead. Defaults to False.
- <u>gerber_threshold (float, optional):</u> The threshold of the Gerber statistic in standard deviations.
Defaults to 0.5.
- <u>gerber_statistic (int, optional):</u> The Gerber statistic. Options are: 0 (the original statistic), 1 (the
positive semidefinite variant), 2 (the matrix form). Defaults to 1.
- <u>components (int, optional):</u> The number of principal components the detoned correlation removes. Defaults
to 1.
- <u>bins (str &#124; int, optional):</u> The number of histogram bins of the mutual information, or the rule per
pair. Options are: "freedman" (Freedman and Diaconis, skfolio's default), "hacine_gharbi"
(Hacine-Gharbi, López de Prado's choice), or an integer. Defaults to "freedman".
- <u>alpha (float, optional):</u> The share of the lowest returns that forms the tail of the lower tail
dependence. Defaults to 0.05.
- <u>gnpr_theta (float, optional):</u> The weight θ of the co-movement in the GNPR distance, between 0 and 1.
Defaults to 0.5.
- <u>gnpr_bandwidth (float, optional):</u> The width of the histogram bins of the GNPR distance, in returns per
period. Defaults to 0.01.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The codependence (or distance) matrix of the assets, from the
periods in which every asset has a return.

**Notes:**

- The distance correlation builds a matrix of T × T distances per asset, so it
takes longer on many daily periods.
- Riskfolio-Lib's mutual information defaults to Knuth's bins, skfolio's to
Freedman-Diaconis; with the same bins, both equal this one.
- The absolute and squared angular distances take the whole of 1 - &#124;ρ&#124; and 1 - ρ²;
half of them, as the correlation distance takes of 1 - ρ, gives a distance √2 times
smaller with the same clusters.
- The codependence is the one the hierarchical optimizers and `get_asset_clusters` take, or the distance they
cluster on.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_codependence_matrix(method="distance")
```

Which returns:

|      |   AAPL |   MSFT |    JNJ |    XOM |
|:-----|-------:|-------:|-------:|-------:|
| AAPL | 1      | 0.5974 | 0.1659 | 0.1473 |
| MSFT | 0.5974 | 1      | 0.1173 | 0.0876 |
| JNJ  | 0.1659 | 0.1173 | 1      | 0.1513 |
| XOM  | 0.1473 | 0.0876 | 0.1513 | 1      |

---

## get_asset_clusters
Group the assets into clusters of assets that move together, the clusters that HERC and NCO allocate across.

Clustering groups the assets by how much they move together, on the distance of a codependence, so that a portfolio, such as one of Hierarchical Equal Risk Contribution (HERC) or Nested Clustered Optimization (NCO), can spread its risk across groups rather than across individual assets that partly duplicate each other. The methods differ in whether they need a number of clusters and in the shape of the groups they find.

The Hierarchical Clustering method builds a tree of the assets by merging, step by step, the two closest groups under the chosen linkage, and cuts it into a number of clusters. Without a number, the cut is at the sharpest bend of the within-cluster dispersion, the two-order difference of the gap statistic (Yue, Wang and Wei, 2008), or at the highest standardized silhouette (López de Prado, 2020).

The formula for the Hierarchical Clustering choice of the number of clusters starts from the pooled within-cluster dispersion $$W_{k}$$ of the cut into k clusters (Tibshirani, Walther and Hastie, 2001), with $$D_{r}$$ the sum of the squared distances between the $$n_{r}$$ assets of cluster r:

$$
W_{k} = \sum_{r=1}^{k} \frac{D_{r}}{2 \cdot n_{r}}
$$

The number of clusters K is the one after the sharpest bend of W:

$$
K = \operatorname*{arg\,max}\left(W_{k+2} + W_{k} - 2 \cdot W_{k+1}\right) + 1
$$

The tree shows at which distance groups merge, so a cluster that only joins the others high up is a distinct source of risk. Different linkages give different trees: Ward's method (Ward, 1963) favours compact groups of similar size, single linkage long chains.

The Fast Threshold Clustering Algorithm (FTCA) of Varadi (2013) is a greedy clustering on a codependence threshold that needs no number of clusters. Among the assets not yet clustered it takes the one with the highest average codependence H and the one with the lowest L. If H and L are codependent above the threshold, they form a cluster with every remaining asset whose average codependence with them is above it; otherwise H forms a cluster with the remaining assets above the threshold with H, and then L with those above it with L. This repeats until every asset belongs to a cluster.

The formula for the Fast Threshold Clustering Algorithm starts from the average codependence $$A_{i}$$ of every asset i with the n assets not yet clustered, with $$C_{i,j}$$ the codependence:

$$
A_{i} = \frac{\sum_{j=1}^{n} C_{i,j}}{n}
$$

When H and L are codependent above the threshold c, an asset a joins their cluster when its average codependence with the two exceeds c:

- $$\frac{C_{a,H} + C_{a,L}}{2} > c$$

A high threshold gives many small clusters, a low one a few large ones. It is fast and transparent, but greedy: an asset can end up in the cluster of the first anchor it passes rather than the one it fits best.

The Optimal Number of Clusters (ONC) algorithm of López de Prado and Lewis (2019) finds the number of clusters itself. Every asset is the point given by its row of the distance matrix; for every number of clusters from 2 to $$N - 1$$, k-means runs ten times from k-means++ starts, and the clustering with the highest quality is kept. The clusters of below-average quality are then clustered again on their own, and their new clusters kept when they raise the average quality (López de Prado, 2020, snippets 4.1 and 4.2).

The formula for the Optimal Number of Clusters starts from the silhouette $$S_{i}$$ of every asset, with $$a_{i}$$ its average distance to the assets of its own cluster and $$b_{i}$$ that to the assets of the nearest other cluster:

$$
S_{i} = \frac{b_{i} - a_{i}}{\max\left(a_{i}, b_{i}\right)}
$$

The quality q of a clustering is the mean of the silhouettes over their standard deviation:

$$
q = \frac{\operatorname{mean}\left(S\right)}{\operatorname{std}\left(S\right)}
$$

A silhouette close to 1 means an asset sits well inside its cluster, one below 0 that it lies closer to another cluster. It needs no tree and suits groups of uneven size.

**Also known as:**

- Hierarchical Clustering: agglomerative clustering, correlation clusters, dendrogram
- Fast Threshold Clustering Algorithm: FTCA, threshold clustering
- Optimal Number of Clusters: ONC

**References:**

- paper | Hierarchical Clustering: Ward, J. H. (1963). "Hierarchical Grouping to Optimize an Objective Function." Journal of the American Statistical Association, 58(301), 236-244.
- paper | Hierarchical Clustering: Yue, S., Wang, X. and Wei, M. (2008). "Application of Two-Order Difference to Gap Statistic." Transactions of Tianjin University, 14(3), 217-221.
- paper | Hierarchical Clustering: Tibshirani, R., Walther, G. and Hastie, T. (2001). "Estimating the Number of Clusters in a Data Set via the Gap Statistic." Journal of the Royal Statistical Society B, 63(2), 411-423.
- paper | Fast Threshold Clustering Algorithm: Varadi, D. (2013). "The Fast Threshold Clustering Algorithm (FTCA)." CSS Analytics.
- paper | Optimal Number of Clusters: López de Prado, M. and Lewis, M. J. (2019). "Detection of False Investment Strategies Using Unsupervised Learning Methods." Quantitative Finance, 19(9), 1555-1565.
- paper | Hierarchical Clustering, Optimal Number of Clusters: López de Prado, M. (2020). "Machine Learning for Asset Managers." Cambridge University Press.
- library | Referenced against skfolio's [HierarchicalClustering](https://skfolio.org/generated/skfolio.cluster.HierarchicalClustering.html){:target="_blank"} (Hierarchical Clustering)
- library | Referenced against ffn's [calc_ftca](https://github.com/pmorissette/ffn/blob/v1.4.1/ffn/core.py#L2297){:target="_blank"} (Fast Threshold Clustering Algorithm)
- library | Shares similar logic as RiskLabAI's [cluster_k_means_top](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/cluster/clustering.py#L194){:target="_blank"} (Optimal Number of Clusters, López de Prado, Machine Learning for Asset Managers, snippet 4.2)

**Args:**

- <u>method (str, optional):</u> The clustering. Options are: "hierarchical" (Hierarchical Clustering), "ftca"
(Fast Threshold Clustering Algorithm), "onc" (Optimal Number of Clusters). Defaults to "hierarchical".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>codependence (str, optional):</u> The codependence the assets are clustered on (see
get_codependence_matrix). Options are: "pearson" (the linear correlation of the
covariance matrix), "spearman" (the rank correlation of the returns, Spearman, 1904), "kendall" (the
rank correlation τ_b of the returns, Kendall, 1938), "gerber" (co-movements beyond half a standard
deviation, Gerber et al., 2022), "detoned" (the correlation without the market component, López de
Prado, 2020), "distance" (the distance correlation, Székely et al., 2007, through √(1 - dCor)),
"mutual_information" (through the variation of information, Meilă, 2007), "lower_tail" (how often
two assets fall into their lowest 5% of returns together, through -ln λ), "absolute_angular" (&#124;ρ&#124;
through √(1 - &#124;ρ&#124;), López de Prado, 2020), "squared_angular" (ρ² through √(1 - ρ²), López de Prado,
2020), "gnpr" (the rank co-movement and the difference between the return distributions, θ = 0.5,
Marti et al., 2016). Defaults to "pearson".
- <u>covariance (str, optional):</u> The covariance estimator whose correlation the Pearson codependence is.
Options are: "sample" (sample covariance), "ledoit_wolf" (Ledoit-Wolf),
"ledoit_wolf_constant_correlation" (Ledoit-Wolf constant correlation), "ledoit_wolf_single_factor"
(Ledoit-Wolf single factor), "oas" (Oracle Approximating Shrinkage), "shrunk" (fixed shrinkage),
"semicovariance" (semicovariance), "exponential" (exponentially weighted), "denoised" (denoised,
constant residual eigenvalue), "denoised_spectral" (denoised, spectral), "denoised_shrink"
(denoised, targeted shrinkage), "gerber" (Gerber), "factor" (factor model),
"minimum_covariance_determinant" (Minimum Covariance Determinant), "jlogo" (j-LoGo), "geodesic"
(geodesic shrinkage), "regime_adjusted_ew" (regime adjusted exponentially weighted), "nercome"
(NERCOME), "ccc_garch" (CCC-GARCH), "mm" (MM-estimator), "rocke" (Rocke's S-estimator). Defaults to
"sample".
- <u>linkage_method (str, optional):</u> The linkage of the hierarchical clustering. Options are: "single"
(single linkage), "complete" (complete linkage), "average" (average linkage), "ward" (Ward's
method), "dbht" (the Directed Bubble Hierarchical Tree of Song, Di Matteo and Aste, 2012, which
finds the number of clusters itself in the TMFG planar graph of the codependence). Defaults to
"ward".
- <u>clusters (int &#124; None, optional):</u> The number of clusters of the hierarchical clustering, or the most
clusters ONC tries. Defaults to None, chosen by the two-order difference of the gap statistic (by
the DBHT itself for its linkage; up to N - 1 for ONC).
- <u>cluster_criterion (str, optional):</u> How the hierarchical clustering chooses the number of clusters when
it is not given. Options are: "two_difference_gap" (the two-order difference of the gap statistic),
"standardized_silhouette" (the highest mean over standard deviation of the silhouette coefficients).
Defaults to "two_difference_gap".
- <u>threshold (float, optional):</u> The codependence above which FTCA puts assets in one cluster. Defaults to
0.5.
- <u>seed (int &#124; None, optional):</u> The seed of the k-means starts of ONC (numpy's default generator), so the
same returns give the same clusters. Defaults to 0.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Cluster of every asset, numbered from 1 (for FTCA in the
order the clusters are formed, for ONC in the order of their first asset).

**Notes:**

- ONC follows the comparisons of López de Prado (2020, snippet 4.2): it clusters
again when at least two clusters are below the average quality and keeps the new
clusters when their quality is the higher one. A cluster whose silhouettes are
all equal (one asset alone) has no quality and is left as it is. Across seeds the
clusters of well-separated groups agree; where groups overlap, a k-means start can
settle elsewhere, which the seed fixes.
- The codependence and its distance are those of `get_codependence_matrix`.
- skfolio's HierarchicalClustering picks the number of clusters from the sum of the average distances within
the clusters, so its default cut can differ from the Hierarchical Clustering here; with the same number of
clusters the clusters match.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_asset_clusters(method="ftca")
```

Which returns:

|      |   Cluster |
|:-----|----------:|
| AAPL |         1 |
| MSFT |         1 |
| JNJ  |         2 |
| XOM  |         3 |

---

## get_coskewness_matrix
Calculate the coskewness matrix M3 of the assets, the third co-moments of their returns: how the return of one asset moves with the joint variation of two others.

Coskewness extends skewness to several assets: it measures how the return of one asset moves with the joint variation of two others, for example whether an asset tends to fall when the others swing widely. The third moment of a portfolio follows from the matrix and the portfolio weights alone, so the matrix is the input of mean-variance-skewness optimizations and of the modified (Cornish-Fisher) VaR of a portfolio.

The formula for the coskewness matrix is as follows:

$$
m_{i,j,k} = \sum_{t=1}^{T} w_{t} \cdot (r_{t,i} - \mu_{i}) \cdot (r_{t,j} - \mu_{j}) \cdot (r_{t,k} - \mu_{k})
$$

$$
\text{Standardized m}_{i,j,k} = \frac{m_{i,j,k}}{\sigma_{i} \cdot \sigma_{j} \cdot \sigma_{k}}
$$

$$
\sigma_{i} = \sqrt{\sum_{t=1}^{T} w_{t} \cdot (r_{t,i} - \mu_{i})^{2}}
$$

$$
w_{t} = \frac{1}{T}
$$

$$
w_{t} = \frac{\lambda^{T - t}}{\sum_{s=1}^{T} \lambda^{T - s}}
$$

$$
\lambda = 1 - \frac{2}{\texttt{span} + 1}
$$

Where $$r_{t,i}$$ is the return of asset i in each of the T periods, $$\mu_{i}$$ its average return, $$w_{t}$$ the weight of period t and span the span of the exponential weights. The first weights are those of the sample, semi and CCC-GARCH estimators and the second those of the exponential one. The semi estimator counts only the deviations below the average and sets the others to zero. The CCC-GARCH estimator uses as returns the standardized residuals of the CCC-GARCH(1, 1) model, rescaled to unit variance and multiplied by each asset's volatility for the next period (Bollerslev, 1990), which gives the coskewness the model expects for the next period.

A positive entry means the products of the three deviations from the average are positive on balance, which happens in a period when none or two of the three assets are below their averages, and a negative entry means they are negative on balance. Each entry is a sum of such products, so a single large move can set the sign of an entry, which is why coskewness from a short history is unstable.

**Also known as:** third co-moment matrix, M3.

**References:**

- paper | Jondeau, E. and Rockinger, M. (2006). "Optimal Portfolio Allocation under Higher Moments." European Financial Management, 12(1), 29-55.
- paper | Martellini, L. and Ziemann, V. (2010). "Improved Estimates of Higher-Order Comoments and Implications for Portfolio Selection." The Review of Financial Studies, 23(4), 1467-1502.
- library | Shares similar logic as PerformanceAnalytics (R)'s [M3.MM](https://github.com/cran/PerformanceAnalytics/blob/2.1.0/R/MultivariateMoments.R#L34){:target="_blank"} (sample)
- library | Shares similar logic as PerformanceAnalytics (R)'s [M3.ewma](https://github.com/cran/PerformanceAnalytics/blob/2.1.0/R/MultivariateMoments.R#L1486){:target="_blank"} (exponential)
- library | Shares similar logic as PortfolioAnalytics (R)'s [CCCgarch.MM](https://github.com/cran/PortfolioAnalytics/blob/2.1.2/R/moment.functions.R#L22){:target="_blank"} (CCC-GARCH)

**Args:**

- <u>method (str, optional):</u> The estimator of the co-moments. Options are: "sample" (equal weights),
"exponential" (exponentially weighted), "semi" (lower semi co-moment), "ccc_garch" (CCC-GARCH
scenarios). Defaults to "sample".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>span (int, optional):</u> The span in periods of the exponential weights. Defaults to 180.
- <u>standardized_moments (bool, optional):</u> Whether to divide by the product of the
standard deviations, so the diagonal m_iii is the skewness of each asset
and the entries are comparable across frequencies. Defaults to True.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per asset i and one column per pair of assets (j, k), from
the periods in which every asset has a return, per period (not annualized).

**Notes:**

- The unstandardized sample matrix follows the same formula as PerformanceAnalytics'
M3.MM. Its M3.ewma (default λ = 0.97, a span of about 65.7) assumes returns with a
zero mean; the exponential estimate takes the deviations from the average return and
follows the same formula as M3.ewma on the demeaned returns.
- Unstandardized co-moments of daily returns are of the order of 1e-6, below the
default rounding of 4 decimals; a higher rounding shows them.
- The CCC-GARCH residuals are those of the CCC-GARCH covariance estimator of `get_covariance_estimate`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# The coskewness of each pair of assets with AAPL
toolkit.portfolio.get_coskewness_matrix().loc[:, "AAPL"]
```

Which returns:

|      |   AAPL |    MSFT |     JNJ |
|:-----|-------:|--------:|--------:|
| AAPL | 0.4539 |  0.3026 |  0.0257 |
| MSFT | 0.3026 |  0.198  | -0.0169 |
| JNJ  | 0.0257 | -0.0169 | -0.168  |

---

## get_cokurtosis_matrix
Calculate the cokurtosis matrix M4 of the assets, the fourth co-moments of their returns: how often assets have extreme returns at the same time.

Cokurtosis extends kurtosis to several assets: it measures how often assets have extreme returns at the same time, the joint fat tails that a covariance matrix does not show. The kurtosis of a portfolio with weights w is w'M4(w ⊗ w ⊗ w) / σ_p⁴, the input of kurtosis-aware optimizations and the modified (Cornish-Fisher) VaR of a portfolio.

The formula for the cokurtosis matrix is as follows:

$$
m_{i,j,k,l} = \sum_{t=1}^{T} w_{t} \cdot (r_{t,i} - \mu_{i}) \cdot (r_{t,j} - \mu_{j}) \cdot (r_{t,k} - \mu_{k}) \cdot (r_{t,l} - \mu_{l})
$$

$$
\text{Standardized m}_{i,j,k,l} = \frac{m_{i,j,k,l}}{\sigma_{i} \cdot \sigma_{j} \cdot \sigma_{k} \cdot \sigma_{l}}
$$

$$
\sigma_{i} = \sqrt{\sum_{t=1}^{T} w_{t} \cdot (r_{t,i} - \mu_{i})^{2}}
$$

$$
w_{t} = \frac{1}{T}
$$

$$
w_{t} = \frac{\lambda^{T - t}}{\sum_{s=1}^{T} \lambda^{T - s}}
$$

$$
\lambda = 1 - \frac{2}{\texttt{span} + 1}
$$

Where $$r_{t,i}$$ is the return of asset i in each of the T periods, $$\mu_{i}$$ its average return, $$w_{t}$$ the weight of period t and span the span of the exponential weights. The first weights are those of the sample, semi and CCC-GARCH estimators and the second those of the exponential one. The semi estimator puts $$\min\left(r_{t,i} - \mu_{i}, 0\right)$$ in place of every deviation, the lower semi cokurtosis. The CCC-GARCH estimator takes the standardized residuals of the CCC-GARCH(1, 1) model at the next-period volatilities as the returns, the next-period cokurtosis of the model.

With the default standardized moments, a diagonal entry is the kurtosis of one asset, which is 3 for a normal distribution, so a diagonal above 3 marks heavier tails than normal, and an off-diagonal entry is large when two assets have their extreme returns in the same periods. The fourth power gives the largest deviations most of the weight, so one extreme period can set an entry, and a short history is a poor guide to joint tails.

**Also known as:** fourth co-moment matrix, M4.

**References:**

- paper | Jondeau, E. and Rockinger, M. (2006). "Optimal Portfolio Allocation under Higher Moments." European Financial Management, 12(1), 29-55.
- paper | Cajas, D. (2022). "Convex Optimization of Portfolio Kurtosis." SSRN 4202967.
- library | Shares similar logic as PerformanceAnalytics (R)'s [M4.MM](https://github.com/cran/PerformanceAnalytics/blob/2.1.0/R/MultivariateMoments.R#L72){:target="_blank"} (sample)
- library | Shares similar logic as PerformanceAnalytics (R)'s [M4.ewma](https://github.com/cran/PerformanceAnalytics/blob/2.1.0/R/MultivariateMoments.R#L1543){:target="_blank"} (exponential)
- library | Shares similar logic as Riskfolio-Lib's [cokurt_matrix](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.cokurt_matrix){:target="_blank"} (sample and semi, as N² × N²)
- library | Shares similar logic as PortfolioAnalytics (R)'s [CCCgarch.MM](https://github.com/cran/PortfolioAnalytics/blob/2.1.2/R/moment.functions.R#L22){:target="_blank"} (CCC-GARCH)

**Args:**

- <u>method (str, optional):</u> The estimator of the co-moments. Options are: "sample" (equal weights),
"exponential" (exponentially weighted), "semi" (lower semi co-moment), "ccc_garch" (CCC-GARCH
scenarios). Defaults to "sample".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>span (int, optional):</u> The span in periods of the exponential weights. Defaults to 180.
- <u>standardized_moments (bool, optional):</u> Whether to divide by the product of the
standard deviations, so the diagonal m_iiii is the kurtosis of each asset
(3 for a normal distribution, not the excess). Defaults to True.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per asset i and one column per triple of assets
(j, k, l), N × N³, from the periods in which every asset has a return, per
period (not annualized).

**Notes:**

- The unstandardized sample matrix follows the same formula as PerformanceAnalytics'
M4.MM; Riskfolio-Lib's `cokurt_matrix` holds the sample and semi cokurtosis as an
N² × N² matrix. The exponential estimate follows the same formula as M4.ewma on the
demeaned returns.
- The CCC-GARCH residuals are those of the coskewness matrix and the CCC-GARCH covariance estimator.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# The cokurtosis of each pair of assets with AAPL twice
toolkit.portfolio.get_cokurtosis_matrix().loc[:, ("AAPL", "AAPL")]
```

Which returns:

|      |   AAPL |   MSFT |
|:-----|-------:|-------:|
| AAPL | 9.5182 | 6.0896 |
| MSFT | 6.0896 | 4.8517 |

---

## get_estimation_uncertainty
Calculate how uncertain the estimates of the expected returns and the covariance matrix are.

Expected returns and covariances are estimated from one short history, so they carry estimation error that an optimizer does not see. Estimating them again on many simulated histories of the same length shows how large that error is: the spread of those estimates gives a confidence interval for every expected return and covariance and a standard error for every expected return. These are the box uncertainty sets of robust (worst-case) mean-variance optimization.

The simulated histories come from one of the following:

- The stationary bootstrap of Politis and Romano (1994), blocks of a random length with a geometric distribution of the chosen mean block length, wrapping from the last period to the first.
- The circular block bootstrap: blocks of a fixed length that wrap around.
- The moving block bootstrap: blocks of a fixed length that start where a whole block fits (Künsch, 1989).
- The normal distribution: histories drawn from a multivariate normal distribution with the average returns and the sample covariance.

Block bootstraps keep the dependence between consecutive returns, such as volatility clustering, that drawing single periods would break.

A wide interval says the single history cannot pin the number down; it does not show that the estimate is biased, and a narrow one is no guarantee, because the spread only reflects variation inside this history. A regime change that the history does not contain is therefore invisible to the intervals, however precise they look.

**Also known as:** bootstrapped uncertainty set.

**References:**

- paper | Politis, D. N. and Romano, J. P. (1994). "The Stationary Bootstrap." Journal of the American Statistical Association, 89(428), 1303-1313.
- paper | Künsch, H. R. (1989). "The Jackknife and the Bootstrap for General Stationary Observations." The Annals of Statistics, 17(3), 1217-1241.
- paper | Tütüncü, R. H. and Koenig, M. (2004). "Robust Asset Allocation." Annals of Operations Research, 132, 157-187.
- library | Shares similar logic as Riskfolio-Lib's [bootstrapping](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.bootstrapping){:target="_blank"}
- library | Shares similar logic as Riskfolio-Lib's [normal_simulation](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.normal_simulation){:target="_blank"} (normal distribution)
- library | Shares similar logic as skfolio's [BootstrapMuUncertaintySet](https://skfolio.org/generated/skfolio.uncertainty_set.BootstrapMuUncertaintySet.html){:target="_blank"}

**Args:**

- <u>method (str, optional):</u> How the histories are simulated. Options are: "stationary" (stationary
bootstrap), "circular" (circular block bootstrap), "moving" (moving block bootstrap), "normal"
(multivariate normal draws). Defaults to "stationary".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>n_bootstrap (int, optional):</u> The number of simulated histories. Defaults to
1000 (as skfolio; Riskfolio-Lib draws 6000).
- <u>block_size (int, optional):</u> The (average) number of periods in a block.
Defaults to 3 (as Riskfolio-Lib's window).
- <u>confidence_level (float, optional):</u> The confidence level of the bounds, the
(1 - c) / 2 and (1 + c) / 2 percentiles of the estimates. Defaults to 0.95.
- <u>seed (int &#124; None, optional):</u> The seed of the random draws, so the result repeats; None draws a new one
every time. Defaults to 0.
- <u>output (str, optional):</u> Options are: "expected_returns" (the Expected Return, Lower, Upper and Standard
Error per asset), "covariance" (the Lower and Upper bound of every covariance). Defaults to
"expected_returns".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The annualized estimates and their bounds (the averages per
period, their bounds and standard errors and the covariances times the number
of periods in a year, without compounding).

**Notes:**

- The bounds of the covariances hold per entry and are not adjusted to form
positive semidefinite matrices. Riskfolio-Lib draws with the arch package, so
its bounds agree with these in distribution, not draw for draw.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_estimation_uncertainty()
```

Which returns:

|      |   Expected Return |   Lower |   Upper |   Standard Error |
|:-----|------------------:|--------:|--------:|-----------------:|
| AAPL |            0.1932 | -0.0568 |  0.4194 |           0.1207 |
| MSFT |            0.2017 | -0.0032 |  0.3985 |           0.1045 |
| JNJ  |            0.0987 | -0.0518 |  0.2328 |           0.0756 |
| XOM  |            0.2911 |  0.063  |  0.5191 |           0.1179 |

---

## get_factor_loadings
Estimate the loadings of a time series factor model.

A time series factor model explains the returns of every asset by its exposure to a few common factors, by default the five factors of Fama and French (market, size, value, profitability and investment): $$r_{i,t} = \alpha_{i} + \sum_{f=1}^{K} \beta_{i,f} \cdot F_{f,t} + \epsilon_{i,t}$$, with K the number of factors. The loadings $$\beta$$ are what the factor covariance, the factor risk contributions, the factor attribution and the augmented and Bayesian Black-Litterman models build on.

The loadings can be estimated in the following ways:

- Ordinary least squares on every factor.
- Forward selection: starting without factors, add the factor with the lowest p-value as long as every p-value stays at or below the threshold (or, with another criterion, as long as it improves); the factors left out load zero.
- Backward selection: starting with every factor, drop the one with the highest p-value until all are at or below the threshold (or as long as dropping one improves the criterion). Both stepwise selections keep at least the single best factor on the p-value.
- Principal components regression: the standardized factors' first principal components that explain the given share of their variance as regressors, mapped back to loadings on the factors, which removes the instability that correlated factors give OLS (Jolliffe, 1982).

The Alpha is the annualized intercept, α times the number of periods in a year. The R Squared is the share of an asset's variance the factors explain and the Residual Volatility (with $$n - 1$$ in the denominator, annualized) what they leave, the idiosyncratic risk the factor covariance keeps on the diagonal.

A loading is the change in an asset's return for a unit change in a factor, measured with the other factors in the model, so a loading of zero means the factor explains none of the asset's return in this sample, not that the asset is unrelated to it. Read the R Squared with the loadings: a low value leaves most of the asset's variance to its own risk, which the residual volatility shows, while the Alpha is only the part the factors do not explain and carries its own sampling error.

**Also known as:** factor exposures, factor betas.

**References:**

- paper | Fama, E. F. and French, K. R. (1993). "Common Risk Factors in the Returns on Stocks and Bonds." Journal of Financial Economics, 33(1), 3-56.
- paper | Fama, E. F. and French, K. R. (2015). "A Five-Factor Asset Pricing Model." Journal of Financial Economics, 116(1), 1-22.
- paper | Connor, G. (1995). "The Three Types of Factor Models: A Comparison of Their Explanatory Power." Financial Analysts Journal, 51(3), 42-46.
- paper | Jolliffe, I. T. (1982). "A Note on the Use of Principal Components in Regression." Journal of the Royal Statistical Society, Series C, 31(3), 300-303.
- library | Referenced against Riskfolio-Lib's [loadings_matrix](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.loadings_matrix){:target="_blank"} (backward selection, every factor kept)
- library | Referenced against Riskfolio-Lib's [PCR](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.PCR){:target="_blank"}
- library | Shares similar logic as Riskfolio-Lib's [forward_regression](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.forward_regression){:target="_blank"}
- library | Shares similar logic as Riskfolio-Lib's [backward_regression](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.backward_regression){:target="_blank"}

**Args:**

- <u>selection (str, optional):</u> Options are: "ols" (every factor), "forward" (forward selection), "backward"
(backward selection), "pcr" (principal components regression). Defaults to "ols".
- <u>criterion (str, optional):</u> What the stepwise selections compare. Options are: "pvalue" (p-value), "aic"
(Akaike information criterion), "bic" (Schwarz information criterion), "r_squared" (R squared),
"adjusted_r_squared" (adjusted R squared). Defaults to "pvalue".
- <u>threshold (float, optional):</u> The highest p-value a selected factor may have.
Defaults to 0.05.
- <u>components (float, optional):</u> The principal components the principal components regression keeps: a
number of 1 or more, or between 0 and 1 the share of the variance of the standardized factors to
explain. Defaults to 0.95.
- <u>factors (pd.DataFrame &#124; None, optional):</u> The factor returns, one column per
factor, at the frequency of the period. Defaults to None, the Fama and
French five factors of the region.
- <u>region (str, optional):</u> The region of the Fama and French factors. Options are: "United States",
"Developed", "Developed ex US", "Europe", "Japan", "Asia Pacific ex Japan", "North America".
Defaults to "United States".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset the Alpha (annualized), the loading on every factor,
the R Squared and the Residual Volatility (annualized), from the periods in
which every asset and every factor has a return.

**Notes:**

- The Fama and French factors are excess returns while the asset returns are
total returns, so the Alpha holds the risk free rate. Ken French publishes the
factors with a delay, so the latest weeks are left out.
- OLS gives the loadings of Riskfolio-Lib's `loadings_matrix` as a backward selection at a
threshold of 1; the AIC and BIC are defined as statsmodels defines them
(Riskfolio-Lib's AIC and SIC).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_factor_loadings(selection="forward")
```

Which returns:

|      |   Alpha |   Mkt-RF |     SMB |     HML |     RMW |     CMA |   R Squared |   Residual Volatility |
|:-----|--------:|---------:|--------:|--------:|--------:|--------:|------------:|----------------------:|
| AAPL |  0.0726 |   1.1791 | -0.2683 | -0.3519 |  0      |  0.3824 |      0.6004 |                0.1761 |
| MSFT |  0.0851 |   1.0449 | -0.321  | -0.3811 |  0.3329 | -0.2635 |      0.6806 |                0.1453 |
| JNJ  |  0.0387 |   0.2901 | -0.1045 |  0.1992 |  0.1657 |  0      |      0.0868 |                0.1599 |
| XOM  |  0.1409 |   0.7905 | -0.2442 |  1.0268 | -0.4884 |  0.2562 |      0.3934 |                0.2105 |

---

## get_factor_risk_contributions
Calculate how much each factor, by default the five factors of Fama and French, contributes to the risk of a portfolio, rather than each asset.

Factor risk contributions split the risk of a portfolio among the factors it is exposed to rather than among its assets, so they show whether the risk comes from the market, from a style such as value or size, or from the assets themselves. The portfolio's exposure to the factors is y = B'w, with B the loadings of the assets on the factors, and the marginal risk of the factors follows from that of the assets m = ∂ρ/∂w through the pseudo-inverse of B': ∂ρ/∂y = pinv(B')'m. A factor contributes its exposure times its marginal risk, and the part of the weights the factors cannot span forms an Other factor, so the contributions add up to the risk measure (Meucci, 2009; Roncalli and Weisang, 2016). With fewer assets than factors the factors span every portfolio and Other is zero.

The risk measure is any of the asset risk contributions: the volatility (annualized), the expected shortfall, the drawdowns or the other measures of the Risk module (per period).

Read each factor's contribution as its share of the portfolio's risk, so the contributions add up to the total and a negative one means that factor reduces the risk. A large Other row says the portfolio's risk comes from asset-specific risk the factors cannot span, and a factor can carry a large share with a small exposure when the portfolio's risk moves most with it.

**Also known as:** factor risk decomposition, factor risk budget, risk factor contributions.

**References:**

- paper | Meucci, A. (2009). "Managing Diversification." Risk, 22(5), 74-79.
- paper | Roncalli, T. and Weisang, G. (2016). "Risk Parity Portfolios with Risk Factors." Quantitative Finance, 16(3), 377-388.
- paper | Fama, E. F. and French, K. R. (2015). "A Five-Factor Asset Pricing Model." Journal of Financial Economics, 116(1), 1-22.
- library | Referenced against Riskfolio-Lib's [Factors_Risk_Contribution](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/risk.html#RiskFunctions.Factors_Risk_Contribution){:target="_blank"}

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset; weights that sum to less than one hold the rest, 1 - Σw, as cash at the risk
free rate, and weights above one borrow the difference at it
(cash has no risk and contributes nothing). Defaults to None, which uses the
latest weights of the Portfolio the Toolkit came from, or equal weights.
- <u>risk_measure (str, optional):</u> A risk measure of get_risk_contributions. Options are: "volatility" (of
the covariance estimate), "cvar" (the expected shortfall), "semideviation" (below a return of zero),
"mad" (the mean absolute deviation), "cdar" (the Conditional Drawdown at Risk), "var" (historical
Value at Risk), "evar" (Entropic Value at Risk), "worst_realization" (the largest loss),
"gini_mean_difference" (Gini mean difference), "tail_gini" (Tail Gini), "lower_partial_moment"
(first lower partial moment below zero), "kurtosis" (square root of the fourth central moment),
"maximum_drawdown" (maximum drawdown), "average_drawdown" (average drawdown), "drawdown_at_risk"
(Drawdown at Risk), "entropic_drawdown_at_risk" (Entropic Drawdown at Risk), "ulcer_index" (Ulcer
Index). Defaults to "volatility".
- <u>alpha (float, optional):</u> The tail probability of the tail measures, e.g.
0.05 for the worst 5% of periods. Defaults to 0.05.
- <u>selection (str, optional):</u> How the loadings are estimated (see get_factor_loadings). Options are: "ols"
(every factor), "forward" (forward selection), "backward" (backward selection), "pcr" (principal
components regression). Defaults to "ols".
- <u>factors (pd.DataFrame &#124; None, optional):</u> The factor returns, one column per
factor, at the frequency of the period. Defaults to None, the Fama and
French five factors of the region.
- <u>region (str, optional):</u> The region of the Fama and French factors. Options are: "United States",
"Developed", "Developed ex US", "Europe", "Japan", "Asia Pacific ex Japan", "North America".
Defaults to "United States".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per factor, Other and in total, the Exposure, Marginal
Contribution, Risk Contribution and Percentage Contribution, on the periods in
which the assets held and the factors all have a return.

**Notes:**

- Riskfolio-Lib's `Factors_Risk_Contribution` uses the same inputs with OLS loadings: the
volatility uses the sample covariance (with $$n - 1$$ in the denominator) of the asset returns, annualized,
and the other measures their historical returns.
- The loadings come from `get_factor_loadings` and the marginal risk of the assets from
`get_risk_contributions`.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_factor_risk_contributions(
    weights={"AAPL": 0.4, "MSFT": 0.3, "JNJ": 0.2, "XOM": 0.1}
)
```

Which returns:

| Factor   |   Exposure |   Marginal Contribution |   Risk Contribution |   Percentage Contribution |
|:---------|-----------:|------------------------:|--------------------:|--------------------------:|
| Mkt-RF   |     0.9376 |                  0.1727 |              0.1619 |                    0.873  |
| SMB      |    -0.1694 |                 -0.0254 |              0.0043 |                    0.0232 |
| HML      |    -0.1765 |                 -0.0437 |              0.0077 |                    0.0415 |
| RMW      |     0.2806 |                  0.0337 |              0.0095 |                    0.051  |
| CMA      |     0.1144 |                  0.0184 |              0.0021 |                    0.0113 |
| Other    |            |                         |              0      |                    0      |
| Total    |            |                         |              0.1855 |                    1      |

---

## get_entropy_pooling
Reweight the historical periods so that they agree with views on the assets, by Entropy Pooling (Meucci, 2008).

Entropy Pooling turns views on the assets into a new set of probabilities for the historical periods. The probabilities are those closest to equal probabilities in relative entropy under which the views hold. The returns themselves stay as they were, so the posterior keeps the fat tails and co-movements of the history; only how much each period counts changes. The posterior expected returns and covariance matrix follow from the probabilities.

Views are annualized, like those of the Black-Litterman model, and can be set on the expected return of an asset (an arithmetic return a year) or on the difference between the expected returns of two, on the volatility of an asset, on the correlation of two assets, and as a ranking of the expected returns from the highest to the lowest. A ranking view (Meucci, 2008) states only the order, not by how much: every asset's expected return under the new probabilities is at most that of the asset ranked above it. Each view is an equality or an inequality. The views on volatilities hold the expected returns found with the views on them, and the views on correlations hold both the expected returns and the volatilities, the sequential treatment of Meucci, Ardia and Keel (2011).

The views of several experts can be pooled. Every expert's views give their own probabilities, which are combined with the weights of the experts, any weight left to sum to one going to the equal prior probabilities: linearly, as their weighted average (Stone, 1961), or logarithmically, as their weighted geometric average scaled to sum to one (Genest and Zidek, 1986). Optionally, an expert far from the consensus weighs less, by a penalty on the relative entropy of their probabilities to those of the consensus.

Read the posterior probabilities against the equal prior, or the prior moments against the posterior ones: a view the history already supports changes them little, while a view it contradicts pushes the probability onto the periods that point the view's way. The posterior moments then rest on those periods, so a large change in an expected return or volatility after a view far from the history says more about the view than about the asset.

**Also known as:** fully flexible views, fully flexible probabilities.

**References:**

- paper | Meucci, A. (2008). "Fully Flexible Views: Theory and Practice." Risk, 21(10), 97-102.
- paper | Meucci, A., Ardia, D. and Keel, S. (2011). "Fully Flexible Extreme Views." The Journal of Risk, 14(2), 39-49.
- paper | Stone, M. (1961). "The Opinion Pool." The Annals of Mathematical Statistics, 32(4), 1339-1342.
- paper | Genest, C. and Zidek, J. V. (1986). "Combining Probability Distributions: A Critique and an Annotated Bibliography." Statistical Science, 1(1), 114-135.
- library | Referenced against skfolio's [EntropyPooling](https://skfolio.org/generated/skfolio.prior.EntropyPooling.html){:target="_blank"}
- library | Referenced against skfolio's [OpinionPooling](https://skfolio.org/generated/skfolio.prior.OpinionPooling.html){:target="_blank"}

**Args:**

- <u>views (dict[str, float &#124; tuple[str, float]] &#124; None, optional):</u> The annualized expected return
views, per asset or pair of assets: a number, or a pair such as (">=", 0.10) for an
inequality, such as {"AAPL": 0.10} or {"AAPL-MSFT": 0.02} for the difference between two.
Defaults to None.
- <u>volatility_views (dict[str, float &#124; tuple[str, float]] &#124; None, optional):</u> The annualized
volatility views, per asset: a number, or a pair such as ("<=", 0.25). Defaults to None.
- <u>correlation_views (dict[str, float &#124; tuple[str, float]] &#124; None, optional):</u> The correlation
views, per pair of assets: a number, or a pair such as (">=", 0.5). Defaults to None.
- <u>ranking (list[str] &#124; None, optional):</u> Assets from the highest expected return
to the lowest, at least two, such as ["XOM", "MSFT", "AAPL"]. Defaults to None.
- <u>opinions (list[dict] &#124; None, optional):</u> The views of several experts to pool,
instead of views, volatility_views, correlation_views and ranking: a list with a
dictionary per expert with the keys "views", "volatility_views", "correlation_views"
and "ranking". Defaults to None.
- <u>opinion_weights (list[float] &#124; None, optional):</u> The weight of every opinion,
summing to at most one. Defaults to None, equal weights.
- <u>pooling (str, optional):</u> How the opinions are pooled. Options are: "linear" (arithmetic mixture),
"logarithmic" (geometric mixture). Defaults to "linear".
- <u>divergence_penalty (float, optional):</u> The penalty α on an opinion's relative
entropy to the consensus. Defaults to 0.
- <u>output (str, optional):</u> Options are: "moments" (the prior and posterior expected return and volatility
per asset), "covariance" (the posterior covariance matrix), "probabilities" (the prior and posterior
probability of every period), "summary" (the relative entropy and the effective number of periods).
Defaults to "moments".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The output chosen: the expected returns (arithmetic averages
times the number of periods in a year) and volatilities (annualized), the
annualized covariance matrix, the probabilities, or the Relative Entropy,
Effective Number of Scenarios (exp of the entropy of the probabilities, T for
equal ones) and the number of Scenarios.

**Notes:**

- The posterior covariance is the probability-weighted covariance, the sum over the periods of $$p_{t}$$ times the
outer product of $$r_{t} - \mu$$ with itself, with $$\mu = \sum_{t=1}^{T} p_{t} \cdot r_{t}$$, without a small-sample
correction, the basis on which the views are imposed, so a volatility view comes back exactly. skfolio
applies numpy's correction for weights, $$\frac{1}{1 - \sum_{t=1}^{T} p_{t}^{2}}$$, on top, which raises
the variance by about $$\frac{1}{T}$$ (0.1% for daily data, 3% for 36 monthly returns).
- The prior volatility is the sample standard deviation of the returns (with $$n - 1$$ in the denominator),
as elsewhere in the Finance Toolkit. With equal probabilities the posterior's
basis gives a volatility √((T - 1) / T) times the prior's, so without views
the two columns differ by that factor.
- With mean and volatility views the probabilities agree with skfolio's EntropyPooling
to 1e-9; with correlation views the views are met here more tightly and the posterior
lies at least as close to the prior (a lower relative entropy).
- A ranking is the set of relative views ("MSFT-XOM": ("<=", 0)) that
PortfolioAnalytics' meucci.ranking imposes, which takes the order from the lowest
expected return to the highest. A ranking the history already follows leaves the
probabilities equal.
- The views take the same form as those of `get_black_litterman_weights`. They are applied in the order
skfolio's EntropyPooling takes them, and the problem is solved through its dual with SciPy's L-BFGS-B.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_entropy_pooling(
    views={"AAPL": 0.05, "XOM-JNJ": (">=", 0.02)},
    volatility_views={"MSFT": 0.30},
)
```

Which returns:

|      |   Prior Return |   Posterior Return |   Prior Volatility |   Posterior Volatility |
|:-----|---------------:|-------------------:|-------------------:|-----------------------:|
| AAPL |         0.1932 |             0.05   |             0.2786 |                 0.3151 |
| MSFT |         0.2017 |             0.118  |             0.2571 |                 0.3    |
| JNJ  |         0.0987 |             0.0698 |             0.1673 |                 0.1696 |
| XOM  |         0.2911 |             0.264  |             0.2702 |                 0.2762 |

---

## get_return_contributions
Calculate how much each asset added to the portfolio's return in every period.

Return contribution splits the portfolio's return into the part each asset added, so it shows which holdings drove the result of a week, month, quarter or year, and whether a good period came from one asset or from many. A strong return on a small weight adds little, which the returns of the assets alone hide.

The formula for the return contributions is as follows:

$$
c_{i,t} = w_{i,t-1} \cdot r_{i,t}
$$

$$
R_{t} = \sum_{i=1}^{N} c_{i,t}
$$

$$
C_{i} = \sum_{t=1}^{T} c_{i,t} \cdot \prod_{s=1}^{t - 1} (1 + R_{s})
$$

Where $$w_{i,t-1}$$ is the weight of asset i at the start of day t, $$r_{i,t}$$ its daily return, $$R_{t}$$ the portfolio's daily return, N the number of assets and T the number of days in the period. Over a longer period the daily contributions are carried by the growth of the portfolio since the period began, so $$C_{i}$$ is the contribution in money divided by the value at the start of the period, and the contributions add up to the compounded return of the portfolio (Bacon, 2008), the Portfolio column. Weights that sum to less than one hold the rest as cash at the risk free rate, and weights above one borrow the difference at it, which shows as a Cash column. With fixed weights (those given, or equal weights) the sample starts on the first day every asset held has a return; without weights, the weights of the Portfolio the Toolkit came from move from day to day as they did.

A large positive contribution marks an asset that drove the period's return, through its weight, its return or both, and a negative one an asset that held it back. Summing an asset's contributions over the periods does not give its contribution over the whole range, as each period starts from the portfolio's value at that time; take a longer period instead. Compare the contributions with the risk contributions of the same weights: an asset that carries much of the risk but little of the return is a candidate to cut.

Contribution is not attribution: it says what each asset added, not whether holding it was a good decision against a benchmark, which the allocation and selection effects of a Brinson attribution do. With fixed weights the portfolio is rebalanced to those weights every day, which a real portfolio is not, so the contributions differ from those of a buy-and-hold portfolio whose weights drift with the prices. The returns are those of the price data, in the currency of each listing.

**Also known as:** contribution to return, return attribution by asset, performance contribution.

**References:**

- paper | Bacon, C. R. (2008). "Practical Portfolio Performance Measurement and Attribution." 2nd edition, Wiley, chapter 5.
- library | Shares similar logic as PerformanceAnalytics (R)'s [to.period.contributions](https://github.com/cran/PerformanceAnalytics/blob/2.1.0/R/to.period.contributions.R#L45){:target="_blank"}

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset; weights that sum to less than one hold the rest, 1 - Σw, as cash at the risk
free rate, and weights above one borrow the difference at it
(a Cash column). Defaults to None, which uses the weights of the Portfolio the
Toolkit came from over time, or equal weights.
- <u>period (str, optional):</u> The period to add the contributions up over. Options are: "daily" (daily
returns), "weekly" (weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns),
"yearly" (yearly returns). Defaults to "monthly".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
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

pd.DataFrame: Per period the contribution of every asset held and the
Portfolio return, compounded within the period.

**Notes:**

- The contributions follow PerformanceAnalytics' to.period.contributions of the daily
contributions; with given weights these are rebalanced every day, not left to drift.
- With fixed weights (given, or equal ones) the periods start on the first day on
which every asset held has a return, so an asset that was not listed yet does not
count as a return of 0, as in `get_portfolio_risk_metrics`. Within the sample a day
on which an asset has no return (it did not trade) is a contribution of 0.
- The weights are the latest weights of the Portfolio the Toolkit came from, as they moved from day to day,
or, when weights are given (or there is no Portfolio), those weights restored every day.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_return_contributions(
    weights={"AAPL": 0.4, "MSFT": 0.3, "JNJ": 0.2, "XOM": 0.1}, period="yearly"
)
```

Which returns:

| Date   |    AAPL |    MSFT |     JNJ |     XOM |   Portfolio |
|:-------|--------:|--------:|--------:|--------:|------------:|
| 2021   |  0.1698 |  0.1574 |  0.0289 |  0.0514 |      0.4074 |
| 2022   | -0.1049 | -0.0914 |  0.0105 |  0.0655 |     -0.1204 |
| 2023   |  0.1833 |  0.1649 | -0.0136 | -0.0046 |      0.3301 |
| 2024   |  0.1263 |  0.0396 | -0.0087 |  0.0116 |      0.1689 |
| 2025   |  0.0598 |  0.04   |  0.0889 |  0.0187 |      0.2074 |

---

## get_stress_test
Calculate how a portfolio would have fared in historical market crises.

A stress test asks how a portfolio would have fared in a market crisis of the past. It replays each historical scenario on today's holdings: the return of every asset and of the buy-and-hold portfolio from the start to the end of the scenario, next to the benchmark. That shows how deep the portfolio could fall in a crash like those before, and which holdings would drive or cushion the loss, which a volatility figure from calm years does not.

The default scenarios run from the peak to the trough of the S&P 500: the Dot-com Crash, the Global Financial Crisis, the Euro Area Debt Crisis, the 2015-2016 and 2018 Q4 sell-offs, the COVID-19 Crash and the 2022 Rate Shock. Custom scenarios take any start and end date.

The formula for the stress test is as follows:

$$
W = \sum_{i=1}^{N} w_{i}
$$

$$
\text{Portfolio Return} = \frac{W \cdot \sum_{i=1}^{M} w_{i} \cdot r_{i}}{\sum_{i=1}^{M} w_{i}} + (1 - W) \cdot r_{\text{cash}}
$$

$$
\text{Coverage} = \frac{\sum_{i=1}^{M} \left\lvert w_{i}\right\rvert}{\sum_{i=1}^{N} \left\lvert w_{i}\right\rvert}
$$

Where $$w_{i}$$ are the weights of the N assets, $$r_{i}$$ the return of asset i from its last price on or before the start of the scenario to its last price on or before the end, M the number of assets with prices in the scenario and $$r_{\text{cash}}$$ the return of cash, the 13-week Treasury bill yield over the scenario, earned on the part of the weights below one (or paid on the part above one). Assets that were not listed yet are left out and the others scaled up to the same net weight, and the Coverage shows the share of the portfolio's gross exposure that had data, between 0 and 1. The weights are held fixed through the scenario, a buy-and-hold portfolio that is not rebalanced along the way, and the asset returns are in the currency of each listing.

Read the Portfolio Return against the Benchmark Return of the same scenario: a portfolio that lost much less than the benchmark in most crises is defensive, one that lost more takes more market risk than the benchmark. The asset columns show which holdings carried the loss and which cushioned it.

A historical stress test only replays what happened: the next crisis need not look like any of the past ones, as the 2022 Rate Shock showed, when stocks and bonds fell together. Today's holdings were often different companies in a past crisis, or not listed at all, which a Coverage below 1 flags; a portfolio scaled up from the assets that did exist can look very different from the actual one. The peak-to-trough window of the S&P 500 is not the worst window for every portfolio, and the path within it, which the maximum drawdown measures, can be deeper than the return from start to end. The Value at Risk and the Conditional Value at Risk of the risk module give model-based alternatives.

**Also known as:** historical scenario analysis, crisis replay, what-if analysis.

**References:**

- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | FinancialModelingPrep, [Dividend Adjusted Price Chart](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-dividend-adjusted){:target="_blank"} (historical-price-eod/dividend-adjusted)
- source | FinancialModelingPrep, [Dividends Company](https://site.financialmodelingprep.com/developer/docs/stable/dividends-company){:target="_blank"} (dividends)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset; weights that sum to less than one hold the rest, 1 - Σw, as cash at the risk
free rate, and weights above one borrow the difference at it
(the 13-week Treasury bill yield over the scenario, a Cash column).
Defaults to None, which uses the latest weights of the Portfolio the Toolkit
came from, or equal weights.
- <u>scenarios (dict[str, tuple[str, str]] &#124; None, optional):</u> Custom scenarios as
{"name": ("start date", "end date")}. Defaults to None, the scenarios
above.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per scenario its Start Date and End Date, the Portfolio Return,
the Benchmark Return, the Coverage (the share of the portfolio's gross
exposure with prices in the scenario, from 0 to 1) and the return of every
asset.

**Notes:**

- An asset that was not listed yet at the start of a scenario has no return there;
the other weights are scaled up to a net weight of one and the Coverage shows
the share of the gross exposure that had data: the sum of $$\left\lvert w_{i}\right\rvert$$ over the assets
with prices divided by that over all assets.
- When the assets with prices have a net weight of zero or less (only the short
positions of a long-short portfolio), they cannot be scaled up to the
portfolio, so the Portfolio Return of that scenario is empty and a warning is
logged, as it is when none of the assets has prices.
- The prices are retrieved for each scenario, so the scenarios do not have to fall within the Toolkit's date
range.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_stress_test()
```

Which returns:

| Scenario                | Start Date   | End Date   |   Portfolio Return |   Benchmark Return |   Coverage |    AAPL |    MSFT |     JNJ |     XOM |
|:------------------------|:-------------|:-----------|-------------------:|-------------------:|-----------:|--------:|--------:|--------:|--------:|
| Dot-com Crash           | 2000-03-24   | 2002-10-09 |            -0.22   |            -0.4751 |          1 | -0.8044 | -0.6061 |  0.6314 | -0.1009 |
| Global Financial Crisis | 2007-10-09   | 2009-03-09 |            -0.3836 |            -0.5519 |          1 | -0.504  | -0.4817 | -0.2658 | -0.2829 |
| Euro Area Debt Crisis   | 2011-04-29   | 2011-10-03 |            -0.0479 |            -0.1861 |          1 |  0.0697 | -0.0415 | -0.0386 | -0.1812 |
| 2015-2016 Sell-off      | 2015-05-21   | 2016-02-11 |            -0.0673 |            -0.1298 |          1 | -0.2769 |  0.0619 |  0.008  | -0.0624 |
| 2018 Q4 Sell-off        | 2018-09-20   | 2018-12-24 |            -0.2118 |            -0.1935 |          1 | -0.3303 | -0.1676 | -0.1292 | -0.2199 |
| COVID-19 Crash          | 2020-02-19   | 2020-03-23 |            -0.3271 |            -0.3372 |          1 | -0.3067 | -0.2739 | -0.2491 | -0.4789 |
| 2022 Rate Shock         | 2022-01-03   | 2022-10-12 |             0.0017 |            -0.245  |          1 | -0.2368 | -0.3212 | -0.0329 |  0.5976 |

---

## get_look_through_exposure
Calculate a portfolio's exposure after looking through its funds.

A look-through exposure shows what a portfolio really holds once its funds are opened up. It answers how much of the portfolio sits in a sector, a country or a single company when the funds in it hold the same names as the direct positions, which the weights of the positions alone hide.

The formula for the look-through exposure is as follows:

$$
\text{Exposure}_{k} = \sum_{i=1}^{N} w_{i} \cdot e_{i,k}
$$

$$
\text{Active Exposure}_{k} = \text{Exposure}_{k} - \text{Benchmark Exposure}_{k}
$$

Where $$w_{i}$$ is the weight of asset i in the portfolio, $$e_{i,k}$$ its exposure to sector, country or holding k and N the number of assets. A fund's exposures are its own sector, country or holding weights as Financial Modeling Prep publishes them; a stock counts fully towards its own sector, country or itself. Weights that sum to less than one leave the rest as a Cash row (negative when the weights sum to more than one, borrowed). The benchmark's exposure and the difference, the active exposure, are shown next to it when the benchmark is a fund.

It shows, for example, that a portfolio of a technology ETF and Apple holds far more Apple and technology than either position suggests. A positive active exposure is an overweight against the benchmark, a negative one an underweight; their sum over all sectors is zero when both add up to one, and the largest ones are the bets the portfolio makes. Read it next to the sector and country weightings of the funds and the active share, which measures the overall overlap of the holdings with the benchmark.

The exposures are only as current as the fund data: funds publish their holdings with a delay, so the look-through shows what a fund held then, not now. A fund's sector and country weights follow its provider's classification, which may differ from the classification of the stocks held directly, so the same company can land in two sectors; a fund that names its sectors as an index provider does (Information Technology, Financials, Health Care) is read under the sector names of the stocks' profiles (Technology, Financial Services, Healthcare), so each sector has one row. Country exposure follows the country the data assigns to each company, not where it earns its revenue, so a European company with most of its sales in the United States counts as European. A fund that publishes only its largest holdings leaves the rest out of the holdings view. Derivatives, cash and other non-equity positions inside funds may not be in the published weights, so the exposures of a fund need not sum to its full weight.

**Also known as:** look-through analysis, underlying exposure, X-ray.

**References:**

- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)
- source | FinancialModelingPrep, [ETF Sector Weighting](https://site.financialmodelingprep.com/developer/docs/stable/sector-weighting){:target="_blank"} (etf/sector-weightings)
- source | FinancialModelingPrep, [ETF & Fund Country Allocation](https://site.financialmodelingprep.com/developer/docs/stable/country-weighting){:target="_blank"} (etf/country-weightings)
- source | FinancialModelingPrep, [ETF & Mutual Fund Information](https://site.financialmodelingprep.com/developer/docs/stable/information){:target="_blank"} (etf/info)
- source | FinancialModelingPrep, [Company Profile Data](https://site.financialmodelingprep.com/developer/docs/stable/profile-symbol){:target="_blank"} (profile)
- source | Yahoo Finance, through yfinance, without a key or plan: the profiles, the sector weightings and the ten largest holdings of a fund. It has no country weightings.

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset; weights that
sum to less than one hold the rest, 1 - Σw, as a Cash row, negative when
above one (borrowed). Defaults to None, which uses the latest weights of the
Portfolio the Toolkit came from, or equal weights.
- <u>by (str, optional):</u> What to look through to. Options are: "sector" (the sectors), "country" (the
countries), "holdings" (the holdings). Defaults to "sector".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark, a fund, as an
asset as well, looked through as any other fund, with its weight under
"Benchmark" or its ticker. Without weights it has the weight the Portfolio
holds it at (none when it does not hold it, which leaves the result as it
is without the benchmark), or an equal share with the other assets when
there is no Portfolio. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Exposure per sector, country or holding, largest first, with
the Benchmark Exposure and Active Exposure where the benchmark is a fund.

**Notes:**

- Fund holdings lists often show only the largest positions; the rest is reported as
"Other", for the benchmark as for the assets, and weights of a fund that sum to more
than one are scaled down. Assets without a known classification are "Unclassified",
and so is a fund without sector or country weightings (such as a gold fund by
country): its profile holds where the fund is registered, not what it holds.
- The fund weightings and holdings are the latest Financial Modeling Prep publishes,
whatever the Toolkit's dates. Their "Updated At" (see `toolkit.etf.get_holdings`) is
the date Financial Modeling Prep updated them; the positions themselves can be
weeks older, and differ in date between funds.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "AAPL", "XLE", "JNJ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_look_through_exposure()
```

Which returns:

| Sector                 |   Exposure |   Benchmark Exposure |   Active Exposure |
|:-----------------------|-----------:|---------------------:|------------------:|
| Technology             |     0.3965 |               0.3757 |            0.0208 |
| Healthcare             |     0.261  |               0.0994 |            0.1616 |
| Energy                 |     0.2512 |               0.0373 |            0.2139 |
| Communication Services |     0.029  |               0.0923 |           -0.0633 |
| Consumer Cyclical      |     0.0263 |               0.0896 |           -0.0633 |
| Consumer Defensive     |     0.0156 |               0.0495 |           -0.0339 |
| Industrials            |     0.0144 |               0.0803 |           -0.0659 |
| Utilities              |     0.0027 |               0.0204 |           -0.0177 |
| Basic Materials        |     0.0025 |               0.017  |           -0.0145 |
| Financial Services     |     0.0005 |               0.1208 |           -0.1203 |
| Cash & Others          |     0.0004 |               0      |            0.0004 |
| Real Estate            |     0      |               0.0175 |           -0.0175 |

---

## get_brinson_attribution
Calculate the Brinson-Fachler attribution of the portfolio's return over the benchmark, by sector, over the Toolkit's date range.

Performance attribution explains why a portfolio beat or lagged its benchmark. The Brinson-Fachler method splits the excess return into three effects per sector:

- Allocation: the reward for overweighting sectors that beat the benchmark (and underweighting those that lagged).
- Selection: the reward for holding better stocks than the benchmark within a sector.
- Interaction: the combined effect of both decisions.

Over a longer range the effects of sub-periods (weeks, months, quarters or years) do not simply add up to the compounded excess return. Every sub-period therefore gets its own attribution with the weights at its start, and the effects are linked into effects over the whole range that add up to the compounded excess return, with the linking of Cariño (1999) or Menchero (2000).

The formula for the Brinson-Fachler attribution is as follows:

$$
\text{Allocation}_{t} = (w_{p,t} - w_{b,t}) \cdot (r_{b,t} - B_{t})
$$

$$
\text{Selection}_{t} = w_{b,t} \cdot (r_{p,t} - r_{b,t})
$$

$$
\text{Interaction}_{t} = (w_{p,t} - w_{b,t}) \cdot (r_{p,t} - r_{b,t})
$$

Where $$w_{p,t}$$ and $$w_{b,t}$$ are the portfolio and benchmark weights of a segment at the start of sub-period t, $$r_{p,t}$$ and $$r_{b,t}$$ its portfolio and benchmark returns and $$B_{t}$$ the benchmark return of the sub-period. Without a period the three effects apply once to the whole range.

The formula for the linking of Cariño (1999) is as follows:

$$
\text{Linked Effect} = \sum_{t=1}^{T} \frac{k_{t}}{K} \cdot \text{Effect}_{t}
$$

$$
k_{t} = \frac{\ln\left(1 + R_{t}\right) - \ln\left(1 + B_{t}\right)}{R_{t} - B_{t}} \quad \text{if } R_{t} \neq B_{t}
$$

$$
k_{t} = \frac{1}{1 + R_{t}} \quad \text{if } R_{t} = B_{t}
$$

Where $$R_{t}$$ and $$B_{t}$$ are the portfolio and benchmark returns of sub-period t, R and B those compounded over all T sub-periods and K is $$k_{t}$$ with R and B in place of $$R_{t}$$ and $$B_{t}$$.

The formula for the linking of Menchero (2000) is as follows:

$$
\text{Linked Effect} = \sum_{t=1}^{T} (M + \alpha_{t}) \cdot \text{Effect}_{t}
$$

$$
M = \frac{\frac{R - B}{T}}{(1 + R)^{1/T} - (1 + B)^{1/T}} \quad \text{if } R \neq B
$$

$$
M = (1 + R)^{(T - 1)/T} \quad \text{if } R = B
$$

$$
\alpha_{t} = \frac{R - B - M \cdot \sum_{s=1}^{T} (R_{s} - B_{s})}{\sum_{s=1}^{T} (R_{s} - B_{s})^{2}} \cdot (R_{t} - B_{t})
$$

Read each sector's Allocation and Selection as the two decisions the portfolio made: a positive Allocation means the overweights went to sectors that beat the benchmark or the underweights to those that lagged, and a positive Selection means its stocks beat the benchmark's within the sector. Interaction is the product of the weight difference and the return difference, so it is large only where the portfolio both weighted a sector differently and picked stocks differently from the benchmark there.

**Also known as:** BHB attribution, Brinson-Hood-Beebower attribution.

**References:**

- paper | Brinson, G.P. and Fachler, N. (1985). "Measuring Non-US Equity Portfolio Performance." The Journal of Portfolio Management, 11(3), 73-76.
- paper | Brinson, G.P., Hood, L.R. and Beebower, G.L. (1986). "Determinants of Portfolio Performance." Financial Analysts Journal, 42(4), 39-44.
- paper | Cariño, D.R. (1999). "Combining Attribution Effects Over Time." The Journal of Performance Measurement, 3(4), 5-14.
- paper | Menchero, J. (2000). "An Optimized Approach to Linking Attribution Effects Over Time." The Journal of Performance Measurement, 5(1), 36-42.
- paper | Bacon, C. (2004). Practical Portfolio Performance Measurement and Attribution. Wiley, pp. 191-196.

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset at the start of
the date range, scaled to sum to one, as the attribution compares fully
invested portfolios. Defaults to None, which uses the latest weights of the
Portfolio the Toolkit came from, or equal weights.
- <u>period (str &#124; None, optional):</u> The sub-periods whose attributions are linked, each ending on the last
trading day of the calendar period. Options are: "weekly", "monthly", "quarterly", "yearly". Defaults
to None, which attributes the whole range as one period.
- <u>linking (str, optional):</u> How the effects of the sub-periods are linked when a period is given. Options
are: "carino" (Cariño, 1999), "menchero" (Menchero, 2000). Defaults to "carino".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per sector and in total, the Portfolio Weight, Benchmark Weight
(at the start of the range), Portfolio Return, Benchmark Return (over the whole
range) and the Allocation, Selection, Interaction and Total Effect, linked over
the sub-periods when a period is given. The Total row's effects add up to the
excess return.

**Notes:**

- The benchmark fund's sector weights are its current weights, applied to the whole
date range, and the sector funds stand in for the benchmark's sectors; for a
benchmark other than the S&P 500 this is an approximation.
- A fund's weight is spread over its current sector weightings and every part earns
the fund's own return, as the return of a fund's sectors separately is not known.
Assets without a sector are "Unclassified" and compared with the benchmark as a
whole.
- A sector whose sector fund has no price within a few trading days of the start of
the range (XLC starts on 2018-06-19, XLRE on 2015-10-08) has no benchmark return,
since the fund's return from its first price covers only part of the range. The
sector keeps its benchmark weight rather than handing it to the other sectors, a
warning names the fund and its first date, and the benchmark's total return, every
allocation effect, the sector's selection and interaction effects and the Total
row's effects are empty. With a period this holds for the sub-periods that start
before the fund's first price, and as the linking of the effects depends on the
benchmark return compounded over the whole range, all linked effects are empty. A
range that starts at the fund's first price can be attributed in full.
- Cariño's linking scales each sub-period by its logarithmic excess return relative
to the whole range; Menchero's keeps the scaling as close as possible to one
factor for every sub-period. Both make the linked effects add up exactly to the
compounded portfolio return minus the compounded benchmark return.
- The holdings are bought at the start and held without rebalancing, so the portfolio's weights drift with
the returns of its assets; the benchmark's sector weights drift with the returns of the sector funds in the
same way. The compounded returns of the sub-periods therefore equal the returns of the attribution without
a period, and only the effects differ: they reflect the weights held in each sub-period rather than those
at the start.
- The portfolio's sector returns come from its holdings (buy and hold from the start date). A stock counts
towards its own sector and a fund is looked through to its sector weightings, as in
`get_look_through_exposure`, so that QQQ counts as mostly Technology rather than as the sector of its issuer.
The benchmark's sector weights come from the benchmark fund and its sector returns from the Select Sector
SPDR funds (XLK, XLF, XLV, ...), which track the sectors of the S&P 500. A fund that names its sectors as
an index provider does (Information Technology, Financials, Health Care) is read under the sector names of
the stocks' profiles (Technology, Financial Services, Healthcare). Benchmark sectors without a sector fund,
such as cash, are left out and the other sectors scaled up to one; a warning says so when they hold more
than 1% of the benchmark fund.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM", "JPM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_brinson_attribution()
```

Which returns:

| Sector                 |   Portfolio Weight |   Benchmark Weight |   Portfolio Return |   Benchmark Return |   Allocation Effect |   Selection Effect |   Interaction Effect |   Total Effect |
|:-----------------------|-------------------:|-------------------:|-------------------:|-------------------:|--------------------:|-------------------:|---------------------:|---------------:|
| Basic Materials        |                0   |             0.017  |                    |             0.1115 |              0.0012 |             0      |              -0      |         0.0012 |
| Communication Services |                0   |             0.0923 |                    |             0.2249 |             -0.0042 |             0      |              -0      |        -0.0042 |
| Consumer Cyclical      |                0   |             0.0896 |                    |             0.0881 |              0.0082 |             0      |              -0      |         0.0082 |
| Consumer Defensive     |                0   |             0.0495 |                    |             0.0183 |              0.008  |             0      |              -0      |         0.008  |
| Energy                 |                0.2 |             0.0373 |             0.1625 |             0.0661 |             -0.0185 |             0.0036 |               0.0157 |         0.0008 |
| Financial Services     |                0.2 |             0.1208 |             0.371  |             0.152  |             -0.0022 |             0.0265 |               0.0173 |         0.0416 |
| Healthcare             |                0.2 |             0.0994 |             0.4809 |             0.1447 |             -0.0035 |             0.0334 |               0.0338 |         0.0637 |
| Industrials            |                0   |             0.0803 |                    |             0.1976 |             -0.0014 |             0      |              -0      |        -0.0014 |
| Real Estate            |                0   |             0.0175 |                    |             0.036  |              0.0025 |             0      |              -0      |         0.0025 |
| Technology             |                0.4 |             0.3758 |             0.1419 |             0.2489 |              0.0017 |            -0.0402 |              -0.0026 |        -0.0411 |
| Utilities              |                0   |             0.0204 |                    |             0.1511 |              0.0006 |             0      |              -0      |         0.0006 |
| Total                  |                1   |             1      |             0.2596 |             0.1798 |             -0.0077 |             0.0233 |               0.0642 |         0.0798 |

---

## get_factor_attribution
Attribute the return of a portfolio in every period to factors, by default the five factors of Fama and French (market, size, value, profitability and investment).

Factor attribution explains a portfolio's return by the factors it is exposed to, such as the market, size and value. It shows the part of the return each factor explains and the specific return that is left, which is the part the factors cannot account for: the result of picking assets rather than of tilting towards factors. The portfolio's exposure to a factor is the weighted sum of its assets' loadings on it.

The formula for the factor attribution is as follows:

$$
\text{Exposure}_{f,t} = \sum_{i=1}^{N} w_{i,t} \cdot \beta_{i,f}
$$

$$
\text{Contribution}_{f,t} = \text{Exposure}_{f,t} \cdot \text{Factor Return}_{f,t}
$$

$$
\text{Common Return}_{t} = \sum_{f=1}^{K} \text{Contribution}_{f,t}
$$

$$
\text{Specific Return}_{t} = \text{Total Return}_{t} - \text{Common Return}_{t}
$$

$$
\text{Tilt Return}_{t} = \sum_{f=1}^{K} \text{Average Exposure}_{f} \cdot \text{Factor Return}_{f,t}
$$

$$
\text{Timing Return}_{t} = \text{Common Return}_{t} - \text{Tilt Return}_{t}
$$

Where $$w_{i,t}$$ is the weight of each of the N assets in period t, $$\beta_{i,f}$$ its loading on each of the K factors f and $$\text{Average Exposure}_{f}$$ the average exposure over the periods. The Specific Return holds the alphas of the assets (and the risk free rate, as the Fama and French factors are excess returns) and their residual returns. The Tilt Return is what the average exposure earned and the Timing Return what moving the exposures around it added, which is zero for weights that stay the same.

Read the Common Return against the Specific Return to see how much of the result the factors explain, a large Specific Return meaning the assets' own returns drove it. Read the Tilt Return against the Timing Return to see whether the average exposures or their changes earned the common part.

**Also known as:** factor return attribution, returns-based attribution.

**References:**

- paper | Grinold, R. C. and Kahn, R. N. (2000). "Active Portfolio Management." 2nd edition, McGraw-Hill, chapter 17.
- paper | Fama, E. F. and French, K. R. (2015). "A Five-Factor Asset Pricing Model." Journal of Financial Economics, 116(1), 1-22.
- library | Referenced against empyrical's [perf_attrib](https://github.com/stefan-jansen/empyrical-reloaded/blob/0.7.3/src/empyrical/perf_attrib.py#L5){:target="_blank"}
- library | Shares similar logic as empyrical's [compute_exposures](https://github.com/stefan-jansen/empyrical-reloaded/blob/0.7.3/src/empyrical/perf_attrib.py#L139){:target="_blank"}
- library | Shares similar logic as pyfolio's [perf_attrib](https://github.com/stefan-jansen/pyfolio-reloaded/blob/0.9.9/src/pyfolio/perf_attrib.py#L29){:target="_blank"}

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset; weights that sum to less than one hold the rest, 1 - Σw, as cash at the risk
free rate, and weights above one borrow the difference at it
(no factor loading, so its return is part of the Specific Return). Defaults
to None, which uses the weights of the Portfolio the Toolkit came from over
time, or equal weights.
- <u>selection (str, optional):</u> How the loadings are estimated (see get_factor_loadings). Options are: "ols"
(every factor), "forward" (forward selection), "backward" (backward selection), "pcr" (principal
components regression). Defaults to "ols".
- <u>factors (pd.DataFrame &#124; None, optional):</u> The factor returns, one column per
factor, at the frequency of the period. Defaults to None, the Fama and
French five factors of the region.
- <u>region (str, optional):</u> The region of the Fama and French factors. Options are: "United States",
"Developed", "Developed ex US", "Europe", "Japan", "Asia Pacific ex Japan", "North America".
Defaults to "United States".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per period the contribution of every factor and the Common,
Specific, Total, Tilt and Timing Return, on the periods in which the assets and
the factors all have a return.

**Notes:**

- The loadings are estimated on the whole period, so the attribution of an early
period uses information from later ones; it explains the past, it does not
forecast.
- The loadings of the assets on the factors come from a regression over the whole period (see
`get_factor_loadings`).
- The weights are those of the Portfolio the Toolkit came from at the end of the period before, or, when
weights are given (or there is no Portfolio), those weights restored every period.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_factor_attribution(
    weights={"AAPL": 0.4, "MSFT": 0.3, "JNJ": 0.2, "XOM": 0.1}, period="monthly"
).tail(4).T
```

Which returns:

|                 |   2025-09 |   2025-10 |   2025-11 |   2025-12 |
|:----------------|----------:|----------:|----------:|----------:|
| Mkt-RF          |    0.0297 |    0.017  |   -0.0012 |   -0.003  |
| SMB             |    0.0043 |    0.0028 |   -0.0033 |    0.0004 |
| HML             |    0.0019 |    0.0058 |   -0.0068 |   -0.0042 |
| RMW             |   -0.005  |   -0.013  |    0.0032 |    0.0006 |
| CMA             |   -0.003  |   -0.0055 |    0.0008 |    0.0005 |
| Common Return   |    0.0278 |    0.0071 |   -0.0072 |   -0.0058 |
| Specific Return |    0.0256 |    0.0227 |    0.0284 |   -0.0055 |
| Total Return    |    0.0534 |    0.0298 |    0.0213 |   -0.0113 |
| Tilt Return     |    0.0278 |    0.0071 |   -0.0072 |   -0.0058 |
| Timing Return   |    0      |    0      |    0      |    0      |

---

## get_minimum_variance_weights
Calculate the weights of the minimum variance portfolio: the fully invested portfolio of the Toolkit's assets with the lowest volatility.

The minimum variance portfolio is the fully invested portfolio with the lowest volatility. It uses only the covariance matrix, not the expected returns, so the estimation error of the expected returns does not enter it.

The weights minimize w'Σw subject to the weights summing to one and lying between the minimum and maximum weight, where Σ is the annualized covariance matrix of the returns.

An L2 regularization γ adds the penalty γ w'w, so the weights minimize w'(Σ + γI)w, a ridge on the weights. With the weights summing to one, w'w is the squared distance from the equal weights plus 1/N, so a higher γ moves the portfolio towards equal weights, which tempers the estimation error in Σ.

The optimizer never looks at expected returns, so a high weight reflects a low variance and low co-movement with the other assets in the sample, not a good return, and an asset with a poor expected return can still hold a large weight. With the default bounds the weights are long only and fully invested, and the result is only as reliable as the covariance it is built from, so a large weight on an asset with a short or calm history reflects that history rather than a lasting safety.

**Also known as:** global minimum variance portfolio, GMV, lowest risk portfolio.

**References:**

- paper | Markowitz, H. (1952). "Portfolio Selection." The Journal of Finance, 7(1), 77-91.
- paper | DeMiguel, V., Garlappi, L., Nogales, F. J. and Uppal, R. (2009). "A Generalized Approach to Portfolio Optimization: Improving Performance by Constraining Portfolio Norms." Management Science, 55(5), 798-812.
- paper | Hoerl, A. E. and Kennard, R. W. (1970). "Ridge Regression: Biased Estimation for Nonorthogonal Problems." Technometrics, 12(1), 55-67.
- paper | Lobo, M. S., Fazel, M. and Boyd, S. (2007). "Portfolio Optimization with Linear and Fixed Transaction Costs." Annals of Operations Research, 152(1), 341-365.
- library | Referenced against PyPortfolioOpt's [EfficientFrontier.min_volatility](https://pyportfolioopt.readthedocs.io/en/latest/MeanVariance.html#pypfopt.efficient_frontier.EfficientFrontier.min_volatility){:target="_blank"}
- library | Referenced against PyPortfolioOpt's [objective_functions.L2_reg](https://pyportfolioopt.readthedocs.io/en/latest/MeanVariance.html#pypfopt.objective_functions.L2_reg){:target="_blank"}
- library | Referenced against skfolio's [MeanRisk](https://skfolio.org/generated/skfolio.optimization.MeanRisk.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The frequency of the returns the covariance matrix is estimated from. Options
are: "daily" (daily returns), "weekly" (weekly returns), "monthly" (monthly returns), "quarterly"
(quarterly returns), "yearly" (yearly returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio, 0 for a market neutral one (which needs a negative
minimum_weight). At 0 the portfolio with the lowest variance holds nothing,
so all weights are 0. The rest, 1 minus the net exposure, is a Cash row at
the risk free rate (negative when borrowed above one), which the Portfolio's
Expected Return and Sharpe Ratio include. Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover or transaction cost needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>l2_regularization (float, optional):</u> The weight γ of the L2 penalty γ w'w on
the weights, in annualized variance units, which pulls the portfolio
towards equal weights and spreads it over more assets, e.g. 0.05. It is
PyPortfolioOpt's L2_reg gamma on an annualized covariance matrix; on a
covariance matrix per period, that gamma is γ divided by the number of
periods in a year. Defaults to 0, no penalty.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution (the share of the portfolio's
volatility). Returns and volatilities are annualized.

**Notes:**

- The returns are taken between the periods in which every asset has a return: a
period in which one market is closed is left out and the returns of the other
assets in it are carried, compounded, into the next period. An asset with a short
history shortens the sample of all assets, which a logged warning names with the
dates the sample covers.
- The returns are in each asset's own listing currency, not converted; a logged
warning names the currencies when they differ.
- The expected returns are the historical average returns, annualized; the Sharpe
ratios use the average risk free rate over the same periods.
- Every optimizer with weight bounds takes the same constraints. Sector and
country bounds limit the total weight of the assets in a group (an asset
without a sector or country, such as the benchmark, is in none). With
`look_through=True` they limit what the assets hold instead, as
`get_look_through_exposure` shows it: a fund counts towards each sector or
country by its share in the fund, $$\sum_{i=1}^{N} s_{i,g} \cdot w_{i}$$ (shares that sum to
more than one scaled down, the part a fund leaves out as "Other"), the benchmark
included when it is a fund, and an asset without such data as "Unclassified",
which a logged warning names. An asset without any fund data counts by its
profile, as a stock does; a logged warning names it when the profile marks it
as a fund or does not tell it from one. A gross
exposure limit is linearized with one extra variable $$t_{i} \geq \left\lvert w_{i}\right\rvert$$ per asset
($$t_{i} \geq w_{i}$$, $$t_{i} \geq -w_{i}$$ and $$\sum_{i=1}^{N} t_{i}$$ at most the limit), so the solution stays exact. A
maximum turnover from the current weights is linearized the same way, with one
variable $$d_{i} \geq \left\lvert w_{i} - w_{0,i}\right\rvert$$ per asset and $$\sum_{i=1}^{N} d_{i}$$ at most the limit (Lobo, Fazel and
Boyd, 2007). A combination of constraints no portfolio can meet raises an
error before the optimization runs.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_minimum_variance_weights(
    sector_bounds={"Healthcare": (0, 0.4)}, maximum_weight={"XOM": 0.15}
)
```

Which returns:

|           |   Weight |   Expected Return |   Volatility |   Sharpe Ratio |   Risk Contribution |
|:----------|---------:|------------------:|-------------:|---------------:|--------------------:|
| AAPL      |   0.1225 |            0.1932 |       0.2786 |         0.5725 |              0.1683 |
| MSFT      |   0.3275 |            0.2017 |       0.2571 |         0.6534 |              0.4499 |
| JNJ       |   0.4    |            0.0987 |       0.1673 |         0.3884 |              0.2624 |
| XOM       |   0.15   |            0.2911 |       0.2702 |         0.9524 |              0.1194 |
| Portfolio |   1      |            0.1729 |       0.1463 |         0.9513 |              1      |

---

## get_maximum_sharpe_weights
Calculate the weights of the maximum Sharpe ratio portfolio.

The maximum Sharpe ratio portfolio is the fully invested portfolio with the highest expected return per unit of volatility above the risk free rate. It is the tangency portfolio, where a line from the risk free rate touches the efficient frontier.

The weights maximize $$\frac{w' \cdot \mu - r_{f}}{\sqrt{w' \cdot \Sigma \cdot w}}$$ subject to the weights summing to one and lying between the minimum and maximum weight, with $$\mu$$ the annualized expected returns, $$\Sigma$$ the annualized covariance matrix and $$r_{f}$$ the risk free rate.

An L2 regularization $$\gamma$$ adds the penalty $$\gamma \cdot w' \cdot w$$ to the variance in the denominator, $$\frac{w' \cdot \mu - r_{f}}{\sqrt{w' \cdot (\Sigma + \gamma \cdot I) \cdot w}}$$, which moves the portfolio towards equal weights.

Read the weights as the mix that the expected returns make most efficient, so the ratio the result reports is an in-sample figure built from those expected returns, not a measured outcome. Compare the weights with the minimum variance portfolio, since the difference is what the expected returns add, and a difference that rests on a few assets with noisy estimates should not be trusted.

**Also known as:** tangency portfolio, optimal risky portfolio, max Sharpe.

**References:**

- paper | Tobin, J. (1958). "Liquidity Preference as Behavior Towards Risk." The Review of Economic Studies, 25(2), 65-86.
- paper | Sharpe, W.F. (1966). "Mutual Fund Performance." The Journal of Business, 39(1), 119-138.
- paper | DeMiguel, V., Garlappi, L., Nogales, F. J. and Uppal, R. (2009). "A Generalized Approach to Portfolio Optimization: Improving Performance by Constraining Portfolio Norms." Management Science, 55(5), 798-812.
- paper | Hoerl, A. E. and Kennard, R. W. (1970). "Ridge Regression: Biased Estimation for Nonorthogonal Problems." Technometrics, 12(1), 55-67.
- library | Referenced against PyPortfolioOpt's [EfficientFrontier.max_sharpe](https://pyportfolioopt.readthedocs.io/en/latest/MeanVariance.html#pypfopt.efficient_frontier.EfficientFrontier.max_sharpe){:target="_blank"}
- library | Referenced against PyPortfolioOpt's [objective_functions.L2_reg](https://pyportfolioopt.readthedocs.io/en/latest/MeanVariance.html#pypfopt.objective_functions.L2_reg){:target="_blank"}
- library | Referenced against skfolio's [MeanRisk](https://skfolio.org/generated/skfolio.optimization.MeanRisk.html){:target="_blank"} (with transaction costs)

**Args:**

- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns. Options are: "mean" (the
historical average), "geometric" (the compounded average), "exponential" (the exponentially weighted
average, recent periods weigh most), "exponential_geometric" (that average compounded over a year),
"capm" (the returns the Capital Asset Pricing Model implies from each asset's beta to the benchmark,
Sharpe, 1964), "bayes_stein" (the averages shrunk towards that of the minimum variance portfolio,
Jorion, 1986), "james_stein" (the averages shrunk towards their grand mean, James and Stein, 1961),
"bodnar_okhrin_parolya" (the averages and their grand mean combined with optimal weights, Bodnar,
Okhrin and Parolya, 2019). Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio, 0 for a market neutral one (which needs a negative
minimum_weight). The rest, 1 minus the net exposure, is a Cash row at the
risk free rate (negative when borrowed above one), which the Portfolio's
Expected Return and Sharpe Ratio include. Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover or transaction cost needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>transaction_cost (float, optional):</u> The cost per unit of weight traded
from the current weights, e.g. 0.001 for 10 basis points, subtracted once
from the portfolio's annualized expected return. It adds a Transaction
Cost column, the cost times &#124;w_i - w0_i&#124; per asset and their sum for the
portfolio, whose Expected Return and Sharpe Ratio are after it. Defaults
to 0.
- <u>l2_regularization (float, optional):</u> The weight γ of the L2 penalty γ w'w on
the weights, in annualized variance units, which pulls the portfolio
towards equal weights and spreads it over more assets, e.g. 0.05. It is
PyPortfolioOpt's L2_reg gamma on an annualized covariance matrix; on a
covariance matrix per period, that gamma is γ divided by the number of
periods in a year. Defaults to 0, no penalty.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution. Returns and volatilities are
annualized.

**Notes:**

- The expected returns are the noisiest input of the optimization, so with the
historical averages the weights tend to concentrate in the assets that happened
to do best. A maximum weight, the CAPM or shrunk (Bayes-Stein, James-Stein,
Bodnar-Okhrin-Parolya) expected returns or the Black-Litterman returns temper
that.
- A transaction cost lowers the expected return of the portfolio by the cost
times the turnover from the current weights, so the optimizer only trades when
the gain in Sharpe ratio pays for it. The cost
is taken once from an annualized return, which spreads it over a year of
holding the portfolio. The Portfolio row shows the expected return and Sharpe
ratio after the cost, the ones the optimizer maximized.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_maximum_sharpe_weights(maximum_weight=0.4)
```

Which returns:

|           |   Weight |   Expected Return |   Volatility |   Sharpe Ratio |   Risk Contribution |
|:----------|---------:|------------------:|-------------:|---------------:|--------------------:|
| AAPL      |   0.0293 |            0.1933 |       0.2786 |         0.5727 |              0.0287 |
| MSFT      |   0.3129 |            0.2017 |       0.2572 |         0.6532 |              0.3207 |
| JNJ       |   0.2578 |            0.0984 |       0.1673 |         0.3867 |              0.1137 |
| XOM       |   0.4    |            0.291  |       0.2702 |         0.9522 |              0.5369 |
| Portfolio |   1      |            0.2105 |       0.1568 |         1.1275 |              1      |

---

## get_mean_variance_weights
Calculate the weights of a mean-variance efficient portfolio.

A mean-variance efficient portfolio is one that no other portfolio beats on both expected return and volatility (Markowitz, 1952). With a target return, it is the portfolio with the lowest volatility that expects at least that return. With a target volatility σ*, it is the portfolio with the highest expected return whose annualized volatility is at most σ*: max w'μ subject to w'Σw ≤ σ*². Without either, it is the portfolio that maximizes the investor's utility, the expected return minus half the risk aversion times the variance: w'μ - (λ/2) w'Σw.

An L2 regularization γ adds the penalty γ w'w, which moves the portfolio towards equal weights: with a target return the weights minimize w'(Σ + γI)w, the utility becomes w'μ - (λ/2) w'Σw - γ w'w and with a target volatility the weights maximize w'μ - γ w'w, with the volatility limit still on w'Σw.

Above the minimum variance portfolio, a higher target return or a lower risk aversion gives a portfolio with more volatility, so the weights trace the frontier as the setting moves. Read a single set of weights against the return and volatility it reports rather than against another method's weights, because a different setting puts the same method at a different point of the frontier.

**Also known as:** Markowitz portfolio, efficient portfolio, quadratic utility portfolio.

**References:**

- paper | Markowitz, H. (1952). "Portfolio Selection." The Journal of Finance, 7(1), 77-91.
- paper | Merton, R. C. (1972). "An Analytic Derivation of the Efficient Portfolio Frontier." Journal of Financial and Quantitative Analysis, 7(4), 1851-1872.
- paper | DeMiguel, V., Garlappi, L., Nogales, F. J. and Uppal, R. (2009). "A Generalized Approach to Portfolio Optimization: Improving Performance by Constraining Portfolio Norms." Management Science, 55(5), 798-812.
- paper | Hoerl, A. E. and Kennard, R. W. (1970). "Ridge Regression: Biased Estimation for Nonorthogonal Problems." Technometrics, 12(1), 55-67.
- library | Referenced against PyPortfolioOpt's [EfficientFrontier.efficient_return](https://pyportfolioopt.readthedocs.io/en/latest/MeanVariance.html#pypfopt.efficient_frontier.EfficientFrontier.efficient_return){:target="_blank"} (target return)
- library | Referenced against PyPortfolioOpt's [EfficientFrontier.efficient_risk](https://pyportfolioopt.readthedocs.io/en/latest/MeanVariance.html#pypfopt.efficient_frontier.EfficientFrontier.efficient_risk){:target="_blank"} (target volatility)
- library | Referenced against PyPortfolioOpt's [EfficientFrontier.max_quadratic_utility](https://pyportfolioopt.readthedocs.io/en/latest/MeanVariance.html#pypfopt.efficient_frontier.EfficientFrontier.max_quadratic_utility){:target="_blank"} (risk aversion)
- library | Referenced against PyPortfolioOpt's [objective_functions.L2_reg](https://pyportfolioopt.readthedocs.io/en/latest/MeanVariance.html#pypfopt.objective_functions.L2_reg){:target="_blank"}

**Args:**

- <u>target_return (float &#124; None, optional):</u> The annualized return the portfolio must
at least expect, e.g. 0.12 for 12%, with the cash of a net exposure other than one
at the risk free rate. Defaults to None, which uses the target
volatility or the risk aversion.
- <u>risk_aversion (float, optional):</u> The investor's risk aversion λ; higher values
give less risky portfolios. Not used with a target return or target
volatility. Defaults to 2.5.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns. Options are: "mean" (the
historical average), "geometric" (the compounded average), "exponential" (the exponentially weighted
average, recent periods weigh most), "exponential_geometric" (that average compounded over a year),
"capm" (the returns the Capital Asset Pricing Model implies from each asset's beta to the benchmark,
Sharpe, 1964), "bayes_stein" (the averages shrunk towards that of the minimum variance portfolio,
Jorion, 1986), "james_stein" (the averages shrunk towards their grand mean, James and Stein, 1961),
"bodnar_okhrin_parolya" (the averages and their grand mean combined with optimal weights, Bodnar,
Okhrin and Parolya, 2019). Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio, 0 for a market neutral one (which needs a negative
minimum_weight). The rest, 1 minus the net exposure, is a Cash row at the
risk free rate (negative when borrowed above one), which the Portfolio's
Expected Return and Sharpe Ratio include. Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover or transaction cost needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>transaction_cost (float, optional):</u> The cost per unit of weight traded
from the current weights, e.g. 0.001 for 10 basis points, subtracted once
from the portfolio's annualized expected return. It adds a Transaction
Cost column, the cost times &#124;w_i - w0_i&#124; per asset and their sum for the
portfolio, whose Expected Return and Sharpe Ratio are after it. Defaults
to 0.
- <u>target_volatility (float &#124; None, optional):</u> The highest annualized volatility
of the portfolio (the volatility per period times the square root of the
number of periods in a year), e.g. 0.15 for 15%. Cannot be combined with
a target return. Defaults to None, which uses the target return or the
risk aversion.
- <u>l2_regularization (float, optional):</u> The weight γ of the L2 penalty γ w'w on
the weights, in annualized variance units, which pulls the portfolio
towards equal weights and spreads it over more assets, e.g. 0.05. It is
PyPortfolioOpt's L2_reg gamma on an annualized covariance matrix; on a
covariance matrix per period, that gamma is γ divided by the number of
periods in a year. Defaults to 0, no penalty.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution.

**Notes:**

- The target return is a lower bound on the expected return, as on the efficient
frontier of Markowitz (1952) and Merton (1972): a target below the return of the
minimum variance portfolio within the constraints gives that portfolio. A target
above the highest return the assets can reach within the constraints raises an
error that states that return.
- A target volatility below that of the minimum variance portfolio within the
constraints raises an error that states that volatility. Above the volatility
of the highest return portfolio the target does not bind, and that portfolio
is returned.
- A target return and a target volatility together are refused: on the efficient
frontier the one fixes the other.
- The default risk aversion is 2.5.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_mean_variance_weights(
    target_return=0.3, minimum_weight=-0.5, gross_exposure=1.6
)
```

Which returns:

|           |   Weight |   Expected Return |   Volatility |   Sharpe Ratio |   Risk Contribution |
|:----------|---------:|------------------:|-------------:|---------------:|--------------------:|
| AAPL      |   0.0057 |            0.1932 |       0.2786 |         0.5725 |              0.0027 |
| MSFT      |   0.4234 |            0.2017 |       0.2571 |         0.6534 |              0.2149 |
| JNJ       |  -0.2459 |            0.0987 |       0.1673 |         0.3884 |              0.0022 |
| XOM       |   0.8168 |            0.2911 |       0.2702 |         0.9524 |              0.7803 |
| Portfolio |   1      |            0.3    |       0.2521 |         1.0561 |              1      |

---

## get_efficient_frontier
Calculate the efficient frontier: the portfolios with the lowest volatility for every level of expected return, and their weights.

The efficient frontier of Markowitz (1952) is the set of portfolios with the lowest volatility for each level of expected return, from the minimum variance portfolio up to the highest return the weight bounds allow. Every portfolio below the frontier takes more risk than needed for its return. It answers what the best attainable trade-off between risk and return is for a set of assets, and how far a given portfolio is from it.

The formula for each portfolio on the efficient frontier minimizes the variance for a target return:

$$
\text{Portfolio Variance} = w^{T} \cdot \Sigma \cdot w
$$

$$
w^{T} \cdot \mu = \text{Target Return}
$$

$$
\sum_{i=1}^{N} w_{i} = 1
$$

Where w are the weights of the N assets, $$\Sigma$$ their covariance matrix and $$\mu$$ their expected returns, both from the chosen estimators and annualized, and the Target Return runs in evenly spaced steps (20 by default) from the return of the minimum variance portfolio to the highest attainable one. Weight bounds, sector and country bounds, net and gross exposure and a maximum turnover from the current weights constrain every portfolio. The table shows each portfolio's expected return, volatility, Sharpe ratio and weights. Merton (1972) derives the unconstrained frontier in closed form; with bounds it is found numerically.

An L2 regularization gamma moves every portfolio towards equal weights, while the volatility shown stays the square root of the variance above. The formula for the regularized objective is as follows:

$$
\text{Objective} = w^{T} \cdot (\Sigma + \gamma \cdot I) \cdot w
$$

Where I is the identity matrix. DeMiguel, Garlappi, Nogales and Uppal (2009) show that constraining the norm of the weights this way, a ridge penalty in the sense of Hoerl and Kennard (1970), improves the out-of-sample performance of optimized portfolios.

Read the frontier from left to right: each step up in return costs more volatility than the one before, and the portfolio with the highest Sharpe ratio is the tangency portfolio, the one to combine with cash. A current portfolio that lies well below the frontier can reach the same return with less risk. The frontier is only as good as its inputs: Michaud (1989) calls mean-variance optimizers estimation-error maximizers, as they put the largest weights on the assets whose expected returns are most overestimated, so a frontier from historical means looks far better on paper than it turns out. Small changes in expected returns move the weights a lot, which shrinkage covariance estimators, expected return estimators, weight bounds and the L2 regularization dampen. The mean-risk weights, the Black-Litterman weights and the risk parity weights of the same module are alternatives that lean less on expected returns.

**Also known as:** Markowitz frontier, mean-variance frontier, risk-return frontier.

**References:**

- paper | Markowitz, H. (1952). "Portfolio Selection." The Journal of Finance, 7(1), 77-91.
- paper | Merton, R.C. (1972). "An Analytic Derivation of the Efficient Portfolio Frontier." The Journal of Financial and Quantitative Analysis, 7(4), 1851-1872. [https://doi.org/10.2307/2329621](https://doi.org/10.2307/2329621){:target="_blank"}
- paper | Michaud, R.O. (1989). "The Markowitz Optimization Enigma: Is 'Optimized' Optimal?" Financial Analysts Journal, 45(1), 31-42. [https://doi.org/10.2469/faj.v45.n1.31](https://doi.org/10.2469/faj.v45.n1.31){:target="_blank"}
- paper | DeMiguel, V., Garlappi, L., Nogales, F. J. and Uppal, R. (2009). "A Generalized Approach to Portfolio Optimization: Improving Performance by Constraining Portfolio Norms." Management Science, 55(5), 798-812.
- paper | Hoerl, A. E. and Kennard, R. W. (1970). "Ridge Regression: Biased Estimation for Nonorthogonal Problems." Technometrics, 12(1), 55-67.
- library | Referenced against PyPortfolioOpt's [objective_functions.L2_reg](https://pyportfolioopt.readthedocs.io/en/latest/MeanVariance.html#pypfopt.objective_functions.L2_reg){:target="_blank"}

**Args:**

- <u>points (int, optional):</u> The number of portfolios on the frontier. Defaults to 20.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns. Options are: "mean" (the
historical average), "geometric" (the compounded average), "exponential" (the exponentially weighted
average, recent periods weigh most), "exponential_geometric" (that average compounded over a year),
"capm" (the returns the Capital Asset Pricing Model implies from each asset's beta to the benchmark,
Sharpe, 1964), "bayes_stein" (the averages shrunk towards that of the minimum variance portfolio,
Jorion, 1986), "james_stein" (the averages shrunk towards their grand mean, James and Stein, 1961),
"bodnar_okhrin_parolya" (the averages and their grand mean combined with optimal weights, Bodnar,
Okhrin and Parolya, 2019). Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio, 0 for a market neutral one (which needs a negative
minimum_weight). At 0 the portfolio with the lowest variance holds nothing,
so the first portfolio of the frontier has all weights 0 and no Sharpe ratio
(NaN). The rest, 1 minus the net exposure, earns the risk free rate
(borrowed at it above one) in the Expected Return and Sharpe Ratio. Defaults
to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover or transaction cost needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>l2_regularization (float, optional):</u> The weight γ of the L2 penalty γ w'w on
the weights, in annualized variance units, which pulls the portfolio
towards equal weights and spreads it over more assets, e.g. 0.05. It is
PyPortfolioOpt's L2_reg gamma on an annualized covariance matrix; on a
covariance matrix per period, that gamma is γ divided by the number of
periods in a year. Defaults to 0, no penalty.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per portfolio on the frontier (numbered from the lowest risk), its
annualized Expected Return, Volatility and Sharpe Ratio and the weight per asset.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_efficient_frontier(points=5)
```

Which returns:

|   Portfolio |   Expected Return |   Volatility |   Sharpe Ratio |   AAPL |   MSFT |    JNJ |    XOM |
|------------:|------------------:|-------------:|---------------:|-------:|-------:|-------:|-------:|
|           1 |            0.1575 |       0.135  |         0.9166 | 0.0212 | 0.2166 | 0.5821 | 0.1801 |
|           2 |            0.1909 |       0.1439 |         1.0917 | 0.0178 | 0.265  | 0.388  | 0.3292 |
|           3 |            0.2243 |       0.1679 |         1.1349 | 0.0145 | 0.3133 | 0.194  | 0.4782 |
|           4 |            0.2576 |       0.2016 |         1.111  | 0.0111 | 0.3616 | 0      | 0.6274 |
|           5 |            0.291  |       0.2702 |         0.9522 | 0      | 0      | 0      | 1      |

---

## get_risk_parity_weights
Calculate the risk parity weights: the portfolio in which every asset contributes the same share of the volatility, or the share set by a risk budget.

Risk parity is the portfolio in which every asset contributes the same share of the risk, or the share set by a risk budget. Volatile assets get smaller weights, and correlated assets share their risk budget, so no single asset dominates the portfolio's risk. Risk parity needs no expected returns, which are the inputs mean-variance analysis is most sensitive to, and spreads the risk where an equally weighted portfolio spreads the capital (Maillard, Roncalli and Teïletche, 2010). The risk contribution of an asset is its weight times the derivative of the risk measure by that weight; for the measures here, which double when every weight doubles, the contributions add up to the risk of the portfolio, and risk parity sets each to its budget, an equal share by default. For a risk measure other than the volatility, the weights are those of the y that minimizes the measure subject to a logarithmic barrier on the budgets, scaled to sum to one (Roncalli, 2013), which makes the problem convex.

The Volatility Risk Parity gives every asset the same share, or its budgeted share, of the volatility of the portfolio from the covariance estimate. It is the equal risk contribution portfolio of Maillard, Roncalli and Teiletche (2010), whose volatility lies between that of the minimum variance and that of the equally weighted portfolio.

The formula for the Volatility Risk Parity sets the risk contribution $$\text{RC}_{i}$$ of every asset, with $$w_{i}$$ its weight, $$\Sigma$$ the annualized covariance matrix and $$\sigma_{p}$$ the volatility of the portfolio of the N assets, to its budget $$b_{i}$$ times $$\sigma_{p}$$:

$$
\sigma_{p} = \sqrt{\sum_{i=1}^{N} \sum_{j=1}^{N} w_{i} \cdot w_{j} \cdot \Sigma_{i,j}}
$$

$$
\text{RC}_{i} = \frac{w_{i} \cdot \sum_{j=1}^{N} \Sigma_{i,j} \cdot w_{j}}{\sigma_{p}}
$$

$$
\text{RC}_{i} = b_{i} \cdot \sigma_{p}
$$

Spinu (2013) showed that the weights follow from the y that minimizes a convex function F, scaled to sum to one:

$$
F(y) = \frac{\sum_{i=1}^{N} \sum_{j=1}^{N} y_{i} \cdot y_{j} \cdot \Sigma_{i,j}}{2} - \sum_{i=1}^{N} b_{i} \cdot \ln\left(y_{i}\right)
$$

$$
w_{i} = \frac{y_{i}}{\sum_{j=1}^{N} y_{j}}
$$

With equal correlations, the weights are proportional to the inverse volatilities; otherwise assets that correlate with the rest get less.

The Mean Absolute Deviation Risk Parity gives every asset the same share, or its budgeted share, of the mean absolute deviation of the portfolio returns from their mean (Konno and Yamazaki, 1991).

The formula for the Mean Absolute Deviation Risk Parity starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and $$\mu_{p}$$ their average, and sets the risk contribution $$\text{RC}_{i}$$ of every asset, its weight times the derivative of MAD by that weight, to its budget $$b_{i}$$ times MAD:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{MAD} = \frac{\sum_{t=1}^{T} \left\lvert X_{t} - \mu_{p}\right\rvert}{T}
$$

$$
\text{RC}_{i} = b_{i} \cdot \text{MAD}
$$

Deviations count in proportion to their size, so the weights depend less on a few extreme periods than those of the Volatility Risk Parity.

The Semideviation Risk Parity gives every asset the same share, or its budgeted share, of the downside deviation of the portfolio below a return of zero (Sortino and Price, 1994), so only the periods in which the portfolio loses count.

The formula for the Semideviation Risk Parity starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and sets the risk contribution $$\text{RC}_{i}$$ of every asset, its weight times the derivative of SD by that weight, to its budget $$b_{i}$$ times SD:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{SD} = \sqrt{\frac{\sum_{t=1}^{T} \min\left(X_{t}, 0\right)^{2}}{T}}
$$

$$
\text{RC}_{i} = b_{i} \cdot \text{SD}
$$

Assets that lose when the portfolio loses get smaller weights, while upside swings do not count against an asset.

The Lower Partial Moment Risk Parity gives every asset the same share, or its budgeted share, of the first lower partial moment of the portfolio below a return of zero, its average shortfall (Bawa, 1975).

The formula for the Lower Partial Moment Risk Parity starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and sets the risk contribution $$\text{RC}_{i}$$ of every asset, its weight times the derivative of LPM by that weight, to its budget $$b_{i}$$ times LPM:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{LPM} = \frac{\sum_{t=1}^{T} \max\left(-X_{t}, 0\right)}{T}
$$

$$
\text{RC}_{i} = b_{i} \cdot \text{LPM}
$$

Shortfalls count in proportion to their size, so deep losses weigh less than in the Semideviation Risk Parity.

The Gini Mean Difference Risk Parity gives every asset the same share, or its budgeted share, of the Gini mean difference of the portfolio, the average absolute difference between its returns in two periods (Yitzhaki, 1982).

The formula for the Gini Mean Difference Risk Parity starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and sets the risk contribution $$\text{RC}_{i}$$ of every asset, its weight times the derivative of GMD by that weight, to its budget $$b_{i}$$ times GMD:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{GMD} = \frac{\sum_{s=1}^{T} \sum_{t=1}^{T} \left\lvert X_{s} - X_{t}\right\rvert}{T \cdot (T - 1)}
$$

$$
\text{RC}_{i} = b_{i} \cdot \text{GMD}
$$

It spreads the dispersion of the returns like the Volatility Risk Parity, with absolute rather than squared differences.

The Tail Gini Risk Parity gives every asset the same share, or its budgeted share, of the Tail Gini of the portfolio, a loss measure of the worst $$\alpha$$ share of the returns that also counts how far the losses within that tail spread out (Furman, Wang and Zitikis, 2017; Cajas, 2021).

The formula for the Tail Gini Risk Parity starts from the Conditional Value at Risk $$\text{CVaR}(\alpha_{j})$$ of the portfolio returns $$X_{t}$$, the sum of the weights $$w_{i}$$ times the returns $$r_{i,t}$$ of the N assets, at $$m = 100$$ tail probabilities $$\alpha_{1}$$ to $$\alpha_{m} = \alpha$$ spaced evenly from 0.0001, weighed with the coefficients $$c_{j}$$, the middle one for every j from 2 to $$m - 1$$, and sets the risk contribution $$\text{RC}_{i}$$ of every asset, its weight times the derivative of TG by that weight, to its budget $$b_{i}$$ times TG:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{TG} = \sum_{j=1}^{m} c_{j} \cdot \text{CVaR}(\alpha_{j})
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

$$
\text{RC}_{i} = b_{i} \cdot \text{TG}
$$

The assets behind the very worst periods of the portfolio get the smallest weights.

The Conditional Value at Risk Range Parity gives every asset the same share, or its budgeted share, of the Conditional Value at Risk of the losses plus that of the gains of the portfolio, the width of both tails of its returns (Cajas, 2021).

The formula for the Conditional Value at Risk Range Parity starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and the tail probabilities $$p_{t}$$ of the lowest returns and $$q_{t}$$ of the highest: $$\frac{1}{\alpha \cdot T}$$ for each of the $$\left\lfloor \alpha \cdot T\right\rfloor$$ returns furthest in the tail, what is left of a total of 1 for the next one and zero for the others, with $$\alpha$$ the tail probability. It sets the risk contribution $$\text{RC}_{i}$$ of every asset, its weight times the derivative of the range by that weight, to its budget $$b_{i}$$ times the range:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{CVaR Range} = \sum_{t=1}^{T} q_{t} \cdot X_{t} - \sum_{t=1}^{T} p_{t} \cdot X_{t}
$$

$$
\text{RC}_{i} = b_{i} \cdot \text{CVaR Range}
$$

Extreme gains count against an asset as much as extreme losses.

The Tail Gini Range Risk Parity gives every asset the same share, or its budgeted share, of the Tail Gini of the losses plus that of the gains of the portfolio, the width of both tails with the most extreme returns weighing most (Cajas, 2021).

The formula for the Tail Gini Range Risk Parity starts from the portfolio returns $$X_{t}$$, the sum of the weights $$w_{i}$$ times the returns $$r_{i,t}$$ of the N assets, and the Conditional Value at Risk of the returns and of the returns with the sign turned at $$m = 100$$ tail probabilities $$\alpha_{1}$$ to $$\alpha_{m} = \alpha$$ spaced evenly from 0.0001, weighed with the coefficients $$c_{j}$$, the middle one for every j from 2 to $$m - 1$$, and sets the risk contribution $$\text{RC}_{i}$$ of every asset, its weight times the derivative of the range by that weight, to its budget $$b_{i}$$ times the range:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{TG Range} = \sum_{j=1}^{m} c_{j} \cdot (\text{CVaR}(X, \alpha_{j}) + \text{CVaR}(-X, \alpha_{j}))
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

$$
\text{RC}_{i} = b_{i} \cdot \text{TG Range}
$$

Like the Conditional Value at Risk Range Parity it counts both tails, with the most extreme returns weighing more.

The Ulcer Index Risk Parity gives every asset the same share, or its budgeted share, of the Ulcer Index of the portfolio, the root mean square of the drawdowns of its uncompounded cumulative return (Martin and McCann, 1989).

The formula for the Ulcer Index Risk Parity starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, and its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$, the highest Y up to t and at least zero, and sets the risk contribution $$\text{RC}_{i}$$ of every asset, its weight times the derivative of UI by that weight, to its budget $$b_{i}$$ times UI:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

$$
\text{UI} = \sqrt{\frac{\sum_{t=1}^{T} D_{t}^{2}}{T}}
$$

$$
\text{RC}_{i} = b_{i} \cdot \text{UI}
$$

The assets that keep the portfolio under water longest get the smallest weights.

The Conditional Value at Risk Parity gives every asset the same share, or its budgeted share, of the expected shortfall of the portfolio, the average loss in its worst $$\alpha$$ share of the periods (Rockafellar and Uryasev, 2000).

The formula for the Conditional Value at Risk Parity starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and the tail probabilities $$p_{t}$$: $$\frac{1}{\alpha \cdot T}$$ for each of the $$\left\lfloor \alpha \cdot T\right\rfloor$$ lowest returns, what is left of a total of 1 for the next one and zero for the others, with $$\alpha$$ the tail probability. It sets the risk contribution $$\text{RC}_{i}$$ of every asset, its weight times its average loss in the tail periods, to its budget $$b_{i}$$ times the CVaR:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{CVaR} = -\sum_{t=1}^{T} p_{t} \cdot X_{t}
$$

$$
\text{RC}_{i} = -w_{i} \cdot \sum_{t=1}^{T} p_{t} \cdot r_{i,t}
$$

$$
\text{RC}_{i} = b_{i} \cdot \text{CVaR}
$$

Assets that fall together with the rest in the worst periods get smaller weights than the Volatility Risk Parity gives them; the tail rests on few periods, so the weights move more from one sample to the next.

The Conditional Drawdown at Risk Parity gives every asset the same share, or its budgeted share, of the average of the deepest $$\alpha$$ share of the drawdowns of the uncompounded cumulative return of the portfolio (Chekhlov, Uryasev and Zabarankin, 2005).

The formula for the Conditional Drawdown at Risk Parity starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$, the highest Y up to t and at least zero, and the tail probabilities $$p_{t}$$: $$\frac{1}{\alpha \cdot T}$$ for each of the $$\left\lfloor \alpha \cdot T\right\rfloor$$ deepest drawdowns, what is left of a total of 1 for the next one and zero for the others, with $$\alpha$$ the tail probability. It sets the risk contribution $$\text{RC}_{i}$$ of every asset, its weight times the derivative of CDaR by that weight, to its budget $$b_{i}$$ times CDaR:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

$$
\text{CDaR} = \sum_{t=1}^{T} p_{t} \cdot D_{t}
$$

$$
\text{RC}_{i} = b_{i} \cdot \text{CDaR}
$$

The assets that drove the deepest falls of the portfolio get the smallest weights; the deepest drawdowns often belong to one episode, so the weights rest on few independent observations.

**Also known as:**

- Volatility Risk Parity: equal risk contribution, ERC, risk budgeting, risk parity
- Mean Absolute Deviation Risk Parity: MAD risk parity, MAD risk budgeting
- Semideviation Risk Parity: downside risk parity, semideviation risk budgeting
- Lower Partial Moment Risk Parity: LPM risk parity
- Gini Mean Difference Risk Parity: GMD risk parity
- Tail Gini Risk Parity: Tail Gini risk budgeting
- Conditional Value at Risk Range Parity: CVaR range risk parity
- Tail Gini Range Risk Parity: Tail Gini range risk budgeting
- Ulcer Index Risk Parity: drawdown risk parity
- Conditional Value at Risk Parity: CVaR risk parity, expected shortfall risk parity, CVaR risk budgeting
- Conditional Drawdown at Risk Parity: CDaR risk parity, drawdown risk budgeting

**References:**

- paper | Volatility Risk Parity: Maillard, S., Roncalli, T. and Teïletche, J. (2010). "The Properties of Equally Weighted Risk Contribution Portfolios." The Journal of Portfolio Management, 36(4), 60-70.
- paper | Volatility Risk Parity: Spinu, F. (2013). "An Algorithm for Computing Risk Parity Weights." SSRN Working Paper.
- paper | Volatility Risk Parity: Richard, J.-C. and Roncalli, T. (2019). "Constrained Risk Budgeting Portfolios: Theory, Algorithms, Applications & Puzzles." arXiv:1902.05710.
- paper | Mean Absolute Deviation Risk Parity, Semideviation Risk Parity, Lower Partial Moment Risk Parity, Gini Mean Difference Risk Parity, Tail Gini Risk Parity, Conditional Value at Risk Range Parity, Tail Gini Range Risk Parity, Ulcer Index Risk Parity, Conditional Value at Risk Parity, Conditional Drawdown at Risk Parity: Roncalli, T. (2013). "Introduction to Risk Parity and Budgeting." Chapman & Hall/CRC, Boca Raton.
- paper | Mean Absolute Deviation Risk Parity: Konno, H. and Yamazaki, H. (1991). "Mean-Absolute Deviation Portfolio Optimization Model and Its Applications to Tokyo Stock Market." Management Science, 37(5), 519-531.
- paper | Semideviation Risk Parity: Sortino, F. A. and Price, L. N. (1994). "Performance Measurement in a Downside Risk Framework." The Journal of Investing, 3(3), 59-64.
- paper | Lower Partial Moment Risk Parity: Bawa, V. S. (1975). "Optimal Rules for Ordering Uncertain Prospects." Journal of Financial Economics, 2(1), 95-121.
- paper | Gini Mean Difference Risk Parity: Yitzhaki, S. (1982). "Stochastic Dominance, Mean Variance, and Gini's Mean Difference." The American Economic Review, 72(1), 178-185.
- paper | Tail Gini Risk Parity: Furman, E., Wang, R. and Zitikis, R. (2017). "Gini-Type Measures of Risk and Variability: Gini Shortfall, Capital Allocations, and Heavy-Tailed Risks." Journal of Banking & Finance, 83, 70-84.
- paper | Tail Gini Risk Parity, Conditional Value at Risk Range Parity, Tail Gini Range Risk Parity: Cajas, D. (2021). "OWA Portfolio Optimization: A Disciplined Convex Programming Framework." SSRN Working Paper 3988927.
- paper | Ulcer Index Risk Parity: Martin, P. G. and McCann, B. B. (1989). "The Investor's Guide to Fidelity Funds." John Wiley & Sons, New York.
- paper | Conditional Value at Risk Parity: Rockafellar, R. T. and Uryasev, S. (2000). "Optimization of Conditional Value-at-Risk." Journal of Risk, 2(3), 21-41.
- paper | Conditional Drawdown at Risk Parity: Chekhlov, A., Uryasev, S. and Zabarankin, M. (2005). "Drawdown Measure in Portfolio Optimization." International Journal of Theoretical and Applied Finance, 8(1), 13-58.
- paper | Mean Absolute Deviation Risk Parity, Lower Partial Moment Risk Parity, Gini Mean Difference Risk Parity, Tail Gini Risk Parity, Conditional Value at Risk Range Parity, Tail Gini Range Risk Parity, Conditional Value at Risk Parity, Conditional Drawdown at Risk Parity: Kelley, J. E. (1960). "The Cutting-Plane Method for Solving Convex Programs." Journal of the Society for Industrial and Applied Mathematics, 8(4), 703-712.
- library | Referenced against skfolio's [RiskBudgeting](https://skfolio.org/generated/skfolio.optimization.RiskBudgeting.html){:target="_blank"} (Volatility Risk Parity)
- library | Referenced against skfolio's [RiskBudgeting](https://skfolio.org/generated/skfolio.optimization.RiskBudgeting.html){:target="_blank"} (other risk measures)
- library | Referenced against Riskfolio-Lib's [Portfolio.rp_optimization](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/portfolio.html#Portfolio.Portfolio.rp_optimization){:target="_blank"} (other risk measures)

**Args:**

- <u>risk_budget (dict[str, float] &#124; None, optional):</u> The share of the risk per
asset, e.g. {"AAPL": 0.4, "MSFT": 0.2, ...}, positive for every asset;
it is scaled to sum to one. A budget that names an asset outside the
portfolio or leaves an asset out raises a ValueError that lists them.
Defaults to None, an equal share for every asset.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); it
cannot be negative. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>risk_measure (str, optional):</u> The risk the assets share. Options are: "volatility" (Volatility Risk
Parity, of the covariance estimator), "mad" (Mean Absolute Deviation Risk Parity, Konno and Yamazaki,
1991), "semideviation" (Semideviation Risk Parity, below a zero return), "lower_partial_moment" (Lower
Partial Moment Risk Parity, below a zero return), "gini_mean_difference" (Gini Mean Difference Risk
Parity, Yitzhaki, 1982), "tail_gini" (Tail Gini Risk Parity, Furman et al., 2017), "cvar_range"
(Conditional Value at Risk Range Parity, of the losses and of the gains), "tail_gini_range" (Tail
Gini Range Risk Parity, of the losses and of the gains), "ulcer_index" (Ulcer Index Risk Parity, of
the uncompounded cumulative return), "cvar" (Conditional Value at Risk Parity, Rockafellar and
Uryasev, 2002), "cdar" (Conditional Drawdown at Risk Parity, Chekhlov et al., 2005). Defaults to
"volatility".
- <u>alpha (float, optional):</u> The tail probability of the CVaR, CDaR, CVaR
range and Tail Gini measures, e.g. 0.05 for the worst 5% of periods.
Defaults to 0.05.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution (of the volatility). With
another risk measure, also that measure (per period, positive for a loss,
named after it, e.g. "CVaR") of every asset on its own and of the portfolio,
and each asset's share of the portfolio's measure, e.g. "CVaR Contribution"
(w_i ∂ρ/∂w_i / ρ(w) with central finite differences).

**Notes:**

- The volatility weights minimize $$\frac{w' \cdot \Sigma \cdot w}{2} - \sum_{i=1}^{N} b_{i} \cdot \ln\left(w_{i}\right)$$ and are scaled to sum to
one (Spinu, 2013). With another risk measure $$\rho$$, the weights minimize $$\rho(y)$$ subject to
$$\sum_{i=1}^{N} b_{i} \cdot \ln\left(y_{i}\right) \geq 0$$ and $$y \geq 0$$, scaled to $$w = \frac{y}{\sum_{i=1}^{N} y_{i}}$$ (Roncalli, 2013):
the measures that are linear programmes, and the Gini mean difference and Tail Gini measures, exactly with
cutting planes (Kelley, 1960), as the concave $$\sum_{i=1}^{N} b_{i} \cdot \ln\left(y_{i}\right)$$ lies below each of its tangents,
which are added as linear constraints where the linear programme's solution needs them; the semideviation
and the Ulcer Index with SLSQP as $$\rho(y) - \sum_{i=1}^{N} b_{i} \cdot \ln\left(y_{i}\right)$$.
- The worst realization and the range are not risk parity measures, as their contributions come from a
single period.
- Weight, sector and country bounds turn it into constrained risk budgeting
(Richard and Roncalli, 2019): the bounds are linear constraints on w = y / Σy,
so the problem stays convex. Where a bound
binds, the risk contributions can no longer all match the budget.
- Risk parity holds long positions only and is fully invested, so it takes no
negative minimum weight and no net or gross exposure.
- The other risk measures are per period of the chosen frequency and taken of the
historical returns, not of the covariance estimator. The CVaR, the CDaR, the
Ulcer Index and the Tail Gini measures follow a few periods and have kinks: at
the optimum the budget holds for one of the slopes on either side of a kink,
while the central finite differences of the contribution column average them,
so that column can differ from the budget by a few percent.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_risk_parity_weights(sector_bounds={"Healthcare": (0, 0.3)})
```

Which returns:

|           |   Weight |   Expected Return |   Volatility |   Sharpe Ratio |   Risk Contribution |
|:----------|---------:|------------------:|-------------:|---------------:|--------------------:|
| AAPL      |   0.1991 |            0.1932 |       0.2786 |         0.5725 |              0.2763 |
| MSFT      |   0.2388 |            0.2017 |       0.2571 |         0.6534 |              0.2816 |
| JNJ       |   0.3    |            0.0987 |       0.1673 |         0.3884 |              0.1575 |
| XOM       |   0.2621 |            0.2911 |       0.2702 |         0.9524 |              0.2846 |
| Portfolio |   1      |            0.1925 |       0.1523 |         1.0429 |              1      |

---

## get_hierarchical_risk_parity_weights
Calculate the Hierarchical Risk Parity (HRP) weights, which split the risk over clusters of similar assets without inverting the covariance matrix.

Hierarchical Risk Parity (López de Prado, 2016) splits the risk over clusters of similar assets. The assets are clustered by their correlations, ordered so that similar assets sit next to each other, and the weight is split top-down between the two halves of every cluster in inverse proportion to their variance. It never inverts the covariance matrix, so it stays stable with many or highly correlated assets, where mean-variance weights become erratic.

The risk of each half is that of its inverse risk portfolio, every asset weighted by the inverse of its own risk: the variance by default, as in the paper, or another risk measure of the historical returns, such as the CVaR, which splits by the losses in the worst periods, or the CDaR, which splits by the drawdowns. Raffinot (2017, 2018) allocates across hierarchical clusters with such measures.

The weight of an asset depends on where its cluster sits in the tree and not on its return: the method uses the covariance matrix and the cluster order, and the returns only when a risk measure other than variance is chosen, so two assets with the same variance can get different weights when they sit in different branches. Read a weight as a branch's share of the whole budget and compare branches rather than single assets, since changing the linkage method changes the tree and so the weights.

**Also known as:** HRP, hierarchical clustering portfolio.

**References:**

- paper | López de Prado, M. (2016). "Building Diversified Portfolios that Outperform Out of Sample." The Journal of Portfolio Management, 42(4), 59-69.
- paper | Raffinot, T. (2017). "Hierarchical Clustering-Based Asset Allocation." The Journal of Portfolio Management, 44(2), 89-99.
- paper | Raffinot, T. (2018). "The Hierarchical Equal Risk Contribution Portfolio." SSRN 3237540.
- library | Referenced against Riskfolio-Lib's [HCPortfolio](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/hcportfolio.html#HCPortfolio.HCPortfolio){:target="_blank"} (HRP)
- library | Referenced against skfolio's [HierarchicalRiskParity](https://skfolio.org/generated/skfolio.optimization.HierarchicalRiskParity.html){:target="_blank"}
- library | Shares similar logic as PyPortfolioOpt's [HRPOpt](https://pyportfolioopt.readthedocs.io/en/latest/OtherOptimizers.html#pypfopt.hierarchical_portfolio.HRPOpt){:target="_blank"}
- library | Shares similar logic as RiskLabAI's [hrp](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/optimization/hrp.py#L169){:target="_blank"}

**Args:**

- <u>linkage_method (str, optional):</u> The linkage of the hierarchical clustering. Options are: "single"
(single linkage), "complete" (complete linkage), "average" (average linkage), "ward" (Ward's
method), "dbht" (the Directed Bubble Hierarchical Tree of Song, Di Matteo and Aste, 2012, on the
TMFG planar graph of the codependence, ordered by the distance itself). Defaults to "single".
- <u>codependence (str, optional):</u> The codependence the assets are clustered on. The rank correlations depend
only on the order of the returns, so a few extreme returns weigh less; the
distance correlation and mutual information also capture non-linear co-movement.
Options are: "pearson" (the linear correlation of the covariance matrix),
"spearman" (the rank correlation of the returns, Spearman, 1904), "kendall" (the
rank correlation τ_b of the returns, Kendall, 1938), "gerber" (co-movements
beyond half a standard deviation, Gerber et al., 2022), "detoned" (the
correlation without the market component, López de Prado, 2020), "distance" (the
distance correlation, Székely et al., 2007, through √(1 - dCor)),
"mutual_information" (through the variation of information, Meilă, 2007),
"lower_tail" (how often two assets fall into their lowest 5% of returns
together, through -ln λ), "absolute_angular" (&#124;ρ&#124; through √(1 - &#124;ρ&#124;), López de
Prado, 2020), "squared_angular" (ρ² through √(1 - ρ²), López de Prado, 2020),
"gnpr" (the rank co-movement and the difference between the return
distributions, θ = 0.5, Marti et al., 2016). Defaults to "pearson".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); it
cannot be negative. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>risk_measure (str, optional):</u> The risk measure of the splits. Options are: "variance" (of the covariance
matrix), "volatility" (of the covariance matrix), "mad" (mean absolute deviation, Konno and
Yamazaki, 1991), "semideviation" (below the minimum acceptable return), "lower_partial_moment"
(first order), "worst_realization" (the worst return), "gini_mean_difference" (Yitzhaki, 1982),
"tail_gini" (Furman et al., 2017), "range" (the best minus the worst return), "cvar_range" (the CVaR
of the losses and of the gains), "tail_gini_range" (the Tail Gini of the losses and of the gains),
"ulcer_index" (of the uncompounded cumulative return), "cvar" (Rockafellar and Uryasev, 2002),
"cdar" (Chekhlov et al., 2005). Defaults to "variance".
- <u>alpha (float, optional):</u> The tail probability of the CVaR, CDaR, CVaR
range and Tail Gini measures, e.g. 0.05 for the worst 5% of periods.
Defaults to 0.05.
- <u>minimum_acceptable_return (float &#124; str, optional):</u> The threshold of the semideviation and the lower
partial moment, as a return per period of the chosen frequency, or "mean" for each asset's average
return. Defaults to 0.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution, and with a risk measure of the
returns, that measure per period (e.g. "CVaR").

**Notes:**

- Weight bounds move each split just enough to keep both halves within the sum of
their assets' bounds.
- The risk measures of the returns are per period of the chosen frequency and not
annualized, and only their ratios between the halves matter. They equal the weights of
Riskfolio-Lib's HCPortfolio and skfolio's HierarchicalRiskParity with the same risk
measure on the same asset order; those cluster on the correlation distance itself
rather than the distance between its columns, which can order the assets differently.
- A split only moves weight between the two halves of a cluster, so sector and
country bounds, which cut across the clusters, do not apply; neither do short
positions or a net or gross exposure, as HRP is long only and fully invested.
- As in the paper, the clustering uses the Euclidean distance between the columns of the correlation distance
matrix √((1 - ρ) / 2): two assets are close when they relate to all the other assets in the same way. Some
libraries cluster on the correlation distance itself, which can order the assets differently.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_hierarchical_risk_parity_weights(maximum_weight={"JNJ": 0.3})
```

Which returns:

|           |   Weight |   Expected Return |   Volatility |   Sharpe Ratio |   Risk Contribution |
|:----------|---------:|------------------:|-------------:|---------------:|--------------------:|
| AAPL      |   0.1287 |            0.1932 |       0.2786 |         0.5725 |              0.1307 |
| MSFT      |   0.1511 |            0.2017 |       0.2571 |         0.6534 |              0.1184 |
| JNJ       |   0.3    |            0.0987 |       0.1673 |         0.3884 |              0.1503 |
| XOM       |   0.4201 |            0.2911 |       0.2702 |         0.9524 |              0.6006 |
| Portfolio |   1      |            0.2073 |       0.1569 |         1.1059 |              1      |

---

## get_schur_complementary_weights
Calculate the Schur Complementary Allocation weights, which run from Hierarchical Risk Parity (γ = 0) towards the minimum variance portfolio (γ near 1).

Schur Complementary Allocation (Cotton, 2024) unifies Hierarchical Risk Parity and the minimum variance portfolio. Hierarchical Risk Parity splits every cluster between its two halves by their own variances and ignores how the two halves move together; the minimum variance portfolio uses exactly that, through the Schur complements of the inverse covariance matrix, but becomes unstable when the covariance matrix is noisy. Schur Complementary Allocation augments the covariance block of each half with a share γ of what the other half tells about it, and then splits as Hierarchical Risk Parity does on the augmented blocks.

The formula for the Schur Complementary Allocation of a cluster is as follows:

$$
A_{c} = A - \gamma \cdot B \cdot D^{-1} \cdot B'
$$

$$
\tilde{A} = \left(I - \gamma \cdot B \cdot D^{-1} \cdot M'\right)^{-1} \cdot A_{c}
$$

$$
\tilde{A}^{-1} \cdot 1 = A_{c}^{-1} \cdot \left(1 - \gamma \cdot B \cdot D^{-1} \cdot M' \cdot 1\right)
$$

$$
\alpha = 1 - \frac{\text{Var}_{\text{IV}}(\tilde{A})}{\text{Var}_{\text{IV}}(\tilde{A}) + \text{Var}_{\text{IV}}(\tilde{D})}
$$

Where A and D are the covariance blocks of the two halves of a cluster and B the block between them, M the step-up matrix that spreads the assets of the other half over those of this one (the identity for halves of equal size), 1 a vector of ones and $$\text{Var}_{\text{IV}}$$ the variance of the inverse variance portfolio of a block. $$\tilde{A}$$ is made symmetric, and its inverse times a vector of ones gives the minimum variance weights of the half up to a scale. $$\tilde{D}$$ is the same for the other half and $$\alpha$$ is the share of the first half.

The halves are then split further on Ã and D̃. The assets are clustered and ordered as in Hierarchical Risk Parity, so γ = 0 gives its weights.

Set against the Hierarchical Risk Parity weights, which the method reduces to at zero, the difference is what the cross-half covariance adds to each split; set against the minimum variance weights, which it moves towards as the share rises, it shows how far the split stays from the full information. A large swing between two runs with different shares means the cross-half block carries much of the result, so check that the result is not driven by a small, noisy block.

**Also known as:** Schur complementary portfolio, Schur allocation.

**References:**

- paper | Cotton, P. (2024). "Schur Complementary Allocation: A Unification of Hierarchical Risk Parity and Minimum Variance Portfolios." arXiv 2411.05807.
- paper | López de Prado, M. (2016). "Building Diversified Portfolios that Outperform Out of Sample." The Journal of Portfolio Management, 42(4), 59-69.
- library | Referenced against skfolio's [SchurComplementary](https://skfolio.org/generated/skfolio.optimization.SchurComplementary.html){:target="_blank"}

**Args:**

- <u>gamma (float, optional):</u> How much of the covariance between the halves of a
cluster the splits use, between 0 (Hierarchical Risk Parity) and 1.
Defaults to 0.5.
- <u>linkage_method (str, optional):</u> The linkage of the hierarchical clustering, as in Hierarchical Risk
Parity. Options are: "single" (single linkage), "complete" (complete linkage), "average" (average
linkage), "ward" (Ward's method), "dbht" (the Directed Bubble Hierarchical Tree of Song, Di Matteo
and Aste, 2012). Defaults to "single".
- <u>codependence (str, optional):</u> The codependence the assets are clustered on (see
get_hierarchical_risk_parity_weights). Defaults to. Options are: "pearson" (the
linear correlation of the covariance matrix), "spearman" (the rank correlation
of the returns, Spearman, 1904), "kendall" (the rank correlation τ_b of the
returns, Kendall, 1938), "gerber" (co-movements beyond half a standard
deviation, Gerber et al., 2022), "detoned" (the correlation without the market
component, López de Prado, 2020), "distance" (the distance correlation, Székely
et al., 2007, through √(1 - dCor)), "mutual_information" (through the variation
of information, Meilă, 2007), "lower_tail" (how often two assets fall into their
lowest 5% of returns together, through -ln λ), "absolute_angular" (&#124;ρ&#124; through
√(1 - &#124;ρ&#124;), López de Prado, 2020), "squared_angular" (ρ² through √(1 - ρ²),
López de Prado, 2020), "gnpr" (the rank co-movement and the difference between
the return distributions, θ = 0.5, Marti et al., 2016). Defaults to "pearson".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix (see
get_hierarchical_risk_parity_weights). A shrinkage estimator such as "ledoit_wolf" keeps the
augmented blocks positive definite at a higher gamma. Defaults to. Options are: "sample" (the sample
covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled identity, Ledoit and Wolf, 2004),
"ledoit_wolf_constant_correlation" (shrunk towards the average correlation, Ledoit and Wolf, 2004),
"ledoit_wolf_single_factor" (shrunk towards the covariance that the benchmark as a single factor
implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating Shrinkage, Chen et al., 2010), "shrunk"
(a fixed 10% towards the scaled identity), "semicovariance" (the co-movement below a zero return,
Estrada, 2008), "exponential" (exponentially weighted, recent periods weigh most, RiskMetrics),
"denoised" (the eigenvalues of the correlation matrix that random returns could produce averaged,
Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to zero), "denoised_shrink" (the
noise correlations shrunk towards their diagonal, López de Prado, 2020), "gerber" (co-movements
beyond half a standard deviation, Gerber et al., 2022), "factor" (the covariance of the Fama and
French five factor model with OLS loadings, Fama and French, 1993), "minimum_covariance_determinant"
(the reweighted covariance of the half of the periods with the smallest covariance determinant,
robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the sparse inverse covariance on the
TMFG planar graph of the correlations, Barfuss et al., 2016), "geodesic" (10% towards the scaled
identity along the geodesic of the positive definite matrices, Bhatia, 2007), "regime_adjusted_ew"
(exponentially weighted with a half-life of 40 periods, rescaled by the recent realized against
predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one part of the periods and the
variances along them from the other, averaged over random splits, Lam, 2016), "ccc_garch" (the
next-period covariance of GARCH(1, 1) volatilities with constant correlations, Bollerslev, 1990),
"mm" (the robust MM-estimator, Maronna et al., 2019), "rocke" (Rocke's robust S-estimator, Maronna
et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); it
cannot be negative. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution. Returns and volatilities are
annualized.

**Notes:**

- Weight bounds move each split just enough to keep both halves within the sum of
their assets' bounds, as in Hierarchical Risk Parity; the method is long only
and fully invested.
- The portfolio's variance need not fall as gamma rises: the augmented blocks can
make a split worse when the covariance matrix is poorly conditioned. skfolio
by default caps gamma where the variance stops falling;
here gamma is used as given, so compare the Volatility with that of a lower
gamma. When an augmented block is not positive definite, the method returns an
error that asks for a lower gamma or a shrinkage covariance estimator.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_schur_complementary_weights(gamma=0.5)
```

Which returns:

|           |   Weight |   Expected Return |   Volatility |   Sharpe Ratio |   Risk Contribution |
|:----------|---------:|------------------:|-------------:|---------------:|--------------------:|
| AAPL      |   0.1146 |            0.1932 |       0.2786 |         0.5725 |              0.136  |
| MSFT      |   0.1448 |            0.2017 |       0.2571 |         0.6534 |              0.1365 |
| JNJ       |   0.5231 |            0.0987 |       0.1673 |         0.3884 |              0.479  |
| XOM       |   0.2175 |            0.2911 |       0.2702 |         0.9526 |              0.2485 |
| Portfolio |   1      |            0.1663 |       0.1372 |         0.9663 |              1      |

---

## get_stacking_weights
Calculate the weights of a stacked portfolio.

Stacking (Wolpert, 1992) combines several portfolio optimizers instead of choosing one. Each optimizer gives its portfolio, and a final optimizer divides the weight over those portfolios as if they were assets, judged by the returns each earns out of sample. Each optimizer has its own strengths (inverse volatility is robust, maximum diversification spreads the risk, Hierarchical Risk Parity avoids inverting the covariance matrix, minimum CVaR guards the tail); stacking combines them by how they hold up.

The formula for the stacked portfolio is as follows:

$$
w = W \cdot v
$$

Where W is the N by K matrix whose column k holds the weights of method k optimized on all periods, and v the weights the final method gives the K portfolios, optimized on the returns of the K portfolios. With folds, the periods are cut into that many consecutive blocks; for each block the methods are optimized on the other periods and their portfolios earn the block's returns, so every return the final method sees is out of sample (a K-fold cross-validation without shuffling). Without folds it uses the in-sample returns R W, which favours the methods that fit the past best.

Read the weights of the final method as each portfolio's share of the blend, and the stacked weights as the blend itself: a method with a near-zero share adds little that the others do not already give. With folds the shares reflect out-of-sample performance, and without them they reflect in-sample fit, so a method that fits the past best gets the largest share in the second case, which is the case to distrust.

**Also known as:** stacking, stacked generalization, ensemble optimization.

**References:**

- paper | Wolpert, D. H. (1992). "Stacked Generalization." Neural Networks, 5(2), 241-259.
- library | Referenced against skfolio's [StackingOptimization](https://skfolio.org/generated/skfolio.optimization.StackingOptimization.html){:target="_blank"}

**Args:**

- <u>methods (str &#124; list[str] &#124; None, optional):</u> The optimizers to combine, a list or a comma-separated
string, each with its default settings. Options are: "minimum_variance" (Minimum Variance),
"maximum_sharpe" (Maximum Sharpe), "risk_parity" (Risk Parity), "inverse_volatility" (Inverse
Volatility), "maximum_diversification" (Maximum Diversification), "hierarchical_risk_parity"
(Hierarchical Risk Parity), "hierarchical_equal_risk_contribution" (Hierarchical Equal Risk
Contribution), "nested_clustered_optimization" (Nested Clustered Optimization),
"schur_complementary" (Schur Complementary), "minimum_cvar" (Minimum CVaR), "minimum_drawdown"
(Minimum Drawdown), "minimum_mad" (Minimum MAD), "minimum_semideviation" (Minimum Semideviation),
"equal_weight" (Equal Weight). Defaults to None, which uses "inverse_volatility",
"maximum_diversification", "hierarchical_risk_parity" and "minimum_cvar".
- <u>final_method (str, optional):</u> The optimizer that weights the methods' portfolios. Options are:
"minimum_variance" (Minimum Variance), "maximum_sharpe" (Maximum Sharpe), "risk_parity" (Risk
Parity), "inverse_volatility" (Inverse Volatility), "maximum_diversification" (Maximum
Diversification), "hierarchical_risk_parity" (Hierarchical Risk Parity),
"hierarchical_equal_risk_contribution" (Hierarchical Equal Risk Contribution),
"nested_clustered_optimization" (Nested Clustered Optimization), "schur_complementary" (Schur
Complementary), "minimum_cvar" (Minimum CVaR), "minimum_drawdown" (Minimum Drawdown), "minimum_mad"
(Minimum MAD), "minimum_semideviation" (Minimum Semideviation), "equal_weight" (Equal Weight).
Defaults to "minimum_variance".
- <u>folds (int &#124; None, optional):</u> The number of consecutive blocks of the
cross-validation, at least 2, or None to use the in-sample returns.
Defaults to 5.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix of the methods that use one (see
get_minimum_variance_weights). Defaults to. Options are: "sample" (the sample covariance, ddof=1),
"ledoit_wolf" (shrunk towards the scaled identity, Ledoit and Wolf, 2004),
"ledoit_wolf_constant_correlation" (shrunk towards the average correlation, Ledoit and Wolf, 2004),
"ledoit_wolf_single_factor" (shrunk towards the covariance that the benchmark as a single factor
implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating Shrinkage, Chen et al., 2010), "shrunk"
(a fixed 10% towards the scaled identity), "semicovariance" (the co-movement below a zero return,
Estrada, 2008), "exponential" (exponentially weighted, recent periods weigh most, RiskMetrics),
"denoised" (the eigenvalues of the correlation matrix that random returns could produce averaged,
Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to zero), "denoised_shrink" (the
noise correlations shrunk towards their diagonal, López de Prado, 2020), "gerber" (co-movements
beyond half a standard deviation, Gerber et al., 2022), "factor" (the covariance of the Fama and
French five factor model with OLS loadings, Fama and French, 1993), "minimum_covariance_determinant"
(the reweighted covariance of the half of the periods with the smallest covariance determinant,
robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the sparse inverse covariance on the
TMFG planar graph of the correlations, Barfuss et al., 2016), "geodesic" (10% towards the scaled
identity along the geodesic of the positive definite matrices, Bhatia, 2007), "regime_adjusted_ew"
(exponentially weighted with a half-life of 40 periods, rescaled by the recent realized against
predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one part of the periods and the
variances along them from the other, averaged over random splits, Lam, 2016), "ccc_garch" (the
next-period covariance of GARCH(1, 1) volatilities with constant correlations, Bollerslev, 1990),
"mm" (the robust MM-estimator, Maronna et al., 2019), "rocke" (Rocke's robust S-estimator, Maronna
et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns of "maximum_sharpe" (see
get_maximum_sharpe_weights). Defaults to. Options are: "mean" (the historical average), "geometric"
(the compounded average), "exponential" (the exponentially weighted average, recent periods weigh
most), "exponential_geometric" (that average compounded over a year), "capm" (the returns the
Capital Asset Pricing Model implies from each asset's beta to the benchmark, Sharpe, 1964),
"bayes_stein" (the averages shrunk towards that of the minimum variance portfolio, Jorion, 1986),
"james_stein" (the averages shrunk towards their grand mean, James and Stein, 1961),
"bodnar_okhrin_parolya" (the averages and their grand mean combined with optimal weights, Bodnar,
Okhrin and Parolya, 2019). Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution of the stacked portfolio, and a
column per method with its weights, whose Portfolio row is the method's weight
in the stacked portfolio. Returns and volatilities are annualized.

**Notes:**

- Every method and the final method are long only and fully invested and use their
default settings; the risk free rate of the maximum Sharpe ratio is the Toolkit's
average over the periods it is optimized on.
- skfolio's StackingOptimization uses 5-fold cross-validation by default as well;
its blocks follow scikit-learn's KFold, the same consecutive blocks with the
first ones one period longer when the periods do not divide evenly.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_stacking_weights()[
    [
        "Weight",
        "Maximum Diversification",
        "Hierarchical Risk Parity",
        "Minimum CVaR",
    ]
]
```

Which returns:

|           |   Weight |   Maximum Diversification |   Hierarchical Risk Parity |   Minimum CVaR |
|:----------|---------:|--------------------------:|---------------------------:|---------------:|
| AAPL      |   0.1287 |                    0.0922 |                     0.1287 |         0      |
| MSFT      |   0.1511 |                    0.2349 |                     0.1511 |         0.1823 |
| JNJ       |   0.5207 |                    0.4195 |                     0.5207 |         0.5968 |
| XOM       |   0.1995 |                    0.2534 |                     0.1995 |         0.2209 |
| Portfolio |   1      |                    0      |                     1      |         0      |

---

## get_hierarchical_equal_risk_contribution_weights
Calculate the Hierarchical Equal Risk Contribution (HERC) weights, which split the weight top-down over clusters of similar assets by their risk.

Hierarchical Equal Risk Contribution (Raffinot, 2018) splits the weight top-down over clusters of similar assets by their risk. The assets are clustered by their correlations and the dendrogram is cut into clusters. Within a cluster every asset gets a weight in inverse proportion to its variance; between clusters the weight is split top-down along the dendrogram, each branch getting a weight in inverse proportion to its risk, the sum of the variances of its clusters. Unlike Hierarchical Risk Parity, which halves the ordered list of assets, the splits follow the tree, so assets that belong together are never split up, and the weight is allocated over the clusters rather than over the assets: riskier clusters get less.

The clustering uses the correlation distance √((1 - ρ) / 2) with Ward linkage, as in the paper. Without a given number of clusters, the number of clusters is the one at the sharpest bend of the pooled within-cluster dispersion, the two-order difference of the gap statistic (Yue, Wang and Wei, 2008; Tibshirani, Walther and Hastie, 2001), or with the standardized silhouette the number whose clusters have the highest mean over standard deviation of the silhouette coefficients (López de Prado, 2020; Rousseeuw, 1987).

The risk of a cluster is that of its inverse risk portfolio: the variance by default, or, as in the paper, another risk measure of the historical returns, such as the CVaR or the CDaR. With equal weights within the clusters, the assets of a cluster share its weight equally while the clusters are still split by the risk of their inverse risk portfolios, the HERC2 variant of Riskfolio-Lib.

Read a HERC weight as the asset's share of its cluster times the cluster's share of the whole, so a small weight can come from a cluster with many assets rather than from the asset itself. The number of clusters decides how the weight splits between the groups, so two runs should be compared only when they use the same number of clusters, whether it is given or chosen by one of the criteria above.

**Also known as:** HERC, hierarchical clustering-based risk parity.

**References:**

- paper | Raffinot, T. (2018). "The Hierarchical Equal Risk Contribution Portfolio." SSRN 3237540.
- paper | Raffinot, T. (2017). "Hierarchical Clustering-Based Asset Allocation." The Journal of Portfolio Management, 44(2), 89-99.
- paper | López de Prado, M. (2020). "Machine Learning for Asset Managers." Cambridge University Press.
- paper | Rousseeuw, P. J. (1987). "Silhouettes: A Graphical Aid to the Interpretation and Validation of Cluster Analysis." Journal of Computational and Applied Mathematics, 20, 53-65.
- library | Referenced against skfolio's [HierarchicalEqualRiskContribution](https://skfolio.org/generated/skfolio.optimization.HierarchicalEqualRiskContribution.html){:target="_blank"}
- library | Referenced against Riskfolio-Lib's [HCPortfolio](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/hcportfolio.html#HCPortfolio.HCPortfolio){:target="_blank"} (HERC and HERC2)

**Args:**

- <u>linkage_method (str, optional):</u> The linkage of the hierarchical clustering; Ward's method is the
paper's. Options are: "single" (single linkage), "complete" (complete linkage), "average" (average
linkage), "ward" (Ward's method), "dbht" (the Directed Bubble Hierarchical Tree of Song, Di Matteo
and Aste, 2012, whose own clusters are used without a number of clusters). Defaults to "ward".
- <u>clusters (int &#124; None, optional):</u> The number of clusters. Defaults to None,
chosen by the two-order difference of the gap statistic.
- <u>cluster_criterion (str, optional):</u> How the number of clusters is chosen when it is not given. Options
are: "two_difference_gap" (the sharpest bend of the within-cluster dispersion, Yue, Wang and Wei,
2008), "standardized_silhouette" (the highest mean over standard deviation of the silhouette
coefficients, López de Prado, 2020). Defaults to "two_difference_gap".
- <u>codependence (str, optional):</u> The codependence the assets are clustered on. The rank correlations depend
only on the order of the returns, so a few extreme returns weigh less; the
distance correlation and mutual information also capture non-linear co-movement.
Options are: "pearson" (the linear correlation of the covariance matrix),
"spearman" (the rank correlation of the returns, Spearman, 1904), "kendall" (the
rank correlation τ_b of the returns, Kendall, 1938), "gerber" (co-movements
beyond half a standard deviation, Gerber et al., 2022), "detoned" (the
correlation without the market component, López de Prado, 2020), "distance" (the
distance correlation, Székely et al., 2007, through √(1 - dCor)),
"mutual_information" (through the variation of information, Meilă, 2007),
"lower_tail" (how often two assets fall into their lowest 5% of returns
together, through -ln λ), "absolute_angular" (&#124;ρ&#124; through √(1 - &#124;ρ&#124;), López de
Prado, 2020), "squared_angular" (ρ² through √(1 - ρ²), López de Prado, 2020),
"gnpr" (the rank co-movement and the difference between the return
distributions, θ = 0.5, Marti et al., 2016). Defaults to "pearson".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix, which also gives the correlations
that are clustered. The shrinkage and denoised estimators stabilize the weights when there are many
assets compared to the number of periods. Options are: "sample" (the sample covariance, ddof=1),
"ledoit_wolf" (shrunk towards the scaled identity, Ledoit and Wolf, 2004),
"ledoit_wolf_constant_correlation" (shrunk towards the average correlation, Ledoit and Wolf, 2004),
"ledoit_wolf_single_factor" (shrunk towards the covariance that the benchmark as a single factor
implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating Shrinkage, Chen et al., 2010), "shrunk"
(a fixed 10% towards the scaled identity), "semicovariance" (the co-movement below a zero return,
Estrada, 2008), "exponential" (exponentially weighted, recent periods weigh most, RiskMetrics),
"denoised" (the eigenvalues of the correlation matrix that random returns could produce averaged,
Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to zero), "denoised_shrink" (the
noise correlations shrunk towards their diagonal, López de Prado, 2020), "gerber" (co-movements
beyond half a standard deviation, Gerber et al., 2022), "factor" (the covariance of the Fama and
French five factor model with OLS loadings, Fama and French, 1993), "minimum_covariance_determinant"
(the reweighted covariance of the half of the periods with the smallest covariance determinant,
robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the sparse inverse covariance on the
TMFG planar graph of the correlations, Barfuss et al., 2016), "geodesic" (10% towards the scaled
identity along the geodesic of the positive definite matrices, Bhatia, 2007), "regime_adjusted_ew"
(exponentially weighted with a half-life of 40 periods, rescaled by the recent realized against
predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one part of the periods and the
variances along them from the other, averaged over random splits, Lam, 2016), "ccc_garch" (the
next-period covariance of GARCH(1, 1) volatilities with constant correlations, Bollerslev, 1990),
"mm" (the robust MM-estimator, Maronna et al., 2019), "rocke" (Rocke's robust S-estimator, Maronna
et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); it
cannot be negative. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>risk_measure (str, optional):</u> The risk measure of the clusters. Options are: "variance" (of the
covariance matrix), "volatility" (of the covariance matrix), "mad" (mean absolute deviation, Konno
and Yamazaki, 1991), "semideviation" (below the minimum acceptable return), "lower_partial_moment"
(first order), "worst_realization" (the worst return), "gini_mean_difference" (Yitzhaki, 1982),
"tail_gini" (Furman et al., 2017), "range" (the best minus the worst return), "cvar_range" (the CVaR
of the losses and of the gains), "tail_gini_range" (the Tail Gini of the losses and of the gains),
"ulcer_index" (of the uncompounded cumulative return), "cvar" (Rockafellar and Uryasev, 2002),
"cdar" (Chekhlov et al., 2005). Defaults to "variance".
- <u>alpha (float, optional):</u> The tail probability of the CVaR, CDaR, CVaR
range and Tail Gini measures, e.g. 0.05 for the worst 5% of periods.
Defaults to 0.05.
- <u>minimum_acceptable_return (float &#124; str, optional):</u> The threshold of the semideviation and the lower
partial moment, as a return per period of the chosen frequency, or "mean" for each asset's average
return. Defaults to 0.
- <u>within_clusters (str, optional):</u> The weights within a cluster. Options are: "inverse_risk" (inverse to
each asset's risk), "equal" (equal weights, HERC2). Defaults to "inverse_risk".
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution, with a risk measure of the
returns that measure per period (e.g. "CDaR"), and the Cluster of every asset
(numbered from 1). Returns and volatilities are annualized.

**Notes:**

- Weight, sector and country bounds are applied after the allocation: when the
weights fall outside them, they move to the weights within the bounds with the
smallest relative change, $$\sum_{i=1}^{N} \left(\frac{w_{i}}{w_{\text{HERC},i}} - 1\right)^{2}$$.
- The risk measures of the returns are per period of the chosen frequency and not
annualized. With the same clusters, the weights equal those of Riskfolio-Lib's
HCPortfolio and skfolio's HierarchicalEqualRiskContribution with the same risk
measure. Riskfolio-Lib's own
two-order difference sums the standard deviation of the distances within each
cluster, which can pick another number of clusters, and skfolio's
HierarchicalClustering picks it from the sum of the average distances within the
clusters, so its default cut and weights can differ (on 10 assets up to 0.285 in
a weight, and no difference with the same 6 clusters).
- HERC is long only and fully invested, so short positions and a net or gross
exposure do not apply.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_hierarchical_equal_risk_contribution_weights()[
    ["Weight", "Volatility", "Sharpe Ratio", "Risk Contribution", "Cluster"]
]
```

Which returns:

|           |   Weight |   Volatility |   Sharpe Ratio |   Risk Contribution |   Cluster |
|:----------|---------:|-------------:|---------------:|--------------------:|----------:|
| AAPL      |   0.2917 |       0.2786 |         0.5725 |              0.412  |         1 |
| MSFT      |   0.3425 |       0.2571 |         0.6534 |              0.4348 |         1 |
| JNJ       |   0.2645 |       0.1673 |         0.3884 |              0.1009 |         2 |
| XOM       |   0.1014 |       0.2702 |         0.9524 |              0.0523 |         3 |
| Portfolio |   1      |       0.1715 |         0.8592 |              1      |           |

---

## get_nested_clustered_optimization_weights
Calculate the Nested Clustered Optimization (NCO) weights, optimized within clusters of similar assets and then across the clusters.

Nested Clustered Optimization (López de Prado, 2019) optimizes the weights within clusters of similar assets and then across the clusters. The assets are clustered by their correlations, the objective is optimized within every cluster, and then once more across the clusters, each cluster acting as one asset that holds its own optimal portfolio. Estimation noise in the covariance matrix mostly sits among correlated assets, which is what makes mean-variance weights unstable; by optimizing within and across clusters separately, the noise stays contained and the weights steadier out of sample.

With W the matrix whose column k holds the optimal weights within cluster k, the clusters have the expected returns W'μ and the covariance matrix W'ΣW; the weights across the clusters v are optimal for those, and the weight of every asset is w = W v. With another risk measure than the variance, the minimum variance objective minimizes that measure of the historical returns and the risk parity objective equalizes its risk contributions, within the clusters and across them on the returns of the clusters' portfolios.

Each asset's weight is its share of its cluster's portfolio times the share the cluster gets across clusters, so an asset with a low weight may simply belong to a cluster the optimizer gave little, and the cluster composition is the first thing to check. The within-cluster weights depend on the objective chosen for them, so the same assets can get different weights under another objective, and the expected returns enter only through that objective.

**Also known as:** NCO, nested clustered optimisation.

**References:**

- paper | López de Prado, M. (2019). "A Robust Estimator of the Efficient Frontier." SSRN 3469961.
- paper | López de Prado, M. (2020). "Machine Learning for Asset Managers." Cambridge University Press, chapter 7.
- library | Referenced against Riskfolio-Lib's [HCPortfolio](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/hcportfolio.html#HCPortfolio.HCPortfolio){:target="_blank"} (NCO)
- library | Shares similar logic as skfolio's [NestedClustersOptimization](https://skfolio.org/generated/skfolio.optimization.NestedClustersOptimization.html){:target="_blank"}
- library | Shares similar logic as RiskLabAI's [get_optimal_portfolio_weights_nco](https://github.com/RiskLabAI/RiskLabAI.py/blob/v3.2.0/src/RiskLabAI/optimization/nco.py#L49){:target="_blank"}

**Args:**

- <u>objective (str, optional):</u> The objective at both levels. Options are: "minimum_variance" (the lowest
risk), "maximum_sharpe" (the highest Sharpe ratio), "risk_parity" (equal risk contribution).
Defaults to "minimum_variance".
- <u>linkage_method (str, optional):</u> The linkage of the hierarchical clustering. Options are: "single"
(single linkage), "complete" (complete linkage), "average" (average linkage), "ward" (Ward's
method), "dbht" (the Directed Bubble Hierarchical Tree of Song, Di Matteo and Aste, 2012, whose own
clusters are used without a number of clusters). Defaults to "ward".
- <u>clusters (int &#124; None, optional):</u> The number of clusters. Defaults to None,
chosen by the two-order difference of the gap statistic.
- <u>cluster_criterion (str, optional):</u> How the number of clusters is chosen when it is not given. Options
are: "two_difference_gap" (the sharpest bend of the within-cluster dispersion, Yue, Wang and Wei,
2008), "standardized_silhouette" (the highest mean over standard deviation of the silhouette
coefficients, López de Prado, 2020), "onc" (the Optimal Number of Clusters algorithm of López de
Prado and Lewis, 2019). Defaults to "two_difference_gap".
- <u>codependence (str, optional):</u> The codependence the assets are clustered on. The rank correlations depend
only on the order of the returns, so a few extreme returns weigh less; the
distance correlation and mutual information also capture non-linear co-movement.
Options are: "pearson" (the linear correlation of the covariance matrix),
"spearman" (the rank correlation of the returns, Spearman, 1904), "kendall" (the
rank correlation τ_b of the returns, Kendall, 1938), "gerber" (co-movements
beyond half a standard deviation, Gerber et al., 2022), "detoned" (the
correlation without the market component, López de Prado, 2020), "distance" (the
distance correlation, Székely et al., 2007, through √(1 - dCor)),
"mutual_information" (through the variation of information, Meilă, 2007),
"lower_tail" (how often two assets fall into their lowest 5% of returns
together, through -ln λ), "absolute_angular" (&#124;ρ&#124; through √(1 - &#124;ρ&#124;), López de
Prado, 2020), "squared_angular" (ρ² through √(1 - ρ²), López de Prado, 2020),
"gnpr" (the rank co-movement and the difference between the return
distributions, θ = 0.5, Marti et al., 2016). Defaults to "pearson".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix, which also gives the correlations
that are clustered: "denoised" (the eigenvalues of the correlation matrix that random returns could
produce averaged, Laloux et al., 2000). Options are: "sample" (the sample covariance, ddof=1),
"ledoit_wolf" (shrunk towards the scaled identity, Ledoit and Wolf, 2004),
"ledoit_wolf_constant_correlation" (shrunk towards the average correlation, Ledoit and Wolf, 2004),
"ledoit_wolf_single_factor" (shrunk towards the covariance that the benchmark as a single factor
implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating Shrinkage, Chen et al., 2010), "shrunk"
(a fixed 10% towards the scaled identity), "semicovariance" (the co-movement below a zero return,
Estrada, 2008), "exponential" (exponentially weighted, recent periods weigh most, RiskMetrics),
"denoised" (the eigenvalues of the correlation matrix that random returns could produce averaged,
Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to zero), "denoised_shrink" (the
noise correlations shrunk towards their diagonal, López de Prado, 2020), "gerber" (co-movements
beyond half a standard deviation, Gerber et al., 2022), "factor" (the covariance of the Fama and
French five factor model with OLS loadings, Fama and French, 1993), "minimum_covariance_determinant"
(the reweighted covariance of the half of the periods with the smallest covariance determinant,
robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the sparse inverse covariance on the
TMFG planar graph of the correlations, Barfuss et al., 2016), "geodesic" (10% towards the scaled
identity along the geodesic of the positive definite matrices, Bhatia, 2007), "regime_adjusted_ew"
(exponentially weighted with a half-life of 40 periods, rescaled by the recent realized against
predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one part of the periods and the
variances along them from the other, averaged over random splits, Lam, 2016), "ccc_garch" (the
next-period covariance of GARCH(1, 1) volatilities with constant correlations, Bollerslev, 1990),
"mm" (the robust MM-estimator, Maronna et al., 2019), "rocke" (Rocke's robust S-estimator, Maronna
et al., 2019). Defaults to "denoised".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns of the "maximum_sharpe"
objective. Options are: "mean" (the historical average), "geometric" (the compounded average),
"exponential" (the exponentially weighted average, recent periods weigh most),
"exponential_geometric" (that average compounded over a year), "capm" (the returns the Capital Asset
Pricing Model implies from each asset's beta to the benchmark, Sharpe, 1964), "bayes_stein" (the
averages shrunk towards that of the minimum variance portfolio, Jorion, 1986), "james_stein" (the
averages shrunk towards their grand mean, James and Stein, 1961), "bodnar_okhrin_parolya" (the
averages and their grand mean combined with optimal weights, Bodnar, Okhrin and Parolya, 2019).
Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>risk_measure (str, optional):</u> The risk measure of the minimum variance and risk parity objectives (see
get_mean_risk_weights); the volatility gives the weights of the variance, and the maximum Sharpe
ratio takes the variance only. Options are: "variance" (of the covariance matrix), "volatility" (of
the covariance matrix), "mad" (mean absolute deviation, Konno and Yamazaki, 1991), "semideviation"
(below the minimum acceptable return), "lower_partial_moment" (first order), "worst_realization"
(the worst return), "gini_mean_difference" (Yitzhaki, 1982), "tail_gini" (Furman et al., 2017),
"range" (the best minus the worst return), "cvar_range" (the CVaR of the losses and of the gains),
"tail_gini_range" (the Tail Gini of the losses and of the gains), "ulcer_index" (of the uncompounded
cumulative return), "cvar" (Rockafellar and Uryasev, 2002), "cdar" (Chekhlov et al., 2005). Defaults
to "variance".
- <u>alpha (float, optional):</u> The tail probability of the CVaR, CDaR, CVaR
range and Tail Gini measures, e.g. 0.05 for the worst 5% of periods.
Defaults to 0.05.
- <u>minimum_acceptable_return (float &#124; str, optional):</u> The threshold of the semideviation and the lower
partial moment, as a return per period of the chosen frequency, or "mean" for each asset's average
return. Defaults to 0.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution, with a risk measure of the
returns that measure per period (e.g. "MAD"), and the Cluster of every asset
(numbered from 1). Returns and volatilities are annualized.

**Notes:**

- Both levels are long only and fully invested. Weight, sector and country
bounds and a net or gross exposure do not apply: the weight of an asset is the
product of its weight within its cluster and the cluster's weight, from two
separate problems, so a bound on it is not a constraint either problem can
hold.
- With the maximum Sharpe ratio objective, a cluster without an asset whose expected
return exceeds the risk free rate holds its minimum variance portfolio. Across the
clusters, at least one cluster needs an expected return above it.
- The paper clusters with k-means and solves both levels without bounds,
allowing short positions. Here the clustering is hierarchical, as in HERC.
- The clusters are found as in `get_hierarchical_equal_risk_contribution_weights` (correlation distance, Ward
linkage, the number of clusters from the two-order difference of the gap statistic) and the covariance
matrix is denoised by default, as in the paper.
- With another risk measure than the variance, the objectives follow Riskfolio-Lib's HCPortfolio.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_nested_clustered_optimization_weights()[
    ["Weight", "Volatility", "Sharpe Ratio", "Risk Contribution", "Cluster"]
]
```

Which returns:

|           |   Weight |   Volatility |   Sharpe Ratio |   Risk Contribution |   Cluster |
|:----------|---------:|-------------:|---------------:|--------------------:|----------:|
| AAPL      |   0.1081 |       0.2786 |         0.5725 |              0.1106 |         1 |
| MSFT      |   0.1388 |       0.2571 |         0.6534 |              0.1362 |         1 |
| JNJ       |   0.575  |       0.1673 |         0.3884 |              0.575  |         3 |
| XOM       |   0.1782 |       0.2702 |         0.9524 |              0.1782 |         2 |
| Portfolio |   1      |       0.1366 |         0.9061 |              1      |           |

---

## get_inverse_volatility_weights
Calculate inverse volatility weights: each asset's weight is proportional to one over its volatility, $$w_{i} = \frac{\frac{1}{\sigma_{i}}}{\sum_{j=1}^{N} \frac{1}{\sigma_{j}}}$$.

Inverse volatility weighting gives every asset a weight proportional to one over its volatility, so the calmer assets get more weight and the volatile ones less. It answers how to spread a portfolio so that no single volatile asset dominates its risk, without estimating expected returns or correlations, the inputs that make mean-variance optimization unstable.

The formula for the inverse volatility weights is as follows:

$$
w_{i} = \frac{\frac{1}{\sigma_{i}}}{\sum_{j=1}^{N} \frac{1}{\sigma_{j}}}
$$

Where $$\sigma_{i}$$ is the volatility of asset i, the square root of the diagonal of the covariance matrix from the chosen estimator and frequency, and N the number of assets, so the weights are positive and sum to one. Next to each weight the table shows the asset's expected return, volatility, Sharpe ratio and its share of the portfolio's risk, and a Portfolio row with the same for the whole portfolio.

Maillard, Roncalli and Teïletche (2010) show that the portfolio in which every asset contributes the same to the risk, the risk parity (equal risk contribution) portfolio, equals the inverse volatility portfolio when all correlations between the assets are the same, which is why it is also called naive risk parity. A portfolio of a bond fund with a volatility of 0.05 and a stock fund with 0.20 puts 80% in the bond fund, so each holds a similar share of the risk only as long as the two are about as correlated with each other as the pair would be with any third asset.

The method ignores the correlations: two highly correlated assets each get their full weight, so together they carry more of the risk than their weights suggest, and an asset that diversifies the others gets no credit for it. The risk contribution column shows how far the actual risk shares are from equal, and the risk parity weights correct for it with the full covariance matrix. Volatility is estimated from the past, so an asset that was calm before a shock gets a large weight just before it turns volatile; a shrinkage or exponentially weighted covariance estimator reacts differently. The minimum variance weights and the mean-risk weights of the same module are optimized alternatives.

**Also known as:** naive risk parity, volatility weighting.

**References:**

- paper | Maillard, S., Roncalli, T. and Teïletche, J. (2010). "The Properties of Equally Weighted Risk Contribution Portfolios." The Journal of Portfolio Management, 36(4), 60-70. [https://doi.org/10.3905/jpm.2010.36.4.060](https://doi.org/10.3905/jpm.2010.36.4.060){:target="_blank"}
- library | Shares similar logic as skfolio's [InverseVolatility](https://skfolio.org/generated/skfolio.optimization.InverseVolatility.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_inverse_volatility_weights()
```

Which returns:

|           |   Weight |   Expected Return |   Volatility |   Sharpe Ratio |   Risk Contribution |
|:----------|---------:|------------------:|-------------:|---------------:|--------------------:|
| AAPL      |   0.2092 |            0.1933 |       0.2786 |         0.5727 |              0.3023 |
| MSFT      |   0.2267 |            0.2017 |       0.2572 |         0.6532 |              0.2743 |
| JNJ       |   0.3484 |            0.0984 |       0.1673 |         0.3867 |              0.2083 |
| XOM       |   0.2157 |            0.291  |       0.2702 |         0.9522 |              0.2152 |
| Portfolio |   1      |            0.1832 |       0.1491 |         1.0028 |              1      |

---

## get_maximum_omega_weights
Calculate the weights of the portfolio with the highest Omega ratio over the historical returns: the gains above a minimum acceptable return divided by the losses below it.

The maximum Omega portfolio is the mix of assets whose returns above a minimum acceptable return, zero by default, most outweigh its shortfalls below it. It maximizes the Omega ratio of Keating and Shadwick (2002), the gains above that return divided by the losses below it, which uses the whole return distribution instead of its mean and variance, so it rewards positive skew and penalizes fat left tails that a Sharpe ratio overlooks.

With $$\tau$$ the minimum acceptable return, $$\Omega(w) = 1 + \frac{\bar{r}' \cdot w - \tau}{\mathbb{E}\left[\max\left(0, \tau - r'_{t} \cdot w\right)\right]}$$. This ratio is maximized exactly as a linear programme with the Charnes-Cooper transformation: with $$y = \kappa \cdot w$$ and $$\kappa > 0$$, maximize $$\bar{r}' \cdot y - \tau \cdot \kappa$$ subject to $$\frac{\sum_{t=1}^{T} \max\left(0, \tau \cdot \kappa - r'_{t} \cdot y\right)}{T} = 1$$ and the weight constraints, then $$w = \frac{y}{\kappa}$$.

An Omega ratio of one means the average return equals the minimum acceptable return, and a ratio above one means the average return is above it, the more so the more the returns above that level outweigh the shortfalls below it. The weights are the mix with the highest ratio over the historical returns, so a high ratio can rest on a few large gains above the minimum acceptable return, and the downside the portfolio leaves should be checked separately.

**Also known as:** Omega optimization, maximum gain-loss ratio.

**References:**

- paper | Keating, C. and Shadwick, W. F. (2002). "A Universal Performance Measure." Journal of Performance Measurement, 6(3), 59-84.
- paper | Kapsos, M., Christofides, N. and Rustem, B. (2014). "Worst-Case Robust Omega Ratio." European Journal of Operational Research, 234(2), 499-507.
- library | Referenced against Riskfolio-Lib's [Portfolio.optimization](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/portfolio.html#Portfolio.Portfolio.optimization){:target="_blank"} (first lower partial moment)

**Args:**

- <u>minimum_acceptable_return (float, optional):</u> The threshold between gains and
losses, as a return per period of the chosen frequency (e.g. 0.0002 a day).
Defaults to 0.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>expected_returns (str, optional):</u> The estimator of the expected returns. Options are: "mean" (the
historical average), "geometric" (the compounded average), "exponential" (the exponentially weighted
average, recent periods weigh most), "exponential_geometric" (that average compounded over a year),
"capm" (the returns the Capital Asset Pricing Model implies from each asset's beta to the benchmark,
Sharpe, 1964), "bayes_stein" (the averages shrunk towards that of the minimum variance portfolio,
Jorion, 1986), "james_stein" (the averages shrunk towards their grand mean, James and Stein, 1961),
"bodnar_okhrin_parolya" (the averages and their grand mean combined with optimal weights, Bodnar,
Okhrin and Parolya, 2019). Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio, 0 for a market neutral one. The rest, 1 minus the net exposure,
is a Cash row at the risk free rate (negative when borrowed above one),
which the Portfolio's Expected Return and Sharpe Ratio include. Defaults to
1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution, with the Omega Ratio of every
asset on its own and of the portfolio.

**Notes:**

- Some portfolio within the constraints needs an average return above the minimum
acceptable return; otherwise no Omega ratio is above one and the method returns
an error that says so.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_maximum_omega_weights()[
    ["Weight", "Expected Return", "Volatility", "Risk Contribution", "Omega Ratio"]
]
```

Which returns:

|           |   Weight |   Expected Return |   Volatility |   Risk Contribution |   Omega Ratio |
|:----------|---------:|------------------:|-------------:|--------------------:|--------------:|
| AAPL      |   0.0594 |            0.1932 |       0.2786 |              0.0615 |        1.1306 |
| MSFT      |   0.2822 |            0.2017 |       0.2571 |              0.2875 |        1.1459 |
| JNJ       |   0.2697 |            0.0987 |       0.1673 |              0.1258 |        1.1083 |
| XOM       |   0.3887 |            0.2911 |       0.2702 |              0.5251 |        1.1954 |
| Portfolio |   1      |            0.2082 |       0.1551 |              1      |        1.2567 |

---

## get_mean_risk_weights
Calculate the weights of a mean-risk portfolio with a risk measure other than the volatility.

A mean-risk portfolio is the portfolio with the lowest risk, the lowest risk at a target return or above, or the highest ratio of the average excess return to the risk. Mean-variance analysis measures risk by the variance; the mean-risk portfolios keep its trade-off between expected return and risk and measure the risk of the historical portfolio returns in another way. Measures that only count losses leave upside swings unpenalized, the dispersion measures count deviations in proportion to their size rather than their square, and the drawdown measures penalize deep and long falls.

There are two objectives. The minimum risk portfolio minimizes the risk measure, with at least a target expected return when one is given. The maximum ratio portfolio maximizes the expected excess return over the risk measure, with the transformation of Charnes and Cooper (1962) that turns the ratio into a problem of the same kind as the minimum risk one; with the volatility as the measure, it would be the maximum Sharpe ratio portfolio.

The Mean-MAD Optimization weighs the expected return of a portfolio against its Mean Absolute Deviation, the average absolute deviation of the portfolio returns from their mean. Konno and Yamazaki (1991) proposed this measure as the risk of a portfolio model that a linear programme solves, so that large portfolios can be optimized as linear programmes, and showed that it gives the mean-variance portfolios when returns are normally distributed.

The formula for the Mean Absolute Deviation starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and $$\mu_{p}$$ their average:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{MAD} = \frac{\sum_{t=1}^{T} \left\lvert X_{t} - \mu_{p}\right\rvert}{T}
$$

Each deviation counts in proportion to its size, so single extreme periods weigh less than in the variance, and gains count as much as losses.

The Mean-Semideviation Optimization weighs the expected return of a portfolio against its Semideviation, the deviation of the portfolio returns below a minimum acceptable return: the downside risk that Markowitz (1959) proposed as the semivariance and that Estrada (2008) made practical for portfolio optimization. Returns above the threshold do not count, so the portfolio is not penalized for its upside.

The formula for the Semideviation starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and the minimum acceptable return $$\tau$$:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{SD} = \sqrt{\frac{\sum_{t=1}^{T} \min\left(X_{t} - \tau, 0\right)^{2}}{T}}
$$

With the average return $$\mu_{p}$$ of the portfolio as the threshold rather than a fixed $$\tau$$, the Semideviation divides by $$T - 1$$:

$$
\text{SD} = \sqrt{\frac{\sum_{t=1}^{T} \min\left(X_{t} - \mu_{p}, 0\right)^{2}}{T - 1}}
$$

The squares make deep losses weigh most. A threshold of zero penalizes losses only, and the mean as the threshold penalizes every period below average, whose square is about half the variance for symmetric returns.

The Mean-LPM Optimization weighs the expected return of a portfolio against its Lower Partial Moment, the first lower partial moment of the portfolio returns: the average shortfall below a minimum acceptable return (Bawa, 1975). It counts how much the portfolio falls short of the threshold on average, and nothing for the periods above it.

The formula for the Lower Partial Moment starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and the minimum acceptable return $$\tau$$:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{LPM} = \frac{\sum_{t=1}^{T} \max\left(\tau - X_{t}, 0\right)}{T}
$$

A shortfall counts in proportion to its size rather than its square, so the portfolio that minimizes it accepts an occasional deep loss in exchange for fewer small ones.

The Mean-Worst Realization Optimization weighs the expected return of a portfolio against its Worst Realization, the largest loss of the portfolio over the sample: the minimax rule of Young (1998), which judges the portfolio by its single worst period.

The formula for the Worst Realization starts from the return $$X_{t}$$ of the portfolio in each of the periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and takes the lowest of them with the sign turned:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{WR} = -\min\left(X_{t}\right)
$$

It is the most conservative of the mean-risk measures and rests on a single period, so the weights can change completely when another period becomes the worst; it suits an investor who must survive the worst case seen.

The Mean-Gini Optimization weighs the expected return of a portfolio against its Gini Mean Difference, the average absolute difference between the portfolio returns of two periods (Yitzhaki, 1982). Shalit and Yitzhaki (1984) built a mean-Gini portfolio theory on it, which ranks portfolios consistently with expected utility for a wider set of return distributions than the variance does.

The formula for the Gini Mean Difference starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{GMD} = \frac{\sum_{s=1}^{T} \sum_{t=1}^{T} \left\lvert X_{s} - X_{t}\right\rvert}{T \cdot (T - 1)}
$$

It measures dispersion like the volatility, but with absolute rather than squared differences, so it is less sensitive to a few extreme periods; gains and losses count alike.

The Mean-Tail Gini Optimization weighs the expected return of a portfolio against its Tail Gini, a loss measure of the worst $$\alpha$$ share of the portfolio returns that, unlike the Conditional Value at Risk, also counts how far the losses within that tail spread out (Furman, Wang and Zitikis, 2017). The Tail Gini is a weighted sum of the Conditional Value at Risk at tail probabilities up to alpha, an ordered weighted average of the sorted returns (Cajas, 2021).

The formula for the Tail Gini starts from the Conditional Value at Risk $$\text{CVaR}(\alpha_{j})$$ of the portfolio returns $$X_{t}$$, the sum of the weights $$w_{i}$$ times the returns $$r_{i,t}$$ of the N assets, at $$m = 100$$ tail probabilities $$\alpha_{1}$$ to $$\alpha_{m} = \alpha$$ spaced evenly from 0.0001, weighed with the coefficients $$c_{j}$$, the middle one for every j from 2 to $$m - 1$$:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{TG} = \sum_{j=1}^{m} c_{j} \cdot \text{CVaR}(\alpha_{j})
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

The worst returns within the tail weigh more than in the Conditional Value at Risk, so the portfolio that minimizes it avoids the assets behind the very worst periods.

The Mean-Range Optimization weighs the expected return of a portfolio against its Range, the difference between the best and the worst return of the portfolio over the sample, the width of its returns (Cajas, 2021).

The formula for the Range starts from the return $$X_{t}$$ of the portfolio in each of the periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{Range} = \max\left(X_{t}\right) - \min\left(X_{t}\right)
$$

It rests on two periods only and penalizes the best period as much as the worst, so it suits a search for steady returns rather than a protection against losses.

The Mean-CVaR Range Optimization weighs the expected return of a portfolio against its Conditional Value at Risk Range, the Conditional Value at Risk of the losses plus that of the gains: the average of the worst $$\alpha$$ share of the returns subtracted from the average of the best $$\alpha$$ share, a measure of the width of both tails (Cajas, 2021).

The formula for the Conditional Value at Risk Range starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and the tail probabilities $$p_{t}$$ of the lowest returns and $$q_{t}$$ of the highest: $$\frac{1}{\alpha \cdot T}$$ for each of the $$\left\lfloor \alpha \cdot T\right\rfloor$$ returns furthest in the tail, what is left of a total of 1 for the next one and zero for the others, with $$\alpha$$ the tail probability:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{CVaR Range} = \sum_{t=1}^{T} q_{t} \cdot X_{t} - \sum_{t=1}^{T} p_{t} \cdot X_{t}
$$

It sits between the Range, which takes a single period in each tail, and a dispersion measure of all periods; a narrow range means neither tail stretches far.

The Mean-Tail Gini Range Optimization weighs the expected return of a portfolio against its Tail Gini Range, the Tail Gini of the losses plus that of the gains, the width of both tails of the portfolio returns with the most extreme returns in each weighing most (Cajas, 2021).

The formula for the Tail Gini Range starts from the Tail Gini of the portfolio returns $$X_{t}$$, the sum of the weights $$w_{i}$$ times the returns $$r_{i,t}$$ of the N assets, and the Tail Gini of the returns with the sign turned, each a weighted sum of the Conditional Value at Risk at $$m = 100$$ tail probabilities $$\alpha_{1}$$ to $$\alpha_{m} = \alpha$$ spaced evenly from 0.0001, with the coefficients $$c_{j}$$, the middle one for every j from 2 to $$m - 1$$:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{TG Range} = \sum_{j=1}^{m} c_{j} \cdot (\text{CVaR}(X, \alpha_{j}) + \text{CVaR}(-X, \alpha_{j}))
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

It penalizes extreme gains as much as extreme losses, with the most extreme returns weighing more.

The Mean-Ulcer Optimization weighs the expected return of a portfolio against its Ulcer Index, the root mean square of the drawdowns of the uncompounded cumulative return of the portfolio (Martin and McCann, 1989). Squaring the drawdowns penalizes deep and long drawdowns most.

The formula for the Ulcer Index starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, and its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$, the highest Y up to t and at least zero:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

$$
\text{UI} = \sqrt{\frac{\sum_{t=1}^{T} D_{t}^{2}}{T}}
$$

A portfolio that recovers quickly from its falls has a low Ulcer Index even with a volatile return.

The Mean-CVaR Optimization weighs the expected return of a portfolio against its Conditional Value at Risk (CVaR), the average loss in the worst $$\alpha$$ share of the periods, also called the expected shortfall. Rockafellar and Uryasev (2000) showed that minimizing the CVaR over the weights is a linear programme over the historical returns, which accounts for skewed and fat-tailed returns without a model of their distribution. The maximum ratio portfolio of the Mean-CVaR Optimization is the maximum STARR (stable tail adjusted return ratio) portfolio of Martin, Rachev and Siboulet (2003), the maximum Sharpe ratio portfolio with the tail loss in place of the volatility.

The formula for the Conditional Value at Risk starts from the return $$X_{t}$$ of the portfolio in each of the T periods, with $$w_{i}$$ the weight and $$r_{i,t}$$ the return of asset i of the N assets, and takes, with $$\alpha$$ the tail probability, the value of the expression below at the $$\zeta_{0}$$ that minimizes it, which is the Value at Risk:

$$
X_{t} = \sum_{i=1}^{N} w_{i} \cdot r_{i,t}
$$

$$
\text{CVaR} = \zeta_{0} + \frac{\sum_{t=1}^{T} \max\left(0, -X_{t} - \zeta_{0}\right)}{\alpha \cdot T}
$$

The Conditional Value at Risk is a coherent measure of risk (Acerbi and Tasche, 2002): unlike the Value at Risk, the risk of a combination of portfolios is never more than the sum of their risks, so diversification is never penalized. It only looks at the losses in the tail, so with $$\alpha = 0.05$$ it rests on one period in twenty and the weights move more from one sample to the next than those of the minimum variance portfolio.

The Mean-CDaR Optimization weighs the expected return of a portfolio against its Conditional Drawdown at Risk (CDaR), the average of the worst $$\alpha$$ share of the drawdowns of the uncompounded cumulative return of the portfolio (Chekhlov, Uryasev and Zabarankin, 2005): the Conditional Value at Risk applied to the drawdowns rather than to the returns. With alpha close to 0 the CDaR approaches the maximum drawdown, with $$\alpha = 1$$ the average drawdown.

The formula for the Conditional Drawdown at Risk starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, and its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$, the highest Y up to t and at least zero:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

It takes, with $$\alpha$$ the tail probability, the value of the expression below at the $$\zeta_{0}$$ that minimizes it, which is the Drawdown at Risk:

$$
\text{CDaR} = \zeta_{0} + \frac{\sum_{t=1}^{T} \max\left(0, D_{t} - \zeta_{0}\right)}{\alpha \cdot T}
$$

It suits an investor or manager who is judged on drawdowns; consecutive drawdown periods belong to the same episode, so the tail rests on few independent falls.

The Mean-Maximum Drawdown Optimization weighs the expected return of a portfolio against its Maximum Drawdown, the largest fall of the uncompounded cumulative return of the portfolio from a peak over the sample.

The formula for the Maximum Drawdown starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, and its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$, the highest Y up to t and at least zero:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

$$
\text{MDD} = \max\left(D_{t}\right)
$$

It describes a single episode, so the weights fit the worst fall of the sample and can change completely with another sample.

The Mean-Average Drawdown Optimization weighs the expected return of a portfolio against its Average Drawdown, the average drawdown of the uncompounded cumulative return of the portfolio over all periods (Chekhlov, Uryasev and Zabarankin, 2005).

The formula for the Average Drawdown starts from the uncompounded cumulative return $$Y_{t}$$ of the portfolio, with $$w_{i}$$ the weight and $$r_{i,s}$$ the return of asset i of the N assets in period s, and its drawdowns $$D_{t}$$ below the running peak $$P_{t}$$, the highest Y up to t and at least zero, averaged over the T periods:

$$
Y_{t} = \sum_{s=1}^{t} \sum_{i=1}^{N} w_{i} \cdot r_{i,s}
$$

$$
D_{t} = P_{t} - Y_{t}
$$

$$
\text{ADD} = \frac{\sum_{t=1}^{T} D_{t}}{T}
$$

Every period under water counts, so it penalizes long drawdowns as much as deep ones and rests on more of the sample than the Maximum Drawdown.

**Also known as:**

- Mean Absolute Deviation: mean-MAD portfolio, Konno-Yamazaki model
- Semideviation: mean-semideviation portfolio, mean-semivariance portfolio
- Lower Partial Moment: mean-LPM portfolio
- Worst Realization: minimax portfolio
- Gini Mean Difference: mean-Gini portfolio
- Ulcer Index: mean-Ulcer portfolio
- Conditional Value at Risk: mean-CVaR portfolio, mean-expected shortfall portfolio, minimum CVaR portfolio, maximum STARR portfolio
- Conditional Drawdown at Risk: mean-CDaR portfolio, minimum CDaR portfolio
- Maximum Drawdown: minimum maximum drawdown portfolio
- Average Drawdown: minimum average drawdown portfolio

**References:**

- paper | Charnes, A. and Cooper, W. W. (1962). "Programming with Linear Fractional Functionals." Naval Research Logistics Quarterly, 9(3-4), 181-186.
- paper | Mean Absolute Deviation: Konno, H. and Yamazaki, H. (1991). "Mean-Absolute Deviation Portfolio Optimization Model and Its Applications to Tokyo Stock Market." Management Science, 37(5), 519-531.
- paper | Semideviation: Markowitz, H. (1959). "Portfolio Selection: Efficient Diversification of Investments." John Wiley & Sons, New York.
- paper | Semideviation: Estrada, J. (2008). "Mean-Semivariance Optimization: A Heuristic Approach." Journal of Applied Finance, 18(1), 57-72.
- paper | Lower Partial Moment: Bawa, V. S. (1975). "Optimal Rules for Ordering Uncertain Prospects." Journal of Financial Economics, 2(1), 95-121.
- paper | Worst Realization: Young, M. R. (1998). "A Minimax Portfolio Selection Rule with Linear Programming Solution." Management Science, 44(5), 673-683.
- paper | Gini Mean Difference: Yitzhaki, S. (1982). "Stochastic Dominance, Mean Variance, and Gini's Mean Difference." The American Economic Review, 72(1), 178-185.
- paper | Gini Mean Difference: Shalit, H. and Yitzhaki, S. (1984). "Mean-Gini, Portfolio Theory, and the Pricing of Risky Assets." The Journal of Finance, 39(5), 1449-1468.
- paper | Tail Gini: Furman, E., Wang, R. and Zitikis, R. (2017). "Gini-Type Measures of Risk and Variability: Gini Shortfall, Capital Allocations, and Heavy-Tailed Risks." Journal of Banking & Finance, 83, 70-84.
- paper | Tail Gini, Range, Conditional Value at Risk Range, Tail Gini Range: Cajas, D. (2021). "OWA Portfolio Optimization: A Disciplined Convex Programming Framework." SSRN Working Paper 3988927.
- paper | Ulcer Index: Martin, P. G. and McCann, B. B. (1989). "The Investor's Guide to Fidelity Funds." John Wiley & Sons, New York.
- paper | Conditional Value at Risk: Rockafellar, R. T. and Uryasev, S. (2000). "Optimization of Conditional Value-at-Risk." Journal of Risk, 2(3), 21-41.
- paper | Conditional Value at Risk, Conditional Drawdown at Risk: Rockafellar, R. T. and Uryasev, S. (2002). "Conditional Value-at-Risk for General Loss Distributions." Journal of Banking & Finance, 26(7), 1443-1471.
- paper | Conditional Value at Risk: Acerbi, C. and Tasche, D. (2002). "On the Coherence of Expected Shortfall." Journal of Banking & Finance, 26(7), 1487-1503.
- paper | Conditional Value at Risk: Martin, R. D., Rachev, S. T. and Siboulet, F. (2003). "Phi-Alpha Optimal Portfolios and Extreme Risk Management." Wilmott Magazine, November, 70-83.
- paper | Conditional Drawdown at Risk, Maximum Drawdown, Average Drawdown: Chekhlov, A., Uryasev, S. and Zabarankin, M. (2005). "Drawdown Measure in Portfolio Optimization." International Journal of Theoretical and Applied Finance, 8(1), 13-58.
- paper | Gini Mean Difference, Tail Gini, Tail Gini Range: Kelley, J. E. (1960). "The Cutting-Plane Method for Solving Convex Programs." Journal of the Society for Industrial and Applied Mathematics, 8(4), 703-712.
- paper | Gini Mean Difference, Tail Gini, Tail Gini Range: Ben-Ameur, W. and Neto, J. (2007). "Acceleration of Cutting-Plane and Column Generation Algorithms: Applications to Network Design." Networks, 49(1), 3-17.
- library | Referenced against skfolio's [MeanRisk](https://skfolio.org/generated/skfolio.optimization.MeanRisk.html){:target="_blank"}
- library | Referenced against Riskfolio-Lib's [Portfolio.optimization](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/portfolio.html#Portfolio.Portfolio.optimization){:target="_blank"}
- library | Referenced against Riskfolio-Lib's [Portfolio.owa_optimization](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/portfolio.html#Portfolio.Portfolio.owa_optimization){:target="_blank"} (Tail Gini)

**Args:**

- <u>risk_measure (str, optional):</u> The risk measure. Options are: "mad" (Mean Absolute Deviation, Konno and
Yamazaki, 1991), "semideviation" (Semideviation, below the minimum acceptable return),
"lower_partial_moment" (Lower Partial Moment, first order), "worst_realization" (Worst Realization,
the worst return), "gini_mean_difference" (Gini Mean Difference, Yitzhaki, 1982), "tail_gini" (Tail
Gini, Furman et al., 2017), "range" (Range, the best minus the worst return), "cvar_range"
(Conditional Value at Risk Range, of the losses and of the gains), "tail_gini_range" (Tail Gini
Range, of the losses and of the gains), "ulcer_index" (Ulcer Index, of the uncompounded cumulative
return), "cvar" (Conditional Value at Risk, Rockafellar and Uryasev, 2002), "cdar" (Conditional
Drawdown at Risk, Chekhlov et al., 2005), "maximum_drawdown" (Maximum Drawdown, of the uncompounded
cumulative return), "average_drawdown" (Average Drawdown, of the uncompounded cumulative return).
Defaults to "mad".
- <u>objective (str, optional):</u> Options are: "minimum_risk" (the lowest risk), "maximum_ratio" (the highest
average excess return per unit of risk). Defaults to "minimum_risk".
- <u>target_return (float &#124; None, optional):</u> The annualized expected return the
minimum risk portfolio must at least have, e.g. 0.12 for 12%, with the cash of a
net exposure other than one at the risk free rate. Defaults to None,
no target.
- <u>alpha (float, optional):</u> The tail probability of the CVaR, the CVaR
range, the CDaR and the Tail Gini measures, e.g. 0.05 for the worst 5% of
periods (or drawdowns). Defaults to 0.05.
- <u>minimum_acceptable_return (float &#124; str, optional):</u> The threshold of the semideviation and the lower
partial moment, as a return per period of the chosen frequency (e.g. 0.0002 a day), or "mean" for
each asset's average return. Defaults to 0.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>expected_returns (str, optional):</u> The estimator of the expected returns of the ratio and the target
return. Options are: "mean" (the historical average), "geometric" (the compounded average),
"exponential" (the exponentially weighted average, recent periods weigh most),
"exponential_geometric" (that average compounded over a year), "capm" (the returns the Capital Asset
Pricing Model implies from each asset's beta to the benchmark, Sharpe, 1964), "bayes_stein" (the
averages shrunk towards that of the minimum variance portfolio, Jorion, 1986), "james_stein" (the
averages shrunk towards their grand mean, James and Stein, 1961), "bodnar_okhrin_parolya" (the
averages and their grand mean combined with optimal weights, Bodnar, Okhrin and Parolya, 2019).
Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio, 0 for a market neutral one (which needs a negative
minimum_weight). At 0 the portfolio with the lowest CVaR holds nothing, so
all weights are 0, and for the drawdown measures a net exposure of 0 is
refused, as holding nothing has no drawdown. The rest, 1 minus the net
exposure, is a Cash row at the risk free rate (negative when borrowed above
one), which the Portfolio's Expected Return and Sharpe Ratio include.
Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution (of the volatility), with the
risk measure (per period, positive for a loss, named after it, e.g. "MAD")
and its ratio (the average excess return per period over the measure, e.g.
"MAD Ratio") of every asset on its own and of the portfolio.

**Notes:**

- The mean absolute deviation, the lower partial moment, the worst realization, the ranges, the CVaR range,
the CVaR and the drawdown measures are solved exactly as linear programmes with HiGHS. The Gini mean
difference and the Tail Gini measures are ordered weighted averages of the sorted returns, convex because
their weights rise with the rank (Cajas, 2021), and are solved exactly with cutting planes (Kelley, 1960)
stabilized as in Ben-Ameur and Neto (2007): every sorted order of the returns gives a linear lower bound of
the measure, which is added where the linear programme's solution needs it. The semideviation and the
Ulcer Index have continuous gradients and are minimized with SLSQP.
- The maximum ratio maximizes $$\mu' \cdot y - r_{f} \cdot \sum y$$ subject to $$\rho(y) \leq 1$$ and the weight constraints,
with $$y = \kappa \cdot w$$ and $$\kappa > 0$$, then takes $$w = \frac{y}{\kappa}$$ (Charnes and Cooper, 1962).
- The risk measures are per period of the chosen frequency and not annualized;
the drawdowns of the Ulcer Index, the CDaR and the maximum and average drawdown
are those of the uncompounded cumulative return (the sum of the returns, as in
Chekhlov, Uryasev and Zabarankin), which scales with the weights and keeps the
problem linear, as in Riskfolio-Lib and skfolio: they are absolute drawdowns of
a portfolio that keeps its invested amount constant. The compounded drawdowns
of the risk module, relative to the peak value, are close for small drawdowns
and smaller for large ones.
- The CVaR and the CDaR are the values the linear programmes minimize: the average
of the worst α share of the periods (or drawdowns), with a fraction of the
boundary period when αT is not a whole number (Rockafellar and Uryasev,
2002), as in the expected shortfall contributions.
- Riskfolio-Lib's MAD is half of the mean absolute deviation and its lower partial
moments divide by $$T - 1$$, and skfolio's lower partial moment is below the mean;
those scale the measure but leave the weights the same. The Gini mean
difference here is that of the Risk module, $$\frac{\sum_{i=1}^{T} \sum_{j=1}^{T} \left\lvert X_{i} - X_{j}\right\rvert}{T \cdot (T - 1)}$$.
- The target return is a lower bound on the expected return, as in skfolio's
MeanRisk and Riskfolio-Lib: a target below the return of the minimum risk
portfolio within the constraints gives that portfolio, and a target above the
highest return the constraints allow raises an error that states that return.
- The risk free rate is the Toolkit's, averaged over the returns and converted to
a rate per period. For the maximum ratio, some portfolio within the constraints
needs an average return above it; otherwise the method returns an error that
says so.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_mean_risk_weights(objective="maximum_ratio")[["Weight", "Expected Return", "MAD", "MAD Ratio"]]
```

Which returns:

|           |   Weight |   Expected Return |    MAD |   MAD Ratio |
|:----------|---------:|------------------:|-------:|------------:|
| AAPL      |   0.0292 |            0.1932 | 0.0125 |      0.0507 |
| MSFT      |   0.3378 |            0.2017 | 0.0118 |      0.0567 |
| JNJ       |   0.1751 |            0.0987 | 0.0076 |      0.0338 |
| XOM       |   0.4578 |            0.2911 | 0.0129 |      0.079  |
| Portfolio |   1      |            0.2244 | 0.0078 |      0.0967 |

---

## get_critical_line_weights
Calculate the corner portfolios of the efficient frontier with the critical line algorithm of Markowitz (1956).

The critical line algorithm of Markowitz (1956) finds the corner portfolios of the efficient frontier, the exact points where an asset enters or leaves the portfolio. Between two neighbouring corners the efficient weights move along a straight line, so the corners describe the whole long-only (or bounded) frontier without a grid of target returns. The minimum variance portfolio (the last corner) and the maximum Sharpe ratio portfolio follow from them exactly.

Every efficient portfolio minimizes ½ w'Σw - λ μ'w subject to the weights summing to one and lying between their bounds, for some λ ≥ 0, the risk tolerance (the inverse of the risk aversion). The algorithm starts at the portfolio with the highest expected return (λ = ∞) and lowers λ. For the assets strictly between their bounds (the free assets F, the others B are at a bound) the first-order conditions are a linear system.

The formula for the first-order conditions of the free assets is as follows:

$$
\Sigma_{\text{FF}} \cdot w_{F} + \gamma \cdot e = \lambda \cdot \mu_{F} - \Sigma_{\text{FB}} \cdot w_{B}
$$

$$
e' \cdot w_{F} = 1 - e' \cdot w_{B}
$$

Where e is a vector of ones and $$\gamma$$ the multiplier of the budget constraint. The weights are therefore affine in λ until a free asset reaches a bound or the gradient (Σw)_j - λ μ_j + γ of a bound asset changes sign, which frees it. That λ is a corner. On the line between two corners the Sharpe ratio has a single stationary point, which gives the maximum Sharpe ratio portfolio in closed form.

A corner is where an asset reaches a bound or leaves one, so the set of assets at their bounds changes only at corners. An asset that stays at a bound across many corners is held there by the constraints rather than by the estimates, and the frontier is read from the highest return corner down to the minimum variance corner.

**Also known as:** CLA, corner portfolios, turning points of the efficient frontier.

**References:**

- paper | Markowitz, H. (1956). "The Optimization of a Quadratic Function Subject to Linear Constraints." Naval Research Logistics Quarterly, 3(1-2), 111-133.
- paper | Bailey, D. H. and López de Prado, M. (2013). "An Open-Source Implementation of the Critical-Line Algorithm for Portfolio Optimization." Algorithms, 6(1), 169-196.
- library | Referenced against PyPortfolioOpt's [CLA](https://pyportfolioopt.readthedocs.io/en/latest/OtherOptimizers.html#pypfopt.cla.CLA){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. Options are: "sample" (the sample
covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled identity, Ledoit and Wolf, 2004),
"ledoit_wolf_constant_correlation" (shrunk towards the average correlation, Ledoit and Wolf, 2004),
"ledoit_wolf_single_factor" (shrunk towards the covariance that the benchmark as a single factor
implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating Shrinkage, Chen et al., 2010), "shrunk"
(a fixed 10% towards the scaled identity), "semicovariance" (the co-movement below a zero return,
Estrada, 2008), "exponential" (exponentially weighted, recent periods weigh most, RiskMetrics),
"denoised" (the eigenvalues of the correlation matrix that random returns could produce averaged,
Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to zero), "denoised_shrink" (the
noise correlations shrunk towards their diagonal, López de Prado, 2020), "gerber" (co-movements
beyond half a standard deviation, Gerber et al., 2022), "factor" (the covariance of the Fama and
French five factor model with OLS loadings, Fama and French, 1993), "minimum_covariance_determinant"
(the reweighted covariance of the half of the periods with the smallest covariance determinant,
robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the sparse inverse covariance on the
TMFG planar graph of the correlations, Barfuss et al., 2016), "geodesic" (10% towards the scaled
identity along the geodesic of the positive definite matrices, Bhatia, 2007), "regime_adjusted_ew"
(exponentially weighted with a half-life of 40 periods, rescaled by the recent realized against
predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one part of the periods and the
variances along them from the other, averaged over random splits, Lam, 2016), "ccc_garch" (the
next-period covariance of GARCH(1, 1) volatilities with constant correlations, Bollerslev, 1990),
"mm" (the robust MM-estimator, Maronna et al., 2019), "rocke" (Rocke's robust S-estimator, Maronna
et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns. Options are: "mean" (the
historical average), "geometric" (the compounded average), "exponential" (the exponentially weighted
average, recent periods weigh most), "exponential_geometric" (that average compounded over a year),
"capm" (the returns the Capital Asset Pricing Model implies from each asset's beta to the benchmark,
Sharpe, 1964), "bayes_stein" (the averages shrunk towards that of the minimum variance portfolio,
Jorion, 1986), "james_stein" (the averages shrunk towards their grand mean, James and Stein, 1961),
"bodnar_okhrin_parolya" (the averages and their grand mean combined with optimal weights, Bodnar,
Okhrin and Parolya, 2019). Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per corner portfolio, from "Corner 1" (the highest
expected return) to the minimum variance portfolio, followed by the "Minimum
Variance" and "Maximum Sharpe" portfolios, each with its Lambda (the risk
tolerance λ at which it is optimal), the annualized Expected Return,
Volatility and Sharpe Ratio and the weight per asset.

**Notes:**

- The critical line algorithm takes the weight bounds and the budget only; for
sector, country, gross exposure or turnover constraints use
`get_efficient_frontier`, which solves each target return numerically.
- λ is in the units of the annualized expected returns and covariance. The first
corner is optimal for every λ at or above its own, and the last one, at λ = 0,
is the minimum variance portfolio, so it is listed twice.
- PyPortfolioOpt's CLA lists the first portfolio twice (at λ = ∞ and at the first
corner); here it appears once.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_critical_line_weights().drop(columns="Sharpe Ratio")
```

Which returns:

| Portfolio        |   Lambda |   Expected Return |   Volatility |   AAPL |   MSFT |    JNJ |    XOM |
|:-----------------|---------:|------------------:|-------------:|-------:|-------:|-------:|-------:|
| Corner 1         |   0.7508 |            0.2911 |       0.2702 | 0      | 0      | 0      | 1      |
| Corner 2         |   0.2405 |            0.2591 |       0.2031 | 0      | 0.3583 | 0      | 0.6417 |
| Corner 3         |   0.224  |            0.2578 |       0.2016 | 0.0103 | 0.3619 | 0      | 0.6278 |
| Corner 4         |   0      |            0.1577 |       0.135  | 0.0211 | 0.2167 | 0.5821 | 0.1801 |
| Minimum Variance |   0      |            0.1577 |       0.135  | 0.0211 | 0.2167 | 0.5821 | 0.1801 |
| Maximum Sharpe   |   0.147  |            0.2234 |       0.167  | 0.014  | 0.312  | 0.2    | 0.474  |

---

## get_worst_case_mean_variance_weights
Calculate the weights of a worst-case (robust) mean-variance portfolio.

A worst-case (robust) mean-variance portfolio is optimal for the least favourable expected returns within a confidence region around the estimates, instead of for the estimates themselves. The expected returns are the noisiest input of a mean-variance optimization, and the worst case penalizes the portfolios whose return rests most on them.

The formula for the worst-case return $$R(w)$$ is as follows:

$$
\text{Ellipsoid Return} = \mu' \cdot w - \kappa \cdot \sqrt{w' \cdot \Sigma_{\mu} \cdot w}
$$

$$
\text{Box Return} = \mu' \cdot w - \sum_{i=1}^{n} \delta_{i} \cdot \left\lvert w_{i}\right\rvert
$$

$$
\Sigma_{\mu} = \frac{\Sigma \cdot P}{T}
$$

$$
\kappa = \sqrt{\text{Chi Sq Inv}(\alpha, n)}
$$

$$
\delta_{i} = \Phi_{\text{inv}}\left(\frac{1 + \alpha}{2}\right) \cdot \sqrt{\Sigma_{\mu,\text{ii}}}
$$

Where $$\mu$$ is the annualized expected returns, $$\Sigma$$ the annualized covariance matrix, P the periods per year, $$\Sigma_{\mu}$$ the covariance of the annualized average over T periods, $$\alpha$$ the confidence level and n the number of assets. $$\text{Chi Sq Inv}(\alpha, n)$$ is the $$\alpha$$ quantile of the chi-squared distribution with n degrees of freedom and $$\Phi_{\text{inv}}$$ the inverse of the standard normal distribution function. The ellipsoid gives the lowest return over the joint confidence ellipsoid of the n expected returns (Goldfarb and Iyengar, 2003), the box the lowest return when each expected return can lie anywhere in its own confidence interval (Tütüncü and Koenig, 2004).

The objectives replace the expected return $$\mu' \cdot w$$ by $$R(w)$$:

- The maximum Sharpe ratio: maximize $$\frac{R(w) - r_{f}}{\sqrt{w' \cdot \Sigma \cdot w}}$$, solved with the Charnes-Cooper transformation (Charnes and Cooper, 1962).
- The utility: maximize $$R(w) - \left(\frac{\lambda}{2}\right) \cdot w' \cdot \Sigma \cdot w$$ with $$\lambda$$ the risk aversion.
- The minimum variance: minimize $$w' \cdot \Sigma \cdot w$$ subject to $$R(w)$$ being at least the target return.

Compare the robust return of the weights with the plain expected return of the same weights: the gap is what the protection costs in expected return, and the portfolio with the smallest gap is not necessarily the one with the best expected return. Raising the confidence level widens the region, so the gap grows with it, and the result describes the least favourable case within the region rather than the most likely one.

**Also known as:** robust mean-variance, robust Markowitz.

**References:**

- paper | Goldfarb, D. and Iyengar, G. (2003). "Robust Portfolio Selection Problems." Mathematics of Operations Research, 28(1), 1-38.
- paper | Tütüncü, R. H. and Koenig, M. (2004). "Robust Asset Allocation." Annals of Operations Research, 132, 157-187.
- paper | Charnes, A. and Cooper, W. W. (1962). "Programming with Linear Fractional Functionals." Naval Research Logistics Quarterly, 9(3-4), 181-186.
- library | Referenced against Riskfolio-Lib's [Portfolio.wc_optimization](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/portfolio.html#Portfolio.Portfolio.wc_optimization){:target="_blank"} (box)
- library | Referenced against skfolio's [MeanRisk](https://skfolio.org/generated/skfolio.optimization.MeanRisk.html){:target="_blank"} (with an EmpiricalMuUncertaintySet)

**Args:**

- <u>uncertainty (str, optional):</u> The uncertainty set of the expected returns. Options are: "box" (a
confidence interval per estimate), "ellipsoid" (the joint confidence region). Defaults to "box".
- <u>confidence_level (float, optional):</u> The confidence level of the uncertainty
set, e.g. 0.95. A higher level widens the set and gives more cautious
weights. Defaults to 0.95.
- <u>objective (str, optional):</u> Options are: "maximum_sharpe" (the highest worst-case Sharpe ratio),
"utility" (the highest worst-case utility), "minimum_variance" (the lowest variance, which needs a
target return). Defaults to "maximum_sharpe".
- <u>risk_aversion (float, optional):</u> The risk aversion λ of the utility; higher
values give less risky portfolios. Defaults to 2.5.
- <u>target_return (float &#124; None, optional):</u> The lowest annualized worst-case
return of the minimum variance objective, e.g. 0.1 for 10%, with the cash
of a net exposure other than one at the risk free rate. Defaults to
None.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix, as in get_maximum_sharpe_weights.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns, as in
get_maximum_sharpe_weights. Options are: "mean" (the historical average), "geometric" (the
compounded average), "exponential" (the exponentially weighted average, recent periods weigh most),
"exponential_geometric" (that average compounded over a year), "capm" (the returns the Capital Asset
Pricing Model implies from each asset's beta to the benchmark, Sharpe, 1964), "bayes_stein" (the
averages shrunk towards that of the minimum variance portfolio, Jorion, 1986), "james_stein" (the
averages shrunk towards their grand mean, James and Stein, 1961), "bodnar_okhrin_parolya" (the
averages and their grand mean combined with optimal weights, Bodnar, Okhrin and Parolya, 2019).
Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio. The rest, 1 minus the net exposure, is a Cash row at the risk
free rate (negative when borrowed above one), which the Portfolio's Expected
Return and Sharpe Ratio include. Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution, with the Worst-Case Return
and the Worst-Case Sharpe Ratio of every asset on its own and of the
portfolio. Returns and volatilities are annualized.

**Notes:**

- Only the uncertainty of the expected returns is modelled. Uncertainty sets on
the covariance matrix (as in Riskfolio-Lib's worst-case optimization) need
semidefinite programming, which is not available with SciPy's solvers.
- Σ_μ = Σ / T is the covariance of the historical average. For the other
expected return estimators it is an approximation of their uncertainty.
- The box of each expected return is its own two-sided confidence interval
from the normal distribution. Riskfolio-Lib estimates its box and ellipsoid
by bootstrapping by default; with the same δ, Σ_μ and κ the weights agree.
- skfolio's EmpiricalMuUncertaintySet uses only the variances of Σ_μ by default;
the full Σ_μ here equals its full-matrix option.
- With the ellipsoid, Σ_μ = Σ × (periods per year) / T is proportional to Σ, so
every Sharpe ratio falls by the same κ √((periods per year) / T) and the
maximum Sharpe portfolio equals that of `get_maximum_sharpe_weights`. The
ellipsoid changes the weights of the utility and minimum variance objectives,
and the box changes those of all three.
- skfolio's EmpiricalMuUncertaintySet shares the ellipsoid κ² = χ²_n(α) and Σ_μ = Σ / T.
- $$R(w)$$ is concave, so every objective is a convex problem, solved with SLSQP.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_worst_case_mean_variance_weights(
    confidence_level=0.9, maximum_weight=0.5
)[["Weight", "Expected Return", "Worst-Case Return", "Worst-Case Sharpe Ratio"]]
```

Which returns:

|           |   Weight |   Expected Return |   Worst-Case Return |   Worst-Case Sharpe Ratio |
|:----------|---------:|------------------:|--------------------:|--------------------------:|
| AAPL      |      0   |            0.1932 |             -0.0122 |                   -0.1649 |
| MSFT      |      0.5 |            0.2017 |              0.0121 |                   -0.084  |
| JNJ       |      0   |            0.0987 |             -0.0247 |                   -0.349  |
| XOM       |      0.5 |            0.2911 |              0.0919 |                    0.2152 |
| Portfolio |      1   |            0.2464 |              0.052  |                    0.0941 |

---

## get_distributionally_robust_cvar_weights
Calculate the weights of the distributionally robust mean-CVaR portfolio.

The distributionally robust mean-CVaR portfolio minimizes the expected loss plus the risk aversion times the Conditional Value at Risk (CVaR) under the least favourable distribution of the returns within a Wasserstein ball around the historical returns. The historical returns are one sample of the distribution; the ball holds every distribution that lies within a transport distance ε of it, so the portfolio is protected against distributions with heavier losses than the sample happened to show.

With $$X = \xi' \cdot w$$ the portfolio return, $$\alpha$$ the tail probability, $$\rho$$ the risk aversion and $$\epsilon$$ the radius, the weights minimize the largest value of $$\mathbb{E}_{Q}\left[-X\right] + \rho \cdot \text{CVaR}_{\alpha,Q}(-X)$$ over the distributions Q in the ball, where the distance between two distributions is the least average 1-norm change in the returns of the assets that turns one into the other (the type-1 Wasserstein distance), and returns stay at or above -100%. Mohajerin Esfahani and Kuhn (2018) show that this worst case is a linear programme: with the CVaR written as the minimum over $$\tau$$ of $$\tau + \frac{\mathbb{E}\left[\max\left(-X - \tau, 0\right)\right]}{\alpha}$$ the loss is the maximum of two linear pieces, and its worst case is the minimum of $$\lambda \cdot \epsilon + \frac{\sum_{t=1}^{T} s_{t}}{T}$$ over $$\lambda \geq 0$$, with $$s_{t}$$ bounding each piece in period t after the most harmful shift of the returns. Per asset that shift is either none or down to -100%, so the worst case is found exactly. At a radius of 0 it is the historical mean-CVaR portfolio.

A larger radius moves the portfolio towards holdings whose losses stay small under heavier-tailed distributions than the sample shows, and at a radius of zero it is the historical mean-CVaR portfolio. Compare the weights with that historical portfolio: the gap grows with the radius, and since the radius is a choice, the result states how much protection was wanted rather than a forecast.

**Also known as:** Wasserstein robust CVaR, DRO CVaR, distributionally robust mean-CVaR.

**References:**

- paper | Mohajerin Esfahani, P. and Kuhn, D. (2018). "Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations." Mathematical Programming, 171(1-2), 115-166.
- paper | Rockafellar, R. T. and Uryasev, S. (2000). "Optimization of Conditional Value-at-Risk." Journal of Risk, 2(3), 21-41.
- library | Referenced against skfolio's [DistributionallyRobustCVaR](https://skfolio.org/generated/skfolio.optimization.DistributionallyRobustCVaR.html){:target="_blank"}

**Args:**

- <u>alpha (float, optional):</u> The tail probability α of the CVaR, e.g. 0.05
for the average of the worst 5% of periods. Defaults to 0.05.
- <u>wasserstein_radius (float, optional):</u> The radius ε of the Wasserstein ball, in
returns per period of the chosen frequency: the average total change in
the returns of all assets that the distributions considered may have.
Defaults to 0.0005, which suits daily returns (see the Notes).
- <u>risk_aversion (float, optional):</u> The weight ρ of the CVaR against the
expected loss; a high value gives the minimum worst-case CVaR portfolio.
Defaults to 1.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio. The rest, 1 minus the net exposure, is a Cash row at the risk
free rate (negative when borrowed above one), which the Portfolio's Expected
Return and Sharpe Ratio include. Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution, with the historical CVaR and
the Worst-Case CVaR over the Wasserstein ball (per period, positive for a
loss) of every asset on its own and of the portfolio.

**Notes:**

- The radius is in returns per period, so it depends on the frequency. For a
long-only portfolio and a small radius the worst case adds
$$\epsilon \cdot \left(1 + \frac{\rho}{\alpha}\right) \cdot \max\left(w_{i}\right)$$ to the historical objective: the least
favourable distribution moves the asset with the largest weight down in the
tail periods, which favours spreading the weights. With daily returns a radius
of about 0.002 or more already gives equal weights, so the default is 0.0005
(skfolio's is 0.02).
- The worst-case CVaR of an asset or portfolio is the same programme with the
weights fixed, without the expected loss.
- skfolio's DistributionallyRobustCVaR has the same formulation (a 1-norm transport
cost, returns of at least -100%) and the same α = 0.05 (its β = 0.95) and ρ = 1 by
default.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_distributionally_robust_cvar_weights()[
    ["Weight", "Expected Return", "CVaR", "Worst-Case CVaR"]
]
```

Which returns:

|           |   Weight |   Expected Return |   CVaR |   Worst-Case CVaR |
|:----------|---------:|------------------:|-------:|------------------:|
| AAPL      |   0.0581 |            0.1932 | 0.039  |            0.049  |
| MSFT      |   0.2543 |            0.2017 | 0.0356 |            0.0456 |
| JNJ       |   0.4117 |            0.0987 | 0.0227 |            0.0327 |
| XOM       |   0.2759 |            0.2911 | 0.0373 |            0.0473 |
| Portfolio |   1      |            0.1835 | 0.0199 |            0.0241 |

---

## get_maximum_diversification_weights
Calculate the weights of the maximum diversification portfolio.

The maximum diversification portfolio of Choueifaty and Coignard (2008) is the fully invested portfolio with the highest diversification ratio, the weighted average volatility of its assets divided by its own volatility. The ratio is one for a single asset and grows as the assets move less together, so the portfolio holds the assets that diversify each other most. It needs no expected returns, and when every asset has the same Sharpe ratio it is also the maximum Sharpe ratio portfolio.

The weights maximize DR(w) = w'σ / √(w'Σw) subject to the weights summing to one and lying between the minimum and maximum weight, with σ the volatilities of the assets and Σ their annualized covariance matrix. The square of the ratio is the number of independent risk factors a long-only portfolio effectively holds.

The ratio measures the gain from holding the assets together, and the weights go to the holdings that offset each other most, not to those with the best return or the lowest volatility. With the bounds not binding, the weight of an asset uncorrelated with the others falls as its volatility rises, so the portfolio leans towards the calm assets.

**Also known as:** most diversified portfolio, MDP, maximum diversification ratio.

**References:**

- paper | Choueifaty, Y. and Coignard, Y. (2008). "Toward Maximum Diversification." The Journal of Portfolio Management, 35(1), 40-51.
- paper | Choueifaty, Y., Froidure, T. and Reynier, J. (2013). "Properties of the Most Diversified Portfolio." Journal of Investment Strategies, 2(2), 49-70.
- library | Referenced against skfolio's [MaximumDiversification](https://skfolio.org/generated/skfolio.optimization.MaximumDiversification.html){:target="_blank"}

**Args:**

- <u>period (str, optional):</u> The frequency of the returns the covariance matrix is estimated from. Options
are: "daily" (daily returns), "weekly" (weekly returns), "monthly" (monthly returns), "quarterly"
(quarterly returns), "yearly" (yearly returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio, 0 for a market neutral one (which needs a negative
minimum_weight). The rest, 1 minus the net exposure, is a Cash row at the
risk free rate (negative when borrowed above one), which the Portfolio's
Expected Return and Sharpe Ratio include. Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover or transaction cost needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution, with the Diversification Ratio
of the portfolio (one for every asset on its own). Returns and volatilities are
annualized.

**Notes:**

- The ratio is maximized directly, so it works with any weight bounds, including
short positions; with a negative minimum weight the ratio no longer counts
independent risk factors.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_maximum_diversification_weights()[
    ["Weight", "Volatility", "Sharpe Ratio", "Risk Contribution", "Diversification Ratio"]
]
```

Which returns:

|           |   Weight |   Volatility |   Sharpe Ratio |   Risk Contribution |   Diversification Ratio |
|:----------|---------:|-------------:|---------------:|--------------------:|------------------------:|
| AAPL      |   0.0923 |       0.2786 |         0.5727 |              0.1145 |                     1   |
| MSFT      |   0.2349 |       0.2572 |         0.6532 |              0.2687 |                     1   |
| JNJ       |   0.4194 |       0.1673 |         0.3867 |              0.3122 |                     1   |
| XOM       |   0.2533 |       0.2702 |         0.9522 |              0.3046 |                     1   |
| Portfolio |   1      |       0.1405 |         1.043  |              1      |                     1.6 |

---

## get_minimum_tracking_error_weights
Calculate the weights of the portfolio of the Toolkit's assets that follows the benchmark most closely.

The minimum tracking error portfolio is the fully invested portfolio with the lowest tracking error, the volatility of its return minus the benchmark's (Roll, 1992). With the information ratio as the objective it is instead the portfolio with the highest information ratio, the expected return above the benchmark per unit of tracking error, which is what an active manager measured against the benchmark maximizes.

The tracking error is $$\text{TE}(w) = \sqrt{\operatorname{var}\left(R \cdot w - r_{b}\right)}$$, which equals $$\sqrt{w' \cdot \Sigma_{\text{AA}} \cdot w - 2 \cdot w' \cdot \Sigma_{\text{Ab}} + \sigma_{b}^{2}}$$, with $$\Sigma_{\text{AA}}$$ the annualized covariance matrix of the assets, $$\Sigma_{\text{Ab}}$$ their covariances with the benchmark and $$\sigma_{b}^{2}$$ the benchmark's variance. The information ratio is $$\frac{w' \cdot \mu + \left(1 - \sum w\right) \cdot r_{f} - \mu_{b}}{\text{TE}(w)}$$, with $$\mu$$ and $$\mu_{b}$$ the annualized expected returns and the part not invested at the risk free rate $$r_{f}$$, which leaves the tracking error as it is.

A low tracking error means the portfolio's returns move with the benchmark's, not that it earns the benchmark's return: a steady gap above the benchmark has no volatility of its own and adds nothing to the figure. The information ratio, when it is the objective, adds the part not invested at the risk free rate to its numerator and leaves the tracking error unchanged, so an under-invested portfolio can look better on that ratio for reasons unrelated to its holdings.

**Also known as:** index tracking, benchmark tracking, minimum active risk portfolio.

**References:**

- paper | Roll, R. (1992). "A Mean/Variance Analysis of Tracking Error." The Journal of Portfolio Management, 18(4), 13-22.
- paper | Jorion, P. (2003). "Portfolio Optimization with Tracking-Error Constraints." Financial Analysts Journal, 59(5), 70-82.
- paper | Grinold, R.C. and Kahn, R.N. (2000). "Active Portfolio Management." 2nd edition, McGraw-Hill.
- library | Referenced against skfolio's [BenchmarkTracker](https://skfolio.org/generated/skfolio.optimization.BenchmarkTracker.html){:target="_blank"} (tracking error)
- library | Referenced against PyPortfolioOpt's [objective_functions.ex_post_tracking_error](https://pyportfolioopt.readthedocs.io/en/latest/MeanVariance.html#pypfopt.objective_functions.ex_post_tracking_error){:target="_blank"} (tracking error)
- library | Referenced against skfolio's [MeanRisk](https://skfolio.org/generated/skfolio.optimization.MeanRisk.html){:target="_blank"} (information ratio)

**Args:**

- <u>objective (str, optional):</u> Options are: "tracking_error" (the lowest tracking error),
"information_ratio" (the highest information ratio). Defaults to "tracking_error".
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix of the assets and the benchmark.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns. Options are: "mean" (the
historical average), "geometric" (the compounded average), "exponential" (the exponentially weighted
average, recent periods weigh most), "exponential_geometric" (that average compounded over a year),
"capm" (the returns the Capital Asset Pricing Model implies from each asset's beta to the benchmark,
Sharpe, 1964), "bayes_stein" (the averages shrunk towards that of the minimum variance portfolio,
Jorion, 1986), "james_stein" (the averages shrunk towards their grand mean, James and Stein, 1961),
"bodnar_okhrin_parolya" (the averages and their grand mean combined with optimal weights, Bodnar,
Okhrin and Parolya, 2019). Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio, 0 for a market neutral one (which needs a negative
minimum_weight). The rest, 1 minus the net exposure, is a Cash row at the
risk free rate (negative when borrowed above one), which the Portfolio's
Expected Return and Sharpe Ratio include. Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover or transaction cost needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight, Expected Return,
Volatility, Sharpe Ratio and Risk Contribution, and against the benchmark the
Active Return, Tracking Error and Information Ratio (each asset on its own and
the portfolio). Returns, volatilities and tracking errors are annualized.

**Notes:**

- The returns are taken between the periods in which every asset and the benchmark
have a return, with the returns of a period in which one market is closed carried,
compounded, into the next.
- With the sample covariance the tracking error equals the annualized standard
deviation (with $$n - 1$$ in the denominator) of the historical active returns $$R \cdot w - r_{b}$$.
- The information ratio needs an asset that expects more than the benchmark;
otherwise no portfolio has a positive information ratio and an error is raised.
- The weights sum to the net exposure, one by default, and lie between the minimum and maximum weight.
- The benchmark is the Toolkit's (SPY by default) and is not one of the assets.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_minimum_tracking_error_weights()[
    ["Weight", "Expected Return", "Active Return", "Tracking Error", "Information Ratio"]
]
```

Which returns:

|           |   Weight |   Expected Return |   Active Return |   Tracking Error |   Information Ratio |
|:----------|---------:|------------------:|----------------:|-----------------:|--------------------:|
| AAPL      |   0.249  |            0.1933 |          0.0411 |           0.1861 |              0.2209 |
| MSFT      |   0.3641 |            0.2017 |          0.0495 |           0.1693 |              0.2923 |
| JNJ       |   0.2149 |            0.0984 |         -0.0538 |           0.2113 |             -0.2545 |
| XOM       |   0.172  |            0.291  |          0.1388 |           0.2658 |              0.5224 |
| Portfolio |   1      |            0.1928 |          0.0406 |           0.0881 |              0.4603 |

---

## get_growth_optimal_weights
Calculate the weights of the growth optimal (Kelly) portfolio.

The growth optimal portfolio, the Kelly criterion of Kelly (1956) applied to a portfolio, is the fully invested portfolio with the highest expected logarithmic growth of wealth, which in the long run ends up with more wealth than any other strategy with near certainty (Breiman, 1961). Because the full Kelly portfolio is volatile and sensitive to errors in the expected returns, investors often hold a fraction of it (fractional Kelly) and keep the rest in cash.

The exact method maximizes the average log return over the historical returns, $$\frac{\sum_{t=1}^{T} \ln\left(1 + r'_{t} \cdot w\right)}{T}$$. The approximate method maximizes its second-order approximation $$w' \cdot \mu - \frac{w' \cdot \Sigma \cdot w}{2}$$, which is a mean-variance portfolio with a risk aversion of one; it uses the expected returns and covariance matrix instead of the returns themselves. Both keep the weights summing to one and between the minimum and maximum weight. The weights are then multiplied by the fraction and the remainder, 1 - fraction, is held in cash at the risk free rate (borrowed when the fraction is above one).

The growth mix is the one that compounds fastest over these returns, not the one with the highest average return: the logarithm falls without limit as a period's return approaches minus one hundred per cent, so one period with a near-total loss weighs heavily against an asset. The approximate method is a mean-variance portfolio with a fixed risk aversion, so its weights match the exact ones only where the returns are small and close to normal, and a gap between the two methods shows that the second-order approximation is not adequate for these returns.

**Also known as:** Kelly portfolio, log-optimal portfolio, maximum geometric return, fractional Kelly.

**References:**

- paper | Kelly, J.L. (1956). "A New Interpretation of Information Rate." Bell System Technical Journal, 35(4), 917-926.
- paper | Breiman, L. (1961). "Optimal Gambling Systems for Favorable Games." Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability, 1, 65-78.
- paper | Thorp, E.O. (2006). "The Kelly Criterion in Blackjack, Sports Betting and the Stock Market." Handbook of Asset and Liability Management, 1, 385-428.
- library | Referenced against Riskfolio-Lib's [Portfolio.optimization](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/portfolio.html#Portfolio.Portfolio.optimization){:target="_blank"} (Kelly criterion)

**Args:**

- <u>method (str, optional):</u> Options are: "exact" (the historical log returns), "approximate" (the
mean-variance approximation). Defaults to "exact".
- <u>fraction (float, optional):</u> The share of the growth optimal portfolio to hold,
e.g. 0.5 for half Kelly; the rest is cash. Defaults to 1.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix, used by the "approximate" method and
for the volatility and risk contributions. Options are: "sample" (the sample covariance, ddof=1),
"ledoit_wolf" (shrunk towards the scaled identity, Ledoit and Wolf, 2004),
"ledoit_wolf_constant_correlation" (shrunk towards the average correlation, Ledoit and Wolf, 2004),
"ledoit_wolf_single_factor" (shrunk towards the covariance that the benchmark as a single factor
implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating Shrinkage, Chen et al., 2010), "shrunk"
(a fixed 10% towards the scaled identity), "semicovariance" (the co-movement below a zero return,
Estrada, 2008), "exponential" (exponentially weighted, recent periods weigh most, RiskMetrics),
"denoised" (the eigenvalues of the correlation matrix that random returns could produce averaged,
Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to zero), "denoised_shrink" (the
noise correlations shrunk towards their diagonal, López de Prado, 2020), "gerber" (co-movements
beyond half a standard deviation, Gerber et al., 2022), "factor" (the covariance of the Fama and
French five factor model with OLS loadings, Fama and French, 1993), "minimum_covariance_determinant"
(the reweighted covariance of the half of the periods with the smallest covariance determinant,
robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the sparse inverse covariance on the
TMFG planar graph of the correlations, Barfuss et al., 2016), "geodesic" (10% towards the scaled
identity along the geodesic of the positive definite matrices, Bhatia, 2007), "regime_adjusted_ew"
(exponentially weighted with a half-life of 40 periods, rescaled by the recent realized against
predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one part of the periods and the
variances along them from the other, averaged over random splits, Lam, 2016), "ccc_garch" (the
next-period covariance of GARCH(1, 1) volatilities with constant correlations, Bollerslev, 1990),
"mm" (the robust MM-estimator, Maronna et al., 2019), "rocke" (Rocke's robust S-estimator, Maronna
et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns. Options are: "mean" (the
historical average), "geometric" (the compounded average), "exponential" (the exponentially weighted
average, recent periods weigh most), "exponential_geometric" (that average compounded over a year),
"capm" (the returns the Capital Asset Pricing Model implies from each asset's beta to the benchmark,
Sharpe, 1964), "bayes_stein" (the averages shrunk towards that of the minimum variance portfolio,
Jorion, 1986), "james_stein" (the averages shrunk towards their grand mean, James and Stein, 1961),
"bodnar_okhrin_parolya" (the averages and their grand mean combined with optimal weights, Bodnar,
Okhrin and Parolya, 2019). Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully
invested portfolio, 0 for a market neutral one (which needs a negative
minimum_weight). Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset, for the Cash (when the fraction is not one) and for the
portfolio, the Weight, Expected Return, Volatility, Sharpe Ratio and Risk
Contribution, with the Log Growth, the annualized average log return of each
asset on its own and of the portfolio. Returns and volatilities are annualized.

**Notes:**

- With historical average returns the full Kelly weights tend to concentrate in the
assets that happened to grow fastest; a fraction below one or a maximum weight
tempers that. The expected returns only enter the approximate method; the
exact method uses the returns themselves.
- The log growth is the average of $$\ln\left(1 + r\right)$$ per period times the number of periods
in a year, so the growth of daily returns is comparable to that of monthly ones.
- The weight bounds, sector and country bounds and exposures apply to the full
Kelly portfolio; the fraction then scales it, so the weights sum to the fraction
times the net exposure and the rest is cash.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_growth_optimal_weights(fraction=0.5, maximum_weight=0.4)
```

Which returns:

|           |   Weight |   Expected Return |   Volatility |   Sharpe Ratio |   Risk Contribution |   Log Growth |
|:----------|---------:|------------------:|-------------:|---------------:|--------------------:|-------------:|
| AAPL      |      0.1 |            0.1933 |       0.2786 |         0.5727 |              0.2141 |       0.1547 |
| MSFT      |      0.2 |            0.2017 |       0.2572 |         0.6532 |              0.4118 |       0.1687 |
| JNJ       |      0   |            0.0984 |       0.1673 |         0.3867 |              0      |       0.0844 |
| XOM       |      0.2 |            0.291  |       0.2702 |         0.9522 |              0.374  |       0.2544 |
| Cash      |      0.5 |            0.0337 |       0      |                |              0      |       0.0337 |
| Portfolio |      1   |            0.1347 |       0.0959 |         1.0531 |              1      |       0.1301 |

---

## get_resampled_efficient_weights
Calculate the weights of the resampled efficient portfolio (Michaud resampling).

The resampled efficient portfolio of Michaud (1998) is the average of the optimal weights over many return histories that could have been observed instead of the actual one. A single optimization takes the estimated expected returns and covariances at face value and piles into the assets whose estimates happen to be highest; averaging over resampled histories only gives an asset a large weight when it earns it in most of them, which makes the weights more diversified and more stable from one estimate to the next.

Every draw has as many periods as the returns. With parametric resampling, as in Michaud, the draws come from a multivariate normal distribution with the estimated expected returns and covariance; with the bootstrap they are periods of the actual returns drawn with replacement, which keeps their fat tails and skew. The objective is optimized on the sample mean and sample covariance of every draw within the constraints, and the weights are averaged.

A weight in the resampled portfolio is an average over the draws, so an asset that is favoured in only a few of them gets a small weight even when a single optimization on the estimates would have given it a large one. Compare the result with the weights of the same objective on the estimates themselves: a large gap marks assets whose weight rests on the noise in their estimates, which the averaging spreads out.

**Also known as:** Michaud resampling, resampled efficiency, resampled efficient frontier, portfolio resampling.

**References:**

- paper | Michaud, R. O. (1998). "Efficient Asset Management: A Practical Guide to Stock Portfolio Optimization and Asset Allocation." Harvard Business School Press.
- paper | Scherer, B. (2002). "Portfolio Resampling: Review and Critique." Financial Analysts Journal, 58(6), 98-109.
- library | Referenced against Riskfolio-Lib's [Portfolio.optimization](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/portfolio.html#Portfolio.Portfolio.optimization){:target="_blank"} (every draw)

**Args:**

- <u>objective (str, optional):</u> The portfolio optimized in every draw. Options are: "maximum_sharpe" (the
highest Sharpe ratio), "minimum_variance" (the lowest variance), "mean_variance" (the utility with
the risk aversion). Defaults to "maximum_sharpe".
- <u>resamples (int, optional):</u> The number of resampled return histories. The
average settles as their number grows; 500 keeps the weights within
about a percentage point of their limit for a handful of assets.
Defaults to 500.
- <u>resampling (str, optional):</u> How the histories are drawn. Options are: "parametric" (a multivariate
normal distribution with the estimated expected returns and covariance), "bootstrap" (the actual
periods, drawn with replacement). Defaults to "parametric".
- <u>seed (int &#124; None, optional):</u> The seed of the random draws; the same seed
gives the same weights. Defaults to 0; None draws anew on every call.
- <u>risk_aversion (float, optional):</u> The risk aversion of the mean-variance objective. Defaults to 2.5.
- <u>period (str, optional):</u> The frequency of the returns. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix the "parametric" draws come from and
the table reports. Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk
towards the scaled identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk
towards the average correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards
the covariance that the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle
Approximating Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity),
"semicovariance" (the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially
weighted, recent periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation
matrix that random returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those
eigenvalues set to zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal,
López de Prado, 2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al.,
2022), "factor" (the covariance of the Fama and French five factor model with OLS loadings, Fama and
French, 1993), "minimum_covariance_determinant" (the reweighted covariance of the half of the
periods with the smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen,
1999), "jlogo" (the sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss
et al., 2016), "geodesic" (10% towards the scaled identity along the geodesic of the positive
definite matrices, Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of
40 periods, rescaled by the recent realized against predicted risk, Paleologo, 2025), "nercome"
(eigenvectors from one part of the periods and the variances along them from the other, averaged
over random splits, Lam, 2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities
with constant correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019),
"rocke" (Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>expected_returns (str, optional):</u> The estimator of the expected returns the "parametric" draws are
centred on. Options are: "mean" (the historical average), "geometric" (the compounded average),
"exponential" (the exponentially weighted average, recent periods weigh most),
"exponential_geometric" (that average compounded over a year), "capm" (the returns the Capital Asset
Pricing Model implies from each asset's beta to the benchmark, Sharpe, 1964), "bayes_stein" (the
averages shrunk towards that of the minimum variance portfolio, Jorion, 1986), "james_stein" (the
averages shrunk towards their grand mean, James and Stein, 1961), "bodnar_okhrin_parolya" (the
averages and their grand mean combined with optimal weights, Bodnar, Okhrin and Parolya, 2019).
Defaults to "mean".
- <u>expected_returns_span (int, optional):</u> The span in periods of the exponentially weighted expected
returns. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio, 0 for a market neutral one. The rest, 1 minus the net exposure,
is a Cash row at the risk free rate (negative when borrowed above one),
which the Portfolio's Expected Return and Sharpe Ratio include. Defaults to
1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from; they add a Turnover column, &#124;w_i - w0_i&#124;
per asset and its sum for the portfolio. Defaults to None, which uses
the latest weights of the Portfolio the Toolkit came from when a maximum
turnover needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset and for the portfolio, the Weight (the average over
the draws), Expected Return, Volatility, Sharpe Ratio and Risk Contribution
from the estimated expected returns and covariance, with the Weight Standard
Deviation over the draws per asset: how uncertain the optimal weight of the
asset is. Returns and volatilities are annualized.

**Notes:**

- The constraints are linear (or convex, for the gross exposure and turnover), so
the average of weights that meet them meets them too.
- The expected returns and covariance of every draw are its sample mean and
sample covariance; the estimators above set the distribution the parametric
draws come from. A draw without a solution (e.g. one in which no asset beats
the risk free rate for the maximum Sharpe ratio) is left out of the average,
with a warning that says how many were.
- The resampled portfolio is not on the efficient frontier of the estimates: it
gives up some expected Sharpe ratio, measured on those estimates, for weights
that depend less on them (Scherer, 2002).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_resampled_efficient_weights()[
    ["Weight", "Expected Return", "Volatility", "Sharpe Ratio", "Weight Standard Deviation"]
]
```

Which returns:

|           |   Weight |   Expected Return |   Volatility |   Sharpe Ratio |   Weight Standard Deviation |
|:----------|---------:|------------------:|-------------:|---------------:|----------------------------:|
| AAPL      |   0.097  |            0.1932 |       0.2786 |         0.5725 |                      0.1559 |
| MSFT      |   0.2598 |            0.2017 |       0.2571 |         0.6534 |                      0.212  |
| JNJ       |   0.2171 |            0.0987 |       0.1673 |         0.3884 |                      0.2159 |
| XOM       |   0.4261 |            0.2911 |       0.2702 |         0.9524 |                      0.2297 |
| Portfolio |   1      |            0.2166 |       0.1622 |         1.1273 |                             |

---

## get_black_litterman_weights
Calculate the Black-Litterman expected returns and the weights they lead to.

Black-Litterman builds a portfolio from the market's weights and an investor's own views on what assets will return: without views it holds the market, and each view tilts the weights away from it, in proportion to the confidence in that view. It exists because historical average returns make mean-variance weights extreme and unstable, so the expected returns start instead from those at which holding the market portfolio is optimal.

Views are absolute ({"AAPL": 0.10}: AAPL returns 10% a year in total, risk free rate included) or relative ({"AAPL-MSFT": 0.02}: AAPL beats MSFT by 2% a year). Without a confidence, a view is as uncertain as the variance of the view portfolio scaled by $$\tau$$, the uncertainty of the implied returns relative to the covariance (He and Litterman, 1999); a confidence c scales that by $$\frac{1 - c}{c}$$, the method of Idzorek (2005) in the closed form of Walters (2014), so a confidence of 0.5 keeps that uncertainty and one close to 1 moves the return all the way to the view. The risk aversion is 2.5 by default, the value He and Litterman (1999) use for the world market, or the one the benchmark implies, its annualized average excess return over its annualized variance. The weights are the mean-variance portfolio of the posterior returns with the same risk aversion. Without views, or with relative views only, the risk free rate shifts every return by the same amount and leaves the weights unchanged; an absolute view is compared with the implied total return, so there it matters.

The Black-Litterman Model of Black and Litterman (1992) combines the implied returns of the market with views on the assets. The implied excess returns are the reverse optimization of the market weights: the returns for which the market portfolio is the mean-variance optimum. A Bayesian update then blends them with the views, each weighed by its uncertainty.

The formula for the Black-Litterman Model starts from the implied returns Pi, with $$\delta$$ the risk aversion, $$\Sigma$$ the annualized covariance matrix of the assets, $$w_{m}$$ the market weights and $$r_{f}$$ the risk free rate, which makes them total returns like the absolute views:

$$
\Pi = \delta \cdot \Sigma \cdot w_{m} + r_{f}
$$

Every view k is a row $$p_{k}$$ of the matrix P, the weights of its view portfolio, with the view return $$Q_{k}$$ and the uncertainty $$\Omega_{k}$$ from $$\tau$$ and the confidence $$c_{k}$$:

$$
\Omega_{k} = \frac{\tau \cdot p'_{k} \cdot \Sigma \cdot p_{k} \cdot (1 - c_{k})}{c_{k}}
$$

The posterior returns $$\mu$$ move the implied returns towards the views, and M is the uncertainty that remains in them:

$$
\mu = \Pi + \tau \cdot \Sigma \cdot P' \cdot (P \cdot \tau \cdot \Sigma \cdot P' + \Omega)^{-1} \cdot (Q - P \cdot \Pi)
$$

$$
M = \tau \cdot \Sigma - \tau \cdot \Sigma \cdot P' \cdot (P \cdot \tau \cdot \Sigma \cdot P' + \Omega)^{-1} \cdot P \cdot \tau \cdot \Sigma
$$

$$
\Sigma_{\text{Post}} = \Sigma + M
$$

A view moves not only the assets it names but every asset correlated with them, which is what keeps the weights balanced: a view that AAPL will do well also lifts the expected return of correlated stocks such as MSFT. Without views $$M = \tau \cdot \Sigma$$ and the weights are the market weights.

The Augmented Black-Litterman Model of Cheung (2009) takes views on factors next to, or instead of, views on the assets. The assets and the factors, by default the five factors of Fama and French (Mkt-RF, SMB, HML, RMW and CMA) with loadings from an OLS regression of the assets on the factors, form one vector, so a view on a factor ({"HML": 0.03}, value beats growth by 3% a year) moves every asset through its covariance with that factor.

The formula for the Augmented Black-Litterman Model starts from the implied returns Pi of the assets and $$\Pi_{f}$$ of the factors, the factor premiums the market portfolio implies, with $$\delta$$ the risk aversion, $$\Sigma$$ the annualized covariance matrix of the assets, $$\Sigma_{f}$$ that of the factors, B the loadings of the assets on the factors, $$w_{m}$$ the market weights and $$r_{f}$$ the risk free rate:

$$
\Pi = \delta \cdot \Sigma \cdot w_{m} + r_{f}
$$

$$
\Pi_{f} = \delta \cdot \Sigma_{f} \cdot B' \cdot w_{m}
$$

It stacks the two into $$\Pi_{a}$$, with the covariance $$\Sigma_{a}$$ that holds $$\Sigma$$, $$B \cdot \Sigma_{f}$$, its transpose and $$\Sigma_{f}$$ as its four blocks, and the views on assets and factors as the rows of $$P_{a}$$ with the view returns Q and the uncertainties $$\Omega_{k}$$ from $$\tau$$ and the confidence $$c_{k}$$:

$$
\Omega_{k} = \frac{\tau \cdot p'_{k} \cdot \Sigma_{a} \cdot p_{k} \cdot (1 - c_{k})}{c_{k}}
$$

$$
\mu_{a} = \Pi_{a} + \tau \cdot \Sigma_{a} \cdot P'_{a} \cdot (P_{a} \cdot \tau \cdot \Sigma_{a} \cdot P'_{a} + \Omega)^{-1} \cdot (Q - P_{a} \cdot \Pi_{a})
$$

The posterior returns of the assets are the asset part of $$\mu_{a}$$. Factor views are premiums, without the risk free rate; without factor views and with the factors left out, it is the Black-Litterman Model itself.

Compare the posterior return of each asset with its implied return: a move for an asset that no view names shows how much its loading on the viewed factors carries the change, which is the channel the augmented model adds to the asset-only one. A factor view that the implied premium already matches leaves the returns where they were, so a result far from the implied return needs a view that the market portfolio does not agree with.

The Bayesian Black-Litterman Model of Kolm and Ritter (2017) puts the views on the factors of a factor model rather than on the assets: the prior is the factor model itself, with the historical average factor returns as the prior factor premiums, the views update those premiums, and the asset returns follow from the model. It takes views on the factors only, never on the assets, and needs no market weights.

The formula for the Bayesian Black-Litterman Model starts from the prior factor premiums $$\mu_{f}$$, the historical average factor returns with uncertainty $$\tau \cdot \Sigma_{f}$$, and the views on the factors as the rows of P with the view returns Q and the uncertainties Omega; the posterior premiums $$\Pi_{\text{hat}}$$ and their uncertainty $$S_{\text{hat}}$$ are:

$$
S_{\text{hat}} = \tau \cdot \Sigma_{f} - \tau \cdot \Sigma_{f} \cdot P' \cdot (P \cdot \tau \cdot \Sigma_{f} \cdot P' + \Omega)^{-1} \cdot P \cdot \tau \cdot \Sigma_{f}
$$

$$
\Pi_{\text{hat}} = \mu_{f} + \tau \cdot \Sigma_{f} \cdot P' \cdot (P \cdot \tau \cdot \Sigma_{f} \cdot P' + \Omega)^{-1} \cdot (Q - P \cdot \mu_{f})
$$

The asset returns and their covariance follow from the factor model, with $$\alpha$$ the intercepts, B the loadings and D the residual variances of the assets:

$$
\mu = \alpha + B \cdot \Pi_{\text{hat}}
$$

$$
\Sigma_{\text{Post}} = B \cdot \Sigma_{f} \cdot B' + D + B \cdot S_{\text{hat}} \cdot B'
$$

Without views the expected return of every asset is its average return, $$\alpha + B \cdot \mu_{f}$$, and the weights are the mean-variance portfolio of $$\mu$$ and $$\Sigma_{\text{Post}}$$; a view on a factor moves every asset in proportion to its loading on that factor.

The posterior covariance adds the uncertainty of the premiums to the factor covariance and the residual variance, so the residual part does not shrink with the views: an asset with a large residual variance keeps its risk whatever is said about the factors. The intercept of each asset is not moved by the views, so an asset with a high intercept keeps part of its return from the history however the views are set.

**Also known as:**

- Black-Litterman Model: BL model, equilibrium returns with views, implied returns
- Augmented Black-Litterman Model: augmented Black-Litterman, factor views
- Bayesian Black-Litterman Model: Bayesian Black-Litterman, BLB, factor model views

**References:**

- paper | Black-Litterman Model: Black, F. and Litterman, R. (1992). "Global Portfolio Optimization." Financial Analysts Journal, 48(5), 28-43.
- paper | Black-Litterman Model: He, G. and Litterman, R. (1999). "The Intuition Behind Black-Litterman Model Portfolios." Goldman Sachs Investment Management Research.
- paper | Black-Litterman Model: Idzorek, T. (2005). "A Step-by-Step Guide to the Black-Litterman Model: Incorporating User-Specified Confidence Levels." Working paper.
- paper | Black-Litterman Model: Walters, J. (2014). "The Black-Litterman Model in Detail." SSRN Working Paper 1314585.
- paper | Augmented Black-Litterman Model: Cheung, W. (2009). "The Augmented Black-Litterman Model: A Ranking-Free Approach to Factor-Based Portfolio Construction and Beyond." SSRN Working Paper 1347648.
- paper | Bayesian Black-Litterman Model: Kolm, P. and Ritter, G. (2017). "On the Bayesian Interpretation of Black-Litterman." European Journal of Operational Research, 258(2), 564-572.
- library | Referenced against PyPortfolioOpt's [BlackLittermanModel](https://github.com/PyPortfolio/PyPortfolioOpt/blob/v1.6.0/pypfopt/black_litterman.py#L86){:target="_blank"} (Black-Litterman Model)
- library | Referenced against Riskfolio-Lib's [augmented_black_litterman](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.augmented_black_litterman){:target="_blank"} (Augmented Black-Litterman Model)
- library | Referenced against Riskfolio-Lib's [black_litterman_bayesian](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.black_litterman_bayesian){:target="_blank"} (Bayesian Black-Litterman Model)
- library | Shares similar logic as Riskfolio-Lib's [black_litterman](https://riskfolio-lib.readthedocs.io/en/latest/riskfoliolib/parameters.html#ParamsEstimation.black_litterman){:target="_blank"} (Black-Litterman Model)
- library | Shares similar logic as PyPortfolioOpt's [market_implied_risk_aversion](https://pyportfolioopt.readthedocs.io/en/latest/BlackLitterman.html#pypfopt.black_litterman.market_implied_risk_aversion){:target="_blank"}

**Args:**

- <u>views (dict[str, float] &#124; None, optional):</u> The annualized views, absolute views
as total returns, as described above, for the standard and augmented models (the
Bayesian model takes factor views only). Defaults to None, which returns the
market implied returns.
- <u>view_confidences (dict[str, float] &#124; None, optional):</u> The confidence per view,
between 0 and 1. Defaults to None, which sets each view's uncertainty to the
variance of the view scaled by tau.
- <u>market_weights (dict[str, float] &#124; None, optional):</u> The market weight per asset.
Defaults to None, which uses today's market capitalizations of the assets
(whatever the date range) in one currency: that of the Toolkit, or otherwise
USD at the latest exchange rate. Pass the weights of another date to weigh
the assets as they were then.
- <u>risk_aversion (float &#124; str, optional):</u> The risk aversion δ of the market, or
"market" for the one the benchmark implies, (E[r_m] - r_f) / σ²_m, with
the benchmark's arithmetic average return and variance (ddof=1) per
period both annualized by the number of periods in a year, on the periods
of the assets' returns (a benchmark return of a period that is left out is
carried into the next one, compounded). Defaults to 2.5.
- <u>tau (float, optional):</u> The uncertainty of the implied returns relative to the
covariance matrix. Defaults to 0.05.
- <u>method (str, optional):</u> The model. Options are: "standard" (Black-Litterman Model, views on assets),
"augmented" (Augmented Black-Litterman Model, views on assets and factors), "bayesian" (Bayesian
Black-Litterman Model, views on factors only, given as factor_views). Defaults to "standard".
- <u>factor_views (dict[str, float] &#124; None, optional):</u> The annualized views on factors, a premium ({"HML":
0.03}) or the difference of two ({"SMB-HML": 0.01}), for the augmented and Bayesian models. Defaults
to None.
- <u>factor_view_confidences (dict[str, float] &#124; None, optional):</u> The confidence per
factor view, between 0 and 1. Defaults to None, which sets each view's
uncertainty to the variance of the view scaled by tau.
- <u>factors (pd.DataFrame &#124; None, optional):</u> The factor returns, one column per
factor, at the frequency of the period. Defaults to None, the Fama and
French five factors of the region.
- <u>region (str, optional):</u> The region of the Fama and French factors. Defaults to
"United States".
- <u>period (str, optional):</u> The frequency of the returns the covariance matrix is estimated from. Options
are: "daily" (daily returns), "weekly" (weekly returns), "monthly" (monthly returns), "quarterly"
(quarterly returns), "yearly" (yearly returns). Defaults to "daily".
- <u>covariance (str, optional):</u> The estimator of the covariance matrix. The shrinkage and denoised
estimators stabilize the weights when there are many assets compared to the number of periods.
Options are: "sample" (the sample covariance, ddof=1), "ledoit_wolf" (shrunk towards the scaled
identity, Ledoit and Wolf, 2004), "ledoit_wolf_constant_correlation" (shrunk towards the average
correlation, Ledoit and Wolf, 2004), "ledoit_wolf_single_factor" (shrunk towards the covariance that
the benchmark as a single factor implies, Ledoit and Wolf, 2003), "oas" (Oracle Approximating
Shrinkage, Chen et al., 2010), "shrunk" (a fixed 10% towards the scaled identity), "semicovariance"
(the co-movement below a zero return, Estrada, 2008), "exponential" (exponentially weighted, recent
periods weigh most, RiskMetrics), "denoised" (the eigenvalues of the correlation matrix that random
returns could produce averaged, Laloux et al., 2000), "denoised_spectral" (those eigenvalues set to
zero), "denoised_shrink" (the noise correlations shrunk towards their diagonal, López de Prado,
2020), "gerber" (co-movements beyond half a standard deviation, Gerber et al., 2022), "factor" (the
covariance of the Fama and French five factor model with OLS loadings, Fama and French, 1993),
"minimum_covariance_determinant" (the reweighted covariance of the half of the periods with the
smallest covariance determinant, robust to outliers, Rousseeuw and Van Driessen, 1999), "jlogo" (the
sparse inverse covariance on the TMFG planar graph of the correlations, Barfuss et al., 2016),
"geodesic" (10% towards the scaled identity along the geodesic of the positive definite matrices,
Bhatia, 2007), "regime_adjusted_ew" (exponentially weighted with a half-life of 40 periods, rescaled
by the recent realized against predicted risk, Paleologo, 2025), "nercome" (eigenvectors from one
part of the periods and the variances along them from the other, averaged over random splits, Lam,
2016), "ccc_garch" (the next-period covariance of GARCH(1, 1) volatilities with constant
correlations, Bollerslev, 1990), "mm" (the robust MM-estimator, Maronna et al., 2019), "rocke"
(Rocke's robust S-estimator, Maronna et al., 2019). Defaults to "sample".
- <u>covariance_span (int, optional):</u> The span in periods of the exponentially weighted covariance; the
weight of a period halves after about span / 2.9 periods. Defaults to 180.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum of the weights: 1 for a fully invested
portfolio, 0 for a market neutral one (which needs a negative
minimum_weight). The rest, 1 minus the net exposure, is a Cash row at the
risk free rate (negative when borrowed above one), which the Portfolio's
Expected Return and Sharpe Ratio include. Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, which limits the leverage of a long-short portfolio, e.g. 1.6 for
a 130/30 portfolio. Defaults to None, no limit.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per asset its Market Weight, Implied Return, Black-Litterman Return
(both annualized total returns), Posterior Volatility (annualized) and the
resulting Weight; with the Bayesian model the Prior Return in place of the
Market Weight and Implied Return.

**Notes:**

- The Posterior Volatility is the square root of the diagonal of the posterior covariance matrix, Σ + M for
the standard and augmented models (He and Litterman, 1999): the volatility to expect for each asset once
the estimation error of its return is counted too. The weights use Σ itself, so that without views they
are the market weights.
- The posterior returns are computed as Π + τΣP'(PτΣP' + Ω)⁻¹(Q - PΠ), the same as the textbook
((τΣ)⁻¹ + P'Ω⁻¹P)⁻¹((τΣ)⁻¹Π + P'Ω⁻¹Q) without inverting Σ or Ω, so a singular covariance and a
view with full confidence work.
- The risk aversion the market implies is refused when the benchmark earned no more than
the risk free rate over the period, as that implies no positive risk aversion.
- The factor models are estimated on the periods in which the assets and the
factors all have a return.
- The augmented model agrees with Riskfolio-Lib's `augmented_black_litterman` (with τ =
1 / T, its choice) when the loadings hold no intercept: Riskfolio-Lib adds the
intercepts to the posterior returns when they do, which Cheung (2009) does not.
It does not invert the stacked covariance, which is singular when an asset is
itself a factor (the benchmark and Mkt-RF), where Riskfolio-Lib's inverse
loses its accuracy.
- The Bayesian model takes the prior N(μ_f, τΣ_f); Riskfolio-Lib's
`black_litterman_bayesian` takes N(μ_f, Σ_f) with views of uncertainty
τ p'Σ_f p, τ = 1 / T, which gives the result here with a tau of 1 and a confidence
of $$\frac{T}{T + 1}$$ for every view.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.portfolio.get_black_litterman_weights(
    views={"XOM": 0.10, "AAPL-MSFT": 0.02}
)
```

Which returns:

|      |   Market Weight |   Implied Return |   Black-Litterman Return |   Posterior Volatility |   Weight |
|:-----|----------------:|-----------------:|-------------------------:|-----------------------:|---------:|
| AAPL |          0.4861 |           0.1751 |                   0.1772 |                 0.2846 |   0.4727 |
| MSFT |          0.3834 |           0.1538 |                   0.1556 |                 0.2631 |   0.3768 |
| JNJ  |          0.0647 |           0.0511 |                   0.0522 |                 0.1714 |   0.016  |
| XOM  |          0.0658 |           0.0697 |                   0.0847 |                 0.2736 |   0.1345 |

---

## get_weight_limit_check
Check weights against the limits the optimizers take: per limit the value the weights give it, the limit and how far the value is over or under it.

The optimizers find weights that meet a set of limits; this checks weights that already exist, such as those held now or those of a proposal, against the same limits. The weights are checked as they are given: they are not scaled to sum to one and nothing is optimized. Every limit is read as the optimizers read it:

- Per asset, the weight $$w_{i}$$ against the minimum and maximum weight.
- Per sector and country with bounds, the total weight of its assets, the sum of their $$w_{i}$$.
- The net exposure $$\sum_{i=1}^{N} w_{i}$$, which the optimizers hold at exactly the net exposure asked for.
- The gross exposure $$\sum_{i=1}^{N} \left\lvert w_{i}\right\rvert$$ against the gross exposure limit, when given.
- The turnover $$\sum_{i=1}^{N} \left\lvert w_{i} - w_{0,i}\right\rvert$$ from the current weights $$w_{0,i}$$ against the maximum turnover, when there are current weights.

Read each row as one limit: a Difference of zero, shown as Within in the Result column, means the weights meet it, and a positive or negative Difference is the amount by which the value is over the maximum or under the minimum, in the same decimal units as the weights. The Result column restates that amount in percentage points, and a breach here is a breach of the weights as given, because nothing is scaled or repaired.

**Also known as:** constraint check, limit check, compliance check, mandate check, investment guideline check.

**References:**

- paper | Lobo, M. S., Fazel, M. and Boyd, S. (2007). "Portfolio Optimization with Linear and Fixed Transaction Costs." Annals of Operations Research, 152(1), 341-365.
- source | FinancialModelingPrep, [Company Profile Data](https://site.financialmodelingprep.com/developer/docs/stable/profile-symbol){:target="_blank"} (profile)

**Args:**

- <u>weights (dict[str, float] &#124; None, optional):</u> The weight per asset to check, e.g.
{"AAPL": 0.38, "MSFT": 0.62}; an asset left out has a weight of 0. Defaults to
None, which uses the latest weights of the Portfolio the Toolkit came from, as
they are (the same weights the turnover is then measured from). Without
such a Portfolio the weights are needed: equal weights are not assumed, as
they are nobody's holdings. A latest weight the Portfolio does not know (a
holding has no price) is refused for an asset that is checked, not read as 0.
- <u>minimum_weight (float &#124; dict[str, float], optional):</u> The lowest weight of
every asset, or per asset, e.g. {"AAPL": 0.05} (the others keep 0); a
negative value allows short positions. Defaults to 0.
- <u>maximum_weight (float &#124; dict[str, float], optional):</u> The highest weight of
every asset, or per asset, e.g. {"AAPL": 0.3} (the others keep 1).
Defaults to 1.
- <u>sector_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per sector, e.g. {"Technology": (0, 0.4)}, with
the sector of each asset from its company profile. Defaults to None.
- <u>country_bounds (dict[str, tuple[float, float]] &#124; None, optional):</u> The minimum
and maximum total weight per country, named in full or by its two-letter
code, e.g. {"United States": (0, 0.6)}, with the country of each asset
from its company profile. Defaults to None.
- <u>net_exposure (float, optional):</u> The sum the weights should have: 1 for a fully
invested portfolio, 0 for a market neutral one. Defaults to 1.
- <u>gross_exposure (float &#124; None, optional):</u> The highest sum of the absolute
weights, e.g. 1.6 for a 130/30 portfolio. Defaults to None, no limit.
- <u>current_weights (dict[str, float] &#124; None, optional):</u> The weights held now,
e.g. {"AAPL": 0.5, "MSFT": 0.5} (an asset left out is not held), which
the turnover is measured from. Defaults to None, which uses the latest
weights of the Portfolio the Toolkit came from when a maximum turnover
needs them.
- <u>maximum_turnover (float &#124; None, optional):</u> The highest turnover
Σ &#124;w_i - w0_i&#124; from the current weights, e.g. 0.2 to trade at most 10%
of the portfolio each way. Defaults to None, no limit.
- <u>include_benchmark (bool, optional):</u> Whether to include the benchmark as an
asset. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the Toolkit's rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>look_through (bool, optional):</u> Whether the sector and country bounds count
a fund by what it holds, its sector or country weights as
`get_look_through_exposure` shows them, instead of by its profile, which
holds the sector of its manager and the country it is registered in. Passed
by name. Defaults to False.

**Returns:**

pd.DataFrame: Per limit the Value the weights give it, its Minimum and Maximum
(NaN where there is none), the Difference (the value minus the limit it is
outside of: positive when over the maximum, negative when under the minimum,
0 when within) and the Result in words: "Within", "No limit" or the difference
in percentage points, e.g. "8 percentage points over".

**Notes:**

- A value is compared with its limit as the optimizers compare the weights they
find, within their tolerance of 1e-8, so the weights an optimizer returns pass
the limits it was given. Weights copied from a rounded table can be outside a
limit by that rounding; a Difference smaller than the rounding is shown unrounded.
- Each row checks one limit, within that tolerance. Whether any weights can meet
all the limits together, which an optimizer checks before it starts, is another
question and not asked here: limits that contradict each other are checked row
by row, and so is a net exposure of 0 without short positions, which only a
portfolio that holds nothing meets.
- Limits that cannot be read (a value that is not a finite number, a minimum above
its maximum) are refused.
- The sector and country of each asset are those of its company profile, as for
the optimizers (an asset without one, such as the benchmark, is in none). With
look-through they are what the assets hold, also as for the optimizers:
the Value of a sector or country is $$\sum_{i=1}^{N} s_{i,g} \cdot w_{i}$$, a fund by its
share $$s_{i,g}$$ in it and a stock fully towards its own.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "JNJ", "XOM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
)

toolkit.portfolio.get_weight_limit_check(
    weights={"AAPL": 0.38, "MSFT": 0.32, "JNJ": 0.2, "XOM": 0.1},
    maximum_weight=0.3,
    sector_bounds={"Technology": (0, 0.6)},
    current_weights={"AAPL": 0.25, "MSFT": 0.25, "JNJ": 0.25, "XOM": 0.25},
    maximum_turnover=0.2,
)
```

Which returns:

| Limit             |   Value |   Minimum |   Maximum |   Difference | Result                    |
|:------------------|--------:|----------:|----------:|-------------:|:--------------------------|
| Weight AAPL       |    0.38 |         0 |       0.3 |         0.08 | 8 percentage points over  |
| Weight MSFT       |    0.32 |         0 |       0.3 |         0.02 | 2 percentage points over  |
| Weight JNJ        |    0.2  |         0 |       0.3 |         0    | Within                    |
| Weight XOM        |    0.1  |         0 |       0.3 |         0    | Within                    |
| Sector Technology |    0.7  |         0 |       0.6 |         0.1  | 10 percentage points over |
| Net Exposure      |    1    |         1 |       1   |         0    | Within                    |
| Turnover          |    0.4  |           |       0.2 |         0.2  | 20 percentage points over |

---

