---
title: "How to Build a DCF Valuation in Python"
seo_title: "DCF Valuation in Python: Intrinsic Value and Reverse DCF"
date: 2027-10-12 15:00:00 +0200
last_modified_at: 2027-10-12
permalink: /articles/build-a-dcf-valuation-in-python
excerpt: "Coca-Cola earned $11.3 billion after tax from its operations in 2025, yet a DCF on that year's cash flow puts its share at about $6 against a price of $70. Three worked examples in Python with the intrinsic value, the assumptions behind it and the growth a share price implies."
description: "Build a discounted cash flow (DCF) valuation in Python, see how much the discount rate and growth move the value, and use a reverse DCF to find the growth a share price implies."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Fundamental Analysis, Finance How-to]
share: true
standfirst: "A discounted cash flow valuation turns the cash a company is expected to generate into a value per share. In Python it is one method call, and the few numbers you pass to it decide most of the answer."
key_points:
  - "In a five-year DCF of Microsoft, PepsiCo and McDonald's at an 8% discount rate, about 78% of the value comes from the years after the fifth."
  - "Lowering PepsiCo's discount rate from 8% to 6% raises its value per share from $83 to $148, close to its share price of $144 at the end of 2025."
  - "At an 8% discount rate, Microsoft's share price implies that its cash flow grows by 28% a year for five years, against 15% a year from 2016 to 2025."
image: /assets/images/articles/build-a-dcf-valuation-in-python/cover.jpg
cover:
  image: /assets/images/articles/build-a-dcf-valuation-in-python/cover.jpg
  alt: "A wide river valley seen from a wooded hilltop, with the river bending in a loop through sunlit fields while a dark storm cloud hangs over the hill and a broken tree in the foreground."
  credit: "View from Mount Holyoke, Northampton, Massachusetts, after a Thunderstorm (The Oxbow), Thomas Cole, 1836, The Metropolitan Museum of Art, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Thomas_Cole_-_The_Oxbow_(Met).jpg"
  position: "50% 60%"
  creator: "Thomas Cole"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
In 2025 Coca-Cola earned $11.3 billion from its operations after tax. A discounted cash flow valuation on that year's cash flow still puts its share at about $6, against a share price of $70 at the end of the year, because a large one-off payment took most of that year's cash.

How do you value a company by the cash it generates, and how do you know which of your assumptions carry the answer? A discounted cash flow (DCF) valuation projects the cash flow for a number of years, adds a value for everything after them and discounts both to today at the discount rate, the yearly return investors require. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, that is one method call for as many companies as you like. Below are three worked examples with financial statements and prices up to 31 December 2025, retrieved on 20 December 2026, followed by a section on why the valuation of Coca-Cola goes wrong.

<div class="ca-strip">
  <div><strong>3 inputs</strong><span>growth, the discount rate and growth after year five</span></div>
  <div><strong>1 reverse DCF</strong><span>the growth a share price implies</span></div>
  <div><strong>3</strong><span>worked examples below, with charts</span></div>
  <div><strong>Free</strong><span>open-source code, free data plan to start</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free and open source</p>
  <p>The Finance Toolkit gives you financial statements, 1400+ ratios, models and indicators, and macro data for 60+ countries, each calculated in the open so you can check how a number was made.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Finance Toolkit <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/docs" class="hp-btn hp-btn--ghost">Documentation</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fab fa-python" aria-hidden="true"></i><p class="ca-card-title">Python with the Finance Toolkit</p><p>Any recent Python version and one command, <code>pip install financetoolkit</code>. A notebook works well for looking at the tables.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The financial statements come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of data, companies listed in the US) covers the valuations of the latest year. The statements from 2016 need a paid plan.</p></div>
</div>

Every example uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. All amounts are in US dollars.

## Building the DCF

The steps are the same for every company:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` with the tickers, your key and the period you want.
3. Call `get_intrinsic_valuation` from `toolkit.models` with your growth rate, discount rate and growth rate after the projection.
{: .ca-steps}

The three companies are ones whose cash flow moved fairly steadily over the last ten years: Microsoft, PepsiCo and McDonald's. To create a Toolkit for them from 2016 to the end of 2025:

```python
from financetoolkit import Toolkit

companies = Toolkit(["MSFT", "PEP", "MCD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")
```

To value each company with 5% growth a year for five years, an 8% discount rate and 2.5% growth after that:

```python
companies.models.get_intrinsic_valuation(growth_rate=0.05, weighted_average_cost_of_capital=0.08, perpetual_growth_rate=0.025)
```

Which returns, with the amounts in billions:

| | Microsoft | PepsiCo | McDonald's |
|:--|--:|--:|--:|
| Present Value of Cash Flows | 322.4 | 34.2 | 39.9 |
| Present Value of Terminal Value | 1,135.1 | 120.3 | 140.5 |
| Enterprise Value | 1,457.6 | 154.4 | 180.4 |
| Equity Value | 1,439.9 | 113.9 | 126.4 |
| Intrinsic Value | 192.89 | 82.95 | 176.38 |

The cash flow is the Free Cash Flow to the Firm of the latest fiscal year: what is left of the operating profit after tax once the company has paid for new equipment and working capital, before anything goes to lenders or shareholders. The terminal value is what everything after year five is worth, for a cash flow that grows by 2.5% a year forever. Together with the present value of the first five years it makes the enterprise value, the value of the whole business. Add the cash and subtract the debt and you have the equity value, the part for shareholders. Divided by the number of diluted shares (which counts shares that could still be issued), that is the intrinsic value.

If you leave out the three rates, the Toolkit fills them in itself. It takes the growth that the company's reinvestment supports, and as discount rate the company's weighted average cost of capital, the average return its lenders and shareholders require. After year five it takes that same growth, kept between 0% and 2.5%. Those defaults are a starting point. I pass my own here, so that you can see what each one does.

## What You Can Check

Each example below starts with the question you want answered and the call that answers it. **The code is what you run, the chart is what comes back.** Swap in your own tickers and assumptions and it works the same way.

<div class="ca-nav">
  <a href="#value"><i class="fas fa-scale-balanced" aria-hidden="true"></i>The value per share</a>
  <a href="#sensitivity"><i class="fas fa-sliders" aria-hidden="true"></i>The assumptions</a>
  <a href="#implied"><i class="fas fa-arrow-rotate-left" aria-hidden="true"></i>The growth in the price</a>
</div>

### What is the share worth on your assumptions? {#value}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Value Microsoft, PepsiCo and McDonald's with a five-year DCF on their latest Free Cash Flow to the Firm, with 5% growth a year, an 8% discount rate and 2.5% growth after year five, and compare the intrinsic value per share with the share price at the end of 2025.<span class="ca-q__tool">Finance Toolkit · models · get_intrinsic_valuation</span></p></div>

The intrinsic value is what the share is worth if the company does exactly what you assumed. To get it next to the share price at the end of 2025:

```python
companies.models.get_intrinsic_valuation(growth_rate=0.05, weighted_average_cost_of_capital=0.08, perpetual_growth_rate=0.025)
companies.get_historical_data()["Close"].iloc[-1]
```

When plotted:

{% capture code_value %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

companies = Toolkit(["MSFT", "PEP", "MCD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")

valuation = companies.models.get_intrinsic_valuation(growth_rate=0.05, weighted_average_cost_of_capital=0.08, perpetual_growth_rate=0.025)

intrinsic_value = valuation.xs("Intrinsic Value", level=1)
share_price = companies.get_historical_data()["Close"].iloc[-1]

# Where the value comes from: the five years and everything after them
present_value_of_cash_flows = valuation.xs("Present Value of Cash Flows", level=1)
present_value_of_terminal_value = valuation.xs("Present Value of Terminal Value", level=1)
```
{% endcapture %}
{% include ft-chart.html id="dcfhow-value" src="/assets/data/article-charts.json" label="Value per share and where it comes from" code=code_value mcp="Value Microsoft (MSFT), PepsiCo (PEP) and McDonald's (MCD) with a five-year DCF on their latest Free Cash Flow to the Firm, with a growth rate of 5%, a weighted average cost of capital of 8% and a perpetual growth rate of 2.5%, and compare the intrinsic value per share and the present values of the cash flows and the terminal value with the share price at the end of 2025." %}

On these assumptions all three companies are worth far less than their share price: Microsoft $193 against $484, PepsiCo $83 against $144 and McDonald's $176 against $306. A gap that size means the market assumes more growth, a lower discount rate or both, and the next two examples show how much of either.

The second tab shows where the value comes from. **For all three, about 78% of the enterprise value comes from the terminal value, the years after the fifth.** That percentage is the same for each company, as it only depends on the three rates, and it is the reason the growth after year five and the discount rate matter so much more than the five years you projected.

<div class="ca-take"><p>The intrinsic value follows from the assumptions you put in. Read it next to the part that is terminal value, which shows how much of it rests on the years you did not project.</p></div>

### Which assumption moves the value most? {#sensitivity}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>For PepsiCo, give the intrinsic value per share of a five-year DCF with 5% growth for discount rates of 6% to 10% and perpetual growth rates of 1.5%, 2.5% and 3.5%, and for growth rates of 0% to 10% at an 8% discount rate and 2.5% perpetual growth.<span class="ca-q__tool">Finance Toolkit · models · get_intrinsic_valuation</span></p></div>

A sensitivity check changes one assumption at a time and keeps the rest the same. PepsiCo is a good company to do it on, as its cash flow stayed between $6 billion and $8 billion in most of the last ten years. To value it at a 6% discount rate and 3.5% growth after year five, for example:

```python
pepsico = Toolkit(["PEP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")

pepsico.models.get_intrinsic_valuation(growth_rate=0.05, weighted_average_cost_of_capital=0.06, perpetual_growth_rate=0.035)
```

When plotted, for every combination:

{% capture code_sensitivity %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

pepsico = Toolkit(["PEP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")

# The discount rate and the growth after year five
by_discount_rate = {}
for perpetual_growth_rate in [0.015, 0.025, 0.035]:
    for discount_rate in [0.06, 0.07, 0.08, 0.09, 0.10]:
        valuation = pepsico.models.get_intrinsic_valuation(
            growth_rate=0.05, weighted_average_cost_of_capital=discount_rate, perpetual_growth_rate=perpetual_growth_rate
        )
        by_discount_rate[perpetual_growth_rate, discount_rate] = valuation.loc[("PEP", "Intrinsic Value")].iloc[0]

# The growth in the first five years
by_growth_rate = {}
for growth_rate in [0.0, 0.02, 0.04, 0.06, 0.08, 0.10]:
    valuation = pepsico.models.get_intrinsic_valuation(
        growth_rate=growth_rate, weighted_average_cost_of_capital=0.08, perpetual_growth_rate=0.025
    )
    by_growth_rate[growth_rate] = valuation.loc[("PEP", "Intrinsic Value")].iloc[0]
```
{% endcapture %}
{% include ft-chart.html id="dcfhow-sensitivity" src="/assets/data/article-charts.json" label="PepsiCo's value per share under other assumptions" code=code_sensitivity mcp="For PepsiCo (PEP), give the intrinsic value per share of a five-year DCF with a growth rate of 5% for weighted average costs of capital of 6%, 7%, 8%, 9% and 10% and perpetual growth rates of 1.5%, 2.5% and 3.5%, and for growth rates of 0%, 2%, 4%, 6%, 8% and 10% with an 8% weighted average cost of capital and 2.5% perpetual growth, next to the share price at the end of 2025." %}

The discount rate moves the value most. **Going from 8% to 6% raises PepsiCo's value per share from $83 to $148, a little above its share price of $144**, while 10% brings it down to $53. Adding one percentage point to the growth after year five does a little less than taking one off the discount rate, as the terminal value depends on the gap between the two. The growth in the first five years matters least: from no growth to 10% a year the value goes from $61 to $110, and the share price stays above it.

For PepsiCo, the return you require matters more than what you assume for its next five years. At a discount rate a little above 6%, its share price fits a company whose cash flow grows by 5% a year for five years and 2.5% after. For how that rate is built from the risk-free rate and a beta (how strongly a share moves with the market), see [how to calculate a stock's beta and cost of equity](/articles/calculate-beta-and-cost-of-equity).

<div class="ca-take"><p>Spend the most time on the discount rate and the growth after year five. A one-point change in either moves the value far more than a one-point change in the growth you project for the next five years.</p></div>

### What growth does the share price assume? {#implied}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>For Microsoft, PepsiCo and McDonald's, what yearly growth of the Free Cash Flow to the Firm over five years does the share price at the end of 2025 imply at an 8% discount rate and 2.5% perpetual growth, and how fast did that cash flow grow from 2016 to 2025?<span class="ca-q__tool">Finance Toolkit · models · get_reverse_discounted_cash_flow</span></p></div>

A reverse DCF turns the question around. It takes the share price as given and solves for the yearly growth over the five years at which the DCF gives exactly that price. That number is what the market expects at your discount rate, and you can compare it with what the company has achieved. To get it:

```python
companies.models.get_reverse_discounted_cash_flow(weighted_average_cost_of_capital=0.08, perpetual_growth_rate=0.025)
```

When plotted:

{% capture code_implied %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

companies = Toolkit(["MSFT", "PEP", "MCD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")

reverse_dcf = companies.models.get_reverse_discounted_cash_flow(weighted_average_cost_of_capital=0.08, perpetual_growth_rate=0.025)
implied_growth = reverse_dcf["Implied Growth Rate"]

# The growth achieved: the compound yearly growth of the Free Cash Flow to the Firm from 2016 to 2025
free_cash_flow_to_firm = companies.models.get_free_cash_flow_to_firm().xs("Free Cash Flow to Firm", level=1)
achieved_growth = (free_cash_flow_to_firm.iloc[:, -1] / free_cash_flow_to_firm.iloc[:, 0]) ** (1 / 9) - 1
```
{% endcapture %}
{% include ft-chart.html id="dcfhow-implied" src="/assets/data/article-charts.json" label="Growth the share price implies" code=code_implied mcp="For Microsoft (MSFT), PepsiCo (PEP) and McDonald's (MCD), give the implied growth rate of a reverse DCF at the share price of the end of 2025 with an 8% weighted average cost of capital and 2.5% perpetual growth, and the compound yearly growth of their Free Cash Flow to the Firm from 2016 to 2025." %}

Microsoft's share price asks for the most: 28% a year for five years, against 15% a year from 2016 to 2025. Part of that gap is the base year. Microsoft spent heavily on data centres for AI in its 2025 fiscal year, which kept its cash flow well below its operating profit after tax, so the projection starts low. PepsiCo's price implies 15% a year, although its cash flow hardly grew over the ten years. McDonald's price implies 15% too, against 6% achieved.

That puts a number on the gap in the first example. **At an 8% discount rate, each of the three share prices assumes cash flow growth well above what the company achieved over the last ten years.** If you don't believe that growth, the other explanation is that investors require less than 8% a year, as the previous example showed for PepsiCo.

<div class="ca-take"><p>Use the reverse DCF to see what a share price already assumes. An implied growth far above the company's history means either a lower discount rate or a lot of optimism.</p></div>

## Coca-Cola's Value Rests on One Year's Cash Flow

A DCF projects forward from one cash flow, by default that of the latest year, so when that year is unusual the whole valuation follows it. Coca-Cola is an example. Its operating profit after tax was between $7 billion and $11 billion in most years, while its Free Cash Flow to the Firm fell below $1 billion in 2024 and to $3 billion in 2025:

{% capture code_coca_cola %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

coca_cola = Toolkit(["KO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")

# The operating profit after tax and the cash flow the DCF projects, every year
free_cash_flow_to_firm = coca_cola.models.get_free_cash_flow_to_firm()

# The intrinsic value of every year, from that year's cash flow, cash, debt and shares
valuation = coca_cola.models.get_intrinsic_valuation(
    growth_rate=0.05, weighted_average_cost_of_capital=0.08, perpetual_growth_rate=0.025, historical=True
)
share_price = coca_cola.get_historical_data(period="yearly")["Close"]
```
{% endcapture %}
{% include ft-chart.html id="dcfhow-coca-cola" src="/assets/data/article-charts.json" label="Coca-Cola's cash flow and the value it gives" code=code_coca_cola mcp="For Coca-Cola (KO), give the net operating profit after taxes and the Free Cash Flow to the Firm of every year from 2016 to 2025, and the intrinsic value per share of every year (historical) with a growth rate of 5%, an 8% weighted average cost of capital and 2.5% perpetual growth, next to the share price at the end of each year." %}

Both dips come from one-off payments. In 2024 Coca-Cola paid a deposit of $6.0 billion to the US tax authority over a long-running tax dispute, and in 2025 it paid $6.1 billion to the former owners of fairlife, the milk brand it bought in 2020, as part of the purchase price. Both payments went through operating cash flow, so the Toolkit counts them as an increase in working capital (the money tied up in day-to-day business), which comes off the cash flow. **Valued on these two years, Coca-Cola's share was worth less than nothing in 2024 and about $6 in 2025**, while from 2019 to 2023 the same assumptions gave $30 to $38.

The second tab also shows that even in the normal years the DCF stayed well below Coca-Cola's share price, as it did for the three companies above, so the one-offs made an existing gap far larger.

Before you trust a value, look at the cash flow over several years, as in the first tab, and leave out or adjust a year that holds a one-off payment. Next to that, there is `terminal_method="value_driver"`, which bases the terminal value on the operating profit after tax and the return on new investments instead of the last cash flow. For Coca-Cola in 2025 it gives $24 a share instead of $6, as the terminal value no longer grows a cash flow that was cut by a single payment.

## Tips for Building a DCF

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-pen-to-square" aria-hidden="true"></i><p class="ca-card-title">Pass your own rates</p><p><code>growth_rate</code>, <code>weighted_average_cost_of_capital</code> and <code>perpetual_growth_rate</code> take one number for all tickers or a dictionary with one per ticker.</p></div>
  <div><i class="ca-icon fas fa-magnifying-glass-chart" aria-hidden="true"></i><p class="ca-card-title">Check the base year</p><p>Look at <code>get_free_cash_flow_to_firm</code> over several years. A one-off payment or a wave of investment in the latest year carries straight into the value.</p></div>
  <div><i class="ca-icon fas fa-arrow-rotate-left" aria-hidden="true"></i><p class="ca-card-title">Run it in reverse</p><p><code>get_reverse_discounted_cash_flow</code> gives the growth the share price implies at your discount rate, which is often easier to judge than a value.</p></div>
  <div><i class="ca-icon fas fa-mountain-sun" aria-hidden="true"></i><p class="ca-card-title">Pick the terminal value</p><p><code>terminal_method</code> takes <code>"perpetuity"</code>, <code>"value_driver"</code> or <code>"exit_multiple"</code>. Compare them when most of the value sits after year five.</p></div>
  <div><i class="ca-icon fas fa-clock-rotate-left" aria-hidden="true"></i><p class="ca-card-title">Value every year</p><p><code>historical=True</code> values each year from that year's cash flow, cash, debt and shares, which shows how much the value jumps with the base year.</p></div>
  <div><i class="ca-icon fas fa-dice" aria-hidden="true"></i><p class="ca-card-title">Draw the assumptions</p><p><code>get_monte_carlo_intrinsic_valuation</code> draws the three rates many times and gives the spread of the values, along with the chance that the value is above the share price.</p></div>
</div>

## Not a Python User?

The same calculations are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

To get the statements a DCF is built on as tables, see [how to get a company's fundamentals in Python](/articles/get-company-fundamentals-in-python). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** yearly financial statements and daily prices of Microsoft (MSFT), PepsiCo (PEP), McDonald's (MCD) and Coca-Cola (KO), via Financial Modeling Prep, for fiscal years 2016 to 2025, retrieved on 20 December 2026. Microsoft's fiscal year ends in June, the others' in December.

**How the series is built:** the Free Cash Flow to the Firm is the operating income after the effective tax rate, plus depreciation and amortisation, minus capital spending and the increase in net working capital. The intrinsic valuation grows the latest year's figure for five years, adds a terminal value that grows the fifth year's cash flow at the perpetual growth rate forever, discounts both at the given rate and turns the enterprise value into a value per diluted share with the cash, debt, minority interest and preferred stock of the latest balance sheet. The reverse DCF solves the same model for the five-year growth rate at which the value per share equals the share price. The share price is the close of the last trading day of 2025.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than computing the compound yearly growth of the Free Cash Flow to the Firm from 2016 to 2025 for the achieved growth.

**Limits:** the rates in the examples are mine and chosen to show how the model behaves. They are no view on what these companies are worth. The fundamentals are the statements as they stand now, not as they were first reported. A DCF on one base year inherits whatever happened in that year, as Coca-Cola shows, and none of this is investment advice.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([intrinsic valuation docs](/projects/financetoolkit/docs/models/intrinsic-valuation), [reverse DCF docs](/projects/financetoolkit/docs/models/reverse-discounted-cash-flow)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Aswath Damodaran (2012), [Investment Valuation](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/Inv3ed.htm){:target="_blank"}, 3rd edition, Wiley, the standard text on discounted cash flow valuation and the free cash flow to the firm. Alfred Rappaport and Michael Mauboussin (2001), [Expectations Investing](https://www.expectationsinvesting.com/){:target="_blank"}, Harvard Business School Press, on reading the expectations in a share price with a reverse DCF.

{% include ft-charts-script.html %}
