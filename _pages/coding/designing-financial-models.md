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

A model for an asset manager starts with a question that someone in the room has to answer, and the code only earns its place if it answers that question. The equity fund from the introduction shows how this works. It is a EUR 2 billion fund that tilts its portfolio toward quality: a model scores every share on profitability and balance sheet strength, and the portfolio leans toward the highest scores. The backtest of that tilt returns 1.0% a year before costs, and the business case in the earlier chapter arrives at EUR 5.5 million net a year once a 50% haircut is applied. Those two numbers raise the questions this chapter is about. Which instruments are in the universe, which numbers feed the score, and how far can the 1.0% be trusted?

The answer comes from a flow that every section here follows. Tested code calculates the numbers. An AI agent reads the question, chooses the method and the inputs, and explains the result in terms of the question. You keep the points that are yours: the theory you accept, the assumptions and the final call. Each answer is judged on three properties. Correct means the number matches theory or a reported figure. Consistent means the same question gives the same numbers, because they come from code and not from a fresh guess. Reliable means the system flags what does not fit and asks, instead of filling the gap with a plausible value.

## The Finance Database and the Finance Toolkit

Two of my open-source projects form most of the logic in this chapter. The [Finance Database](/projects/financedatabase) answers which instruments are in play. It holds 300,000+ stocks, ETFs and indices, plus currencies and cryptocurrencies, and lets you filter them by country, sector, industry, exchange, market cap and, for ETFs, category and family. For the quality fund, that filter is the investable universe, and it is worth writing down the rule behind it, because a universe that changes between runs changes the backtest. The [Finance Toolkit](/projects/financetoolkit) answers what the numbers are. It calculates 1400+ metrics from financial statements, prices and macroeconomic data: ratios, models such as {% include tip.html t="dupont" label="DuPont" %}, WACC and the Altman Z-Score, performance and risk measures, technical indicators, options, bonds and economic data per country. Both work as a Python package and as an {% include tip.html t="mcp" %} server ([database](/projects/financedatabase/mcp), [toolkit](/projects/financetoolkit/mcp)), which is how an agent calls them.

Other well-known libraries fill the gaps. {% include tip.html t="quantlib" %} handles fixed income and derivatives, {% include tip.html t="statsmodels" %} handles econometrics, {% include tip.html t="pyportfolioopt" %} handles portfolio optimization and {% include tip.html t="scipy" %} handles optimization and statistics. The agent should reach them through code you can read, because a number that comes out of a library you have never opened is still a number you have to defend.

## Azure and Databricks as Building Blocks

In an institution a model does not run on a laptop. The data sits in a governed platform, the code runs in a controlled environment and the language model sits behind the company's access rules. For many asset managers, insurers and banks those platforms are {% include tip.html t="azure" label="Microsoft Azure" %} and {% include tip.html t="databricks" %}, so an agentic model is designed around them from the start. Not everyone works inside an institution, though. On your own, GitHub covers much of the same ground, so each stage below sets the Azure and Databricks building blocks next to what you would use without them:

{% include mf-platform.html stages="code~Code and release~Azure DevOps pipelines run the tests and linters on every change~-~GitHub, with GitHub Actions running the tests and linters on every pull request|database~Data~-~Delta Lake tables governed in Unity Catalog, with a version history~Files in the repository or a local database, kept apart from the calculations|bolt~Running the logic~Azure Functions or Container Apps~Lakeflow Jobs on a schedule~A scheduled GitHub Actions workflow, or a script on your own machine|robot~Language models and agents~Microsoft Foundry, behind your own tenant~Agent Bricks, with your own data rules~Claude Code, Codex or GitHub Copilot, with their own subscription or API|key~Secrets and access~Azure Key Vault and Microsoft Entra ID~Access to data set in Unity Catalog~GitHub secrets and environment variables, never in the code|gauge~Evaluation and monitoring~Azure Monitor logs every agent call~MLflow tracks the evaluation set on every change~The evaluation set in the repository, run by GitHub Actions, with MLflow if you want to track runs" loop="Every change goes around again: the tests, the data, the run, the agent, the access and the evaluation are checked before the next release." %}

The platform decides where the model runs, and the code decides what the number is. That split matters most for the agent. It may be given access to the platform, but the figures it reports should still come from functions that the repository tests.

## Worked Questions by Asset Class

Each section below takes one asset class and a question an analyst would ask. For each question you see which parts of the model do the work, what the result looks like and which checks it passes. Some inputs are assumptions, and they are labelled as such, because the agent should never be the one choosing a risk-free rate or a volatility.

### Equities

Equity questions are about what a company is worth and what drives its return. The first job is often to turn a vague question into a formula with named inputs. Why is Apple's return on equity five times Microsoft's? The DuPont breakdown splits return on equity into margin, asset turnover and leverage. The agent picks that breakdown, selects both companies from the instrument data and calculates the three parts from the statements. Net margin was 26.9% at Apple and 36.2% at Microsoft, asset turnover was 1.15 against 0.50, and the equity multiplier 5.5 against 1.8. Microsoft earns more on each dollar of sales, while Apple's return of 171% comes mainly from leverage and turnover on a small equity base. The three parts multiply back to the return, which is the correctness check. A second check flags that the two companies have different fiscal year-ends, September against June, so the comparison does not pretend they cover the same year.

The required return on a stock is the next question. The capital asset pricing model says it equals the risk-free rate plus beta times the market risk premium. With a risk-free rate of 3%, a market risk premium of 5% and a beta of 1.2, the required return is 9.0%. A beta of 1 returns exactly the market return of 8%, which is a useful sanity check on the formula. The rate and the premium are assumptions, so they are required inputs, labelled as assumptions, and the agent cannot fill them in on its own.

The quality tilt is an equity question at a larger scale. The score combines profitability and balance sheet strength for every share in the universe, and its components can be checked against the DuPont split before any backtest is run. A backtest of the tilt returns 1.0% a year before costs. Whether that is worth anything depends on what costs and the haircut do to it, which is the subject of the business case, and on whether the number survives outside the period it was built on, which is the subject of the evaluation section further down.

For a valuation with no end date, the dividend discount model asks what a share is worth if its dividend grows 4% a year for ever. The next dividend divided by the return minus the growth gives the answer. A dividend of 2.00 growing at that rate, discounted at the 9% from the CAPM example, gives a value of 41.60. At 10% the value is 34.67, a fall of 17% for one point. That is the lesson to explain to a portfolio manager: a valuation rests on a small gap between two rates. The function refuses a growth rate at or above the return, because the formula breaks down there, and a check that the value times the return minus the growth gives back next year's dividend of 2.08 confirms the arithmetic.

### Fixed income

Bonds are a good place to see the model handle a question with exact answers. {% include tip.html t="duration" %} and {% include tip.html t="convexity" %} are the main risk measures. What do we lose on a 10-year bond with a 4% coupon if yields rise by one point? The agent picks duration and convexity, prices the ten cash flows at 4% and estimates the change. The price is 100.00 and the modified duration 8.11. Duration and convexity together give a fall of 7.71%, and repricing the bond at 5% gives 92.28, a fall of 7.72%. The two methods agree to a hundredth of a point, which is the check. For the portfolio manager the useful figure is the sensitivity of about 8% per point of yield. The pricing function refuses to run without coupon frequency, compounding and day count, because a bond priced under the wrong convention gives a number that looks just as precise.

Forward rates answer a different question: what does the curve expect? With a 3.0% one-year and a 3.5% two-year rate, the rate implied for year two is 4.0%. Add a 4.0% three-year rate and the year-three forward is 5.0%. A quick check is that 3.0% followed by 4.0% compounds to 3.5% a year over two years. The curve is an assumption for this example, and the function requires it with its date, so the agent cannot make up a curve to answer the question.

A five-year 4% bond trades at 95. What are its yield and its spread? The yield to maturity is the rate that discounts the cash flows back to 95, and a numerical solver finds it, here 5.16%. Against an assumed government yield of 3.5% that is a spread of 166 basis points. Discounting at 5.16% returns the price of 95.00. If the solver does not converge within its tolerance, it stops with an error, and the agent reports that instead of rounding its way to an answer.

### Derivatives

What is a one-year at-the-money call worth, and how does it move? The agent picks the Black-Scholes model and its five inputs. The price and the strike come from the market, while the rate and the volatility are assumptions. With a price and strike of 100, a 3% rate and 20% volatility, the call is worth 9.41 and the put 6.46. Delta is 0.60, gamma 0.019 and vega 0.39 per volatility point. The Greeks are the answer an analyst needs, because they say how exposed the position is to a move in the price, to its curvature and to volatility. The closed-form price gives the same answer every time, and put-call parity checks that the call minus the put equals 2.96, which is the price minus the discounted strike.

Parity is also the tool for a quote you did not expect. A one-year at-the-money put is quoted at 7.00. From the call of 9.41, parity gives a fair put of 6.46, so the quote sits 0.54 above it. That gap is worth a closer look before anyone trades on it. The agent can compare the quote, but it cannot move it, and the comparison and its tolerance live in code, so the same quote is flagged the same way every time.

A forward is the last of the derivative questions. What is a fair one-year forward for a share with a 1% dividend yield? Cost of carry says the spot price grown at the rate, less the yield. At a price of 100, a 3% rate and a 1% dividend yield the fair forward is 102.02, so a quote of 103 is 0.98 above it. A zero rate and yield give back the spot, which is a quick test of the formula. The rate, yield and maturity are required inputs, and the tolerance is set in code.

### Alternatives

Futures and currencies look like derivatives, but they answer questions about carry. Does rolling a long commodity futures position cost us when the curve is in contango? With spot at 80 and the one-year future at 84, the curve is in contango. Rolling a long position loses 5.0% a year even if the spot price does not move, because each new contract is bought above the spot. A flat curve gives a roll yield of zero, and backwardation gives a positive one. Both prices are assumptions for this example. Contract dates and prices are required inputs, and the agent never fills them in.

What is the six-month EUR/USD forward if the euro rate is 2.5% and the dollar rate 4.0%? Covered interest parity gives the forward from the spot and the difference in rates. With spot at 1.10 dollars per euro, the forward is 1.1081. The euro rate is the lower one, so the euro trades at a premium forward. Equal rates would give back the spot, and the 1.5% gap moves the rate by about 0.7% over six months. The rates are required inputs with a date attached, so the agent cannot pick them.

Private assets raise a different kind of question. Is our private equity allocation as low-risk as its reported volatility suggests? Reported returns for private assets are often smoothed, because they come from periodic valuations, and smoothing hides risk. The agent recognises the pattern, you choose the smoothing weight and the code unsmooths the series. A reported volatility of 8% becomes 13.9% with a weight of 0.5. Smoothing the unsmoothed series gives back the reported figure, which is the check. The code also reruns the result over a range of weights, so you can see how much the answer depends on the weight you chose. Both numbers are assumptions for this example.

### Portfolio

Should we move our 60/40 portfolio to minimum variance? The agent takes monthly returns for SPY and AGG and measures return, volatility, drawdown and correlation before it optimizes anything. From February 2015 to December 2025 the 60/40 mix returned 9.1% a year with 9.9% volatility and a 20.1% drawdown, against 13.8% and 15.0% for SPY alone. Unconstrained minimum variance puts 102% in bonds and a short position in equities. Long-only, it ends at 100% bonds, a return of 1.6% with 5.0% volatility. That is a bond portfolio and not an answer for a 60/40 investor. The agent should say that minimum variance is the wrong objective for this investor and ask which objective or limits you want. The weights must sum to 100%, and the optimizer returns the same weights for the same data and constraints. Mean-variance optimization is sensitive to its inputs, which is why the constraints belong in the code and not in a prompt.

### SAA and TAA

Should we tilt towards equities? Strategic asset allocation comes first, and it sets the policy weights for the target risk. With an assumed 6% return and 16% volatility for equities, 3% and 6% for bonds and a correlation of 0.2, a target volatility of 8% gives 40.5% equities and 59.5% bonds. Tactical tilts are small moves around that policy, and they stay within the bands you set. On 31 December 2025 SPY closed at 676.6, above its 200-day average of 618.7, so the rule tilts the 40/60 policy to 45/55. The signal and the tilt are code, so the same prices give the same tilt. The bands are a setting only you can change, so the agent cannot widen them. The checks are that the weights sum to 100% and that the portfolio volatility comes out at 8%.

### ALM

What happens to our funding ratio if interest rates fall by one point? Assets of 105 against liabilities of 100 give a funding ratio of 105%. A falling rate raises the value of both sides, so the agent has to shock both with the same rule, which is the whole point of asset-liability work. With durations of 8 years on the assets and 15 on the liabilities, assets rise to 113.4 and liabilities to 115. The funding ratio therefore falls to 98.6%, even though both sides gained. The duration gap of 7 years is the exposure, and deciding whether to hedge it or accept it is the decision you own. The durations are labelled inputs, and the report notes that a full model would revalue every cash flow on the shocked curve, so the simple answer is not presented as the complete one.

### Treasury

Treasury questions are mostly arithmetic on exposures, with the hedge ratio set by policy. We receive USD 40 million in six months. How much should we hedge, and at what rate? The hedge ratio of 80% is a policy setting that you choose. The agent finds the exposure and the policy, the code computes the forward from covered interest rate parity, and the hedge becomes a sale of USD 32 million forward. With a spot rate of 1.10, a euro rate of 2.5% and a dollar rate of 4.0%, the six-month forward is 1.1081. Selling USD 32 million forward locks in EUR 28.88 million, and USD 8 million stays open. The hedged and open amounts add up to the exposure, and the agent cannot change the ratio. The rates are assumptions for the example.

What does a one-point rise in rates cost on our floating-rate debt, and what does a swap change? Multiplying EUR 200 million of debt by one point gives EUR 2.0 million a year in extra interest. Swapping 75% of the debt to fixed leaves EUR 50 million floating, so the cost falls to EUR 0.5 million a year. That figure leaves out swap costs and any change in the fixed rate, and the report says so. The swap share is a policy setting, so the decision stays with you.

## Evaluating Honestly

A model that is checked only on the data it was built on will always look good. The quality tilt shows the problem well. The 1.0% a year before costs is the number everyone will quote, and it was found by looking at the same history the score was tuned on. Four habits keep the evaluation honest.

Hold data back first. Build the score on one part of the history and test it on a part the model has never seen, ideally the most recent period. If the 1.0% disappears outside the period it was built on, the tilt was fitted to noise.

Compare against a benchmark that knows nothing. A model that says no failure every time is 98% accurate on trades where 2% fail, so accuracy alone says nothing. For the tilt the comparison is the market index, and a tilt is only worth its costs if it beats that.

Watch for leakage. Any figure published after the date being predicted makes the test too easy. A statement that came out in March cannot inform a January decision, so the backtest should use the date a figure became public and not the period it covers.

Expect drift. The link between inputs and outcomes changes with the regime, so tag the regimes, test outside them and re-validate when a macro indicator moves. A score that worked in one rate environment may behave differently in another, and that is a reason to check it again rather than assume it still holds.

Put a price on each kind of error, as in [The Business Case](/modelling/business-case), and the threshold of the model follows from it. For the fund, the business case asks how much of the 1.0% has to survive for the tilt to pay for its costs, which is about 22% of the backtest. The evaluation is what tells you whether that share is realistic. Before the first line of code, write down three things: the decision and its metric, the data lineage and the user journey.

A model that passes these tests still needs an owner, a log and a way to be switched off. The next chapter turns that into a checklist.

[Governance](/modelling/governance){: .btn .btn--info .btn--large .align-center}
{% include tips-script.html %}
