---
title: Designing Financial Models
seo_title: "Financial Models with AI Agents in Python"
excerpt: "How quantitative finance and AI techniques combine in one model: questions an analyst or portfolio manager would ask, answered by tested logic with an AI agent on top, for every asset class, SAA, TAA, ALM and treasury."
description: "Financial models with AI agents in Python: worked questions for equities, fixed income, derivatives, portfolios, ALM and treasury, checked honestly."
permalink: /modelling/designing-financial-models
redirect_from:
  - /modelling/financial-models
guide_published: 2026-12-20
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

A model for an asset manager starts with a question that someone in the room has to answer. The equity fund from the introduction shows how this works: a EUR 2 billion fund tilts toward quality, and the backtest of that tilt returns 1.0% a year before costs. The business case in the earlier chapter arrives at EUR 5.5 million net a year once a 50% haircut is applied. That raises the questions of this chapter: which instruments are in the universe, which numbers feed the score, and how far can the 1.0% be trusted?

The split is the same throughout. Tested code calculates the numbers, an AI agent reads the question and explains the result, and you keep the theory, the assumptions and the final call. Each answer is judged on three properties:

{% include mf-cards.html cols="3" tone="agent" items="check~Correct~The number matches theory or a reported figure.|fingerprint~Consistent~The same question gives the same numbers, because they come from code and not from a fresh guess.|shield-halved~Reliable~The system flags what does not fit and asks, instead of filling the gap with a plausible value." %}

## The Finance Database and the Finance Toolkit

Two of my open-source projects, the [Finance Database](/projects/financedatabase) and the [Finance Toolkit](/projects/financetoolkit), form most of the logic in this chapter. Both work as a Python package and as an {% include tip.html t="mcp" %} server ([database](/projects/financedatabase/mcp), [toolkit](/projects/financetoolkit/mcp)), which is how an agent calls them:

{% include mf-cards.html cols="2" tone="data" items="database~Finance Database~Which instruments are in play: 300,000+ stocks, ETFs and indices, plus currencies and cryptocurrencies, filtered by country, sector, industry, exchange, market cap and ETF category. For the quality fund this filter is the investable universe, so write the rule down: a universe that changes between runs changes the backtest.|calculator~Finance Toolkit~What the numbers are: 1400+ metrics from statements, prices and macroeconomic data, such as ratios, WACC, the Altman Z-Score, performance and risk measures, technical indicators, options, bonds and economic data per country." %}

Other libraries fill the gaps: {% include tip.html t="quantlib" %} for fixed income and derivatives, {% include tip.html t="statsmodels" %} for econometrics, {% include tip.html t="pyportfolioopt" %} for portfolio optimization and {% include tip.html t="scipy" %} for optimization and statistics. The agent should reach them through code you can read, because a number from a library you have never opened is still a number you have to defend.

## Azure and Databricks as Building Blocks

In an institution the data sits in a governed platform, the code runs in a controlled environment and the language model sits behind the company's access rules. For many asset managers, insurers and banks those platforms are {% include tip.html t="azure" label="Microsoft Azure" %} and {% include tip.html t="databricks" %}, so an agentic model is designed around them. On your own, GitHub covers much of the same ground, so each stage sets the building blocks next to what you would use without them:

{% include mf-platform.html stages="code~Code and release~Azure DevOps pipelines run the tests and linters on every change~-~GitHub, with GitHub Actions running the tests and linters on every pull request|database~Data~-~Delta Lake tables governed in Unity Catalog, with a version history~Files in the repository or a local database, kept apart from the calculations|bolt~Running the logic~Azure Functions or Container Apps~Lakeflow Jobs on a schedule~A scheduled GitHub Actions workflow, or a script on your own machine|robot~Language models and agents~Microsoft Foundry, behind your own tenant~Agent Bricks, with your own data rules~Claude Code, Codex or GitHub Copilot, with their own subscription or API|key~Secrets and access~Azure Key Vault and Microsoft Entra ID~Access to data set in Unity Catalog~GitHub secrets and environment variables, never in the code|gauge~Evaluation and monitoring~Azure Monitor logs every agent call~MLflow tracks the evaluation set on every change~The evaluation set in the repository, run by GitHub Actions, with MLflow if you want to track runs" loop="Every change goes around again: the tests, the data, the run, the agent, the access and the evaluation are checked before the next release." %}

The platform decides where the model runs and the code decides what the number is, so the agent's figures should still come from functions that the repository tests.

## Worked Questions by Asset Class

Pick an asset class. Each one has the questions an analyst would ask, with the result and the check it passes. Inputs that are assumptions are labelled as such, because the agent should never be the one choosing a risk-free rate or a volatility.

<div class="mf-pick" markdown="1">

### Equities

Equity questions ask what a company is worth and what drives its return. The model turns each into a formula with named inputs, such as the {% include tip.html t="dupont" label="DuPont split" %} of return on equity:

{% include mf-cards.html style="figure" cols="2" tone="logic" items="chart-pie~Why is Apple's return on equity so far above Microsoft's?~Microsoft earns more per sale (net margin 36.2% against 26.9%). Apple wins on turnover (1.15 against 0.50) and leverage (5.5 against 1.8). The parts multiply back to the return, for fiscal 2025, which ends in September for Apple and June for Microsoft.~Apple 171%|percent~What return should a stock earn?~3% risk-free plus a beta of 1.2 times a 5% premium is 9.0%, and a beta of 1 must give the market's 8%. The rate and the premium are assumptions, so you set them.~9.0%|star~Is the quality tilt worth it?~The score combines profitability and balance sheet strength, and its parts are checked against the DuPont split first. The backtest returns 1.0% a year before costs, and it must hold outside the period it was built on.~1.0% a year|clock~What is a share worth if its dividend grows for ever?~A current dividend of 2.00 growing 4%, discounted at 9%, is worth 41.60. At 10% it is 34.67, a fall of 17%. Growth at or above the return is refused.~41.60" %}

A valuation rests on a small gap between two rates, which is the lesson to give a portfolio manager. Costs and the haircut that decide the tilt are in [The Business Case](/modelling/business-case), and the test outside its period is in the evaluation section below.

### Fixed income

Bonds are where the model gives exact answers, using {% include tip.html t="duration" %} and {% include tip.html t="convexity" %}:

{% include mf-cards.html style="figure" cols="3" tone="logic" items="chart-simple~What do we lose if yields rise one point?~A 10-year bond with a 4% coupon prices at 100.00 with a modified duration of 8.11. Duration and convexity give a fall of 7.71%, and repricing at 5% gives 92.28, a fall of 7.72%. The pricing function refuses to run without coupon frequency, compounding and day count.~About 8% per point|chart-line~What does the curve expect?~A 3.0% one-year and a 3.5% two-year rate imply 4.0% for year two. Add a 4.0% three-year rate and year three is 5.0%. The curve is an assumption and comes with its date.~5.0% in year three|percent~What are the yield and the spread?~A five-year 4% bond at 95 yields 5.16%, found by a numerical solver. Against an assumed government yield of 3.5% that is 166 basis points. If the solver does not converge it stops with an error.~166 basis points" %}

### Derivatives

{% include mf-cards.html style="figure" cols="3" tone="logic" items="scale-balanced~What is the call worth, and how does it move?~Black-Scholes for one year at a price and strike of 100, a 3% rate and 20% volatility gives a call of 9.41 and a put of 6.46. Delta is 0.60, gamma 0.019 and vega 0.39 per volatility point. Put-call parity checks that call minus put is 2.96.~Call 9.41|magnifying-glass~Is the put quote fair?~A one-year at-the-money put quoted at 7.00 sits 0.54 above the parity value of 6.46. The agent compares the quote but cannot move it, and the tolerance lives in code.~0.54 above parity|clock~What is a fair forward?~With a 3% rate and a 1% dividend yield a price of 100 gives a forward of 102.02, so a quote of 103 is 0.98 above it. A zero rate and yield give back the spot.~102.02" %}

### Alternatives

Futures, currencies and private assets answer questions about carry and smoothing:

{% include mf-cards.html style="figure" cols="3" tone="logic" items="coins~What does a roll cost in contango?~With spot at 80 and the one-year future at 84, rolling a long position loses 5.0% a year even if the spot does not move. A flat curve gives zero and backwardation a positive roll. Contract dates and prices are required inputs.~-5.0% a year|building-columns~What is the six-month EUR/USD forward?~Covered interest parity with spot at 1.10, a euro rate of 2.5% and a dollar rate of 4.0% gives 1.1081, so the euro trades at a premium forward. Equal rates give back the spot.~1.1081|layer-group~Is private equity as low-risk as it looks?~Reported returns are smoothed, which hides risk. You choose the smoothing weight, and with 0.5 a reported volatility of 8% becomes 13.9%. Smoothing the result gives back 8%, and the code reruns it over a range of weights.~8% becomes 13.9%" %}

### Portfolio

Should we move our 60/40 portfolio to minimum variance? The agent measures return, volatility, drawdown and correlation for SPY and AGG before it optimizes anything:

{% include mf-cards.html style="figure" cols="2" tone="logic" items="chart-pie~What the 60/40 mix did~On monthly returns from February 2015 to December 2025 it returned 9.1% a year with 9.9% volatility and a 20.1% drawdown, against 13.8% and 15.0% for SPY alone.~9.1% a year|sliders~What minimum variance gives~Unconstrained it puts 102% in bonds and a short position in equities. Long-only it ends at 100% bonds, a return of 1.6% with 5.0% volatility. That is a bond portfolio, so the agent says the objective is wrong for this investor and asks for another.~100% bonds" %}

Weights must sum to 100% and the same data and constraints give the same weights. Mean-variance optimization is sensitive to its inputs, which is why the constraints belong in the code and not in a prompt.

### SAA and TAA

Should we tilt towards equities? Strategic asset allocation sets the policy weights, tactical tilts are small moves inside bands that only you can change:

{% include mf-cards.html style="figure" cols="2" tone="logic" items="building-columns~Strategic policy~Equities at an assumed 6% return and 16% volatility, bonds at 3% and 6%, a correlation of 0.2 and a target volatility of 8% give 40.5% equities and 59.5% bonds.~40.5% equities|chart-simple~Tactical tilt~On 31 December 2025 SPY closed at 681.9, above its 200-day average of 626.9, so the rule tilts the 40/60 policy to 45/55. The signal is code, so the same prices give the same tilt.~45/55" %}

The checks are that the weights sum to 100% and that the portfolio volatility comes out at 8%.

### ALM

ALM is asset-liability management.

What happens to our funding ratio if interest rates fall by one point? Both sides must be shocked with the same rule, which is the point of asset-liability work:

{% include mf-cards.html style="figure" cols="2" tone="logic" items="scale-balanced~The funding ratio falls~Assets of 105 against liabilities of 100 give 105%. With durations of 8 and 15 years, assets rise to 113.4 and liabilities to 115, so the ratio falls to 98.6% even though both sides gained.~98.6%|gauge-high~The exposure is yours to decide~The duration gap of 7 years is the exposure, and hedging it or accepting it is your decision. The durations are labelled inputs, and the report says a full model would revalue every cash flow on the shocked curve.~7 years" %}

### Treasury

Treasury questions are mostly arithmetic on exposures, with the hedge ratio and swap share set by policy:

{% include mf-cards.html style="figure" cols="2" tone="logic" items="coins~How much of USD 40 million do we hedge?~At a policy ratio of 80% the hedge is a forward sale of USD 32 million. With spot at 1.10, a euro rate of 2.5% and a dollar rate of 4.0% the six-month forward is 1.1081, which locks in EUR 28.88 million. USD 8 million stays open.~USD 32 million|percent~What does a rate rise cost on floating debt?~One point on EUR 200 million is EUR 2.0 million a year. Swapping 75% to fixed leaves EUR 50 million floating, so the cost falls to EUR 0.5 million. Swap costs and any change in the fixed rate are left out, and the report says so.~EUR 0.5 million" %}

</div>

## Evaluating Honestly

A model checked only on the data it was built on always looks good. The 1.0% a year before costs was found on the same history the score was tuned on, and it is the number everyone will quote. The second trap is the number of attempts. The more variants of a score you try, the better the best one looks, even when none of them has any skill:

{% include mf-tries.html %}

With five variants the best one already beats the 1.0% on luck alone. So write down how many you tried, and judge the winner against that number, which is what the [deflated Sharpe ratio](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551){: target="_blank"} does formally. Four habits keep the evaluation honest:

{% include mf-cards.html cols="2" tone="you" items="1~Hold data back~Build the score on one part of the history and test it on a part the model has never seen, ideally the most recent. If the 1.0% disappears there, the tilt was fitted to noise.|2~Compare with a benchmark that knows nothing~A model that always says no failure is 98% accurate when 2% of trades fail. For the tilt the benchmark is the market index.|3~Watch for leakage~A statement published in March cannot inform a January decision, so the backtest uses the date a figure became public and not the period it covers.|4~Expect drift~The link between inputs and outcomes changes with the regime. Tag the regimes, test outside them and re-validate when a macro indicator moves." %}

Put a price on each kind of error, as in [The Business Case](/modelling/business-case), and the threshold of the model follows. For the fund the tilt pays for its costs if 22.5% of the backtest survives, and the evaluation tells you whether it does.

A model that passes these tests is ready to be built end to end, which [Agentic Financial Models](/modelling/agentic-financial-models) does for three questions an investor asks.

{% include mf-lab-script.html %}
{% include mf-pick-script.html %}
{% include tips-script.html %}
