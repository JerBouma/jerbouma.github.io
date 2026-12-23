---
title: "How to Compare Inflation, Rates and Growth Across Countries"
seo_title: "Compare Inflation, Rates and GDP Growth by Country in Python"
date: 2027-12-07 15:00:00 +0100
last_modified_at: 2027-12-07
permalink: /articles/compare-inflation-rates-and-growth
excerpt: "From the end of 2019 to the end of 2025 the US economy grew about 15%, against 5 to 7% for the euro area, the UK and Japan, and Japan was the only one of the four whose policy rate was still clearly below inflation at the end of 2025. Four worked examples in Python with inflation, policy rates, real rates and GDP growth for any country."
description: "Compare inflation, central bank policy rates, real interest rates and GDP growth across countries in Python, with the same call for the US, euro area, UK and Japan."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Macroeconomics, Finance How-to]
share: true
standfirst: "Every country publishes its inflation, interest rate and growth figures through its own statistics office or central bank. In Python each is one method call that returns the same table for any country, with no key or sign-up."
key_points:
  - "Inflation peaked at 9.1% in the United States in June 2022, four months before the euro area and the United Kingdom peaked above 10%, while Japan stayed below 4.5%."
  - "The real policy rate, the central bank's rate minus inflation, turned positive in the US, the euro area and the UK during 2023. Japan's was still -1.3% at the end of 2025."
  - "From the end of 2019 to the end of 2025 the US economy grew about 15% after inflation, against 5 to 7% for the other three."
image: /assets/images/articles/compare-inflation-rates-and-growth/cover.jpg
cover:
  image: /assets/images/articles/compare-inflation-rates-and-growth/cover.jpg
  alt: "A painting of a wide harbour entrance under a large blue sky, with sailing ships at anchor, a stone fort and tower on the left and a crowd of people on the rocks in the foreground."
  credit: "The Entrance to the Port of Marseille, Claude-Joseph Vernet, 1754, Musée du Louvre, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Claude-Joseph_Verne_-_L%27entr%C3%A9e_du_port_de_Marseille_(1754).jpg"
  position: "50% 70%"
  creator: "Claude-Joseph Vernet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
At the end of 2025 the US economy was about 15% larger after inflation than at the end of 2019, just before the pandemic. The euro area, the United Kingdom and Japan grew by 5 to 7% over the same six years. The UK also had the furthest to climb back: in the spring of 2020, when lockdowns closed shops and offices, its output fell more than a fifth below where it had been.

How do you put the inflation, interest rates and growth of different countries side by side? The figures come from different statistics offices and central banks, each with its own format, so most of the work of a comparison usually goes into collecting the data. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, each series is one method call that returns the same table for any country, and the macro data needs no key. Below are four worked examples for the United States, the euro area, the United Kingdom and Japan with data up to December 2025, retrieved on 20 December 2026, and a section on where a series with the same name is built in different ways.

<div class="ca-strip">
  <div><strong>4 economies</strong><span>the US, the euro area, the UK and Japan</span></div>
  <div><strong>3 measures</strong><span>inflation, policy rates and growth</span></div>
  <div><strong>4</strong><span>worked examples below, with charts</span></div>
  <div><strong>No key</strong><span>the macro data is free to use</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free and open source</p>
  <p>The Finance Toolkit gives you financial statements, 1400+ ratios, models and indicators, and macro data for 60+ countries, each calculated in the open so you can check how a number was made.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Finance Toolkit <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/docs" class="hp-btn hp-btn--ghost">Documentation</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fab fa-python" aria-hidden="true"></i><p class="ca-card-title">Python with the Finance Toolkit</p><p>Any recent Python version and one command, <code>pip install financetoolkit</code>. A notebook works well for looking at the tables.</p></div>
  <div><i class="ca-icon fas fa-lock-open" aria-hidden="true"></i><p class="ca-card-title">No API key</p><p>The data comes from public sources such as the Bank for International Settlements, Eurostat, the OECD and national statistics offices. The Toolkit fetches it for you, so there is nothing to sign up for.</p></div>
</div>

The company data elsewhere in the Toolkit needs a key from Financial Modeling Prep, but none of the examples in this article needs one. Every series comes back as a table with a column per country and a row per month or quarter, so the countries line up without any extra work.

## Getting the Data

The steps are the same for every country:

1. Install the library with `pip install financetoolkit`.
2. Create an `Economics` object with the period you want.
3. Call the method for the series, such as `get_inflation_rate`, with a list of countries.
{: .ca-steps}

I compare four large economies that each have one central bank: the United States, the euro area, the United Kingdom and Japan. To create an `Economics` object for 2019 to 2025:

```python
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")
```

To get the inflation rate of each:

```python
economics.get_inflation_rate(countries=["United States", "Euro Area", "United Kingdom", "Japan"])
```

Which returns, for the last three months of 2025:

| | United States | Euro Area | United Kingdom | Japan |
|:--|--:|--:|--:|--:|
| October 2025 | NaN | 0.0210 | 0.0360 | 0.0293 |
| November 2025 | 0.0274 | 0.0210 | 0.0320 | 0.0283 |
| December 2025 | 0.0268 | 0.0200 | 0.0340 | 0.0204 |

Each number is the rise in consumer prices over the twelve months before, as a fraction, so 0.0268 is 2.7%. The US has no figure for October, shown as NaN, for a reason explained further down. Countries go in by name, and the same list works for every method below.

## What You Can Compare

Each example below starts with the question you want answered and the call that answers it. **Every call returns one table with a column per country, so you can swap in your own countries without changing anything else.**

<div class="ca-nav">
  <a href="#inflation"><i class="fas fa-cart-shopping" aria-hidden="true"></i>Inflation</a>
  <a href="#rates"><i class="fas fa-building-columns" aria-hidden="true"></i>Policy rates</a>
  <a href="#real"><i class="fas fa-scale-balanced" aria-hidden="true"></i>Real rates</a>
  <a href="#growth"><i class="fas fa-chart-line" aria-hidden="true"></i>Growth</a>
</div>

### Where did inflation rise highest? {#inflation}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What was the inflation rate of the United States, the euro area, the United Kingdom and Japan in every month from 2019 to 2025, and when did each peak?<span class="ca-q__tool">Finance Toolkit · macroeconomics · get_inflation_rate</span></p></div>

Inflation here is the change in consumer prices over twelve months, the number each statistics office leads its release with. To get it for every month and find the peak of each country:

```python
inflation = economics.get_inflation_rate(countries=["United States", "Euro Area", "United Kingdom", "Japan"])
inflation.max()
```

The United States peaked first, and the euro area and the UK peaked higher:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

countries = ["United States", "Euro Area", "United Kingdom", "Japan"]

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=countries)

peak = inflation.max()
peak_month = inflation.idxmax()
```
{% endcapture %}
{% include ft-chart.html id="macrohow-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation" code=code_inflation mcp="What was the yearly inflation rate of the United States, the Euro Area, the United Kingdom and Japan in every month from January 2019 to December 2025, and in which month did each peak?" %}

US inflation peaked at 9.1% in June 2022. The euro area and the UK depended more on gas, whose price soared after Russia invaded Ukraine in February 2022. Their inflation peaked four months later, at 10.6% and 11.1%. Japan's inflation came last and stayed lowest, at 4.3% in early 2023.

By the end of 2025 inflation had come down a long way in all four. The euro area and Japan were at about the 2% that their central banks aim for, while the US was still at 2.7% and the UK at 3.4%. Looking at the peaks alone would hide that the same shock reached each economy at a different time, and that the central banks responded at different times as well.

<div class="ca-take"><p>Compare the timing as well as the peak.</p></div>

### Who raised rates first? {#rates}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Give the central bank policy rate of the United States, the euro area, the United Kingdom and Japan at the end of every month from 2019 to 2025, and the month each first raised it after the pandemic.<span class="ca-q__tool">Finance Toolkit · rates · get_central_bank_policy_rate</span></p></div>

The policy rate is the interest rate a central bank sets to steer what banks, companies and households pay to borrow: the federal funds rate in the United States, Bank Rate in the UK. To get it at the end of every month:

```python
policy_rates = economics.get_central_bank_policy_rate(countries=["United States", "Euro Area", "United Kingdom", "Japan"], period="monthly")
```

Without `period` it comes back for every day. The Bank of England moved first, and the Bank of Japan more than two years after that:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

countries = ["United States", "Euro Area", "United Kingdom", "Japan"]

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

policy_rates = economics.get_central_bank_policy_rate(countries=countries, period="monthly")

# The first month each rate was higher than the month before, from 2021
first_rise = policy_rates.loc["2021":].diff().gt(0).idxmax()
peak = policy_rates.max()
```
{% endcapture %}
{% include ft-chart.html id="macrohow-rates" src="/assets/data/article-charts.json" label="Central bank policy rates" code=code_rates mcp="Give the central bank policy rate of the United States, the Euro Area, the United Kingdom and Japan at the end of every month from January 2019 to December 2025, and the month in which each first raised it after the pandemic." %}

The Bank of England raised its rate in December 2021, the Federal Reserve in March 2022 and the European Central Bank in July 2022. The Fed went furthest, to a range of 5.25% to 5.5% by the summer of 2023, and the Bank of England stopped at 5.25%. The Bank of Japan did not raise its rate until March 2024, which ended eight years of negative rates, and by the end of 2025 it was at 0.75%.

The order in which they moved matches the inflation of the first example only in part. The UK and the euro area had the highest inflation, yet the ECB moved after both the Bank of England and the Federal Reserve.

<div class="ca-take"><p>Read a policy rate next to the inflation it is meant to bring down.</p></div>

### Was policy tight or loose? {#real}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What was the real policy rate, the policy rate minus inflation, of the United States, the euro area, the United Kingdom and Japan in every month from 2019 to 2025, and when did each turn positive after 2022?<span class="ca-q__tool">Finance Toolkit · macroeconomics · get_real_interest_rate</span></p></div>

The real policy rate is the policy rate minus inflation. Above zero, borrowing costs more than prices rise, which holds spending back. Below zero, money stays cheap even after a rate rise. To get it, using the policy rate as the interest rate:

```python
real_rates = economics.get_real_interest_rate(countries=["United States", "Euro Area", "United Kingdom", "Japan"], rate_type="policy", period="monthly")
```

All four fell far below zero as inflation rose, and only three came back above it:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

countries = ["United States", "Euro Area", "United Kingdom", "Japan"]

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

real_rates = economics.get_real_interest_rate(countries=countries, rate_type="policy", period="monthly")

# The first month each real rate was above zero after 2022 (empty for Japan)
first_positive = real_rates.loc["2022":].apply(lambda rate: rate[rate > 0].index.min())

# Sensitivity: the euro area with the ECB deposit rate throughout
fixedincome = FixedIncome(start_date="2019-01-01", end_date="2025-12-31")

ecb_rates = fixedincome.get_european_central_bank_rates(period="monthly")
euro_area_inflation = economics.get_inflation_rate(countries=["Euro Area"])
euro_area_with_deposit_rate = ecb_rates["Deposit"] - euro_area_inflation["Euro Area"]
average_2024 = euro_area_with_deposit_rate.loc["2024"].mean()
```
{% endcapture %}
{% include ft-chart.html id="macrohow-real" src="/assets/data/article-charts.json" label="Real policy rates" code=code_real mcp="What was the real policy rate, the policy rate minus inflation, of the United States, the Euro Area, the United Kingdom and Japan in every month from January 2019 to December 2025, and in which month did each turn positive after 2022?" %}

The US real rate turned positive in the spring of 2023, and the euro area and the UK followed that autumn, once inflation had come down while their rates stayed high. Japan's never did. At the end of 2025 it was still -1.3%, the only one of the four clearly below zero, even after the Bank of Japan's rate rises of 2024 and 2025.

This is the real rate measured against inflation that has already happened. Central banks and markets also look at the inflation they expect, which can turn sooner, so at a turning point the backward-looking figure lags.

<div class="ca-take"><p>The real rate shows whether policy holds the economy back. Japan's stayed below zero through 2025 while the other three turned positive in 2023.</p></div>

### Which economy grew most? {#growth}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How much did the real GDP of the United States, the euro area, the United Kingdom and Japan grow from the end of 2019 to the end of 2025, and how far did each fall in 2020?<span class="ca-q__tool">Finance Toolkit · macroeconomics · get_gross_domestic_product_growth</span></p></div>

Real GDP growth measures the change in everything an economy produces, after removing inflation and seasonal patterns. The Toolkit gives the growth on the quarter before, and chaining those quarters together shows how large each economy is against a starting point. To get the growth and turn it into an index with the end of 2019 at 100:

```python
gdp_growth = economics.get_gross_domestic_product_growth(countries=["United States", "Euro Area", "United Kingdom", "Japan"])
real_gdp_index = (1 + gdp_growth.loc["2020Q1":]).cumprod() * 100
```

All four were back at their size of 2019 by the end of 2021, and from there the United States pulled away:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

countries = ["United States", "Euro Area", "United Kingdom", "Japan"]

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

gdp_growth = economics.get_gross_domestic_product_growth(countries=countries)

# Real GDP with the fourth quarter of 2019 = 100
real_gdp_index = (1 + gdp_growth.loc["2020Q1":]).cumprod() * 100

# Growth on the same quarter a year earlier
gdp_growth_on_a_year_earlier = economics.get_gross_domestic_product_growth(countries=countries, year_over_year=True)
```
{% endcapture %}
{% include ft-chart.html id="macrohow-growth" src="/assets/data/article-charts.json" label="Real GDP" code=code_growth mcp="How much did the real GDP of the United States, the Euro Area, the United Kingdom and Japan grow from the fourth quarter of 2019 to the fourth quarter of 2025, chaining the growth of each quarter, and how far below the end of 2019 was each at its lowest in 2020?" %}

At the end of 2025 the US economy was about 15% larger than six years earlier, against 5 to 7% for the euro area, the UK and Japan. The UK fell furthest in the lockdowns, to 22% below its size at the end of 2019, and was the last of the four back above it.

Measured against a year earlier, US growth stayed above 2% in every quarter from 2023, while the other three were mostly between 0 and 2%. Real GDP also grows with the number of people, so part of any gap can come from a faster-growing population. Output per person takes that out.

<div class="ca-take"><p>Chain the quarters into an index to see how much each economy has grown since a starting point.</p></div>

## The Same Name Can Hide a Different Measure

A table with a column per country makes it tempting to compare the columns directly. Three of the series in this article are built differently from one country to the next, or from one year to the next, and each of them changes a number.

The US growth figure in the news is about four times as large. The Toolkit gives the growth of a quarter on the quarter before, as Eurostat and the Office for National Statistics report it, while the Bureau of Economic Analysis headlines the US figure annualized, which means as a yearly rate, compounded over four quarters. The US economy grew 1.0% in the third quarter of 2025 by the first measure, which is about 3.9% annualized. Put a US headline next to a euro area one without converting it, and it looks as if the US grew four times as fast as it did.

The US has no inflation figure for October 2025. The federal government was shut down from the start of October to the middle of November, so the Bureau of Labor Statistics could not collect prices, and it [never published that month](https://www.bls.gov/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi-faq.htm){:target="_blank"}. An average over 2025 then uses eleven months instead of twelve without telling you, and the real rate for that month is empty as well.

Next to that, the euro area series switches from one ECB rate to another along the way. Up to September 2024 the series is the ECB's main refinancing rate, and from then on the deposit facility rate, which the ECB now uses to steer money markets and which had been half a percentage point lower than the main refinancing rate. With the deposit rate throughout, the euro area's real rate turns positive a month later, in October 2023, and averages 1.3% in 2024 instead of 1.7%. **The order of the four stays the same, while a yearly average for the euro area moves by a third of a percentage point.**

## Tips for Comparing Countries

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-calendar" aria-hidden="true"></i><p class="ca-card-title">Use yearly data</p><p><code>period="yearly"</code> gives yearly figures from the Global Macro Database, which covers far more countries and years.</p></div>
  <div><i class="ca-icon fas fa-filter" aria-hidden="true"></i><p class="ca-card-title">Look at core inflation</p><p><code>measure="core"</code> leaves out food and energy, for the United States and the euro area.</p></div>
  <div><i class="ca-icon fas fa-calendar-check" aria-hidden="true"></i><p class="ca-card-title">Compare with a year earlier</p><p><code>year_over_year=True</code> gives GDP growth on the same quarter a year before, which smooths out one-off quarters.</p></div>
  <div><i class="ca-icon fas fa-landmark" aria-hidden="true"></i><p class="ca-card-title">Use bond yields</p><p><code>rate_type="long_term"</code> measures the real rate with the ten-year government bond yield in place of the policy rate.</p></div>
  <div><i class="ca-icon fas fa-users" aria-hidden="true"></i><p class="ca-card-title">Per person</p><p><code>get_real_gross_domestic_product_per_capita</code> gives output per person, which takes population growth out of the comparison.</p></div>
  <div><i class="ca-icon fas fa-briefcase" aria-hidden="true"></i><p class="ca-card-title">Add jobs</p><p><code>get_unemployment_rate</code> takes the same list of countries and returns the same kind of table.</p></div>
</div>

## Not a Python User?

The same data is available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

For the same comparison over whole years, with Brazil next to the US, the UK, Germany and Japan, see [one inflation shock, five different policy responses](/articles/macroeconomic-indicators-finance-toolkit). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** monthly consumer price inflation from the Bureau of Labor Statistics (CPI-U, via the Bank for International Settlements), Eurostat (HICP), the Office for National Statistics and the Statistics Bureau of Japan; central bank policy rates from the Bank for International Settlements; the ECB's key interest rates from the European Central Bank; quarterly real GDP from the OECD Quarterly National Accounts, Eurostat and the Office for National Statistics. January 2019 to December 2025, retrieved on 20 December 2026.

**How the series is built:** inflation is the change in the consumer price index over twelve months. The policy rate is the rate at the end of each month. For the United States it is the midpoint of the Federal Reserve's target range, and for the euro area the main refinancing rate up to 17 September 2024 and the deposit facility rate from 18 September 2024. The real policy rate is the policy rate minus inflation in the same month. GDP growth is the change in seasonally and calendar adjusted real GDP on the quarter before, not annualized.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than chaining the quarterly growth from the first quarter of 2020 into an index with the fourth quarter of 2019 at 100, annualizing one US quarter for comparison, and subtracting euro area inflation from the ECB deposit rate for the sensitivity check.

**Limits:** the inflation measures differ in what they include, most of all in how they treat the cost of owner-occupied housing. The real rate uses past inflation, not expected inflation. GDP figures are revised for years after their first release, so the growth of a quarter can change between vintages. Four economies and six years show how to make the comparison, but they do not explain why the economies grew at different speeds.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** John B. Taylor (1993), [Discretion Versus Policy Rules in Practice](https://doi.org/10.1016/0167-2231(93)90009-L){:target="_blank"}, Carnegie-Rochester Conference Series on Public Policy 39, a rule for the policy rate from inflation and the output gap. Ben S. Bernanke and Olivier Blanchard (2025), [What Caused the US Pandemic-Era Inflation?](https://doi.org/10.1257/mac.20230195){:target="_blank"}, American Economic Journal: Macroeconomics 17(3), on the energy prices, shortages and labour markets behind the inflation of 2021 to 2023. Bureau of Labor Statistics, [2025 federal government shutdown: impact on the Consumer Price Index](https://www.bls.gov/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi-faq.htm){:target="_blank"}, what is missing for October 2025 and why.

{% include ft-charts-script.html %}
