---
title: Designing Financial Models
seo_title: "Financial Models with AI Agents in Python | Modelling"
excerpt: "How quantitative finance and AI techniques combine in one model: questions an analyst or portfolio manager would ask, answered by tested logic with an AI agent on top, for every asset class, SAA, TAA, ALM and treasury."
description: "Financial models that combine quantitative finance with AI agents in Python: equities, fixed income, options, portfolios, SAA, TAA, ALM and treasury, each answering a real analyst question with checks for correctness, consistency and reliability."
permalink: /modelling/designing-financial-models
redirect_from:
  - /modelling/financial-models
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

Every section starts with a question an analyst or portfolio manager would ask, followed by the flow of the model that answers it: tested code (blue), the points where an AI agent reads, chooses or explains (orange) and the points that stay yours (green). Equities, fixed income, derivatives and alternatives have three examples each, taken from standard textbook theory.

Here is that flow for a question about a company:

{% include mf-flow.html nodes="you~user~You ask~An analyst or portfolio manager poses the question|agent~brain~Agent understands~Picks the method and the inputs|data~database~Data~Selected by code, not recalled|logic~calculator~Code calculates~Tested functions return the numbers and checks|agent~comments~Agent explains~In terms of the question|you~graduation-cap~You decide~Theory, assumptions and the final call" legend="logic~Code|agent~AI agent|you~You|data~Data" %}

Each answer is judged on three properties. **Correct** means the number matches theory or a reported figure. **Consistent** means the same question gives the same numbers, because they come from code. **Reliable** means the system flags what does not fit and asks instead of guessing.

## The Finance Database and the Finance Toolkit

Two of my open-source projects form most of the logic in this chapter. The [Finance Database](/projects/financedatabase) answers "which instruments?". It holds 300,000+ stocks, ETFs and indices, plus currencies and cryptocurrencies, and lets you filter them by country, sector, industry, exchange, market cap and, for ETFs, category and family. The [Finance Toolkit](/projects/financetoolkit) answers "what are the numbers?". It calculates 1400+ metrics from financial statements, prices and macroeconomic data: ratios, models such as {% include tip.html t="dupont" label="DuPont" %}, WACC and the Altman Z-Score, performance and risk measures, technical indicators, options, bonds and economic data per country. Both work as a Python package and as an {% include tip.html t="mcp" %} server ([database](/projects/financedatabase/mcp), [toolkit](/projects/financetoolkit/mcp)), which is how an agent calls them. Other well-known libraries fill the gaps: {% include tip.html t="quantlib" %} for fixed income and derivatives, {% include tip.html t="statsmodels" %} for econometrics, {% include tip.html t="pyportfolioopt" %} for portfolio optimization and {% include tip.html t="scipy" %} for optimization and statistics.

## Azure and Databricks as Building Blocks

In an institution a model does not run on a laptop. The data lives in a governed platform, the code runs in a controlled environment and the language model sits behind the company's access rules. For many asset managers, insurers and banks those platforms are {% include tip.html t="azure" label="Microsoft Azure" %} and {% include tip.html t="databricks" %}, so an agentic model is designed with them from the start.

Not everyone works inside an institution. On your own, GitHub covers much of the same ground, so each stage below shows the Azure and Databricks building blocks next to what you would use without them:

{% include mf-platform.html stages="code~Code and release~Azure DevOps pipelines run the tests and linters on every change~-~GitHub, with GitHub Actions running the tests and linters on every pull request|database~Data~-~Delta Lake tables governed in Unity Catalog, with a version history~Files in the repository or a local database, kept apart from the calculations|bolt~Running the logic~Azure Functions or Container Apps~Lakeflow Jobs on a schedule~A scheduled GitHub Actions workflow, or a script on your own machine|robot~Language models and agents~Microsoft Foundry, behind your own tenant~Agent Bricks, with your own data rules~Claude Code, Codex or GitHub Copilot, with their own subscription or API|key~Secrets and access~Azure Key Vault and Microsoft Entra ID~Access to data set in Unity Catalog~GitHub secrets and environment variables, never in the code|gauge~Evaluation and monitoring~Azure Monitor logs every agent call~MLflow tracks the evaluation set on every change~The evaluation set in the repository, run by GitHub Actions, with MLflow if you want to track runs" loop="Every change goes around again: the tests, the data, the run, the agent, the access and the evaluation are checked before the next release." %}

The platform decides where the model runs, and the code decides what the number is.

## Worked Questions by Asset Class

Pick an asset class and then an example. Each one follows the same pattern: the question, the flow, the result and the three checks.

<div class="mf-tabset mf-tabset--outer">

<div class="mf-tabgroup" data-tab="Equities">

<p class="mf-tabgroup__line">What a company is worth and what drives its return.</p>

<div class="mf-tabset">

{% include mf-ask.html tab="DuPont" question="Why is Apple's return on equity five times Microsoft's?" nodes="agent~brain~Understand~Picks the DuPont breakdown|data~database~Select~Both companies from the instrument data|logic~calculator~Calculate~DuPont analysis on the statements|logic~scale-balanced~Check~The parts multiply to ROE|agent~comments~Explain~Margin against leverage" result="Net margin was 26.9% at Apple and 36.2% at Microsoft. Asset turnover was 1.15 against 0.50 and the equity multiplier 5.5 against 1.8. Apple's return of 171% comes from a small equity base." correct="Margin times turnover times multiplier gives the return on equity: 171% and 33%." consistent="Every figure comes from tested code." reliable="A check flags different fiscal year-ends, here September against June." %}

{% include mf-ask.html tab="CAPM" question="What return should we require from a stock with a beta of 1.2?" nodes="agent~brain~Understand~Picks the capital asset pricing model|you~user~Assume~Risk-free rate and market premium|logic~calculator~Calculate~Risk-free plus beta times premium|logic~scale-balanced~Check~A beta of 1 returns the market|agent~comments~Explain~What the rate means for a valuation" result="With a risk-free rate of 3%, a market risk premium of 5% and a beta of 1.2, the required return is 9.0%. The rate and the premium are assumptions for this example." correct="A beta of 1 returns exactly the market return of 8%." consistent="A one-line formula in code, so the same inputs give the same rate." reliable="The rate and premium are required inputs labeled as assumptions, never found by the agent." %}

{% include mf-ask.html tab="Gordon growth" question="What is a share worth if its dividend grows 4% a year for ever?" nodes="agent~brain~Understand~Picks the dividend discount model|logic~calculator~Value~Next dividend over return minus growth|logic~sliders~Sensitivity~Discount rates of 9% and 10%|logic~scale-balanced~Check~Growth must stay below the return|agent~comments~Explain~Why a small rate change matters" result="A dividend of 2.00 growing 4% a year, discounted at the 9% from the CAPM example, gives a value of 41.60. At 10% it is 34.67, a fall of 17% for one point." correct="The value times return minus growth equals next year's dividend of 2.08." consistent="A closed formula, so the same inputs give the same value." reliable="The function refuses a growth rate at or above the return, where the model breaks down." %}

</div>

</div>

<div class="mf-tabgroup" data-tab="Fixed income">

<p class="mf-tabgroup__line">{% include tip.html t="duration" %} and {% include tip.html t="convexity" %} are the key risk measures.</p>

<div class="mf-tabset">

{% include mf-ask.html tab="Duration" question="What do we lose on a 10-year bond with a 4% coupon if yields rise by one point?" nodes="agent~brain~Understand~Picks duration and convexity|logic~calculator~Price~Discounts the ten cash flows at 4%|logic~sliders~Estimate~Duration and convexity|logic~scale-balanced~Check~Full repricing at 5%|agent~comments~Explain~What it means for the portfolio" result="The price is 100.00 and the modified duration 8.11. Duration and convexity give a fall of 7.71%, and repricing at 5% gives 92.28, a fall of 7.72%." correct="Estimate and full repricing agree within a hundredth of a point." consistent="Pricing is a formula in code, so the same bond gives the same risk." reliable="The pricing function refuses to run without coupon frequency, compounding and day count." %}

{% include mf-ask.html tab="Forward rates" question="What rate for year two is implied by a 3.0% one-year and a 3.5% two-year rate?" nodes="agent~brain~Understand~Reads the curve and the question|logic~calculator~Convert~Spot rates to discount factors|logic~sliders~Bootstrap~The forward rate between two dates|logic~scale-balanced~Check~The forwards compound back to the spot|agent~comments~Explain~What the curve expects" result="With spot rates of 3.0%, 3.5% and 4.0% for one, two and three years, the rate implied for year two is 4.0% and for year three 5.0%. The curve is an assumption for this example." correct="3.0% followed by 4.0% compounds to 3.5% a year over two years." consistent="Discount factors and forwards are formulas in code." reliable="The curve is a required input with its date, so the agent cannot invent one." %}

{% include mf-ask.html tab="Yield and spread" question="A five-year 4% bond trades at 95. What is its yield and spread?" nodes="agent~brain~Understand~Reads price, coupon and conventions|logic~calculator~Solve~The yield that discounts the cash flows to 95|logic~sliders~Spread~Yield minus the government yield|logic~scale-balanced~Check~Repricing at the yield gives 95|agent~comments~Explain~What the spread pays for" result="The yield to maturity is 5.16%. Against an assumed government yield of 3.5% that is a spread of 166 basis points." correct="Discounting at 5.16% returns the price of 95.00." consistent="A numerical solver with a fixed tolerance gives the same yield every time." reliable="The solver stops with an error if it does not converge, and the agent reports it." %}

</div>

</div>

<div class="mf-tabgroup" data-tab="Derivatives">

<p class="mf-tabgroup__line">Prices follow from a few inputs, and {% include tip.html t="putcall" %} checks any option price.</p>

<div class="mf-tabset">

{% include mf-ask.html tab="Black-Scholes" question="What is a one-year at-the-money call worth, and how does it move?" nodes="agent~brain~Understand~Picks the model and the five inputs|logic~calculator~Price~Black-Scholes call and put|logic~sliders~Greeks~Delta, gamma and vega|logic~scale-balanced~Check~Put-call parity|agent~comments~Explain~In terms of the exposure" result="With a price and strike of 100, a 3% rate and 20% volatility, the call is worth 9.41 and the put 6.46. Delta is 0.60, gamma 0.019 and vega 0.39 per volatility point." correct="Call minus put is 2.96, the price minus the discounted strike." consistent="A closed-form price, so there is no run-to-run variation." reliable="Volatility and the rate are required inputs. The agent only judges whether the model fits." %}

{% include mf-ask.html tab="Put-call parity" question="A one-year at-the-money put is quoted at 7.00. Is that fair?" nodes="agent~brain~Understand~Picks put-call parity|logic~calculator~Price~Black-Scholes call at 9.41|logic~sliders~Parity~Call minus price plus discounted strike|logic~scale-balanced~Compare~Fair put against the quote|agent~comments~Explain~What the gap means" result="Parity gives a fair put of 6.46, so the quote of 7.00 is 0.54 above it. That is a gap worth a closer look before anyone trades on it." correct="Call minus put equals price minus discounted strike: 2.96." consistent="The same formula and tolerance every time." reliable="The agent reads the quote but cannot move it. The comparison and its tolerance are code." %}

{% include mf-ask.html tab="Forward price" question="What is a fair one-year forward price for a share with a 1% dividend yield?" nodes="agent~brain~Understand~Picks cost of carry|logic~calculator~Price~Spot grown at the rate less the yield|logic~sliders~Compare~Fair price against the quote|logic~scale-balanced~Check~Zero rate and yield gives the spot|agent~comments~Explain~What a gap would mean" result="At a price of 100, a 3% rate and a 1% dividend yield the fair forward is 102.02. A quote of 103 is 0.98 above it." correct="With a zero rate and yield the forward equals the spot." consistent="A closed formula, so the same inputs give the same price." reliable="Rate, yield and maturity are required inputs, and the tolerance is set in code." %}

</div>

</div>

<div class="mf-tabgroup" data-tab="Alternatives">

<p class="mf-tabgroup__line">Futures curves, currencies and smoothed private returns.</p>

<div class="mf-tabset">

{% include mf-ask.html tab="Roll yield" question="Does rolling a long commodity futures position cost us when the curve is in contango?" nodes="agent~brain~Understand~Reads the futures curve|logic~calculator~Calculate~Spot against the one-year future|logic~scale-balanced~Check~A flat curve gives zero|agent~comments~Explain~Why the spot return is not the whole story" result="With spot at 80 and the one-year future at 84 the curve is in contango. Rolling a long position loses 5.0% a year even if the spot price does not move. Both prices are assumptions for this example." correct="A flat curve gives a roll yield of zero, backwardation a positive one." consistent="A formula in code, so the same curve gives the same yield." reliable="Contract dates and prices are required inputs, never filled in by the agent." %}

{% include mf-ask.html tab="FX forward" question="What is the six-month EUR/USD forward if the euro rate is 2.5% and the dollar rate 4.0%?" nodes="agent~brain~Understand~Reads the currency pair and the rates|logic~calculator~Calculate~Spot adjusted by the rate difference|logic~scale-balanced~Check~Equal rates give the spot|agent~comments~Explain~Why the euro trades at a premium" result="With spot at 1.10 dollars per euro the forward is 1.1081. The euro rate is lower, so the euro trades at a premium forward." correct="Equal rates give the spot rate, and the 1.5% rate gap moves it by 0.7% over six months." consistent="Covered interest parity is a formula in code." reliable="The rates are required inputs with a date, so the agent cannot pick them." %}

{% include mf-ask.html tab="Unsmoothing" question="Is our private equity allocation as low-risk as its reported volatility suggests?" nodes="agent~brain~Understand~Recognises smoothed returns|you~user~Assume~Chooses the smoothing weight|logic~calculator~Unsmooth~Scales the volatility|logic~scale-balanced~Check~Smoothing it again returns the series|agent~comments~Explain~Reported against true risk" result="A reported volatility of 8% becomes 13.9% once the returns are unsmoothed with a weight of 0.5. Both numbers are assumptions for this example." correct="Smoothing the unsmoothed series gives back the reported one." consistent="A formula in code, so the same inputs give the same volatility." reliable="The weight is a labeled input, and the code reruns the result for a range of weights." %}

</div>

</div>

<div class="mf-tabgroup" data-tab="Portfolio">

<p class="mf-tabgroup__line">Mean-variance optimization is sensitive to its inputs.</p>

<div class="mf-tabset">

{% include mf-ask.html tab="Minimum variance" question="Should we move our 60/40 portfolio to minimum variance?" nodes="agent~brain~Understand~Takes SPY and AGG, monthly returns|logic~calculator~Measure~Return, volatility, drawdown, correlation|logic~sliders~Optimize~Minimum variance, with and without short selling|logic~scale-balanced~Check~Weights sum to 100%|agent~comments~Explain~What changes for the portfolio" result="From February 2015 to December 2025, the 60/40 mix returned 9.1% a year with 9.9% volatility and a 20.1% drawdown, against 13.8% and 15.0% for SPY. Unconstrained minimum variance puts 102% in bonds and a short position in equities. Long-only, it ends at 100% bonds, a return of 1.6% with 5.0% volatility, which is a bond portfolio and not an answer for a 60/40 investor." correct="Weights sum to 100% and the 60/40 return is the weighted monthly return of the two series." consistent="The optimizer is deterministic, so the same data and constraints give the same weights." reliable="The optimizer has long-only bounds in code. The agent says that minimum variance is the wrong objective for a 60/40 investor and asks which objective or limits you want." %}

</div>

</div>

<div class="mf-tabgroup" data-tab="SAA and TAA">

<p class="mf-tabgroup__line">{% include tip.html t="saa" label="Policy weights" %} come first, and {% include tip.html t="taa" label="tilts" %} stay within bands.</p>

<div class="mf-tabset">

{% include mf-ask.html tab="Tilt" question="Should we tilt towards equities?" nodes="agent~brain~Understand~Separates the policy from the tilt|logic~calculator~Policy~Weights for the target volatility|logic~sliders~Signal~Price against its 200-day average|logic~code~Rule~Tilt only within the bands|agent~comments~Explain~Policy, signal and limits|you~user~Decide~You own the bands" result="With an assumed 6% return and 16% volatility for equities, 3% and 6% for bonds and a correlation of 0.2, a target volatility of 8% gives 40.5% equities and 59.5% bonds. On 31 December 2025 SPY closed at 676.6, above its 200-day average of 618.7, so the rule tilts a 40/60 policy to 45/55." correct="The weights sum to 100% and the portfolio volatility is 8%." consistent="The signal and the tilt are code, so the same prices always give the same tilt." reliable="The assumptions are labeled as such in the input data, and the bands are a setting only you can change, so the agent cannot widen them." %}

</div>

</div>

<div class="mf-tabgroup" data-tab="ALM">

<p class="mf-tabgroup__line">Assets against liabilities, measured by the {% include tip.html t="fundingratio" label="funding ratio" %}.</p>

<div class="mf-tabset">

{% include mf-ask.html tab="Funding ratio" question="What happens to our funding ratio if interest rates fall by one point?" nodes="agent~brain~Understand~Picks a rate shock on both sides|logic~calculator~Start~Assets 105, liabilities 100|logic~sliders~Shock~Durations of 8 and 15 years|logic~scale-balanced~Check~Both sides revalued the same way|agent~comments~Explain~The duration gap|you~user~Decide~Hedge or accept" result="Assets rise to 113.4 and liabilities to 115, so the funding ratio falls from 105% to 98.6% even though both sides gained. The duration gap of 7 years is the exposure." correct="The funding ratio is the shocked assets divided by the shocked liabilities, and the arithmetic adds up on both sides." consistent="The shock is a formula in code, so the answer does not change between runs." reliable="The durations are labeled inputs, and the report notes that a full model would revalue every cash flow on the shocked curve." %}

</div>

</div>

<div class="mf-tabgroup" data-tab="Treasury">

<p class="mf-tabgroup__line">Mostly arithmetic on exposures, with the hedge ratio set by policy.</p>

<div class="mf-tabset">

{% include mf-ask.html tab="FX hedge" question="We receive USD 40 million in six months. How much should we hedge, and at what rate?" nodes="agent~brain~Understand~Finds the exposure and the policy|you~user~Policy~Hedge 80% of the exposure|logic~calculator~Forward~From covered interest rate parity|logic~code~Hedge~Sell USD 32 million forward|agent~comments~Explain~What stays open" result="With a spot rate of 1.10, a euro rate of 2.5% and a dollar rate of 4.0%, the six-month forward is 1.1081. Selling USD 32 million forward locks in EUR 28.88 million, and USD 8 million stays open. The rates are assumptions for the example." correct="The forward rate follows from covered interest rate parity, and the hedged and open amounts add up to the exposure." consistent="The forward rate and the hedge amount are calculated in code." reliable="The hedge ratio is a policy setting that the code reads, and the agent cannot change it." %}

{% include mf-ask.html tab="Rate risk" question="What does a one-point rise in rates cost on our floating-rate debt, and what does a swap change?" nodes="agent~brain~Understand~Reads the debt and the shock|logic~calculator~Exposure~EUR 200 million times 1%|you~user~Policy~Swap 75% to fixed|logic~code~Residual~Only EUR 50 million floats|agent~comments~Explain~Cost before and after" result="Without a swap, interest rises by EUR 2.0 million a year. With 75% swapped to fixed, it rises by EUR 0.5 million. This is before swap costs and any change in the fixed rate." correct="The hedged and the unhedged part add up to the total debt." consistent="The cost is multiplication in code, with the same answer every time." reliable="The report lists what the figure leaves out, such as swap costs, and the swap share is a policy setting." %}

</div>

</div>

</div>

## Evaluating Honestly

A model that is checked on the data it was built on will always look good. Four habits keep the evaluation honest:

{% include mf-cards.html tone="you" cols="2" items="1~Hold out data~Build on one part and test on a part the model has never seen, ideally the most recent period|2~Beat the zero-information benchmark~A model that says no failure every time is 98% accurate on trades where 2% fail, so accuracy alone says nothing|3~Watch for leakage~Any figure that was published after the date being predicted makes the test too easy|4~Expect drift~The link between inputs and outcome changes with the regime, so tag regimes, test outside them and re-validate when a macro indicator moves" %}

Put a price on each kind of error, as in [The Business Case](/modelling/business-case), and the threshold of the model follows from it. Those three artefacts, the decision and its metric, the data lineage and the user journey, are best written before the first line of code.

A model that passes these tests still needs an owner, a log and a way to be switched off. The next chapter turns that into a checklist.

[Governance](/modelling/governance){: .btn .btn--info .btn--large .align-center}
{% include tips-script.html %}
